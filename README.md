## EM Wave Tools (Normal Incidence)

Lightweight Python utilities for electromagnetic plane-wave calculations at normal incidence between two isotropic media (lossy or lossless). Includes computational tools, plotting utilities, an example, and unit tests.

### Installation

1) Create and activate a virtual environment (recommended), then:

```bash
pip install -r em_wave_tools/requirements.txt
```

### Usage Overview

- Material parameters:
  - `complex_permittivity(eps_r, sigma, freq)` → complex ε_c [F/m]
  - `intrinsic_impedance(mu_r, eps_r, sigma, freq)` → complex η [Ω]
- Propagation:
  - `propagation_constants(mu_r, eps_r, sigma, freq)` → (α [Np/m], β [rad/m])
  - `skin_depth(alpha)` → δ [m]
- Fresnel coefficients (normal incidence):
  - `reflection_coefficient(eta1, eta2)` → r (field)
  - `transmission_coefficient_field(eta1, eta2)` → t (field)
- Power:
  - `power_reflectance(r)` → |R|²
  - `power_transmittance(t, eta1, eta2)` → |T|²
  - `transmission_through_thickness(t, eta1, eta2, alpha, d)` → transmitted through thickness d
- Plotting:
  - `plot_wave(E0, freq, eta1, eta2, alpha2, beta1, beta2, t_field, output_path, ...)` → saves PNG

### Mathematical Formulas

- Complex permittivity:
  \[ \varepsilon_c = \varepsilon_0 \left( \varepsilon_r - j \frac{\sigma}{\omega \varepsilon_0} \right) \]
- Intrinsic impedance:
  \[ \eta = \sqrt{\frac{\mu_0 \mu_r}{\varepsilon_c}} \]
- Propagation constants (exact, stable):
  \[ x = \frac{\sigma}{\omega \varepsilon}, \quad
     \alpha = \omega \sqrt{ \frac{\mu \varepsilon}{2} \left( \sqrt{1 + x^2} - 1 \right) }, \quad
     \beta = \omega \sqrt{ \frac{\mu \varepsilon}{2} \left( \sqrt{1 + x^2} + 1 \right) } \]
- Fresnel coefficients (normal incidence):
  \[ r = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}, \quad
     t = \frac{2 \eta_2}{\eta_1 + \eta_2} \]
- Power:
  \[ |R|^2 = |r|^2, \quad
     |T|^2 = \frac{\Re\{\eta_2\}}{\Re\{\eta_1\}} |t|^2 \]
- With thickness \( d \) and attenuation \( \alpha \):
  \[ T_{\text{after}} = |T|^2 e^{-2 \alpha d} \]

### Example

Run the demo:

```bash
python -m em_wave_tools.examples.demo_air_to_copper
```

This computes η1, η2, α, β, r, t, |R|², |T|², skin depth, and saves a plot `wave_air_to_copper.png`.

Example snippet:

```python
from em_wave_tools.materials import intrinsic_impedance
from em_wave_tools.propagation import propagation_constants, skin_depth
from em_wave_tools.coefficients import reflection_coefficient, transmission_coefficient_field
from em_wave_tools.power import power_reflectance, power_transmittance

freq = 1e9
eta1 = intrinsic_impedance(mu_r=1.0, eps_r=1.0, sigma=0.0, freq=freq)
eta2 = intrinsic_impedance(mu_r=1.0, eps_r=1.0, sigma=5.8e7, freq=freq)
alpha2, beta2 = propagation_constants(mu_r=1.0, eps_r=1.0, sigma=5.8e7, freq=freq)
r = reflection_coefficient(eta1, eta2)
t = transmission_coefficient_field(eta1, eta2)
R = power_reflectance(r)
T = power_transmittance(t, eta1, eta2)
```

### Project Structure

```
em_wave_tools/
  __init__.py
  constants.py
  materials.py
  propagation.py
  coefficients.py
  power.py
  plots.py
  utils.py
  examples/
    demo_air_to_copper.py
  tests/
    test_basic.py
  README.md
  requirements.txt
```

### Testing

```bash
pytest -q
```

### Notes

- All constants use SI units. Functions validate inputs and are pure (no global state).
- Plotting uses a headless backend and writes PNG files (no GUI).



## Example output

Produced by actually running [`examples/demo_air_to_copper.py`](examples/demo_air_to_copper.py) (1 GHz plane wave, air to copper):

![A 1 GHz plane wave hitting copper from air at normal incidence: the incident and reflected waves in air are almost equal (99.99% of the power reflects), and the transmitted wave is invisible at this metre scale because the field decays within the 2.09 um skin depth](examples/wave_air_to_copper.png)

The same run prints: |R|^2 = 0.999912, |T|^2 = 8.76e-05, skin depth = 2.09 um.
