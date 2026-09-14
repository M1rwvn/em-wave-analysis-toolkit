from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..coefficients import reflection_coefficient as _r
from ..coefficients import transmission_coefficient_field as _t
from ..power import power_reflectance as _R
from ..power import power_transmittance as _T
from .medium import Medium


@dataclass(frozen=True, slots=True)
class Interface:
    """
    Interface between two isotropic media at normal incidence.
    """

    medium1: Medium
    medium2: Medium
    name: Optional[str] = None

    def reflection_coefficient(self, freq: float) -> complex:
        """Field reflection coefficient r at frequency."""
        eta1 = self.medium1.intrinsic_impedance(freq)
        eta2 = self.medium2.intrinsic_impedance(freq)
        return _r(eta1, eta2)

    def transmission_coefficient(self, freq: float) -> complex:
        """Field transmission coefficient t at frequency."""
        eta1 = self.medium1.intrinsic_impedance(freq)
        eta2 = self.medium2.intrinsic_impedance(freq)
        return _t(eta1, eta2)

    def power_reflectance(self, freq: float) -> float:
        """Power reflectance |R|^2 at frequency."""
        return _R(self.reflection_coefficient(freq))

    def power_transmittance(self, freq: float) -> float:
        """Power transmittance |T|^2 at frequency."""
        eta1 = self.medium1.intrinsic_impedance(freq)
        eta2 = self.medium2.intrinsic_impedance(freq)
        t_field = self.transmission_coefficient(freq)
        return _T(t_field, eta1, eta2)


