"""Material parameter computations for isotropic media."""

from __future__ import annotations

import cmath
import math
from typing import Final

from .constants import eps0, mu0
from .utils import omega, validate_non_negative, validate_positive, is_finite_number


def complex_permittivity(eps_r: float, sigma: float, freq: float) -> complex:
    """
    Compute complex absolute permittivity ε_c [F/m].

    Formula:
        ε_c = ε0 * (ε_r - j * σ / (ω ε0))
    """
    if not is_finite_number(eps_r) or eps_r <= 0.0:
        raise ValueError("eps_r must be a positive finite number.")
    validate_non_negative("sigma", sigma)
    validate_positive("freq", freq)

    w: float = omega(freq)
    # ε_c = ε0 * (ε_r - j * σ / (ω ε0)) = ε0*ε_r - j * σ/ω
    eps_c: complex = eps0 * complex(eps_r, 0.0) - 1j * (sigma / w)
    return eps_c


def intrinsic_impedance(mu_r: float, eps_r: float, sigma: float, freq: float) -> complex:
    """
    Compute intrinsic impedance η [Ohm] for an isotropic medium.

    Uses:
        η = sqrt( μ0 μ_r / ε_c )
    where ε_c is the complex absolute permittivity.
    """
    if not is_finite_number(mu_r) or mu_r <= 0.0:
        raise ValueError("mu_r must be a positive finite number.")
    # Reuse validation via complex_permittivity
    eps_c: complex = complex_permittivity(eps_r=eps_r, sigma=sigma, freq=float(freq))
    mu: float = mu0 * float(mu_r)

    if eps_c == 0:
        raise ValueError("Complex permittivity is zero; impedance undefined.")

    eta: complex = cmath.sqrt(mu / eps_c)
    return eta


