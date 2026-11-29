"""Martian atmospheric profile and layering.

Pathfinder ASI/MET entry profile (Magalhaes et al. 1999; PDS) above 9 km,
extended to the surface with a fixed lapse rate and hydrostatic balance
(decision D4). Pressures in mbar, temperatures in K, heights in km.
"""
import numpy as np

K_B = 1.380649e-23        # J/K
AMU = 1.66053907e-27      # kg
G_MARS = 3.71             # m/s^2
M_AIR = 43.49             # amu, Pathfinder EDL mean molecular weight at 9 km
PATHFINDER = "data/raw/profiles/pathfinder/edl_ddr.tab"


def load_pathfinder(path=PATHFINDER, z_max=80.0):
    """Return ascending z [km], p [mbar], T [K] from the PDS EDL table."""
    d = np.genfromtxt(path, delimiter=",")
    z, p, T = d[::-1, 2], d[::-1, 6], d[::-1, 7]
    keep = z < z_max
    return z[keep], p[keep], T[keep]


def extend_to_surface(z, p, T, lapse=2.5, n=91):
    """Add the lowest km below z[0] with T = T0 + lapse*(z0 - z), integrating
    dln p/dz = -m g / (k T) downwards (trapezoid rule)."""
    z_lo = np.linspace(0.0, z[0], n)
    T_lo = T[0] + lapse * (z[0] - z_lo)
    h_inv = M_AIR * AMU * G_MARS / (K_B * T_lo) * 1e3        # 1/km
    seg = 0.5 * (h_inv[:-1] + h_inv[1:]) * np.diff(z_lo)
    lnp = np.log(p[0]) + np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])
    return (np.concatenate([z_lo[:-1], z]), np.concatenate([np.exp(lnp[:-1]), p]),
            np.concatenate([T_lo[:-1], T]))


EDGES = np.concatenate([np.arange(0.0, 20.0, 1.0), np.arange(20.0, 81.0, 4.0)])


def layers(z, p, T, edges=EDGES):
    """Homogeneous layers: pressure [atm] (geometric mean), mean T [K],
    total column [molecules cm^-2] from hydrostatics, N = dp / (m g)."""
    pe = np.exp(np.interp(edges, z, np.log(p)))
    out = []
    for a, b, pa, pb in zip(edges[:-1], edges[1:], pe[:-1], pe[1:]):
        zz = np.linspace(a, b, 21)
        T_mean = np.mean(np.interp(zz, z, T))
        N = (pa - pb) * 100.0 / (M_AIR * AMU * G_MARS) * 1e-4
        out.append((np.sqrt(pa * pb) / 1013.25, T_mean, N))
    return np.array(out)  # columns: p_atm, T, N


def mars_layers(lapse=2.5):
    """Convenience: Pathfinder + extension + layering."""
    z, p, T = extend_to_surface(*load_pathfinder(), lapse=lapse)
    return layers(z, p, T), (z, p, T)
