"""Supporting numbers for the text (explanations, not new results).

Single-grain Mie maximum, absorption per path, single-scattering albedo,
k sensitivity of <C_ext>, monotonicity of the loss difference in r_eff,
laser band vs orbital Doppler shift, CO line spacing near the windows,
Gaussian beam size for 380 urad, and the share of a pass below 30 deg.
Output: results/checks_summary.json
Run after run_gas and run_dust: python -m src.run_checks
"""
import csv
import json
import numpy as np
import miepython
from src import dust, gas
from src.link import BASELINE

C = 2.99792458e8
GM_MARS = 4.2828e13      # m^3 s^-2
R_MARS = 3389.5e3        # m, mean radius


def first_mie_max(m):
    """Size parameter and Q_ext of the first broad (interference) maximum of a
    single sphere; Q_ext is smoothed over dx = 0.5 to step over the ripples."""
    x = np.linspace(0.1, 8, 16000)
    q = miepython.efficiencies_mx(m, x)[0]
    n = int(0.5 / (x[1] - x[0]))
    i = np.argmax(np.convolve(q, np.ones(n) / n, "same")[n:-n]) + n
    return float(x[i]), float(q[i])


def mean_cs(lam, r_eff, v_eff, m):
    """<C_ext>, <C_sca> over the gamma distribution [um^2]."""
    r = dust.radius_grid(r_eff, v_eff, 1000)
    qe, qs = miepython.efficiencies_mx(m, 2 * np.pi * r / lam)[:2]
    w = dust.gamma_dist(r, r_eff, v_eff)
    return [np.trapezoid(np.pi * r**2 * q * w, r) / np.trapezoid(w, r) for q in (qe, qs)]


def pass_share_below(e_lo, e_hi, h):
    """Overhead circular pass: share of the time above e_lo spent below e_hi.
    Time is proportional to the central angle lambda(e) = arccos(R cos e/(R+h)) - e."""
    lam = lambda e: np.arccos(R_MARS * np.cos(np.radians(e)) / (R_MARS + h)) - np.radians(e)
    return float((lam(e_lo) - lam(e_hi)) / lam(e_lo))


