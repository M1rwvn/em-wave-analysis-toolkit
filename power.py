"""Power quantities derived from field coefficients."""

from __future__ import annotations

import math
from typing import Dict

from .utils import validate_non_negative, is_finite_number
from .propagation import skin_depth as _skin_depth


def power_reflectance(R_field: complex) -> float:
    """
    Power reflectance |R|^2 for a field reflection coefficient r:
        |R|^2 = |r|^2
    """
    return float(abs(R_field) ** 2)


def power_transmittance(t_field: complex, eta1: complex, eta2: complex) -> float:
    """
    Power transmittance |T|^2 for field transmission coefficient t:
        |T|^2 = (Re(η2)/Re(η1)) * |t|^2
    """
    re_eta1: float = float(eta1.real)
    re_eta2: float = float(eta2.real)
    if re_eta1 == 0.0:
        raise ValueError("Re(eta1) must be non-zero for power transmittance.")
    return float((re_eta2 / re_eta1) * (abs(t_field) ** 2))


def transmission_through_thickness(
    t_field: complex, eta1: complex, eta2: complex, alpha: float, d: float
) -> float:
    """
    Power transmittance through a slab of thickness d and attenuation α:
        T_after = |T|^2 * exp(-2 α d)
    """
    validate_non_negative("alpha", alpha)
    validate_non_negative("d", d)
    base_T: float = power_transmittance(t_field, eta1, eta2)
    return float(base_T * math.exp(-2.0 * float(alpha) * float(d)))


def transmission_through_layer(
    medium1: "Medium",
    medium2: "Medium",
    freq: float,
    thickness: float,
) -> Dict[str, float | complex]:
    """
    Compute reflection/transmission and propagation through a finite-thickness layer
    of medium2 when illuminated from medium1 at normal incidence.

    Returns a dictionary with:
        - r_field, t_field: complex field coefficients
        - R_power: power reflectance
        - T_power_no_loss: power transmittance ignoring attenuation
        - T_power_after: power transmittance after attenuation over thickness
        - alpha, beta: propagation constants in medium2
        - skin_depth: δ = 1/alpha in medium2
    """
    # Local imports to avoid circular dependencies at runtime
    from .coefficients import reflection_coefficient, transmission_coefficient_field
    from .materials import intrinsic_impedance
    from .propagation import propagation_constants

    if not is_finite_number(freq) or float(freq) <= 0.0:
        raise ValueError("freq must be a positive finite number.")
    validate_non_negative("thickness", thickness)

    eta1 = intrinsic_impedance(medium1.mu_r, medium1.eps_r, medium1.sigma, freq)
    eta2 = intrinsic_impedance(medium2.mu_r, medium2.eps_r, medium2.sigma, freq)
    alpha, beta = propagation_constants(medium2.mu_r, medium2.eps_r, medium2.sigma, freq)

    r_field = reflection_coefficient(eta1, eta2)
    t_field = transmission_coefficient_field(eta1, eta2)

    R_power = power_reflectance(r_field)
    T_power_no_loss = power_transmittance(t_field, eta1, eta2)
    T_power_after = transmission_through_thickness(t_field, eta1, eta2, alpha, thickness)
    delta = _skin_depth(alpha) if alpha > 0.0 else float("inf")

    return {
        "r_field": r_field,
        "t_field": t_field,
        "R_power": R_power,
        "T_power_no_loss": T_power_no_loss,
        "T_power_after": T_power_after,
        "alpha": alpha,
        "beta": beta,
        "skin_depth": delta,
    }


