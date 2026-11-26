"""Optical link budget for a Mars surface-to-orbit laser link.

Reproduces the 1.55 um budget of Fernandez Rodriguez, Rowland & Overzier
(IAC 2024, arXiv:2504.16955, Table 2). Inputs in SI units; results in dB/dBm.
"""
import numpy as np


def dB(x):
    """Power ratio to decibels."""
    return 10 * np.log10(x)


def gain_tx(theta):
    """Transmit gain for beam divergence theta [rad]: 8 / theta^2.

    This form reproduces the baseline's 77.4 dB for theta = 380 urad.
    """
    return dB(8 / theta**2)


def gain_rx(diameter, wavelength):
    """Receive gain of a circular aperture: (pi D / lambda)^2."""
    return 2 * dB(np.pi * diameter / wavelength)


def free_space_loss(distance, wavelength):
    """Free-space loss (4 pi R / lambda)^2, as a positive number in dB."""
    return 2 * dB(4 * np.pi * distance / wavelength)


def atm_loss(tau, elevation_deg=90.0):
    """Beer-Lambert loss [dB] for zenith optical depth tau at an elevation."""
    return dB(np.e) * tau / np.sin(np.radians(elevation_deg))


def received_dBm(p_tx_mW, theta, diameter, wavelength, distance, loss_atm_dB,
                 eta_tx=0.8, eta_rx=0.8):
    """Received optical power [dBm]."""
    return (dB(p_tx_mW) + gain_tx(theta) + gain_rx(diameter, wavelength)
            - free_space_loss(distance, wavelength) - loss_atm_dB
            + dB(eta_tx * eta_rx))


# Baseline, arXiv:2504.16955 Table 2
BASELINE = dict(p_tx_mW=200.0, theta=380e-6, diameter=0.8,
                wavelength=1.55e-6, distance=354.5e3, loss_atm_dB=7.2)
REQUIRED_DBM = -35.5


if __name__ == "__main__":
    b = BASELINE
    p_rx = received_dBm(**b)
    print(f"transmit power    {dB(b['p_tx_mW']):7.1f} dBm")
    print(f"transmit gain     {gain_tx(b['theta']):7.1f} dB")
    print(f"receive gain      {gain_rx(b['diameter'], b['wavelength']):7.1f} dB")
    print(f"free-space loss   {free_space_loss(b['distance'], b['wavelength']):7.1f} dB")
    print(f"atmospheric loss  {b['loss_atm_dB']:7.1f} dB")
    print(f"received power    {p_rx:7.1f} dBm")
    print(f"margin            {p_rx - REQUIRED_DBM:7.1f} dB")