if __name__ == "__main__":
    g = json.load(open("results/gas_summary.json"))["nominal"]
    lam_mid = g["best_4.55_4.65_um"]
    out = {}
    for key, lam in (("1.55", 1.55), ("mid", lam_mid)):
        m = dust.refractive_index(lam)
        x, q = first_mie_max(m)
        out[f"mie_first_max_x_{key}"] = x
        out[f"mie_first_max_q_{key}"] = q
        out[f"mie_first_max_r_um_{key}"] = x * lam / (2 * np.pi)
        out[f"mie_first_max_dphi_{key}"] = 2 * x * (m.real - 1)
        x15 = 2 * np.pi * 1.5 / lam
        out[f"x_r1.5_{key}"] = x15
        out[f"q_r1.5_{key}"] = float(miepython.efficiencies_mx(m, np.array([x15]))[0][0])
        out[f"abs_coeff_per_um_{key}"] = 4 * np.pi * -m.imag / lam
        ce, cs = mean_cs(lam, 1.5, 0.3, m)
        out[f"ssa_reff1.5_{key}"] = cs / ce
        out[f"k_{key}"] = -m.imag
    m2 = dust.refractive_index(lam_mid, 2.0)
    out["cext_change_k_x2_mid"] = mean_cs(lam_mid, 1.5, 0.3, m2)[0] / mean_cs(
        lam_mid, 1.5, 0.3, dust.refractive_index(lam_mid))[0] - 1
    out["abs_coeff_ratio_mid_to_1.55"] = out["abs_coeff_per_um_mid"] / out["abs_coeff_per_um_1.55"]
    out["k_ratio_mid_to_1.55"] = out["k_mid"] / out["k_1.55"]

    # loss difference R_mid - R_1.55 must be monotonic in r_eff between scenarios E and D
    rows = [r for r in csv.DictReader(open("results/dust_ratios.csv")) if float(r["k_scale"]) == 1.0]
    for v in ("0.1", "0.3"):
        sel = [r for r in rows if r["v_eff"].startswith(v)]
        r_eff = np.array([float(r["r_eff_um"]) for r in sel])
        d = np.array([float(r["ratio_mid"]) - float(r["ratio_1.55"]) for r in sel])
        lo, hi = int(np.argmin(d)), int(np.argmax(d))  # dR rises between its minimum and maximum
        out[f"dR_rising_from_um_v{v}"] = float(r_eff[lo])
        out[f"dR_rising_to_um_v{v}"] = float(r_eff[hi])
        out[f"dR_monotonic_between_v{v}"] = bool(np.all(np.diff(d[lo:hi + 1]) > 0))

    # laser band vs Doppler shift of a circular orbit at the baseline range
    v_orb = np.sqrt(GM_MARS / (R_MARS + BASELINE["distance"]))
    out["v_orbit_km_s"] = v_orb / 1e3
    out["laser_band_GHz"] = 0.5 * 100 * C / 1e9
    for key, lam in (("1.55", 1.55), ("mid", lam_mid)):
        out[f"doppler_max_GHz_{key}"] = v_orb / (lam * 1e-6) / 1e9  # upper bound: full orbital speed

    # CO lines near the windows (strong lines only)
    L = gas.load_lines("CO", 2100.0, 2250.0, wing=0.0, s_min=1e-21)
    nu0 = np.sort(L[L[:, 1] == 1, 2])
    for key, nu in (("mid_window", 1e4 / lam_mid), ("best_4.5_4.8", 1e4 / g["best_4.5_4.8_um"]),
                    ("hapi_max_dev", 2143.08)):
        out[f"co_nearest_line_cm-1_{key}"] = float(nu0[np.argmin(abs(nu0 - nu))])
        out[f"co_gap_cm-1_{key}"] = float(np.diff(nu0)[np.searchsorted(nu0, nu) - 1])
    out["co_spacing_median_cm-1"] = float(np.median(np.diff(nu0)))
    out["co_band_centre_gap_cm-1"] = [float(nu0[nu0 < 2143.3].max()), float(nu0[nu0 > 2143.3].min())]

    # Gaussian beam: full divergence theta = 4 lambda / (pi D)
    out["gauss_D_cm_for_380urad_mid"] = 4 * lam_mid * 1e-6 / (np.pi * BASELINE["theta"]) * 100
    out["pass_share_10_to_30_of_above_10"] = pass_share_below(10, 30, BASELINE["distance"])
    out["angstrom_factor_from_exponent"] = (1.55 / 0.67) ** 0.082
    # Curiosity sol 2081 (scenario C): landing 2012-08-06 05:17 UTC = sol 0, 1 sol = 88775.244 s
    import datetime as dt
    t0 = dt.datetime(2012, 8, 6, 5, 17)
    out["sol2081_utc_date"] = (t0 + dt.timedelta(seconds=2081 * 88775.244)).date().isoformat()

    # real index n at the mid-IR wavelength shifted by +-0.05 (review M3): crossover r*, v_eff 0.3
    r_grid = np.arange(1.5, 4.01, 0.05)
    base = dust.refractive_index(lam_mid)
    r155 = np.array([dust.tau_ratio(1.55, r) for r in r_grid])
    for dn in (-0.05, 0.0, 0.05):
        m = complex(base.real + dn, base.imag)
        rmid = np.array([dust.mean_cext(lam_mid, r, 0.3, m, dust.radius_grid(r, 0.3, 1000))
                         / dust.mean_cext(dust.LAM_VIS, r, 0.3, None, dust.radius_grid(r, 0.3, 1000))
                         for r in r_grid])
        out[f"r_star_n_shift_{dn:+.2f}"] = float(dust.zero_crossing(r_grid, rmid - r155))

    # radius grid: 1000 vs 3000 points, max relative change of <C_ext> (Methods, Validation)
    dev = []
    for lam in (0.67, 1.55, lam_mid):
        for r in (0.5, 1.5, 3.0, 7.0):
            for v in (0.1, 0.4):
                c1 = dust.mean_cext(lam, r, v, r=dust.radius_grid(r, v, 1000))
                c3 = dust.mean_cext(lam, r, v, r=dust.radius_grid(r, v, 3000))
                dev.append(abs(c1 / c3 - 1))
    out["radius_grid_1000_vs_3000_max_rel"] = float(max(dev))

    assert 0 < out["pass_share_10_to_30_of_above_10"] < 1
    json.dump(out, open("results/checks_summary.json", "w"), indent=2)
    for k, v in out.items():
        print(k, v)
