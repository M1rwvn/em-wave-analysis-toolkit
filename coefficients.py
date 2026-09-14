"""Fresnel reflection and transmission coefficients at normal incidence."""

from __future__ import annotations

from .utils import is_finite_number


def reflection_coefficient(eta1: complex, eta2: complex) -> complex:
    """
    Field reflection coefficient r at normal incidence:
        r = (η2 − η1) / (η2 + η1)
    """
    denom: complex = eta2 + eta1
    if denom == 0:
        raise ValueError("Denominator (eta1 + eta2) is zero; reflection undefined.")
    return (eta2 - eta1) / denom


def transmission_coefficient_field(eta1: complex, eta2: complex) -> complex:
    """
    Field transmission coefficient t at normal incidence:
        t = 2η2 / (η1 + η2)
    """
    denom: complex = eta1 + eta2
    if denom == 0:
        raise ValueError("Denominator (eta1 + eta2) is zero; transmission undefined.")
    return (2.0 * eta2) / denom


