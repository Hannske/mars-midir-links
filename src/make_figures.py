"""Figures for the paper, from saved outputs only (rule 5).

fig1_gas.pdf   zenith gas transmission 4.0-5.0 um, laser-band averaged, with
               the chosen window; inset-free second panel at 1.55 um
fig2_dust.pdf  core result: Delta L = L_dust(mid) - L_dust(1.55) [dB, zenith]
               over r_eff and tau_vis; zero contour; observed size ranges
fig3_sens.pdf  crossover radius r* against v_eff for k x 0.5 / 1 / 2
Colours: dataviz reference palette (categorical blue/orange/aqua; diverging
blue-gray-red). Run: python -m src.make_figures
"""
import csv
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from src import gas
from src.run_gas import LASER_BAND
from src.run_link import TAU_VIS_BASELINE

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"
DIVERGING = LinearSegmentedColormap.from_list("bgr", ["#1757ac", "#84b9f3", "#efefef",
                                                      "#f18a59", "#dc3c3d"])
DB = 10 * np.log10(np.e)
plt.rcParams.update({"font.size": 8, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT,
                     "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.5, "lines.linewidth": 1.0,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.bbox": "tight", "pdf.fonttype": 42})
COL = 3.4  # inch, one column of the twocolumn layout


def fig_gas(summary):
    fig = plt.figure(figsize=(2 * COL, 3.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[4, 1], hspace=0.45, wspace=0.12)
    a, b, c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])
    spec = {}
    for band in ("mid", "nir"):
        d = np.load(f"data/processed/gas_{band}_nominal.npz")
        nu = d["nu"]
        spec[band] = (1e4 / nu, np.exp(-gas.band_average(nu, sum(d[m] for m in gas.MOLECULES),
                                                          LASER_BAND)))
    lam = summary["best_4.55_4.65_um"]
    for ax, band in ((a, "mid"), (b, "nir"), (c, "mid")):
        ax.plot(*spec[band], color=BLUE, lw=0.6)
        ax.set_ylim(0, 1.03)
    a.set_xlim(4.0, 5.0)
    a.set_ylabel("zenith transmission")
    a.text(4.27, 0.5, "CO$_2$ $\\nu_3$", ha="center", color=TEXT)
    a.text(4.70, 0.15, "CO (1–0)", ha="center", color=TEXT)
    a.axvspan(4.50, 4.72, color=GRID, zorder=0)
    a.set_title("(a) 4–5 µm", loc="left", fontsize=8, color=TEXT)
    b.set_xlim(1.5445, 1.5552)
    b.set_xticks([1.546, 1.550, 1.554])
    b.tick_params(labelleft=False)
    b.set_title("(b) 1.55 µm", loc="left", fontsize=8, color=TEXT)
    c.set_xlim(4.50, 4.72)
    c.axvline(lam, color=ORANGE, lw=1)
    c.annotate(f"chosen window {lam:.3f} µm", (lam, 0.2), xytext=(5, 0),
               textcoords="offset points", color=TEXT)
    c.set_xlabel("wavelength [µm]")
    c.set_ylabel("zenith transmission")
    c.set_title(f"(c) zoom, averaged over a {LASER_BAND} cm$^{{-1}}$ laser band",
                loc="left", fontsize=8, color=TEXT)
    fig.savefig("figures/fig1_gas.pdf")


def read_ratios():
    rows = list(csv.DictReader(open("results/dust_ratios.csv")))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def fig_dust(d):
    sel = (d["v_eff"] == 0.3) & (d["k_scale"] == 1.0)
    r, diff = d["r_eff_um"][sel], (d["ratio_mid"] - d["ratio_1.55"])[sel]
    tau = np.linspace(0.05, 9, 180)
    dl = DB * np.outer(tau, diff)  # Delta L [dB] = 4.343 tau_vis (ratio_mid - ratio_1.55)
    fig, ax = plt.subplots(figsize=(COL, 2.7))
    m = ax.pcolormesh(r, tau, dl, cmap=DIVERGING, norm=TwoSlopeNorm(0, dl.min(), dl.max()),
                      shading="auto", rasterized=True)
    cs = ax.contour(r, tau, dl, levels=[-20, -10, -5, -2, 2, 5], colors=TEXT2,
                    linewidths=0.5)
    ax.clabel(cs, fmt="%+d dB", fontsize=6)
    ax.contour(r, tau, dl, levels=[0], colors=TEXT, linewidths=1.2)
    cb = fig.colorbar(m, ax=ax)
    cb.set_label("$L_\\mathrm{mid} - L_{1.55}$ [dB, zenith]")
    # scenarios of Table 2 (v_eff = 0.3 ones lie exactly on this map)
    for lab, (x, y) in zip("ABCD", ((1.5, 0.6), (1.5, TAU_VIS_BASELINE), (1.89, 2.11), (4.3, 8.5))):
        ax.scatter(x, y, s=22, color=TEXT, edgecolors="white", linewidths=1, zorder=3)
        ax.annotate(lab, (x, y), xytext=(4, 2), textcoords="offset points", color=TEXT,
                    fontsize=7, fontweight="bold")
    ax.annotate("", (3.0, 0.45), (7.0, 0.45),
                arrowprops=dict(arrowstyle="|-|", color=TEXT, lw=0.8, mutation_scale=3))
    ax.text(5.0, 0.6, "2018 storm, surface view", ha="center", color=TEXT, fontsize=7)
    ax.set_xlabel("dust effective radius $r_\\mathrm{eff}$ [µm]")
    ax.set_ylabel("visible optical depth $\\tau_{0.67}$")
    ax.grid(False)
    fig.savefig("figures/fig2_dust.pdf")


