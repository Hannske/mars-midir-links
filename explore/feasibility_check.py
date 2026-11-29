"""Feasibility check (session 3): gas + dust zenith loss, 1.55 um vs 4-5 um.

SMOKE TEST, NOT A RESULT. Rough choices, all to be revisited:
- Pathfinder ASI profile above 9 km; below 9 km a fixed lapse rate of
  2.5 K/km, integrated hydrostatically (option 1, decided 27 Nov).
- Own Voigt line-by-line (scipy wofz), 1 cm^-1 wing for weak lines and
  25 cm^-1 for strong ones; no line mixing, no sub-Lorentzian CO2 wings,
  no pressure shift.
- CO2: gamma_self; CO: gamma_CO2; H2O: 1.7 x gamma_air (gamma_CO2 missing).
- VMR: CO2 0.951, CO 7.47e-4 (Franz 2017), H2O 10 pr-um column, uniform.
- Dust: Mie, gamma distribution v_eff 0.3, Wolff indices (Ranjan copy).
Run: python explore/feasibility_check.py
"""
import numpy as np
import miepython
from hapi import partitionSum
from scipy.special import wofz

K, AMU, G, C2 = 1.380649e-23, 1.66054e-27, 3.71, 1.4388

# --- profile -----------------------------------------------------------
d = np.genfromtxt("data/raw/profiles/pathfinder/edl_ddr.tab", delimiter=",")
z_top, p_top, T_top = d[::-1, 2], d[::-1, 6], d[::-1, 7]  # ascending z
keep = z_top < 80
z_top, p_top, T_top = z_top[keep], p_top[keep], T_top[keep]
LAPSE = 2.5  # K/km below 9 km
z_lo = np.linspace(0, z_top[0], 91)
T_lo = T_top[0] + LAPSE * (z_top[0] - z_lo)
# hydrostatic downward from 9 km: dlnp/dz = -m g / (k T), m = 43.49 amu
m_air = 43.49 * AMU
H_inv = m_air * G / (K * T_lo) * 1e3  # 1/km
seg = (H_inv[:-1] + H_inv[1:]) / 2 * np.diff(z_lo)
lnp = np.log(p_top[0]) + np.concatenate([np.cumsum(seg[::-1])[::-1], [0]])
z = np.concatenate([z_lo[:-1], z_top]); p = np.concatenate([np.exp(lnp[:-1]), p_top])
T = np.concatenate([T_lo[:-1], T_top])

# layers on a coarse grid; column from dp/(m g)
edges = np.concatenate([np.arange(0, 20, 1.0), np.arange(20, 82, 4.0)])
pe = np.exp(np.interp(edges, z, np.log(p)))
layers = []
for a, b, pa, pb in zip(edges[:-1], edges[1:], pe[:-1], pe[1:]):
    sel = (z >= a) & (z <= b)
    Tl = np.mean(T[sel]) if sel.any() else np.interp((a + b) / 2, z, T)
    N = (pa - pb) * 100 / (m_air * G) * 1e-4  # molecules / cm^2
    layers.append((np.sqrt(pa * pb) / 1013.25, Tl, N))
N_tot = sum(L[2] for L in layers)
print(f"surface p = {p[0]:.2f} mbar, T = {T[0]:.1f} K, column = {N_tot:.2e} cm^-2")

H2O_VMR = 10e-4 / 18 * 6.022e23 / N_tot  # 10 pr-um
GASES = {  # molecule: (file, mass amu, vmr, width column, n column, scale)
    "CO2": (2, 44.0, 0.951, 9, 10, 1.0),
    "CO": (5, 28.0, 7.47e-4, 11, 12, 1.0),
    "H2O": (1, 18.0, H2O_VMR, 6, 7, 1.7),  # shortcut: air x 1.7, replace by Tan 2022 values
}


def load(name, lo, hi):
    a = np.genfromtxt(f"data/raw/hitran/{name}.data", delimiter=",", comments=None,
                      missing_values="#", filling_values=np.nan)
    a = a[np.isfinite(a[:, 1])]  # shortcut: drops CO2 isotopologues 11, 12 ('A', 'B'), trace only
    a[a[:, 1] == 0, 1] = 10  # HITRAN writes isotopologue 10 as '0'
    return a[(a[:, 2] > lo - 25) & (a[:, 2] < hi + 25) & (a[:, 3] > 1e-30)]


