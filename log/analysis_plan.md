# Analysis plan (for review before running)

Drafted 28 Nov 2026 by the AI on Hannes's instruction ("decide on your own").
The code is written and the unit tests pass (`python -m pytest`, 16 tests),
but **no result has been computed yet**. Rule 2: Hannes gives his hand
estimate first, then the scripts run. Modelling choices below are AI
proposals (logged as D7) until Hannes accepts or changes them.

## Idea

The link budget of the baseline (Fernández Rodríguez et al. 2024,
`src/link.py`) keeps a fixed 380 µrad divergence, so receive gain times
free-space loss does not depend on wavelength (tested). The only term that
changes between 1.55 µm and the mid-IR is the atmospheric loss,

    L_atm [dB] = 4.343 (τ_gas(λ) + τ_vis · R(λ; r_eff, v_eff)) / sin(elevation),

with R = ⟨C_ext(λ)⟩ / ⟨C_ext(0.67 µm)⟩ from Mie theory. The analysis
computes τ_gas, then R, then the margin.

## Steps, scripts, outputs

| Step | Script | Output | Check |
| --- | --- | --- | --- |
| 0. Unit tests | `tests/test_physics.py` | pass/fail | Voigt normalisation and limits, S(296 K)=S₀, hydrostatics, Mie Rayleigh λ⁻⁴ and Q_ext→2, r_eff/v_eff recovery, G_r·L_fs λ-independent |
| 1. Gas spectra | `python -m src.run_gas` (~15 min) | `data/processed/gas_*.npz`, `results/gas_summary.json` | surface p vs Pathfinder; widths; best window in 4.55–4.65 µm |
| 2. HAPI cross-check | `python -m src.check_hapi` | `results/check_hapi.json` | our cross-sections vs HAPI, one layer, 2140–2160 cm⁻¹ |
| 3. Dust ratios | `python -m src.run_dust` (~2 min) | `results/dust_ratios.csv`, `results/dust_summary.json` | R(0.67)=1; R(1.55)≈1.1 for r_eff≈1.5 µm (baseline Ångström law) |
| 4. Link margins | `python -m src.run_link` | `results/link_scenarios.csv` | dusty-season row at 1.55 µm reproduces 7.2 dB / 1.8 dB |
| 5. Figures | `python -m src.make_figures` | `figures/fig1_gas.pdf`, `fig2_dust.pdf`, `fig3_sens.pdf` | looked at before use |

## Choices (AI proposals, D7)

- **Spectral grid** 0.001 cm⁻¹ (below the Doppler HWHM ≈ 0.002 cm⁻¹);
  bands 2000–2500 cm⁻¹ (4.0–5.0 µm) and 6430–6475 cm⁻¹ (1.545–1.555 µm).
- **Laser band** 0.5 cm⁻¹ (15 GHz full width): room for 10 Gbit/s modulation
  and the orbital Doppler shift; transmission averaged over it.
- **Mid-IR wavelength** = clearest 0.5 cm⁻¹ window in 4.55–4.65 µm (close to
  the 4.6 µm of the question, between the CO₂ ν₃ edge and the CO band centre).
- **Line wings** 25 cm⁻¹ for strong lines (S > 10⁻²² cm/molecule), 1 cm⁻¹ for
  weak ones; sensitivity case with 5 cm⁻¹.
- **Broadening** CO₂ self, CO by CO₂, H₂O 1.7 × air (F2). No line mixing, no
  χ-factor (sub-Lorentzian wings, Perrin 1989): conservative.
- **Composition** Franz et al. 2017 revised SAM: CO₂ 0.949, CO 7.47 × 10⁻⁴;
  H₂O 10 pr-µm uniform (sensitivity 0 and 30 pr-µm).
- **Profile** Pathfinder above 9 km, 2.5 K/km below (sensitivity 1.5, 3.5).
- **Dust** spheres, Wolff indices, gamma distribution, r_eff 0.5–7 µm,
  v_eff 0.1–0.4 (0.3 nominal; 0.1 from ACS), k at the mid-IR wavelength
  × 0.5 / 1 / 2 (F1). v_eff = 0.5 is excluded: the gamma number density
  diverges at r → 0.
- **Scenarios** (literature values): clear τ 0.6, r 1.5 µm; baseline dusty
  season (τ from 7.2 dB and their factor 1.1), r 1.5 µm; storm onset τ 2.11,
  r 1.89 µm (Lemmon 2019, sol 2081); storm peak τ 8.5 with surface sizes
  r 4.3 µm (Lemmon 2019) or orbital sizes r 1.5 µm, v 0.1 (Luginin 2020).
  Elevations 90° and 30°.

## Figures

1. **Gas transmission** 4.0–5.0 µm (band-averaged), chosen window marked;
   narrow panel at 1.55 µm, same y-axis.
2. **Core result**: ΔL = L_mid − L_1.55 (dust, zenith) over r_eff × τ_vis,
   diverging blue–gray–red map (blue: mid-IR better), zero contour, observed
   size ranges marked.
3. **Sensitivity**: crossover radius r* against v_eff for k × 0.5 / 1 / 2.
Table: link margin per scenario and elevation at both wavelengths.

## Hand estimates wanted from Hannes before running

1. Zenith gas loss in the best 4.6 µm window [dB]?
2. Crossover radius r* where the mid-IR stops helping [µm]?
3. Margin at 4.6 µm in the baseline dusty season [dB]?
