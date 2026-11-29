"""Dust extinction ratios tau(lambda)/tau(0.67 um) and the mid-IR advantage map.

Outputs
  results/dust_ratios.csv    r_eff, v_eff, k_scale, ratio_1.55, ratio_mid
  results/dust_summary.json  crossover radius r* where L(mid) = L(1.55),
                             with sensitivities to v_eff and to k at 4.6 um
Wavelength of the mid-IR link: the gas window from results/gas_summary.json
(falls back to 4.60 um if run_gas has not been run).
Run: python -m src.run_dust
"""
import csv
import json
import numpy as np
from src import dust

R_EFF = np.round(np.arange(0.5, 7.01, 0.1), 2)   # um, covers Lemmon et al. 2019 range
V_EFF = (0.1, 0.2, 0.3, 0.4)                      # 0.3 nominal; 0.1 from ACS (Luginin 2020)
K_SCALE = (0.5, 1.0, 2.0)                         # k at the mid-IR wavelength x 0.5 / 1 / 2 (F1)
N_RADII = 1000   # radius grid; 0.1 % from a 3000-point grid (checked 28 Nov)


def mid_wavelength():
    try:
        with open("results/gas_summary.json") as f:
            return json.load(f)["nominal"]["best_4.55_4.65_um"]
    except (FileNotFoundError, KeyError):
        return 4.60


if __name__ == "__main__":
    lam = mid_wavelength()
    rows, summary = [], {"lambda_mid_um": lam, "n_radii": N_RADII}
    for v in V_EFF:
        grids = [dust.radius_grid(r, v, N_RADII) for r in R_EFF]
        c067 = np.array([dust.mean_cext(dust.LAM_VIS, r, v, r=g) for r, g in zip(R_EFF, grids)])
        r155 = np.array([dust.mean_cext(1.55, r, v, r=g) for r, g in zip(R_EFF, grids)]) / c067
        for ks in K_SCALE:
            m = dust.refractive_index(lam, ks)
            rmid = np.array([dust.mean_cext(lam, r, v, m, g) for r, g in zip(R_EFF, grids)]) / c067
            rows += [(r, v, ks, a, b) for r, a, b in zip(R_EFF, r155, rmid)]
            summary[f"r_star_v{v}_k{ks}"] = float(dust.zero_crossing(R_EFF, rmid - r155))
            print(v, ks, summary[f"r_star_v{v}_k{ks}"], flush=True)
        if v == 0.3:
            summary["ratio_1.55_reff1.5_v0.3"] = float(r155[np.argmin(abs(R_EFF - 1.5))])
    with open("results/dust_ratios.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["r_eff_um", "v_eff", "k_scale", "ratio_1.55", "ratio_mid"])
        w.writerows(rows)
    with open("results/dust_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
