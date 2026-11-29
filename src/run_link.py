"""Link margin at 1.55 um and in the mid-IR window for literature scenarios.

Same budget as the baseline (src/link.py, fixed 380 urad divergence, so
G_r * L_fs does not depend on wavelength); only the atmospheric loss changes:
  L_atm = 4.343 * (tau_gas + tau_vis * ratio(lambda, r_eff, v_eff)) / sin(elev).
Output: results/link_scenarios.csv
Run after run_gas and run_dust: python -m src.run_link
"""
import csv
import json
import numpy as np
from src import dust
from src.link import BASELINE, REQUIRED_DBM, received_dBm

DB = 10 * np.log10(np.e)
# name, tau_vis (0.67 um), r_eff [um], v_eff, source
SCENARIOS = [
    ("clear (pre-storm)", 0.6, 1.5, 0.3, "Lemmon2019"),
    ("baseline dusty season", None, 1.5, 0.3, "FernandezRodriguez2024"),
    ("storm onset", 2.11, 1.89, 0.3, "Lemmon2019 sol 2081"),
    ("storm peak, surface sizes", 8.5, 4.3, 0.3, "Lemmon2019"),
    # surface sizes with the narrow orbital width: worst case for the mid-IR (review M1)
    ("storm peak, large narrow grains", 8.5, 4.3, 0.1, "Lemmon2019, Luginin2020"),
    ("storm peak, orbital sizes", 8.5, 1.5, 0.1, "Luginin2020"),
]
ELEVATIONS = (90.0, 30.0)
# baseline: 7.2 dB at 1.55 um, zenith; their Angstrom exponent -0.082 gives
# tau_1.55 = (1.55/0.67)^0.082 tau_0.67 = 1.071 tau_0.67 (they round it to 1.1)
ANGSTROM_FACTOR = (1.55 / 0.67) ** 0.082
TAU_VIS_BASELINE = BASELINE["loss_atm_dB"] / DB / ANGSTROM_FACTOR


def margin(loss_db, lam_m):
    b = dict(BASELINE, wavelength=lam_m, loss_atm_dB=loss_db)
    return received_dBm(**b) - REQUIRED_DBM


if __name__ == "__main__":
    g = json.load(open("results/gas_summary.json"))["nominal"]
    lam_mid = g["best_4.55_4.65_um"]
    gas_db = {1.55: g["loss_1.55_dB"], lam_mid: g["best_4.55_4.65_dB"]}
    rows = []
    for name, tau_vis, r, v, src in SCENARIOS:
        tau_vis = TAU_VIS_BASELINE if tau_vis is None else tau_vis
        for elev in ELEVATIONS:
            am = 1 / np.sin(np.radians(elev))
            row = [name, src, round(tau_vis, 3), r, v, elev]
            for lam in (1.55, lam_mid):
                loss = (gas_db[lam] + DB * tau_vis * dust.tau_ratio(lam, r, v)) * am
                row += [round(loss, 2), round(margin(loss, lam * 1e-6), 2)]
            rows.append(row)
            print(row)
    with open("results/link_scenarios.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["scenario", "source", "tau_vis", "r_eff_um", "v_eff", "elevation_deg",
                    "loss_1.55_dB", "margin_1.55_dB", f"loss_{lam_mid:.3f}_dB",
                    f"margin_{lam_mid:.3f}_dB"])
        w.writerows(rows)
