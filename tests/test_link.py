"""The code must reproduce the published 1.55 um baseline (arXiv:2504.16955)."""
from src.link import (BASELINE, REQUIRED_DBM, atm_loss, free_space_loss,
                      gain_rx, gain_tx, received_dBm)


def close(a, b, tol=0.1):
    return abs(a - b) < tol


def test_budget_terms():
    assert close(gain_tx(380e-6), 77.4)
    assert close(gain_rx(0.8, 1.55e-6), 124.2)
    assert close(free_space_loss(354.5e3, 1.55e-6), 249.2)


def test_received_power_and_margin():
    p_rx = received_dBm(**BASELINE)
    assert close(p_rx, -33.7)
    assert close(p_rx - REQUIRED_DBM, 1.8)


def test_atmospheric_loss():
    assert close(atm_loss(1.0), 4.343, 0.001)            # 1 optical depth = 4.343 dB
    assert close(atm_loss(1.0, 30.0), 2 * 4.343, 0.001)  # twice the path at 30 deg
