from __future__ import annotations

import math

from em_wave_tools.models import Medium, Interface
from em_wave_tools.power import transmission_through_layer


def test_medium_complex_permittivity_lossless_imag_zero():
    freq = 1.0e9
    air = Medium(eps_r=1.0, mu_r=1.0, sigma=0.0)
    eps_c = air.complex_permittivity(freq)
    assert abs(eps_c.imag) < 1e-15


def test_medium_propagation_constants_positive():
    freq = 1.0e9
    # Use a slightly lossy medium to ensure alpha >= 0; beta should be > 0
    mat = Medium(eps_r=2.5, mu_r=1.0, sigma=0.01)
    alpha, beta = mat.propagation_constants(freq)
    assert alpha >= 0.0
    assert beta > 0.0


def test_interface_reflection_zero_for_identical_media():
    freq = 1.0e9
    m = Medium(eps_r=2.0, mu_r=1.0, sigma=0.0)
    iface = Interface(m, m)
    r = iface.reflection_coefficient(freq)
    assert abs(r) < 1e-12


def test_transmission_through_layer_reduces_T_with_thickness():
    freq = 1.0e9
    air = Medium(eps_r=1.0, mu_r=1.0, sigma=0.0)
    lossy = Medium(eps_r=2.0, mu_r=1.0, sigma=10.0)

    res_thin = transmission_through_layer(air, lossy, freq, thickness=1e-6)
    res_thick = transmission_through_layer(air, lossy, freq, thickness=1e-3)

    assert res_thin["T_power_after"] > res_thick["T_power_after"]


