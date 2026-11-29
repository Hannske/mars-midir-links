"""Limiting-case checks of the gas, dust, atmosphere and link models."""
import numpy as np
import pytest
from src import gas, dust, atmosphere
from src.link import gain_rx, free_space_loss


def test_voigt_is_normalised_and_reduces_to_gauss_and_lorentz():
    x = np.linspace(-50, 50, 2_000_001)
    assert np.trapezoid(gas.voigt(x, 0.01, 0.01), x) == pytest.approx(1.0, rel=1e-3)
    ad = 0.01  # pure Doppler: peak sqrt(ln2/pi)/alpha_D
    assert gas.voigt(np.array([0.0]), ad, 1e-9)[0] == pytest.approx(np.sqrt(np.log(2) / np.pi) / ad, rel=1e-6)
    gl = 0.01  # pure Lorentz: peak 1/(pi gamma)
    assert gas.voigt(np.array([0.0]), 1e-7, gl)[0] == pytest.approx(1 / (np.pi * gl), rel=1e-4)


def test_line_strength_is_unchanged_at_296K():
    assert gas.line_strength(1e-20, 500.0, 2150.0, 1.0, 296.0) == pytest.approx(1e-20)


def test_doppler_width_of_co_at_mars_temperature():
    # nu/c sqrt(2 ln2 kT/m): 2150 cm^-1, 210 K, 28 amu -> ~2.1e-3 cm^-1
    assert gas.doppler_hwhm(2150.0, 210.0, 28.0) == pytest.approx(2.1e-3, rel=0.05)


def test_hydrostatic_extension_is_continuous_and_has_mars_scale_height():
    z, p, T = atmosphere.load_pathfinder()
    ze, pe, Te = atmosphere.extend_to_surface(z, p, T, lapse=0.0)
    assert pe[ze == z[0]][0] == pytest.approx(p[0])
    H = atmosphere.K_B * T[0] / (atmosphere.M_AIR * atmosphere.AMU * atmosphere.G_MARS) / 1e3
    assert pe[0] == pytest.approx(p[0] * np.exp(z[0] / H), rel=1e-3)  # isothermal limit


def test_layer_columns_sum_to_surface_pressure_column():
    lay, (z, p, T) = atmosphere.mars_layers()
    N_expected = (p[0] - np.exp(np.interp(80.0, z, np.log(p)))) * 100 / (
        atmosphere.M_AIR * atmosphere.AMU * atmosphere.G_MARS) * 1e-4
    assert lay[:, 2].sum() == pytest.approx(N_expected, rel=1e-6)


def test_mie_rayleigh_limit_scales_as_lambda_minus_4():
    m = 1.5 - 0.0j
    c1 = dust.mean_cext(1.0, 0.01, m=m, r=np.linspace(0.0099, 0.0101, 5))
    c2 = dust.mean_cext(2.0, 0.01, m=m, r=np.linspace(0.0099, 0.0101, 5))
    assert c1 / c2 == pytest.approx(16.0, rel=0.01)


def test_mie_large_particle_limit_q_ext_to_2():
    lam, r = 0.5, np.linspace(199.9, 200.1, 5)  # x ~ 2500
    c = dust.mean_cext(lam, 200.0, m=1.5 - 0.01j, r=r)
    assert c / (np.pi * 200.0**2) == pytest.approx(2.0, rel=0.01)


@pytest.mark.parametrize("v", [0.1, 0.3])
def test_gamma_distribution_recovers_r_eff_and_v_eff(v):
    r_eff = 1.5
    r = dust.radius_grid(r_eff, v, 20000)
    w = dust.gamma_dist(r, r_eff, v)
    a2 = np.trapezoid(r**2 * w, r)
    re = np.trapezoid(r**3 * w, r) / a2
    ve = np.trapezoid((r - re) ** 2 * r**2 * w, r) / (re**2 * a2)
    assert re == pytest.approx(r_eff, rel=1e-3)
    assert ve == pytest.approx(v, rel=1e-2)


def test_tau_ratio_is_one_at_reference_wavelength():
    assert dust.tau_ratio(0.67, 1.5) == pytest.approx(1.0)


def test_zero_crossing_interpolates():
    assert dust.zero_crossing(np.array([1.0, 2.0, 3.0]), np.array([-1.0, -0.5, 0.5])) == pytest.approx(2.5)


def test_receive_gain_times_free_space_loss_is_wavelength_independent():
    a = gain_rx(0.8, 1.55e-6) - free_space_loss(354.5e3, 1.55e-6)
    b = gain_rx(0.8, 4.6e-6) - free_space_loss(354.5e3, 4.6e-6)
    assert a == pytest.approx(b)


def test_band_average_of_constant_tau():
    nu = np.arange(0, 10, 0.001)
    assert gas.band_average(nu, np.full_like(nu, 0.3), 0.5)[5000] == pytest.approx(0.3)


def test_climatology_closure_and_grain_growth():
    from src import run_climatology as rc
    tau = np.array([0.0, 0.6, 2.11, 8.5, 20.0])
    assert np.allclose(rc.r_eff_of_tau(tau, "growing"), [1.5, 1.5, 1.89, 4.3, 4.3])
    loss = np.array([0.0, 5.9, 6.1])  # zenith dB; margin without atmosphere 9 dB
    assert rc.closed_fraction(loss, 9.0, 90.0) == pytest.approx(2 / 3)
    assert rc.closed_fraction(loss, 9.0, 30.0) == pytest.approx(1 / 3)  # 5.9 dB doubles


def test_perrin_chi_factor_is_one_near_line_and_continuous():
    from src.run_wing import chi
    assert chi(np.array([0.0, 2.9]), 200.0).tolist() == [1.0, 1.0]
    for a in (3.0, 30.0, 120.0):  # continuous at the breaks, falling outwards
        lo, hi = chi(np.array([a - 1e-9, a + 1e-9]), 200.0)
        assert abs(lo - hi) < 1e-6
    d = np.linspace(0, 500, 501)
    assert np.all(np.diff(chi(d, 200.0)) <= 0)
