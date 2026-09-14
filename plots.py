"""Plotting utilities for plane-wave fields at normal incidence."""

from __future__ import annotations

import math
from typing import Optional

import matplotlib

matplotlib.use("Agg")  # Ensure headless backend
import matplotlib.pyplot as plt
import numpy as np

from .coefficients import reflection_coefficient
from .utils import validate_non_negative, validate_positive, is_finite_number
from .models.interface import Interface
from .models.medium import Medium


def plot_wave(
    E0: float,
    freq: float,
    eta1: complex,
    eta2: complex,
    alpha2: float,
    beta1: float,
    beta2: float,
    t_field: complex,
    output_path: str,
    num_points: int = 400,
    z_max: Optional[float] = None,
    time: float = 0.0,
) -> str:
    """
    Plot incident and reflected fields for z<0, and transmitted field for z>0.
    Saves the figure to PNG at output_path and returns that path.
    """
    if not is_finite_number(E0):
        raise ValueError("E0 must be a finite number.")
    validate_positive("freq", freq)
    if not is_finite_number(beta1) or float(beta1) <= 0.0:
        raise ValueError("beta1 must be a positive finite number.")
    if not is_finite_number(beta2) or float(beta2) <= 0.0:
        raise ValueError("beta2 must be a positive finite number.")
    validate_non_negative("alpha2", alpha2)
    if not isinstance(num_points, int) or num_points < 100:
        raise ValueError("num_points must be an integer >= 100.")

    w: float = 2.0 * math.pi * float(freq)
    lam1: float = 2.0 * math.pi / float(beta1)
    if z_max is None:
        z_max = 2.0 * lam1
    if z_max <= 0.0:
        raise ValueError("z_max must be positive.")

    # Spatial grids
    n_neg: int = num_points // 2
    n_pos: int = num_points - n_neg
    z_neg = np.linspace(-float(z_max), 0.0, n_neg, endpoint=False)
    z_pos = np.linspace(0.0, float(z_max), n_pos, endpoint=True)

    # Coefficients
    r_field = reflection_coefficient(eta1, eta2)

    # Fields (phasor time dependence e^{j ω t})
    Ei = float(E0) * np.exp(1j * (w * time - float(beta1) * z_neg))
    Er = r_field * float(E0) * np.exp(1j * (w * time + float(beta1) * z_neg))
    Et = t_field * float(E0) * np.exp(-float(alpha2) * z_pos) * np.exp(
        1j * (w * time - float(beta2) * z_pos)
    )

    # Real parts for plotting
    Ei_r = np.real(Ei)
    Er_r = np.real(Er)
    Et_r = np.real(Et)

    # Plot
    fig, ax = plt.subplots(figsize=(9, 4.5), constrained_layout=True)
    ax.plot(z_neg, Ei_r, label="Incident (z<0)", color="#1f77b4", lw=2)
    ax.plot(z_neg, Er_r, label="Reflected (z<0)", color="#d62728", lw=2, ls="--")
    ax.plot(z_pos, Et_r, label="Transmitted (z>0)", color="#2ca02c", lw=2)
    ax.axvline(0.0, color="k", lw=1.0, alpha=0.6)
    ax.set_xlabel("z [m]")
    ax.set_ylabel("E-field (real) [V/m]")
    ax.set_title("Plane Wave at Normal Incidence")
    ax.grid(True, ls=":", alpha=0.6)
    ax.legend()

    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path


def plot_interface_wave(
    medium1: Medium,
    medium2: Medium,
    freq: float,
    E0: float,
    z_before: tuple[float, float] = (-1.0, 0.0),
    z_after: tuple[float, float] = (0.0, 0.1),
    n_points: int = 1000,
    savepath: str = "interface_wave.png",
) -> str:
    """
    Plot the interface wave using Medium + Interface abstractions.
    - Incident + reflected in medium1 over z_before
    - Transmitted (attenuated) in medium2 over z_after
    Saves PNG to savepath and returns the path.
    """
    if not is_finite_number(E0):
        raise ValueError("E0 must be a finite number.")
    validate_positive("freq", freq)
    if not isinstance(n_points, int) or n_points < 100:
        raise ValueError("n_points must be an integer >= 100.")
    z1_min, z1_max = float(z_before[0]), float(z_before[1])
    z2_min, z2_max = float(z_after[0]), float(z_after[1])
    if not (z1_min < z1_max and z2_min < z2_max):
        raise ValueError("z_before and z_after must be increasing intervals.")
    if not (z1_max <= 0.0 and z2_min >= 0.0):
        raise ValueError("z_before must end at <=0 and z_after must start at >=0.")

    iface = Interface(medium1, medium2)

    # Parameters
    eta1 = medium1.intrinsic_impedance(freq)
    eta2 = medium2.intrinsic_impedance(freq)
    alpha1, beta1 = medium1.propagation_constants(freq)
    alpha2, beta2 = medium2.propagation_constants(freq)
    r_field = iface.reflection_coefficient(freq)
    t_field = iface.transmission_coefficient(freq)

    # Spatial vectors
    n1 = max(100, int(n_points * 0.6))
    n2 = max(100, n_points - n1)
    z_neg = np.linspace(z1_min, z1_max, n1, endpoint=False)
    z_pos = np.linspace(z2_min, z2_max, n2, endpoint=True)

    w = 2.0 * math.pi * float(freq)
    # As in the original plot, we do not attenuate in medium1 for simplicity
    Ei = float(E0) * np.exp(1j * (w * 0.0 - float(beta1) * z_neg))
    Er = r_field * float(E0) * np.exp(1j * (w * 0.0 + float(beta1) * z_neg))
    Et = t_field * float(E0) * np.exp(-float(alpha2) * z_pos) * np.exp(
        1j * (w * 0.0 - float(beta2) * z_pos)
    )

    # Real parts
    Ei_r = np.real(Ei)
    Er_r = np.real(Er)
    Et_r = np.real(Et)

    # Plot
    fig, ax = plt.subplots(figsize=(10, 4.5), constrained_layout=True)
    ax.plot(z_neg, Ei_r, label=f"Incident ({medium1.name or 'medium1'})", lw=2)
    ax.plot(z_neg, Er_r, label=f"Reflected ({medium1.name or 'medium1'})", lw=2, ls="--")
    ax.plot(z_pos, Et_r, label=f"Transmitted ({medium2.name or 'medium2'})", lw=2)
    ax.axvline(0.0, color="k", lw=1.0, alpha=0.7)
    ax.set_xlabel("z [m]")
    ax.set_ylabel("E-field (real) [V/m]")
    ax.set_title("Interface Wave at Normal Incidence")
    ax.grid(True, ls=":", alpha=0.6)
    ax.legend()

    fig.savefig(savepath, dpi=150)
    plt.close(fig)
    return savepath


