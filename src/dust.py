"""Mie extinction of Martian dust for a gamma size distribution.

Refractive index m = n - ik from the Wolff et al. table (secondary copy,
RanjanDustData). Size distribution: Hansen & Travis (1974) Eq. 2.56,
n(r) ~ r^((1-3v)/v) exp(-r/(r_eff v)). Wavelengths and radii in um.
"""
import numpy as np
import miepython

OPTICAL_CONSTANTS = "data/raw/optical_constants/Dust_Refractive_Indicies.txt"
LAM_VIS = 0.67   # reference wavelength of the dust opacity (MCD, baseline)
_oc = None


def refractive_index(lam, k_scale=1.0):
    global _oc
    if _oc is None:
        _oc = np.loadtxt(OPTICAL_CONSTANTS, skiprows=1)
    n = np.interp(lam, _oc[:, 0], _oc[:, 1])
    k = np.interp(lam, _oc[:, 0], _oc[:, 2]) * k_scale
    return complex(n, -k)


def radius_grid(r_eff, v_eff, n=3000):
    """Log grid wide enough for the distribution tails."""
    return np.logspace(np.log10(r_eff * 1e-3), np.log10(r_eff * (1 + 40 * v_eff)), n)


def gamma_dist(r, r_eff, v_eff):
    return r ** ((1 - 3 * v_eff) / v_eff) * np.exp(-r / (r_eff * v_eff))


def mean_cext(lam, r_eff, v_eff=0.3, m=None, r=None):
    """Number-weighted mean extinction cross-section [um^2]."""
    m = refractive_index(lam) if m is None else m
    r = radius_grid(r_eff, v_eff) if r is None else r
    q = miepython.efficiencies_mx(m, 2 * np.pi * r / lam)[0]
    w = gamma_dist(r, r_eff, v_eff)
    return np.trapezoid(np.pi * r**2 * q * w, r) / np.trapezoid(w, r)


def tau_ratio(lam, r_eff, v_eff=0.3, k_scale=1.0):
    """tau(lam) / tau(0.67 um); k_scale multiplies k at lam only."""
    return (mean_cext(lam, r_eff, v_eff, refractive_index(lam, k_scale))
            / mean_cext(LAM_VIS, r_eff, v_eff))


def zero_crossing(r_grid, delta):
    """First r_eff where delta changes sign from negative to positive."""
    s = np.nonzero((delta[:-1] < 0) & (delta[1:] >= 0))[0]
    if len(s) == 0:
        return np.nan
    i = s[0]
    return r_grid[i] - delta[i] * (r_grid[i + 1] - r_grid[i]) / (delta[i + 1] - delta[i])
