from __future__ import annotations

from pathlib import Path

from em_wave_tools.models import Medium, Interface
from em_wave_tools.power import transmission_through_layer
from em_wave_tools.plots import plot_interface_wave


def main() -> None:
    freq = 1.0e9  # 1 GHz
    E0 = 1.0

    air = Medium(eps_r=1.0, mu_r=1.0, sigma=0.0, name="air")
    copper = Medium(eps_r=1.0, mu_r=1.0, sigma=5.8e7, name="copper")
    iface = Interface(air, copper, name="air-copper")

    # Impedances and propagation
    eta1 = air.intrinsic_impedance(freq)
    eta2 = copper.intrinsic_impedance(freq)
    alpha1, beta1 = air.propagation_constants(freq)
    alpha2, beta2 = copper.propagation_constants(freq)

    # Fresnel field coeffs
    r = iface.reflection_coefficient(freq)
    t = iface.transmission_coefficient(freq)

    # Powers
    R = iface.power_reflectance(freq)
    T = iface.power_transmittance(freq)

    # Skin depth (in copper)
    from em_wave_tools.propagation import skin_depth

    delta = skin_depth(alpha2)

    # Transmission through a finite layer (e.g., 1 mm copper)
    thickness = 1.0e-3
    trans = transmission_through_layer(air, copper, freq, thickness)

    # Plot interface wave
    out_plot = Path(__file__).with_name("oo_interface_wave.png")
    plot_interface_wave(
        medium1=air,
        medium2=copper,
        freq=freq,
        E0=E0,
        z_before=(-0.3, 0.0),
        z_after=(0.0, 0.02),
        n_points=1200,
        savepath=str(out_plot),
    )

    # Print results
    print("=== OO API Demo: Air to Copper at 1 GHz ===")
    print(f"eta1 (air)            = {eta1:.6g} Ohm")
    print(f"eta2 (copper)         = {eta2:.6g} Ohm")
    print(f"alpha2 (Np/m)         = {alpha2:.6g}")
    print(f"beta2 (rad/m)         = {beta2:.6g}")
    print(f"r (field)             = {r:.6g}")
    print(f"t (field)             = {t:.6g}")
    print(f"|R|^2 (power)         = {R:.6g}")
    print(f"|T|^2 (power)         = {T:.6g}")
    print(f"skin depth δ (copper) = {delta:.6g} m")
    print("--- Through 1 mm layer ---")
    for k, v in trans.items():
        print(f"{k:>18}: {v}")
    print(f"Plot saved to          = {out_plot.resolve()}")


if __name__ == "__main__":
    main()


