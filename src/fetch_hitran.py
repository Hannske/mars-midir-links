"""Download HITRAN2020 line lists for CO2, CO and H2O with HAPI.

Output: data/raw/hitran/<molecule>.data and .header (git-ignored; see data/README.md).
Run from anywhere:  python src/fetch_hitran.py

Choices made by Hannes (5 Nov 2026): one broad window, all isotopologues,
CO2-broadening parameters requested explicitly.
26 Nov 2026: molecule and isotopologue ids added (the 5 Nov files lacked them).
"""
from pathlib import Path

import hapi

NU_MIN, NU_MAX = 1900.0, 6600.0  # cm-1; covers 4-5 um (2000-2500) and 1.55 um (6452)

# HITRAN molecule numbers
MOLECULES = {"H2O": 1, "CO2": 2, "CO": 5}

# Requested explicitly, so every column is named in the output and none is guessed.
# gamma_CO2/n_CO2/delta_CO2: CO2 broadening (may be missing, '#', for some molecules;
# for CO2 lines in a CO2 atmosphere, gamma_self/n_self are the relevant columns).
PARAMETERS = [
    "molec_id", "local_iso_id",  # needed by HAPI for partition sums and abundances
    "nu", "sw", "a", "elower",
    "gamma_air", "n_air", "delta_air",
    "gamma_self", "n_self",
    "gamma_CO2", "n_CO2", "delta_CO2",
]

OUT_DIR = Path(__file__).resolve().parents[1] / "data" / "raw" / "hitran"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    hapi.db_begin(str(OUT_DIR))
    for name, mol in MOLECULES.items():
        iso_ids = [i for i, row in hapi.ISO_ID.items() if row[0] == mol]
        print(f"{name}: global isotopologue ids {iso_ids}")
        hapi.queryHITRAN(name, iso_ids, NU_MIN, NU_MAX, params=PARAMETERS, dotpar=False)


if __name__ == "__main__":
    main()
