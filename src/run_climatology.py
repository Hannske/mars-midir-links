"""How often does the link close at Gale crater? Dust climatology run.

Data: kriged daily dust scenarios of Montabone et al. 2015 (MY24-31, v2.0)
and Montabone et al. 2020 (MY34, v2.5), MCD website, CC BY-SA 3.0; 9.3 um
absorption column dust optical depth of the total column (cdodtot).
Visible extinction tau_0.67 = FACTOR x cdod, FACTOR 2.6 (range 1.5-3.0,
Montabone 2015 Sec. 2.3.4).
Grain size: 'fixed' r_eff 1.5 um; 'growing' r_eff(tau) piecewise linear
through scenarios A, C, D of the paper (Lemmon et al. 2019), v_eff 0.3.
Ratios R(lam, r_eff) come from results/dust_ratios.csv (src/run_dust.py).
A sol counts as closed when the margin is >= 3 dB at that elevation.
Run: python -m src.run_climatology
"""
import csv
import json
import numpy as np
from scipy.io import netcdf_file
from src.link import BASELINE, REQUIRED_DBM, received_dBm
from src.run_link import TAU_VIS_BASELINE

DB = 10 * np.log10(np.e)
GALE = (-4.59, 137.44)                      # lat, lon [deg]
YEARS = {24: "v2-0", 25: "v2-0", 26: "v2-0", 27: "v2-0", 28: "v2-0", 29: "v2-0",
         30: "v2-0", 31: "v2-0", 34: "v2-5"}
GLOBAL_STORM_YEARS = (25, 28, 34)
FACTORS = (1.5, 2.6, 3.0)
ELEVATIONS = np.arange(10.0, 90.1, 5.0)
GROWTH = ((0.6, 1.5), (2.11, 1.89), (8.5, 4.3))  # (tau_0.67, r_eff um): scenarios A, C, D
THRESHOLD_DB = 3.0


def gale_series(my):
    f = netcdf_file(f"data/raw/dust_climatology/dustscenario_MY{my}_{YEARS[my]}.nc", "r",
                    mmap=False)
    lat, lon = f.variables["latitude"][:], f.variables["longitude"][:]
    i, j = np.argmin(abs(lat - GALE[0])), np.argmin(abs(lon - GALE[1]))
    cd = f.variables["cdodtot"][:, i, j].astype(float)
    cd610 = f.variables["cdod610"][:, i, j].astype(float)
    return f.variables["Ls"][:].astype(float), cd, cd610


def ratio_table():
    rows = [r for r in csv.DictReader(open("results/dust_ratios.csv"))
            if float(r["v_eff"]) == 0.3 and float(r["k_scale"]) == 1.0]
    r = np.array([float(x["r_eff_um"]) for x in rows])
    return r, np.array([float(x["ratio_1.55"]) for x in rows]), \
        np.array([float(x["ratio_mid"]) for x in rows])


def r_eff_of_tau(tau, grains):
    if grains == "fixed":
        return np.full_like(tau, 1.5)
    t, r = zip(*GROWTH)
    return np.interp(tau, t, r)  # constant outside A..D


def zenith_loss(tau, lam_key, grains, gas_db, table):
    r_grid, r155, rmid = table
    ratio = r155 if lam_key == "1.55" else rmid
    return gas_db + DB * tau * np.interp(r_eff_of_tau(tau, grains), r_grid, ratio)


def closed_fraction(loss_zenith, m0, elev):
    return float(np.mean(m0 - loss_zenith / np.sin(np.radians(elev)) >= THRESHOLD_DB))


if __name__ == "__main__":
    g = json.load(open("results/gas_summary.json"))["nominal"]
    lam = {"1.55": 1.55, "mid": g["best_4.55_4.65_um"]}
    gas = {"1.55": g["loss_1.55_dB"], "mid": g["best_4.55_4.65_dB"]}
    m0 = {k: received_dBm(**dict(BASELINE, wavelength=v * 1e-6, loss_atm_dB=0.0)) - REQUIRED_DBM
          for k, v in lam.items()}
    table = ratio_table()
    rows, summary = [], {"lambda_mid_um": lam["mid"], "margin_no_atm_dB": m0["1.55"],
                         "years": list(YEARS), "tau_vis_baseline": TAU_VIS_BASELINE, "global_storm_years": list(GLOBAL_STORM_YEARS)}
    for k in lam:  # largest tau_0.67 that still closes, fixed 1.5 um grains
        R = np.interp(1.5, table[0], table[1] if k == "1.55" else table[2])
        for e in (90.0, 30.0):
            summary[f"tau_limit_{k}_e{e:.0f}"] = float(
                ((m0[k] - THRESHOLD_DB) * np.sin(np.radians(e)) - gas[k]) / (DB * R))
    for my in YEARS:
        ls, cd, cd610 = gale_series(my)
        assert np.all(np.isfinite(cd)) and cd.min() >= 0, my
        summary[f"MY{my}_n_sols"] = len(cd)
        summary[f"MY{my}_tau_vis_median"] = float(np.median(2.6 * cd))
        summary[f"MY{my}_tau_vis_max"] = float(np.max(2.6 * cd))
        summary[f"MY{my}_Ls_of_max"] = float(ls[np.argmax(cd)])
        summary[f"MY{my}_p_ratio_to_610"] = float(np.median(cd / cd610))
        summary[f"MY{my}_sols_above_baseline"] = int(np.sum(2.6 * cd > TAU_VIS_BASELINE))
        for fac in FACTORS:
            tau = fac * cd
            for grains in ("fixed", "growing"):
                for k in lam:
                    L = zenith_loss(tau, k, grains, gas[k], table)
                    for e in ELEVATIONS:
                        rows.append([my, fac, grains, k, e, closed_fraction(L, m0[k], e)])
    with open("results/climatology_closure.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["MY", "factor", "grains", "lam", "elevation_deg", "fraction_closed"])
        w.writerows(rows)

    def frac(my, fac, grains, k, e):
        return next(r[5] for r in rows if r[:5] == [my, fac, grains, k, e])

    for grains in ("fixed", "growing"):
        for k in lam:
            for e in (20.0, 30.0, 90.0):
                for fac in FACTORS:
                    v = [frac(my, fac, grains, k, e) for my in YEARS]
                    s = [frac(my, fac, grains, k, e) for my in GLOBAL_STORM_YEARS]
                    q = [frac(my, fac, grains, k, e) for my in YEARS if my not in GLOBAL_STORM_YEARS]
                    key = f"{grains}_{k}_e{e:.0f}_f{fac}"
                    summary[key + "_mean"] = float(np.mean(v))
                    summary[key + "_min"] = float(np.min(v))
                    summary[key + "_storm_years_mean"] = float(np.mean(s))
                    summary[key + "_quiet_years_mean"] = float(np.mean(q))
    json.dump(summary, open("results/climatology_summary.json", "w"), indent=2)
    for k, v in summary.items():
        if "_f2.6_" in k + "_" or k.startswith("MY"):
            print(k, v)