def tau_spectrum(lo, hi, step=0.001):
    nu = np.arange(lo, hi, step)
    tau = {g: np.zeros_like(nu) for g in GASES}
    for g, (mid, mass, vmr, gw, gn, scale) in GASES.items():
        L = load(g, lo, hi)
        isos = L[:, 1].astype(int)
        for p_atm, Tl, N in layers:
            Q = {i: partitionSum(mid, i, [296.0, Tl]) for i in np.unique(isos)}
            qr = np.array([Q[i][0] / Q[i][1] for i in isos])
            nu0, S0, E = L[:, 2], L[:, 3], L[:, 5]
            S = S0 * qr * np.exp(-C2 * E * (1 / Tl - 1 / 296)) * \
                (1 - np.exp(-C2 * nu0 / Tl)) / (1 - np.exp(-C2 * nu0 / 296))
            gL = scale * L[:, gw] * (296 / Tl) ** np.nan_to_num(L[:, gn], nan=0.7) * p_atm
            gD = nu0 / 2.99792458e8 * np.sqrt(2 * K * Tl / (mass * AMU))  # 1/e half width
            col = vmr * N
            for k in np.nonzero(S * col > 1e-6)[0]:  # skip lines with peak tau << 1e-4
                w = 25.0 if S[k] > 1e-22 else 1.0
                i0, i1 = np.searchsorted(nu, [nu0[k] - w, nu0[k] + w])
                if i0 == i1:
                    continue
                x = (nu[i0:i1] - nu0[k]) / gD[k]
                prof = wofz(x + 1j * gL[k] / gD[k]).real / (gD[k] * np.sqrt(np.pi))
                tau[g][i0:i1] += S[k] * col * prof
    return nu, tau


# --- dust --------------------------------------------------------------
oc = np.loadtxt("data/raw/optical_constants/Dust_Refractive_Indicies.txt", skiprows=1)
R = np.logspace(-2, np.log10(80), 3000)


def m_dust(lam):
    return complex(np.interp(lam, oc[:, 0], oc[:, 1]), -np.interp(lam, oc[:, 0], oc[:, 2]))


def mean_cext(lam, r_eff, v_eff=0.3):
    q = miepython.efficiencies_mx(m_dust(lam), 2 * np.pi * R / lam)[0]
    n = R ** ((1 - 3 * v_eff) / v_eff) * np.exp(-R / (r_eff * v_eff))
    return np.trapezoid(np.pi * R**2 * q * n, R) / np.trapezoid(n, R)


if __name__ == "__main__":
    dB = 10 * np.log10(np.e)
    res = {}
    for band, (lo, hi) in {"1.55": (6430.0, 6475.0), "mid": (2000.0, 2350.0)}.items():
        nu, tau = tau_spectrum(lo, hi)
        res[band] = (nu, tau)
        np.savez(f"data/processed/feasibility_tau_{band}.npz", nu=nu, **tau)
    nu, tau = res["1.55"]
    t155 = sum(tau.values())
    i = np.argmin(abs(nu - 1e4 / 1.55))
    print(f"\n1.55 um: zenith gas loss at 6451.6 cm^-1 = {dB * t155[i]:.4f} dB, "
          f"band median {dB * np.median(t155):.4f} dB")
    nu, tau = res["mid"]
    tot = sum(tau.values())
    print("\nmid-IR zenith gas loss [dB]: median / best 0.5 cm^-1 window per 0.1 um bin")
    win = int(0.5 / 0.001)
    smooth = np.convolve(tot, np.ones(win) / win, "same")
    for l0 in np.arange(4.3, 5.0, 0.1):
        sel = (1e4 / nu >= l0) & (1e4 / nu < l0 + 0.1)
        j = np.argmin(smooth[sel] + 1e9 * ~np.isfinite(smooth[sel]))
        parts = " ".join(f"{g}={dB * np.median(tau[g][sel]):.3f}" for g in tau)
        print(f"  {l0:.1f}-{l0 + 0.1:.1f} um: median {dB * np.median(tot[sel]):8.3f}  "
              f"best {dB * smooth[sel][j]:.4f} at {1e4 / nu[sel][j]:.4f} um  ({parts})")
    # best clean window near 4.6 um
    sel = (1e4 / nu > 4.55) & (1e4 / nu < 4.65)
    j = np.argmin(smooth[sel]); lam_best = 1e4 / nu[sel][j]
    print(f"\nbest 0.5 cm^-1 window in 4.55-4.65 um: {lam_best:.4f} um, {dB * smooth[sel][j]:.4f} dB")

    print("\ndust zenith loss [dB] per unit visible (0.67 um) optical depth")
    print("r_eff  1.55um  4.6um  | storm tau_vis=4: 1.55um  4.6um  saved")
    for r_eff in (1.0, 1.5, 2.0, 3.0, 4.0, 5.0):
        c0 = mean_cext(0.67, r_eff)
        q155, q46 = mean_cext(1.55, r_eff) / c0, mean_cext(lam_best, r_eff) / c0
        print(f"{r_eff:5.1f}  {dB * q155:6.2f}  {dB * q46:5.2f}  |"
              f"  {4 * dB * q155:15.1f}  {4 * dB * q46:5.1f}  {4 * dB * (q155 - q46):+6.1f}")
