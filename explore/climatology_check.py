"""Smoke test: how often would the link close at Gale crater over a Mars year?

Montabone et al. 2015 kriged dust scenarios (MCD website, CC BY-SA 3.0):
9.3 um absorption column dust optical depth, total column (cdodtot).
Visible extinction tau_0.67 ~ 2.6 x cdod (Montabone 2015, Sec. 2.3.4;
the paper gives 1.5-3.0 as the range). Grain size fixed at r_eff 1.5 um,
v_eff 0.3 (seasonal dust); storm grain growth is NOT modelled here.
Run: python -m explore.climatology_check
"""
import json
import numpy as np
from scipy.io import netcdf_file
from src import dust
from src.link import BASELINE, REQUIRED_DBM, received_dBm

DB = 10 * np.log10(np.e)
GALE = (-4.59, 137.44)          # lat, lon (deg)
FACTORS = (1.5, 2.6, 3.0)       # IR absorption -> visible extinction
YEARS = (28, 30)                # MY28: global storm; MY30: no global storm


def gale_series(my):
    f = netcdf_file(f"data/raw/dust_climatology/dustscenario_MY{my}_v2-0.nc", "r",
                    mmap=False)
    lat, lon = f.variables["latitude"][:], f.variables["longitude"][:]
    i, j = np.argmin(abs(lat - GALE[0])), np.argmin(abs(lon - GALE[1]))
    return f.variables["Ls"][:].copy(), f.variables["cdodtot"][:, i, j].copy()


def tau_max(lam_um, gas_db, elev=90.0):
    """Largest tau_0.67 for which the margin stays >= 3 dB."""
    m0 = received_dBm(**dict(BASELINE, wavelength=lam_um * 1e-6, loss_atm_dB=0.0)) - REQUIRED_DBM
    am = 1 / np.sin(np.radians(elev))
    return ((m0 - 3.0) / am - gas_db) / (DB * dust.tau_ratio(lam_um, 1.5, 0.3))


if __name__ == "__main__":
    g = json.load(open("results/gas_summary.json"))["nominal"]
    lam_mid = g["best_4.55_4.65_um"]
    lim = {(lam, e): tau_max(lam, gdb, e)
           for lam, gdb in ((1.55, g["loss_1.55_dB"]), (lam_mid, g["best_4.55_4.65_dB"]))
           for e in (90.0, 30.0)}
    for k, v in lim.items():
        print(f"tau_0.67 limit  lam {k[0]:.3f} um  elev {k[1]:.0f}:  {v:.2f}")
    for my in YEARS:
        ls, cd = gale_series(my)
        assert np.all(np.isfinite(cd)) and cd.min() >= 0
        for fac in FACTORS:
            tau = fac * cd
            frac = {k: np.mean(tau <= v) for k, v in lim.items()}
            print(f"MY{my} factor {fac}: tau_vis median {np.median(tau):.2f}, max {tau.max():.2f};"
                  + "".join(f"  {k[0]:.2f}/{k[1]:.0f}: {100 * f:.0f}%" for k, f in frac.items()))
