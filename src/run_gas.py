"""Gas transmission over 4.0-5.0 um and around 1.55 um (zenith).

Outputs
  data/processed/gas_{band}_{case}.npz   spectra (not committed, ~10 MB)
  results/gas_summary.json               numbers quoted in the paper
Cases: nominal (lapse 2.5 K/km, 10 pr-um H2O, 25 cm^-1 wing) and one-at-a-time
sensitivities (lapse 1.5 / 3.5 K/km, H2O 0 / 30 pr-um, wing 5 cm^-1).
Run: python -m src.run_gas            (about 15 min for all cases)
"""
import json
import os
import numpy as np
from src.atmosphere import mars_layers
from src import gas

BANDS = {"mid": (2000.0, 2500.0), "nir": (6430.0, 6475.0)}  # 4.0-5.0 um, 1.545-1.555 um
STEP = 0.001          # cm^-1, < Doppler HWHM (~0.002 cm^-1 at 4.6 um)
LASER_BAND = 0.5      # cm^-1 full width (15 GHz): 10 Gbit/s modulation plus orbital Doppler shift
CASES = {
    "nominal": dict(lapse=2.5, h2o=10.0, wing=25.0),
    "lapse1.5": dict(lapse=1.5, h2o=10.0, wing=25.0),
    "lapse3.5": dict(lapse=3.5, h2o=10.0, wing=25.0),
    "h2o0": dict(lapse=2.5, h2o=0.0, wing=25.0),
    "h2o30": dict(lapse=2.5, h2o=30.0, wing=25.0),
    "wing5": dict(lapse=2.5, h2o=10.0, wing=5.0),
}


def spectrum(band, lapse, h2o, wing):
    lay, (z, p, T) = mars_layers(lapse)
    nu = np.arange(*BANDS[band], STEP)
    vmr = dict(gas.VMR, H2O=gas.h2o_vmr(h2o, lay[:, 2].sum()))
    tau = {m: gas.tau_molecule(nu, m, lay, vmr[m], wing=wing) for m in gas.MOLECULES}
    return nu, tau, dict(p_surface_mbar=float(p[0]), T_surface_K=float(T[0]),
                         column_cm2=float(lay[:, 2].sum()))


def surface_widths(lay):
    """Median Doppler and Lorentz HWHM [cm^-1] of CO lines (2100-2200 cm^-1)
    in the lowest layer, quoted in the Theory section."""
    p_atm, T, _ = lay[0]
    L = gas.load_lines("CO", 2100.0, 2200.0, wing=0.0, s_min=1e-22)
    m = gas.MOLECULES["CO"]
    gl = L[:, m["gw"]] * (296.0 / T) ** L[:, m["gn"]] * p_atm
    return dict(doppler_hwhm=float(np.median(gas.doppler_hwhm(L[:, 2], T, m["mass"]))),
                lorentz_hwhm=float(np.median(gl)), p_atm=float(p_atm), T=float(T))


def summarise(nu, tau):
    tot = sum(tau.values())
    eq = gas.band_average(nu, tot, LASER_BAND)
    return tot, eq


if __name__ == "__main__":
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    db = 10 * np.log10(np.e)
    out = {"laser_band_cm-1": LASER_BAND, "step_cm-1": STEP,
           "co_widths_surface": surface_widths(mars_layers()[0])}
    for case, kw in CASES.items():
        res = {}
        for band in BANDS:
            nu, tau, prof = spectrum(band, **kw)
            np.savez_compressed(f"data/processed/gas_{band}_{case}.npz", nu=nu, **tau)
            tot, eq = summarise(nu, tau)
            if band == "nir":
                i = np.argmin(abs(1e4 / nu - 1.55))
                res["loss_1.55_dB"] = float(db * eq[i])
            else:
                lam_b, t_b = gas.best_window(nu, eq, 4.5, 4.8)
                lam46, t46 = gas.best_window(nu, eq, 4.55, 4.65)
                i = np.argmin(abs(1e4 / nu - 4.6))
                res.update({
                    "best_4.5_4.8_um": float(lam_b), "best_4.5_4.8_dB": float(db * t_b),
                    "best_4.55_4.65_um": float(lam46), "best_4.55_4.65_dB": float(db * t46),
                    "loss_at_4.600_dB": float(db * eq[i]),
                    "frac_4.5_4.8_below_0.1dB": float(np.mean(
                        db * eq[(1e4 / nu > 4.5) & (1e4 / nu < 4.8)] < 0.1))})
            res.update(prof)
        out[case] = res
        print(case, res)
    with open("results/gas_summary.json", "w") as f:
        json.dump(out, f, indent=2)
