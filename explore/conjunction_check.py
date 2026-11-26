"""Feasibility check (session 0): Earth-Mars geometry for optical links.

1. Reproduces Table 1 of Edwards et al. (2003, MLCD): communication outage
   days against Sun-Probe-Earth (SPE) angle, for the February 2011 conjunction.
2. Shows how outages vary between conjunctions in 2028-2040.
3. Gives point-ahead angles at conjunction and opposition, and the maximum
   Doppler shift at 1.55 and 4.6 um.

Uses astropy's built-in (offline) ephemeris. Run: python explore/conjunction_check.py
"""
import numpy as np
import astropy.units as u
from astropy.coordinates import get_body_barycentric_posvel, solar_system_ephemeris
from astropy.time import Time

solar_system_ephemeris.set("builtin")
STEP = 0.25  # days
t = Time("2009-06-01") + np.arange(0, 365.25 * 32, STEP) * u.day


def posvel(body):
    p, v = get_body_barycentric_posvel(body, t)
    return p.xyz.to(u.km).value.T, v.xyz.to(u.km / u.s).value.T


def angle(a, b):
    c = np.sum(a * b, 1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


pS, _ = posvel("sun")
pE, vE = posvel("earth")
pM, vM = posvel("mars")
SEP = angle(pS - pE, pM - pE)            # Sun-Earth-Probe angle
SPE = angle(pS - pM, pE - pM)            # Sun-Probe-Earth angle
d = np.linalg.norm(pM - pE, axis=1)
los = (pM - pE) / d[:, None]
vrel = vM - vE
v_rad = np.sum(vrel * los, 1)
v_perp = np.linalg.norm(vrel - v_rad[:, None] * los, axis=1)
PAA = 2 * v_perp / 299792.458 * 1e6      # point-ahead angle [urad]
AU = 1.495978707e8

conj = [i for i in range(1, len(t) - 1)
        if SEP[i] < SEP[i - 1] and SEP[i] <= SEP[i + 1] and SEP[i] < 10]
opp = [i for i in range(1, len(t) - 1) if d[i] < d[i - 1] and d[i] <= d[i + 1]]

# MLCD Table 1: (SPE threshold deg, SEP deg, outage days)
MLCD = [(2, 2.8, 23), (4, 5.7, 49), (6, 8.6, 75), (8, 11.4, 100),
        (10, 14.3, 126), (15, 21.9, 190), (20, 28, 255)]


def outage_days(i, spe_threshold):
    w = slice(max(0, i - int(400 / STEP)), min(len(t), i + int(400 / STEP)))
    return np.sum((SPE[w] < spe_threshold) & (SEP[w] < 90)) * STEP


print("Superior conjunctions")
for i in conj:
    print(f"  {t[i].iso[:10]}  min SEP {SEP[i]:.2f} deg  distance {d[i] / AU:.2f} AU"
          f"  point-ahead {PAA[i]:.0f} urad")
print("Oppositions")
for i in opp:
    print(f"  {t[i].iso[:10]}  distance {d[i] / AU:.3f} AU  SPE {SPE[i]:.1f} deg"
          f"  point-ahead {PAA[i]:.0f} urad")

i2011 = next(i for i in conj if t[i].iso.startswith("2011"))
later = [i for i in conj if 2028 <= int(t[i].iso[:4]) <= 2040]
print("\nOutage days per conjunction (SPE threshold)")
print(" SPE  MLCD  Feb-2011  range 2028-2040")
for spe, _, days in MLCD:
    r = [outage_days(i, spe) for i in later]
    print(f" {spe:>3}  {days:>4}  {outage_days(i2011, spe):>8.0f}  {min(r):.0f}-{max(r):.0f}")

for lam in (1.55, 4.6):
    # f = v / lambda; with v in km/s and lambda in um this is directly in GHz
    print(f"Max Doppler at {lam} um: {np.abs(v_rad).max() / lam:.1f} GHz")
