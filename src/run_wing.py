"""Far wing of the CO2 nu3 band in the 4.557 um window, with a published chi factor.

The nominal run (src/run_gas.py) cuts CO2 lines at 25 cm^-1. Here the CO2 lines
are summed out to WING cm^-1 around the window, with the Voigt profile times the
sub-Lorentzian factor chi of Perrin & Hartmann (1989) for CO2-CO2 collisions
(Table 2: piecewise exponential with breaks at 3, 30, 120 cm^-1; Table 3:
B_i(T) = alpha + beta exp(-eps T); valid 190-800 K) and the (nu/nu_l) factor of
their Eq. (2). Martian layers are colder than 190 K, so T is clamped to 190 K
("clamped") or the fit extrapolated ("extrapolated"); pure Lorentz is the upper
bound. CO and H2O come from the saved nominal spectrum.
Output: results/wing_summary.json
Run after run_gas: python -m src.run_wing
"""
import json
import numpy as np
from hapi import partitionSum
from src import gas
from src.atmosphere import mars_layers

DB = 10 * np.log10(np.e)
WING = 600.0          # cm^-1; the line list starts at 1900 cm^-1 (about 300 cm^-1 below the window)
S_MIN = 1e-27         # cm/molecule; weaker lines add < 1e-6 dB here
# Perrin & Hartmann 1989, Table 3, CO2-CO2: (alpha, beta, eps)
B_PARAMS = ((0.0888, -0.160, 0.00410), (0.000, 0.0526, 0.00152), (0.0232, 0.0, 0.0))
BREAKS = (3.0, 30.0, 120.0)


def chi(dnu, T, t_min=None):
    """Perrin & Hartmann (1989) chi factor for CO2-CO2, |dnu| in cm^-1."""
    T = max(T, t_min) if t_min else T
    b1, b2, b3 = (a + b * np.exp(-e * T) for a, b, e in B_PARAMS)
    a1, a2, a3 = BREAKS
    d = np.abs(dnu)
    return np.where(d < a1, 1.0, np.where(
        d < a2, np.exp(-b1 * (d - a1)), np.where(
            d < a3, np.exp(-b1 * (a2 - a1) - b2 * (d - a2)),
            np.exp(-b1 * (a2 - a1) - b2 * (a3 - a2) - b3 * (d - a3)))))


def tau_co2(nu, lay, mode):
    """CO2 optical depth on nu; mode: 'cut25', 'lorentz', 'clamped', 'extrapolated'."""
    m = gas.MOLECULES["CO2"]
    L = gas.load_lines("CO2", nu[0], nu[-1], WING, s_min=S_MIN)
    iso, nu0, S0, E = L[:, 1].astype(int), L[:, 2], L[:, 3], L[:, 5]
    n_T = np.nan_to_num(L[:, m["gn"]], nan=0.75)
    tau = np.zeros_like(nu)
    for p_atm, T, N in lay:
        q = {i: partitionSum(m["mid"], i, [296.0, T]) for i in np.unique(iso)}
        S = gas.line_strength(S0, E, nu0, np.array([q[i][0] / q[i][1] for i in iso]), T)
        gl = L[:, m["gw"]] * (296.0 / T) ** n_T * p_atm
        ad = gas.doppler_hwhm(nu0, T, m["mass"])
        for c in range(0, len(nu0), 20000):  # chunks keep memory small
            sl = slice(c, c + 20000)
            d = nu[:, None] - nu0[None, sl]
            prof = gas.voigt(d, ad[None, sl], gl[None, sl])
            if mode == "cut25":
                prof = np.where(np.abs(d) <= 25.0, prof, 0.0)
            elif mode != "lorentz":
                prof = prof * chi(d, T, 190.0 if mode == "clamped" else None) * nu[:, None] / nu0[None, sl]
            tau += (S[None, sl] * gas.VMR["CO2"] * N * prof).sum(axis=1)
    return tau


if __name__ == "__main__":
    g = json.load(open("results/gas_summary.json"))["nominal"]
    lam = g["best_4.55_4.65_um"]
    d = np.load("data/processed/gas_mid_nominal.npz")
    nu_all = d["nu"]
    sel = np.abs(nu_all - 1e4 / lam) <= 0.25          # the 0.5 cm^-1 laser band
    nu = nu_all[sel]
    other = d["CO"][sel] + d["H2O"][sel]
    lay, _ = mars_layers()
    out = {"lambda_um": lam, "nominal_dB": g["best_4.55_4.65_dB"],
           "T_layers_min_K": float(lay[:, 1].min()), "T_layers_max_K": float(lay[:, 1].max()),
           "co2_nominal_dB": float(DB * -np.log(np.mean(np.exp(-d["CO2"][sel]))))}
    for mode in ("cut25", "lorentz", "clamped", "extrapolated"):
        t = tau_co2(nu, lay, mode)
        out[f"co2_{mode}_dB"] = float(DB * -np.log(np.mean(np.exp(-t))))
        out[f"total_{mode}_dB"] = float(DB * -np.log(np.mean(np.exp(-(t + other)))))
        print(mode, out[f"co2_{mode}_dB"], out[f"total_{mode}_dB"])
    assert abs(out["co2_cut25_dB"] - out["co2_nominal_dB"]) < 0.3 * out["co2_nominal_dB"] + 1e-4
    json.dump(out, open("results/wing_summary.json", "w"), indent=2)
