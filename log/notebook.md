# Research notebook

What happened in each working session, which decisions were taken and by
whom, how the approach changed, and which file backs each result. The IDs
(D, R, F, E) are what the course note cites. Prompts are in `prompts.md`
and `prompts_2026-11-26_planning.md`.

**Research goal:** how much moving a Mars surface-to-orbit laser link from
1.55 µm into the 4–5 µm band changes its atmospheric loss, from clear sky to
a global dust storm (see `CLAUDE.md`). **Deadline:** 30 Nov 2026.

## Decisions

| ID | Date | Decision | Decided by | Basis |
| --- | --- | --- | --- | --- |
| D1 | 2026-11-26 | Deadline 30 Nov; plan compressed to four days; no Mars Climate Database compile, use a published profile | Hannes, on AI recommendation | Planning session |
| D2 | 2026-11-26 | Frame the question as the *atmosphere* limit within the instructor-approved direction (photonic-integrated terminals for deep-space data return) | Hannes, on AI recommendation | Instructor approval of the wider direction |
| D3 | 2026-11-26 | Write the graded HKUST paper only in the AASTeX v7 Overleaf template, at full length per the course requirements; RNAAS is an optional later step, not a constraint now. Replaces Acta Astronautica as benchmark format | Hannes | Course priority; RNAAS guidelines (journals.aas.org/research-note-preparation-guidelines) |
| D4 | 2026-11-27 | Profile: Pathfinder ASI above 9 km; lowest 9 km by a fixed lapse rate, integrated hydrostatically (option 1 of 3). Lapse rate 2.5 K/km set by AI for the feasibility run, to be confirmed | Hannes (option); AI (lapse value) | Options offered: lapse-rate extension, measured surface values, model atmosphere |
| D5 | 2026-11-28 | Paper template changed from AASTeX v7 to TUM Article v2.0.0 (tumarticle) with the HKUST logo; header: PHYS 1002 Introduction to Astrophysics and Astronomy, Department of Physics, HKUST; supervisor Prof. Yi Wang. Replaces D3's template choice; AASTeX kept only for a later RNAAS | Hannes | AI flagged that the TUM layout is not a journal format (journal conventions 2/25), so journal conventions are kept inside it (abstract, numbered sections, author-year citations) |
| D6 | 2026-11-28 | Project layout = Hannes's BIEN 3410 report (preamble copied into `../paper/hkust_preamble.tex`, for paper and course note); numbered bracket citations, IEEEtran list. Introduction drafted by AI in Hannes's prescribed order; `Kaushal2017` (Sect. I.A) chosen by AI as the source for the definition of optical links | Hannes (layout, order, citation style); AI (Kaushal2017, wording) | Hannes's instructions before sleeping; all intro claims checked against the PDFs in `sources/`, DSOC claim still marked CHECK |
| D7 | 2026-11-28 | Analysis design and code (AI proposal, pending Hannes's review; see `log/analysis_plan.md`): laser band 0.5 cm⁻¹, mid-IR wavelength = clearest window in 4.55–4.65 µm, wings 25/1 cm⁻¹, v_eff 0.1–0.4, k(mid-IR) × 0.5/1/2, five literature scenarios, elevations 90°/30°; sensitivity runs for lapse rate, H₂O column, wing cut-off | AI (Hannes delegated: "decide on your own") | Code in `src/atmosphere.py`, `gas.py`, `dust.py`, `run_*.py`, `check_hapi.py`, `make_figures.py`; 16 tests pass; no result computed yet |

## Revisions

Each revision: issue → how AI was used → evidence or test → decision → effect.

| ID | Date | First approach | Issue | AI use and test | Decision | Effect |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 2026-11-28 | Smoke test (`explore/dust_mie_check.py`, placeholder refractive indices, fixed 4.6 µm, single v_eff 0.3): mid-IR advantage reverses for r_eff ≳ 3 µm; this value was written into `CLAUDE.md` as the expected answer | The smoke test used guessed indices, no gas window and no size-distribution or k sensitivity, so the reversal radius and its uncertainty were not established | Prompts 2026-11-28 01:02 and 01:20 (`log/prompts.md`): AI designed and ran the full grid (D7, `src/run_dust.py`: tabulated Wolff indices, window 4.557 µm from `src/run_gas.py`, r_eff 0.5–7 µm, v_eff 0.1–0.4, k × 0.5/1/2). Tests: unit tests (Mie Rayleigh and Q_ext→2 limits, r_eff/v_eff recovery), 1000- vs 3000-radius grid (≤ 0.1 %), R(1.55) = 1.148 vs the baseline's Ångström factor 1.1; independent `physics-checker` run. Hannes's hand estimate still pending (given after the run, against rule 2) | Changed (AI, pending Hannes's approval): use r* from the full run, report it as a function of v_eff, treat k as a minor uncertainty | r* = 2.62 µm (v_eff 0.3) instead of ≈ 3 µm; range 2.06–3.00 µm for v_eff 0.1–0.4; k × 0.5–2 shifts r* by < 0.08 µm (`results/dust_summary.json`). Main uncertainty is the width of the size distribution, not the dust absorption index; Fig. 3 of the paper added |
| R2 | 2026-11-29 | Scenario B (baseline budget) derived from the baseline's 7.2 dB at 1.55 um with their stated factor tau_1.55 = 1.1 tau_0.67 (`src/run_link.py`): tau_0.67 = 1.507 | Hannes recomputed the factor in his review ([`log/review_2026-11-29_improvements.md`](review_2026-11-29_improvements.md)): the baseline's Angstrom exponent -0.082 gives (1.55/0.67)^0.082 = 1.07, not 1.1; checked in the baseline PDF (Sect. 3.1), which states both the exponent and the rounded factor 1.1 | Prompt 2026-11-29 17:09 (`log/prompts.md`): AI checked the claim against the baseline text, changed the code to compute the factor from the exponent (`ANGSTROM_FACTOR`), reran run_link, make_tables, run_climatology and make_figures, and updated every dependent number in the paper; 18 unit tests pass; the reference-checker agent confirmed exponent and factor in the source | Changed: use 1.071 computed from the exponent, since the exponent is the physical input and 1.1 a rounding; decided by Hannes (review request, approved logging as R2 on 29 Nov) | B tau_0.67 1.507 -> 1.548 (`results/link_scenarios.csv`); zenith margin 1.55 / 4.557 um 1.5 / 4.9 -> 1.3 / 4.8 dB, 30 deg -6.0 / +0.8 -> -6.4 / +0.6 dB; baseline loss with our Mie ratio 7.5 -> 7.7 dB; R(1.55) = 1.148 is 7 % instead of 4 % above their factor; sols above B in years without a global storm <= 12 -> <= 7 (`results/climatology_summary.json`). Climatology shares, r* and the conclusions unchanged |

## Findings

| ID | Finding | Evidence |
| --- | --- | --- |
| F1 | The dust k values at 4–5 µm are the least constrained input. Wolff et al. 2009 (CRISM) reach only 3.2 µm; Wolff & Clancy 2003 fit TES data redward of 5 µm, and their starting k there is the Clancy et al. 1995 palagonite (Roush et al. 1991). The table in use gives k = 0.0114 at 4.60 µm. To check against the papers' figures. | `data/raw/optical_constants/Dust_Refractive_Indicies.txt`; Wolff & Clancy 2003 §3 |
| F2 | CO₂-broadened widths for H₂O are not served by HITRANonline (0 of 7,000+ lines in four bands, HAPI 1.3 and API v2), although Tan et al. 2022 (Table 6) list them. A substitute is needed. | E1; `data/README.md` |

| F3 | Feasibility (smoke test, not a result): zenith gas loss in clean 0.5 cm⁻¹ windows near 4.55–4.67 µm is ≈ 0.01 dB; 4.3–4.5 µm is blocked by the CO₂ ν₃ band; CO lines dominate 4.5–4.8 µm but leave gaps (60 % of the 4.5–4.8 µm grid below 0.1 dB). At 1.55 µm the gas loss between lines is ≈ 0. So gas absorption only fixes *where* in the band to sit; dust decides the answer. | E2 |
| F4 | Feasibility dust (Wolff indices, v_eff 0.3, τ_vis = 4, zenith): 4.6 µm saves 13.3 / 9.1 / 4.1 dB over 1.55 µm for r_eff = 1 / 1.5 / 2 µm and loses 1.5–3.3 dB for r_eff ≥ 3 µm. Confirms the reversal noted in `CLAUDE.md` with tabulated indices. | E2 |
| F5 | The baseline converts the visible dust opacity to 1.55 µm with a fixed Ångström exponent of −0.082 from one sol of rover data (τ₁.₅₅ = 1.1 τ₀.₆₇), so the grain-size dependence is fixed in advance. Our Mie ratio R(1.55) for r_eff ≈ 1.5 µm should reproduce ≈ 1.1 (check in `run_dust`). | FernandezRodriguez2024 §3.3 |
| F6 | Surface and orbital grain sizes disagree in the 2018 storm: Curiosity r_eff > 3 µm for ~50 sols, peaks > 6 µm (Lemmon2019); ACS mostly 1–2 µm at the peak, v_eff 0.1, largest > 2.5 µm below 10 km (Luginin2020). Both bracket the expected crossover radius, so both are kept as storm-peak scenarios. | Lemmon2019 abstract, §3.2; Luginin2020 abstract |
| F7 | Checked: Franz2017 Table 5 rows are shifted in the PDF text layer; the revised values are CO₂ 0.949, N₂ 0.0279, Ar 0.0208, O₂ 1.74 × 10⁻³, CO 7.47 × 10⁻⁴ (text confirms N₂ ≈ 2.8 %, Ar ≈ 2.1 %). Bohren & Huffman §4.4 give extinction maxima at 2x(n−1) ≈ (2p+1)π; an anomalous-diffraction formula drafted from memory was removed because it is not in our sources. | Franz2017 §4; Bohren1983 §4.4 |
| F8 | Main result (E3): gas loss in the 4.557 µm window 0.014 dB (1.55 µm: 0.005 dB). Dust: mid-IR gains up to −3.3 dB per unit τ₀.₆₇ (r_eff 1 µm), crossover r* = 2.62 µm, beyond it up to +0.83 dB per unit τ. Baseline dusty season (B): zenith margin 1.5 → 4.9 dB (closes the 3 dB threshold); storm onset (C): −1.5 → +1.2 dB; storm peak: −30.9 → −37.8 dB with surface grain sizes (D), −37.8 → −15.6 dB with orbital sizes (E). No wavelength closes the link at the storm peak. | E3; `results/link_scenarios.csv` |
| F9 | The prompt-logging hook also records task notifications, and these contain local temp paths (7 matches in `log/prompts.md`), against rule 7. Not yet cleaned: Hannes to decide. | `log/prompts.md` |
| F10 | physics-checker (28 Nov, independent hand and script re-derivation): no code bugs; surface pressure, window gas loss, Mie ratios and r* for all v_eff/k cases agree (r* to 0.002 um). Concern: the 25 cm-1 wing cut removes the far wing of the CO2 nu3 band in the 4.557 um window, so the gas loss is underestimated; sub-Lorentzian far wings add 0.001-0.04 dB (pure Lorentz bound 0.70 dB), window loss about 0.01-0.05 dB. Still >= 30x below the smallest dust loss; conclusions unchanged. Paper: Validation updated, gas.py docstring corrected; the extra-wing numbers come from the checker's scripts, not from src/ (rule 4: rerun in src/ with a published CO2 wing correction if kept in the final text). | physics-checker report |
| F11 | Smoke test (29 Nov, `explore/climatology_check.py`, not yet a result): Montabone 2015 kriged dust scenarios MY28 (global storm) and MY30 at Gale, tau_vis = 1.5/2.6/3.0 x 9.3 um absorption CDOD, grains fixed at 1.5 um. Link closes (margin >= 3 dB) for tau_vis <= 1.21 (1.55 um) / 2.21 (4.557 um) at zenith, 0.60 / 1.10 at 30 deg. Fraction of sols closed, factor 2.6: MY30 zenith 100 / 100 %, 30 deg 75 / 100 %; MY28 zenith 88 / 94 %, 30 deg 70 / 87 %. The baseline's tau 1.5 is above the MY30 maximum at Gale (0.99). Limits: 9.3 um absorption saturates in storms, 3 deg grid smooths Gale, no grain growth. Hand estimate from Hannes pending before a full run. | `data/raw/dust_climatology/` (MCD website, CC BY-SA 3.0) |
| F12 | Climatology run (E4), Hannes chose option a (MY24-31 + MY34, grain-growth variant) on 29 Nov; hand estimate not given before the run (rule 2). Gale, factor 2.6, fixed 1.5 um grains, share of sols with margin >= 3 dB, mean over 9 years (worst year): zenith 94 (82) % at 1.55 um vs 97 (87) % at 4.557 um; 30 deg 70 (62) vs 93 (81) %; 20 deg 47 vs 82 %. Factor 1.5/3.0: 30 deg 92/63 vs 97/91 %. Growing grains change 4.557 um by about -1 point, 1.55 um not at all. MY34 Gale peak 6.7 vs Curiosity 8.5: maps underestimate storm peaks. Baseline tau 1.507 exceeded on 0-12 sols in non-storm years, 60-106 in storm years. Paper: Methods, Results (Fig. 5), Validation, Discussion, Conclusion, abstract updated; Montabone2020 added (verified via Crossref, doi 10.1029/2019JE006111). | E6 | Review fixes 29 Nov (2) | `src/run_link.py` (D'), `src/check_hapi.py` (window, cold layer, mean_ratio), `src/run_checks.py` (n shift, radius grid), `src/run_climatology.py` (20 deg summary); reran make_tables, make_figures | 18 unit tests pass |
| E5 | Review fixes 29 Nov | `src/run_link.py` (Angstrom 1.071), `src/run_wing.py` -> `results/wing_summary.json`, `src/run_checks.py` -> `results/checks_summary.json`; reran run_link, make_tables, run_climatology, make_figures | 18 unit tests pass (new: chi factor test) |
| E4 |
| F13 | Hannes's review ([`log/review_2026-11-29_improvements.md`](review_2026-11-29_improvements.md), 29 Nov) checked: (1) [5] state exponent -0.082 AND factor 1.1; the exponent gives (1.55/0.67)^0.082 = 1.071, so 1.1 is rounded. Code now uses 1.071 (`src/run_link.py`): scenario B tau_0.67 1.507 -> 1.548; zenith margin 1.5/4.9 -> 1.3/4.8 dB, 30 deg -6.0/+0.8 -> -6.4/+0.6 dB; R(1.55) is 7 % above their factor; sols above B: <= 7 (non-storm), 60-105 (storm). Shares unchanged. (2) Bohren 4.4 does give maxima at Dphi = (2p+1)pi, but only as a rough rule; full Mie: first broad maximum at x = 4.35 (1.55 um) / 4.47 (4.557 um), r = 1.07 / 3.24 um; x = 6.08 for 1.5 um grains at 1.55 um (Q_ext 2.89 vs 4.31 at max). (3) More k moves r* to LARGER grains (paper text was wrong). (4) k ratio 4.1 but 4 pi k / lambda ratio 1.40; SSA 0.94 (4.557 um) / 0.97 (1.55 um); k x 2 changes <C_ext> by 0.5 %. (5) R_mid - R_1.55 rises monotonically 0.9-4.6 um (v 0.3), 1.0-3.4 um (v 0.1): D/E bracket a height-dependent size approximately. (6) Overhead pass at 354.5 km: 51 % of the time above 10 deg is below 30 deg. (7) Gaussian beam reaching 380 urad at 4.557 um: D = 1.5 cm. (8) Orbital speed 3.38 km/s: Doppler <= 0.74 GHz (4.557 um), 2.2 GHz (1.55 um); laser band 15 GHz. (9) CO line spacing ~3.5 cm-1; 4.669 um and the HAPI max-deviation point 2143.08 cm-1 lie in the band-centre gap 2139.4-2147.1 cm-1. (10) Sol 2081 = 14 Jun 2018. (11) Grain growth constant outside A..D (np.interp). | E5 |
| F14 | Far CO2 wing with the published chi factor (Perrin & Hartmann 1989, CO2-CO2, Tables 2-3; replaces the checker's assumed decay, F10): window loss 0.0136 -> 0.0215 dB (CO2 part 0.0016 -> 0.0094 dB, lines to 600 cm-1); pure Lorentz 0.71 dB; T clamped at 190 K or extrapolated: < 0.1 % difference. Caveat: chi fitted at 190-800 K on the high-frequency side of the band, so this is an extrapolation. Link numbers still use the nominal 0.014 dB (difference 0.008 dB). | E5 |
| F15 | reference-checker (29 Nov): all cited keys exist. Fixed in paper: Didier2022 30 Gbit/s needs a cooled detector (room temperature 16 Gbit/s); clouds 'of limited occurrence' not 'rare'; [5] give no reason for the exponent choice; Luginin2020 large grains below 10 km before onset/decay, not at peak; Rowland2022 relay only suggested; Meyer2025 dropped for PIC multiplexers; Terrasanta2025 'studied'; Montabone saturation reason removed (not verified); Montabone factor 2.6 refers to 0.88 um. Added Gamache2021, Clancy2000, Bai2011 (Crossref-verified); completed Karmous (IEEE COMST 2025), Flannigan, Luginin, Smith2004, Kaushal, Didier, Wolff, Bohren, Tan, IAC paper IDs, miepython 3.3.1. No source found for the H2O factor 1.7 (stated as assumption). Table 5 of [5] names no MCD scenario, so B is called 'baseline budget', not 'warm'. | agent report |
| F16 | referee review (29 Nov), fixes chosen by Hannes ('perform your recommended improvements'): M1 new case D' (r_eff 4.3, v_eff 0.1): mid-IR 13.4 dB worse at zenith (D: 7.0), so the storm peak lies between E and D', not D and E. M2 HAPI check extended to the link window 2190-2200 cm-1, lowest and coldest layer (102 K): mean cross-sections agree to <= 0.03 % (pointwise p99 up to 39 % for CO2 in the cold layer, only at negligible absorption). M3 real index n +-0.05 at the mid-IR wavelength: r* 2.90 / 2.40 um (nominal 2.62), larger than the k effect; 4-5 um constants of the Ranjan copy have undocumented origin. M4 'closes' now qualified 'atmosphere alone, equal receiver sensitivity'; 1.8 dB less sensitivity would undo closure of B. M5 20 deg shares and 1000 vs 3000 radii (0.08 %) now saved; AI-check numbers attributed to the independent check. Minor: extrema 0.9/4.6 um, re-selected window in sensitivity runs, baseline shift 0.5 dB, 'to our knowledge', 9.4 dB condition, fixed 2.6 factor, Pathfinder site. Not done: m2 (ADA rule). Paper text still 9 pages. | E6 |

## Evidence

| ID | What it shows | File | Check |
| --- | --- | --- | --- |
| E4 | Climatology run 29 Nov | `src/run_climatology.py`, data `data/raw/dust_climatology/` (MCD website, CC BY-SA 3.0); outputs `results/climatology_summary.json`, `results/climatology_closure.csv`, `figures/fig5_climatology.pdf` | 17 unit tests pass (new: closure and grain-growth test) |
| E3 | Full analysis run 28 Nov: gas spectra (6 cases), HAPI cross-check, dust grid, link scenarios, figures, link table | `src/run_gas.py`, `check_hapi.py`, `run_dust.py`, `run_link.py`, `make_figures.py`, `make_tables.py`; outputs `results/*.json`, `results/*.csv`, `results/table_link.tex`, `figures/fig1–4.pdf` | 16 unit tests pass; HAPI median 2–6 × 10⁻⁵, p99 ≤ 1.3 %; baseline budget 7.2 dB → 1.8 dB reproduced |
| E2 | Feasibility gas + dust run (session 3) | `explore/feasibility_check.py`; spectra in `data/processed/feasibility_tau_{1.55,mid}.npz` (not committed) | Surface p = 6.96 mbar from the 2.5 K/km extension vs ≈ 6.7 mbar measured by Pathfinder; total column 2.60 × 10²³ cm⁻² |
| E1 | 5 Nov HITRAN files lacked `molec_id`/`local_iso_id`, which HAPI needs; re-fetched with them | `src/fetch_hitran.py`, `data/raw/hitran/` | Same line counts, other columns byte-identical; HAPI Voigt run on CO succeeds |

## Sessions

### Session 1 · 26 Nov 2026 · Claude Code · claude-opus-5-5

- Done: read the course guidelines; set the deadline and a four-day plan;
  set up `CLAUDE.md`, the prompt log and the project skills.
- Decisions: D1, D2 (Hannes).
- Revisions: none.
- Evidence: none.
- My own contribution: proposed the wider direction to the instructor and
  obtained approval; set the deadline; asked for the clean restart.

### Session 2 · 26 Nov 2026 · Claude Code · claude-opus-5-5

- Done: fresh clone; Python environment; downloaded dust refractive
  indices, ACS 2018-storm aerosol profiles, ATRAN files and the Pathfinder
  entry profile (all listed in `data/README.md`).
- Decisions: D3 (Hannes). Open: Mars profile and how to fill the lowest 9 km;
  dust index source; CO₂ broadening of H₂O; whether to keep the ATRAN check.
- Revisions: none.
- Evidence: F1, F2, E1.
- References added: `Magalhaes1999`, `PathfinderEDL`, `Ranjan2017`,
  `RanjanDustData` (checks noted in `references.bib`).
- My own contribution: asked for the data to be downloaded and checked
  before the analysis; asked to check HITRAN for missing parts, which led
  to E1 and F2.

### Template

```markdown
### Session N · date · tool · model
- Done:
- Decisions (IDs, who decided):
- Revisions (IDs):
- Evidence (IDs, files):
- My own contribution (estimates, derivations, choices, writing):
```