def fig_sens(summary):
    fig, ax = plt.subplots(figsize=(COL, 2.0))
    v = (0.1, 0.2, 0.3, 0.4)
    for ks, c in ((0.5, AQUA), (1.0, BLUE), (2.0, ORANGE)):
        ax.plot(v, [summary[f"r_star_v{x}_k{ks}"] for x in v], "-o", ms=4, color=c,
                label=f"$k_{{4.6}}\\times{ks:g}$")
    ax.set_xlabel("effective variance $v_\\mathrm{eff}$")
    ax.set_ylabel("crossover radius $r^*$ [µm]")
    ax.legend(frameon=False)
    fig.savefig("figures/fig3_sens.pdf")


def fig_margin():
    """Dot plot: zenith link margin per scenario at both wavelengths."""
    rows = [r for r in csv.DictReader(open("results/link_scenarios.csv"))
            if float(r["elevation_deg"]) == 90.0]
    key_mid = [k for k in rows[0] if k.startswith("margin_4")][0]
    lam_mid = key_mid.split("_")[1]
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(COL, 2.5))
    for yy, r in zip(y, rows):
        ax.plot([float(r["margin_1.55_dB"]), float(r[key_mid])], [yy, yy], color=GRID, lw=2,
                zorder=1)
    ax.scatter([float(r["margin_1.55_dB"]) for r in rows], y, s=30, color=BLUE, zorder=2,
               label="1.55 µm", edgecolors="white", linewidths=1)
    ax.scatter([float(r[key_mid]) for r in rows], y, s=30, color=ORANGE, zorder=3,
               label=f"{lam_mid} µm", edgecolors="white", linewidths=1)
    ax.axvline(3.0, color=TEXT2, lw=0.8, ls="--")
    ax.text(2.6, y[0] + 0.45, "3 dB threshold", color=TEXT2, fontsize=7, ha="right")
    ax.axvline(0.0, color=TEXT2, lw=0.6)
    ax.set_yticks(y, ["A clear", "B baseline budget", "C storm onset", "D peak, surface sizes",
                      "D′ peak, large narrow", "E peak, orbital sizes"][:len(rows)])
    ax.set_ylim(-0.6, len(rows) - 0.1)
    ax.set_xlabel("zenith link margin [dB]")
    ax.grid(axis="y", visible=False)
    ax.legend(frameon=False, loc="upper left", fontsize=7)
    fig.savefig("figures/fig4_margin.pdf")


def fig_climatology():
    """(a) tau_0.67 at Gale over the year with the closure limits; (b) fraction of
    sols closed against elevation (mean and range over the years)."""
    from src import run_climatology as rc
    s = json.load(open("results/climatology_summary.json"))
    rows = list(csv.DictReader(open("results/climatology_closure.csv")))
    fig, (a, b) = plt.subplots(1, 2, figsize=(2 * COL, 2.4), gridspec_kw=dict(wspace=0.35))
    for my, c, lab in ((30, "#9a9a9a", "MY30 (no global storm)"), (28, AQUA, "MY28"),
                       (34, TEXT, "MY34")):
        ls, cd, _ = rc.gale_series(my)
        o = np.argsort(ls)
        a.plot(ls[o], 2.6 * cd[o], color=c, lw=0.8, label=lab)
    for k, c in (("1.55", BLUE), ("mid", ORANGE)):
        for e, ls_ in (("90", "--"), ("30", ":")):
            a.axhline(s[f"tau_limit_{k}_e{e}"], color=c, lw=1, ls=ls_)
    a.set_xlim(0, 360)
    a.set_xticks(range(0, 361, 90))
    a.set_ylim(0, 7)
    a.set_xlabel("solar longitude $L_s$ [°]")
    a.set_ylabel("$\\tau_{0.67}$ at Gale")
    a.legend(frameon=False, fontsize=7, loc="upper left")
    a.set_title("(a) dust and closure limits", loc="left", fontsize=8, color=TEXT)
    for k, c, lab in (("1.55", BLUE, "1.55 µm"), ("mid", ORANGE, f"{s['lambda_mid_um']:.3f} µm")):
        sel = [r for r in rows if r["lam"] == k and r["grains"] == "fixed"
               and float(r["factor"]) == 2.6]
        e = np.unique([float(r["elevation_deg"]) for r in sel])
        f = np.array([[100 * float(r["fraction_closed"]) for r in sel
                       if float(r["elevation_deg"]) == x] for x in e])
        b.fill_between(e, f.min(1), f.max(1), color=c, alpha=0.2, lw=0)
        b.plot(e, f.mean(1), color=c, label=lab)
    b.set_xlim(10, 90)
    b.set_ylim(0, 100)
    b.set_xlabel("elevation $\\varepsilon$ [°]")
    b.set_ylabel("sols with margin ≥ 3 dB [%]")
    b.legend(frameon=False, fontsize=7, loc="lower right")
    b.set_title("(b) share of the year the link closes", loc="left", fontsize=8, color=TEXT)
    fig.savefig("figures/fig5_climatology.pdf")


if __name__ == "__main__":
    os.makedirs("figures", exist_ok=True)
    fig_gas(json.load(open("results/gas_summary.json"))["nominal"])
    fig_dust(read_ratios())
    fig_sens(json.load(open("results/dust_summary.json")))
    fig_margin()
    fig_climatology()
