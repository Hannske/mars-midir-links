"""LaTeX table of link losses and margins from results/link_scenarios.csv.

Output: results/table_link.tex (rows only; the paper wraps them in a table).
Run: python -m src.make_tables
"""
import csv

LETTERS = ["A", "B", "C", "D", "D$'$", "E"]

if __name__ == "__main__":
    rows = list(csv.DictReader(open("results/link_scenarios.csv")))
    k_loss = [k for k in rows[0] if k.startswith("loss_4")][0]
    k_marg = [k for k in rows[0] if k.startswith("margin_4")][0]
    names = list(dict.fromkeys(r["scenario"] for r in rows))
    out = []
    for r in rows:
        tag = LETTERS[names.index(r["scenario"])]
        out.append(f"{tag} & {float(r['elevation_deg']):.0f} & {float(r['loss_1.55_dB']):.1f} & "
                   f"{float(r[k_loss]):.1f} & {float(r['margin_1.55_dB']):+.1f} & "
                   f"{float(r[k_marg]):+.1f} \\\\")
    with open("results/table_link.tex", "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
