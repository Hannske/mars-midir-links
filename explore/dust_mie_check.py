"""Feasibility check (session 0): Mie extinction of Mars-like dust.

SMOKE TEST, NOT A RESULT. The refractive indices are rough placeholders; the
point is the size-parameter effect. Prints tau(lambda) / tau(0.67 um) for a
gamma size distribution (Hansen & Travis 1974, effective variance 0.3) and the
zenith loss saved by 4.6 um over 1.55 um for a storm with tau_vis = 4.
Run: python explore/dust_mie_check.py
"""
import numpy as np
import miepython

R = np.logspace(-2, np.log10(80), 4000)  # grain radius [um]

# placeholder indices m = n - ik; replace with tabulated Mars dust values
M_067 = 1.50 - 0.0015j
M_155 = 1.50 - 0.0008j
M_46 = 1.45 - 0.005j
M_46_BRACKET = [complex(n, -k) for n in (1.40, 1.50) for k in (0.001, 0.03)]


def mean_cext(lam_um, m, r_eff, v_eff=0.3):
    q_ext = miepython.efficiencies_mx(m, 2 * np.pi * R / lam_um)[0]
    n = R ** ((1 - 3 * v_eff) / v_eff) * np.exp(-R / (r_eff * v_eff))
    return np.trapezoid(np.pi * R**2 * q_ext * n, R) / np.trapezoid(n, R)


print("r_eff  ratio(1.55)  ratio(4.6) bracket  dB saved at tau_vis=4 (zenith)")
for r_eff in (1.0, 1.5, 2.0, 3.0, 4.0, 5.0):
    c0 = mean_cext(0.67, M_067, r_eff)
    r155 = mean_cext(1.55, M_155, r_eff) / c0
    r46 = mean_cext(4.6, M_46, r_eff) / c0
    bracket = [mean_cext(4.6, m, r_eff) / c0 for m in M_46_BRACKET]
    saved = 10 * np.log10(np.e) * 4 * (r155 - r46)
    print(f"{r_eff:5.1f}  {r155:11.2f}  {min(bracket):5.2f}-{max(bracket):.2f}"
          f"  {saved:+8.1f} dB")
