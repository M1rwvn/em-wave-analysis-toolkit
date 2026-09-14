"""Propagation constants for plane waves in isotropic media."""

from __future__ import annotations

import math
from typing import Tuple

from .constants import eps0, mu0
from .utils import omega, validate_non_negative, validate_positive, is_finite_number


def propagation_constants(
    mu_r: float, eps_r: float, sigma: float, freq: float
) -> tuple[float, float]:
    """
    Compute attenuation (alpha) and phase (beta) constants [Np/m, rad/m].

    Exact and numerically stable expressions:
        x = σ / (ω ε)
        α = ω * sqrt( (μ ε / 2) * ( sqrt(1 + x^2) - 1 ) )
        β = ω * sqrt( (μ ε / 2) * ( sqrt(1 + x^2) + 1 ) )
    """
    if not is_finite_number(mu_r) or mu_r <= 0.0:
        raise ValueError("mu_r must be a positive finite number.")
    if not is_finite_number(eps_r) or eps_r <= 0.0:
        raise ValueError("eps_r must be a positive finite number.")
    validate_non_negative("sigma", sigma)
    validate_positive("freq", freq)

    w: float = omega(freq)
    mu: float = mu0 * float(mu_r)
    eps: float = eps0 * float(eps_r)

    if eps <= 0.0:
        raise ValueError("Computed absolute permittivity must be positive.")

    x: float = float(sigma) / (w * eps)
    sqrt_term: float = math.sqrt(1.0 + x * x)
    common: float = (mu * eps) / 2.0

    alpha: float = w * math.sqrt(max(0.0, common * (sqrt_term - 1.0)))
    beta: float = w * math.sqrt(max(0.0, common * (sqrt_term + 1.0)))
    return alpha, beta


def skin_depth(alpha: float) -> float:
    """Skin depth δ = 1 / α [m]."""
    if not is_finite_number(alpha) or alpha <= 0.0:
        raise ValueError("alpha must be a positive finite number to compute skin depth.")
    return 1.0 / float(alpha)


