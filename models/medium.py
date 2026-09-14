from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

from ..materials import complex_permittivity as _complex_permittivity
from ..materials import intrinsic_impedance as _intrinsic_impedance
from ..propagation import propagation_constants as _propagation_constants


@dataclass(frozen=True, slots=True)
class Medium:
    """
    Isotropic medium model.

    Attributes:
        eps_r: Relative permittivity ε_r (dimensionless, > 0).
        mu_r: Relative permeability μ_r (dimensionless, > 0).
        sigma: Conductivity σ [S/m] (≥ 0).
        name: Optional name/label.
    """

    eps_r: float
    mu_r: float
    sigma: float
    name: Optional[str] = None

    def complex_permittivity(self, freq: float) -> complex:
        """Complex absolute permittivity ε_c [F/m] at frequency."""
        return _complex_permittivity(self.eps_r, self.sigma, freq)

    def intrinsic_impedance(self, freq: float) -> complex:
        """Intrinsic impedance η [Ω] at frequency."""
        return _intrinsic_impedance(self.mu_r, self.eps_r, self.sigma, freq)

    def propagation_constants(self, freq: float) -> Tuple[float, float]:
        """Return (alpha [Np/m], beta [rad/m]) at frequency."""
        return _propagation_constants(self.mu_r, self.eps_r, self.sigma, freq)


