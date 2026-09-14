"""Utility helpers for validation and small math pieces."""

from __future__ import annotations

import math


def is_finite_number(value: float) -> bool:
    """Return True if value is a finite real number."""
    return isinstance(value, (int, float)) and math.isfinite(float(value))


def validate_positive(name: str, value: float) -> None:
    """Validate that a numeric value is positive."""
    if not is_finite_number(value) or float(value) <= 0.0:
        raise ValueError(f"{name} must be a positive finite number (got {value!r}).")


def validate_non_negative(name: str, value: float) -> None:
    """Validate that a numeric value is non-negative."""
    if not is_finite_number(value) or float(value) < 0.0:
        raise ValueError(
            f"{name} must be a non-negative finite number (got {value!r})."
        )


def omega(freq_hz: float) -> float:
    """Angular frequency ω [rad/s] from frequency in Hz."""
    validate_positive("freq", freq_hz)
    return 2.0 * math.pi * float(freq_hz)


