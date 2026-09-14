"""
Electromagnetic plane-wave tools for normal incidence between two isotropic media.

This package provides computational utilities to compute material parameters,
propagation constants, Fresnel coefficients, power quantities, and plotting helpers.
"""

from .constants import eps0, mu0, c0, eta0
from .materials import complex_permittivity, intrinsic_impedance
from .propagation import propagation_constants, skin_depth
from .coefficients import reflection_coefficient, transmission_coefficient_field
from .power import (
    power_reflectance,
    power_transmittance,
    transmission_through_thickness,
)
from .plots import plot_wave
from .models import Medium, Interface

__all__ = [
    "eps0",
    "mu0",
    "c0",
    "eta0",
    "complex_permittivity",
    "intrinsic_impedance",
    "propagation_constants",
    "skin_depth",
    "reflection_coefficient",
    "transmission_coefficient_field",
    "power_reflectance",
    "power_transmittance",
    "transmission_through_thickness",
    "plot_wave",
    "Medium",
    "Interface",
]

__version__ = "0.1.0"

