from __future__ import annotations

import math

from em_wave_tools.constants import eps0, eta0
from em_wave_tools.materials import complex_permittivity
from em_wave_tools.coefficients import reflection_coefficient, transmission_coefficient_field
from em_wave_tools.power import power_reflectance, power_transmittance
from em_wave_tools.propagation import skin_depth


def test_complex_permittivity_imag_zero_for_lossless():
    freq = 1.0e9
    eps_c = complex_permittivity(eps_r=1.0, sigma=0.0, freq=freq)
    assert abs(eps_c.imag) < 1e-15


def test_reflection_zero_for_identical_media():
    r = reflection_coefficient(eta0, eta0)
    assert abs(r) < 1e-15


def test_power_conservation_lossless_pair():
    # Choose two lossless real impedances
    eta1 = 50.0 + 0j
    eta2 = 100.0 + 0j
    r = reflection_coefficient(eta1, eta2)
    t = transmission_coefficient_field(eta1, eta2)
    R = power_reflectance(r)
    T = power_transmittance(t, eta1, eta2)
    assert abs((R + T) - 1.0) < 1e-12


def test_skin_depth_positive_when_alpha_positive():
    alpha = 1.23
    delta = skin_depth(alpha)
    assert delta > 0.0


