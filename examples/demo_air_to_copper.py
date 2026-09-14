from __future__ import annotations

from pathlib import Path

from em_wave_tools.constants import eta0
from em_wave_tools.materials import intrinsic_impedance
from em_wave_tools.propagation import propagation_constants, skin_depth
from em_wave_tools.coefficients import (
    reflection_coefficient,
    transmission_coefficient_field,
)
from em_wave_tools.power import (
    power_reflectance,
    power_transmittance,
    transmission_through_thickness,
)
from em_wave_tools.plots import plot_wave


def main() -> None:
    # Parameters
    freq = 1.0e9  # 1 GHz
    E0 = 1.0  # V/m

    # Medium 1: Air (approximately lossless)
    eps_r1, mu_r1, sigma1 = 1.0, 1.0, 0.0

    # Medium 2: Copper (good conductor)
    eps_r2, mu_r2, sigma2 = 1.0, 1.0, 5.8e7

    # Impedances
    eta1 = intrinsic_impedance(mu_r1, eps_r1, sigma1, freq)
    eta2 = intrinsic_impedance(mu_r2, eps_r2, sigma2, freq)

    # Propagation constants
    alpha1, beta1 = propagation_constants(mu_r1, eps_r1, sigma1, freq)
    alpha2, beta2 = propagation_constants(mu_r2, eps_r2, sigma2, freq)

    # Fresnel coefficients
    r = reflection_coefficient(eta1, eta2)
    t = transmission_coefficient_field(eta1, eta2)

    # Power quantities
    R = power_reflectance(r)
    T = power_transmittance(t, eta1, eta2)

    # Skin depth in copper
    delta = skin_depth(alpha2)

    # Plot and save
    out_path = Path(__file__).with_name("wave_air_to_copper.png")
    plot_wave(
        E0=E0,
        freq=freq,
        eta1=eta1,
        eta2=eta2,
        alpha2=alpha2,
        beta1=beta1,
        beta2=beta2,
        t_field=t,
        output_path=str(out_path),
        num_points=600,
    )

    # Print results
    print("=== Air to Copper at 1 GHz ===")
    print(f"eta1 (air)      = {eta1:.6g} Ohm")
    print(f"eta2 (copper)   = {eta2:.6g} Ohm")
    print(f"alpha2 (Np/m)   = {alpha2:.6g}")
    print(f"beta2 (rad/m)   = {beta2:.6g}")
    print(f"r (field)       = {r:.6g}")
    print(f"t (field)       = {t:.6g}")
    print(f"|R|^2 (power)   = {R:.6g}")
    print(f"|T|^2 (power)   = {T:.6g}")
    print(f"skin depth δ    = {delta:.6g} m")
    print(f"Plot saved to   = {out_path.resolve()}")


if __name__ == "__main__":
    main()


