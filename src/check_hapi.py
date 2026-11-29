"""Validation: our Voigt line-by-line code against HAPI for one Martian layer.

Compares absorption cross-sections of CO (CO2-broadened) and CO2 (self) for
the lowest layer over 2140-2160 cm^-1 (CO lines), and for the lowest and the
coldest layer over 2190-2200 cm^-1 (the 4.557 um link window).
Both codes use 25 cm^-1 wings for all lines here; CO2 isotopologues 1-9 only
(HAPI cannot read isotopologue 10, written '0').
Output: results/check_hapi.json (median, 99th percentile and max relative
difference where the layer optical depth exceeds 1e-4, and where the max is).
Run: python -m src.check_hapi
"""
import json
import numpy as np
import hapi
from src.atmosphere import mars_layers
from src import gas

LO, HI, STEP = 2140.0, 2160.0, 0.001

def compare(lay, k, lo, hi, name, table, diluent, rel_floor):
    """Relative difference to HAPI for layer k on lo..hi; points with
    tau > rel_floor (absolute layer optical depth) or all points if None."""
    p_atm, T, N = lay[k]
    nu = np.arange(lo, hi, STEP)
    ours = gas.tau_molecule(nu, name, lay[k:k + 1], 1.0, weak_wing=25.0, tau_floor=0.0,
                            iso_max=9) / N  # cross-section, cm^2/molecule
    _, coef = hapi.absorptionCoefficient_Voigt(
        SourceTables=table, WavenumberGrid=list(nu), Environment={"p": p_atm, "T": T},
        Diluent=diluent, WavenumberWing=25.0, HITRAN_units=True)
    coef = np.array(coef)
    sel = coef * gas.VMR[name] * N > rel_floor if rel_floor else coef > 0
    rel = np.abs(ours[sel] - coef[sel]) / coef[sel]
    return dict(median_rel=float(np.median(rel)), p99_rel=float(np.percentile(rel, 99)),
                max_rel=float(rel.max()), nu_at_max=float(nu[sel][np.argmax(rel)]),
                n_points=int(sel.sum()), range_cm1=[lo, hi], layer=k, T=float(T),
                mean_ratio=float(ours[sel].mean() / coef[sel].mean()))  # effect on the mean tau


if __name__ == "__main__":
    lay, _ = mars_layers()
    hapi.db_begin("data/raw/hitran")
    hapi.select("CO2", Conditions=("AND", (">=", "local_iso_id", 1), ("<=", "local_iso_id", 9)),
                DestinationTableName="CO2_1to9", Output=False)
    cold = int(np.argmin(lay[:, 1]))  # coldest layer
    out = {}
    for name, table, diluent in (("CO", "CO", {"CO2": 1.0}), ("CO2", "CO2_1to9", {"self": 1.0})):
        out[name] = compare(lay, 0, LO, HI, name, table, diluent, 1e-4)
        # the link window (2194.6 cm^-1), lowest and coldest layer, all points (review M2)
        out[name + "_window"] = compare(lay, 0, 2190.0, 2200.0, name, table, diluent, None)
        out[name + "_window_cold"] = compare(lay, cold, 2190.0, 2200.0, name, table, diluent, None)
        for kk in (name, name + "_window", name + "_window_cold"):
            print(kk, out[kk])
    with open("results/check_hapi.json", "w") as f:
        json.dump(out, f, indent=2)
