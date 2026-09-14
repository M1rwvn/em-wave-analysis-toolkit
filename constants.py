"""Physical constants in SI units."""

from __future__ import annotations

import math

eps0: float = 8.854_187_817e-12
"""Vacuum permittivity ε0 [F/m]."""

mu0: float = 4.0e-7 * math.pi
"""Vacuum permeability μ0 [H/m]."""

c0: float = 1.0 / math.sqrt(mu0 * eps0)
"""Speed of light in vacuum c0 [m/s]."""

eta0: float = math.sqrt(mu0 / eps0)
"""Intrinsic impedance of free space η0 [Ohm]."""


