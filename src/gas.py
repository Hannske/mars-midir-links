"""Line-by-line gas optical depth for CO2, CO and H2O on Mars (HITRAN2020).

Voigt profile (scipy wofz), line strengths scaled to the layer temperature
with HAPI's TIPS-2021 partition sums. Wavenumbers in cm^-1.
Choices (see log/notebook.md): CO2 broadened by gamma_self (CO2 is the bath
gas), CO by gamma_CO2, H2O by 1.7 x gamma_air (gamma_CO2 missing, F2); no
line mixing, no pressure shift, Lorentz wings cut at 25 cm^-1. Near a line
this overestimates (real CO2 wings are sub-Lorentzian, Perrin 1989), but the
cut drops the far wing of the 4.3 um band in the 4.56 um window (F10).
"""
import numpy as np
from scipy.special import wofz

K_B, AMU, C2, C_LIGHT = 1.380649e-23, 1.66053907e-27, 1.4387769, 2.99792458e8

# file, HITRAN id, mass [amu], width column, T-exponent column, width scale
MOLECULES = {
    "CO2": dict(mid=2, mass=44.0, gw=9, gn=10, scale=1.0),
    "CO":  dict(mid=5, mass=28.0, gw=11, gn=12, scale=1.0),
    "H2O": dict(mid=1, mass=18.0, gw=6, gn=7, scale=1.7),  # shortcut: replace by Tan et al. 2022 values
}
# Franz et al. 2017, revised SAM volume mixing ratios
VMR = {"CO2": 0.949, "CO": 7.47e-4}


def h2o_vmr(pr_um, column):
    """Uniform H2O mixing ratio for a column of pr_um precipitable micrometres."""
    return pr_um * 1e-4 / 18.015 * 6.02214076e23 / column


def load_lines(name, lo, hi, wing=25.0, s_min=1e-30):
    """HITRAN lines within [lo - wing, hi + wing]; columns as in data/README.md."""
    a = np.genfromtxt(f"data/raw/hitran/{name}.data", delimiter=",", comments=None,
                      missing_values="#", filling_values=np.nan)
    a = a[np.isfinite(a[:, 1])]  # shortcut: drops CO2 isotopologues 11, 12 ('A', 'B'), trace only
    a[a[:, 1] == 0, 1] = 10      # HITRAN writes isotopologue 10 as '0'
    return a[(a[:, 2] > lo - wing) & (a[:, 2] < hi + wing) & (a[:, 3] > s_min)]


def line_strength(S0, E, nu0, q_ratio, T):
    """S(T) from S(296 K); q_ratio = Q(296)/Q(T)."""
    return (S0 * q_ratio * np.exp(-C2 * E * (1 / T - 1 / 296.0))
            * (1 - np.exp(-C2 * nu0 / T)) / (1 - np.exp(-C2 * nu0 / 296.0)))


def doppler_hwhm(nu0, T, mass):
    return nu0 / C_LIGHT * np.sqrt(2 * np.log(2) * K_B * T / (mass * AMU))


def voigt(x_minus_nu0, alpha_d, gamma_l):
    """Area-normalised Voigt profile [cm]; alpha_d, gamma_l are HWHM [cm^-1]."""
    s = alpha_d / np.sqrt(2 * np.log(2))
    z = (x_minus_nu0 + 1j * gamma_l) / (s * np.sqrt(2))
    return wofz(z).real / (s * np.sqrt(2 * np.pi))


def tau_molecule(nu, name, lay, vmr, wing=25.0, strong=1e-22, weak_wing=1.0,
                 tau_floor=1e-6, iso_max=None):
    """Zenith optical depth of one molecule on grid nu for layers lay
    (columns p_atm, T, N). Lines with S > strong get the full wing; weaker
    lines get weak_wing (their far wings are below tau_floor).
    iso_max limits the isotopologues (used for the HAPI comparison)."""
    from hapi import partitionSum
    m = MOLECULES[name]
    L = load_lines(name, nu[0], nu[-1], wing)
    if iso_max is not None:
        L = L[L[:, 1] <= iso_max]
    iso = L[:, 1].astype(int)
    nu0, S0, E = L[:, 2], L[:, 3], L[:, 5]
    n_T = np.nan_to_num(L[:, m["gn"]], nan=0.75)
    tau = np.zeros_like(nu)
    for p_atm, T, N in lay:
        q = {i: partitionSum(m["mid"], i, [296.0, T]) for i in np.unique(iso)}
        S = line_strength(S0, E, nu0, np.array([q[i][0] / q[i][1] for i in iso]), T)
        gl = m["scale"] * L[:, m["gw"]] * (296.0 / T) ** n_T * p_atm
        ad = doppler_hwhm(nu0, T, m["mass"])
        col = vmr * N
        for k in np.nonzero(S * col / ad > tau_floor)[0]:
            w = wing if S[k] > strong else weak_wing
            i0, i1 = np.searchsorted(nu, [nu0[k] - w, nu0[k] + w])
            if i1 > i0:
                tau[i0:i1] += S[k] * col * voigt(nu[i0:i1] - nu0[k], ad[k], gl[k])
    return tau


def band_average(nu, tau, width):
    """Transmission averaged over a laser band of full width [cm^-1],
    returned as the equivalent optical depth -ln<exp(-tau)>."""
    n = max(1, int(round(width / (nu[1] - nu[0]))))
    t = np.convolve(np.pad(np.exp(-tau), n, mode="edge"), np.ones(n) / n, mode="same")[n:-n]
    return -np.log(np.clip(t, 1e-300, None))


def best_window(nu, tau_eq, lam_lo, lam_hi):
    """Wavelength [um] and equivalent tau of the clearest point in a range."""
    lam = 1e4 / nu
    sel = (lam >= lam_lo) & (lam <= lam_hi)
    j = np.argmin(tau_eq[sel])
    return lam[sel][j], tau_eq[sel][j]
