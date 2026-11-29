# Data

Raw and processed data are not committed (`data/raw/` and `data/processed/`
are in `.gitignore`). Download them as described below. Record here the date,
version and source of every file you add, so others can reproduce the work.

| Data | Source | Access | Put in | Cite |
| --- | --- | --- | --- | --- |
| Spectral lines of CO₂, CO and H₂O (HITRAN2020) | [HITRAN via HAPI](https://hitran.org/hapi/) | Free account and free API key; daily request limit | `data/raw/hitran/` (HAPI downloads it) | `Gordon2022`, `Kochanov2016` |
| Mars temperature, pressure and dust by site and season | [Mars Climate Database web interface](http://www-mars.lmd.jussieu.fr/mcd_python), or the [full version](https://www-mars.lmd.jussieu.fr/mars/access.html) (free after registration) | Free for scientific use with citation | `data/raw/mcd/` | Forget et al. 1999; Millour et al.; the version used (6.2 at the time of writing) |
| Mars dust refractive indices | Paper supplements, or on request from the authors | Ask the authors | `data/raw/optical_constants/` | Wolff et al. 2006, 2009; Wolff & Clancy 2003; copy used: `RanjanDustData`, `Ranjan2017` |
| Earth atmospheric transmission (ATRAN), for validation | [Gemini Observatory archive](https://webarchive.gemini.edu/sciops/ObsProcess/obsConstraints/ocTransSpectra.html) | Free text files | `data/raw/atran/` | `Lord1992`, `GeminiATRAN`; acknowledge Gemini Observatory |
| Dust and ice grain-size profiles, 2018 global storm | [Mendeley Data, doi:10.17632/rkszdmpdcy.2](https://doi.org/10.17632/rkszdmpdcy.2) | Free, CC BY 4.0 | `data/raw/acs/` | `Luginin2020`, `LugininData2024` |
| Mars entry profile (density, pressure, temperature), Mars Pathfinder ASI/MET | [PDS, mpfl-m-asimet-4-ddr-edl-v1.0](https://pds.nasa.gov/data/mpfl-m-asimet-4-ddr-edl-v1.0/mpam_0001/edl_ddr/) | Free | `data/raw/profiles/pathfinder/` | `Magalhaes1999`, `PathfinderEDL` |
| Baseline link budget, sites and days below margin | [arXiv:2504.16955](https://arxiv.org/abs/2504.16955) | Free | numbers in `src/link.py` | Fernández Rodríguez et al. 2024 |

**HITRAN key:** never commit it. Keep it in an environment variable or in a
`.env` file in the repository root (ignored by git).

## Files added

| Date | File | Source and version | Notes |
| --- | --- | --- | --- |
| 2026-11-26 | `data/raw/hitran/{H2O,CO2,CO}.data`, `.header` | Re-fetched by `src/fetch_hitran.py` with `molec_id` and `local_iso_id` added (HAPI needs them for partition sums and abundances) | Same line counts; all other columns byte-identical to the 5 Nov files, which they replace. HAPI `absorptionCoefficient_Voigt` runs on them. |
| 2026-11-05 | `data/raw/hitran/H2O.data`, `H2O.header` | HITRAN via HAPI 1.3.0.0 (`pip install hitran-api`), fetched by `src/fetch_hitran.py` | 1900–6600 cm⁻¹, all 7 isotopologues, 116,501 lines. `gamma_CO2`, `n_CO2`, `delta_CO2` and `n_self` are missing on every line. |
| 2026-11-05 | `data/raw/hitran/CO2.data`, `CO2.header` | as above | 1900–6600 cm⁻¹, all 12 isotopologues, 341,850 lines. No missing values. `gamma_CO2` equals `gamma_self` on every line. |
| 2026-11-05 | `data/raw/hitran/CO.data`, `CO.header` | as above | 1900–6600 cm⁻¹, all 6 isotopologues, 2,996 lines. `n_self` is missing on every line. |

Columns in every file, comma-separated, in this order (named in the `extra`
field of each `.header` file): `molec_id`, `local_iso_id`, `nu` (cm⁻¹), `sw` (cm⁻¹/(molec cm⁻²) at 296 K), `a` (s⁻¹),
`elower` (cm⁻¹), `gamma_air`, `n_air`, `delta_air`, `gamma_self`, `n_self`,
`gamma_CO2`, `n_CO2`, `delta_CO2`.

| Date | File | Source and version | Notes |
| --- | --- | --- | --- |
| 2026-11-26 | `data/raw/optical_constants/Dust_Refractive_Indicies.txt` | Third-party copy, labelled "Wolff Dust Refractive Indicies", from the open data of Ranjan, Wordsworth & Sasselov (GitHub `sukritranjan/ranjanwordsworthsasselov2016`, commit b19ef39, 2016-09-22; no licence stated) | 0.263–98.5 µm, columns λ (µm), n, k. Dense 0.0094 µm grid over 4.0–5.0 µm. 1.55 µm: n = 1.489, k = 0.00272; 4.60 µm: n = 1.457, k = 0.0114. Not yet checked against Wolff et al. 2009 (Figs. 13–14) or Wolff & Clancy 2003 (Figs. 2–3). |
| 2026-11-26 | `data/raw/optical_constants/Dust_Refractive_Indicies_Wolff_Pang_Ajello.txt` | as above | Same table extended below 0.263 µm with Pang & Ajello values; UV only, not needed here. |
| 2026-11-26 | `data/raw/acs/` (267 profile files, `readme.txt`, `orbit_list.txt`, supporting-information PDF) | Mendeley Data doi:10.17632/rkszdmpdcy.2 (version 2, 2024-08-20), full zip | Dust and ice r_eff, v_eff, number density, mass loading against altitude, per orbit, 2018 global dust storm. Column list in `readme.txt`. |
| 2026-11-26 | `data/raw/atran/trans_{10,16,30}_{10,15,20}.dat` | Gemini Observatory ATRAN files (Lord 1992), Mauna Kea | 0.9–5.6 µm at 1 nm resolution; H₂O column 1.0/1.6/3.0 mm × airmass 1.0/1.5/2.0. Earth validation would also need N₂O, O₃ and CH₄ lines, which are not in `data/raw/hitran`. |
| 2026-11-26 | `data/raw/profiles/pathfinder/edl_ddr.tab`, `.lbl`, `errata.txt` | PDS mpfl-m-asimet-4-ddr-edl-v1.0, volume mpam_0001 | 700 rows, 141–9.0 km above the landing site; at 9 km p = 2.90 mbar, T = 187.6 K, Ls 142 (4 July 1997). Columns in `edl_ddr.lbl` (pressure in mbar). Stops at 9 km (parachute release), so the lowest 9 km, about half the gas column, must be added, e.g. hydrostatically down to the surface pressure. The errata say updated ASI profiles were not on this volume. |
| 2026-11-29 | `data/raw/dust_climatology/dustscenario_MY{24..31}_v2-0.nc`, `dustscenario_MY34_v2-5.nc` | Kriged daily dust scenarios, Mars Climate Database website (www-mars.lmd.jussieu.fr/mars/dust_climatology/), CC BY-SA 3.0; Montabone et al. 2015, 2020 | 9.3 µm absorption column dust optical depth (`cdodtot`, `cdod610`), 3° x 3°, 669 sols per year. Visible extinction ≈ 2.6 × (site note). |

A `#` marks a missing value. Widths are in
cm⁻¹/atm at 296 K.

**H₂O broadened by CO₂ is not available from HITRANonline** (checked 26 Nov
2026): `gamma_CO2` and `n_CO2` are `#` on all H₂O lines tested (0–500,
2000–2005, 3600–3700, 6440–6460 cm⁻¹; 7,000+ lines), through both HAPI 1.3 and
the HITRAN API v2. Tan et al. 2022 (Table 6) list CO₂ broadening for H₂O, so
those values exist outside the line list served online. A substitute must be
chosen (see `log/notebook.md`).

Not yet checked: whether the `gamma_CO2` values come from Tan et al. 2022
(see the `iref` line references). The API key was not used: HAPI 1.3.0.0 does
not send one.
