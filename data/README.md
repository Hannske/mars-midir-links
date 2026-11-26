# Data

Raw and processed data are not committed (`data/raw/` and `data/processed/`
are in `.gitignore`). Download them as described below. Record here the date,
version and source of every file you add, so others can reproduce the work.

| Data | Source | Access | Put in | Cite |
| --- | --- | --- | --- | --- |
| Spectral lines of CO₂, CO and H₂O (HITRAN2020) | [HITRAN via HAPI](https://hitran.org/hapi/) | Free account and free API key; daily request limit | `data/raw/hitran/` (HAPI downloads it) | Gordon et al. 2022; Kochanov et al. 2016 |
| Mars temperature, pressure and dust by site and season | [Mars Climate Database web interface](http://www-mars.lmd.jussieu.fr/mcd_python), or the [full version](https://www-mars.lmd.jussieu.fr/mars/access.html) (free after registration) | Free for scientific use with citation | `data/raw/mcd/` | Forget et al. 1999; Millour et al.; the version used (6.2 at the time of writing) |
| Mars dust refractive indices | Paper supplements, or on request from the authors | Ask the authors | `data/raw/optical_constants/` | Wolff et al. 2006, 2009; Ockert-Bell et al. 1997; Clancy et al. 1995 |
| Earth atmospheric transmission (ATRAN), for validation | [Gemini Observatory archive](https://webarchive.gemini.edu/sciops/ObsProcess/obsConstraints/ocTransSpectra.html) | Free text files | `data/raw/atran/` | Lord 1992 |
| Dust and ice grain-size profiles, 2018 global storm | [Mendeley Data, doi:10.17632/rkszdmpdcy.2](https://doi.org/10.17632/rkszdmpdcy.2) | Free, CC BY 4.0 | `data/raw/acs/` | Luginin et al. 2020 and the dataset |
| Baseline link budget, sites and days below margin | [arXiv:2504.16955](https://arxiv.org/abs/2504.16955) | Free | numbers in `src/link.py` | Fernández Rodríguez et al. 2024 |

**HITRAN key:** never commit it. Keep it in an environment variable or in a
`.env` file in the repository root (ignored by git).

## Files added

| Date | File | Source and version | Notes |
| --- | --- | --- | --- |
| 2026-11-05 | `data/raw/hitran/H2O.data`, `H2O.header` | HITRAN via HAPI 1.3.0.0 (`pip install hitran-api`), fetched by `src/fetch_hitran.py` | 1900–6600 cm⁻¹, all 7 isotopologues, 116,501 lines. `gamma_CO2`, `n_CO2`, `delta_CO2` and `n_self` are missing on every line. |
| 2026-11-05 | `data/raw/hitran/CO2.data`, `CO2.header` | as above | 1900–6600 cm⁻¹, all 12 isotopologues, 341,850 lines. No missing values. `gamma_CO2` equals `gamma_self` on every line. |
| 2026-11-05 | `data/raw/hitran/CO.data`, `CO.header` | as above | 1900–6600 cm⁻¹, all 6 isotopologues, 2,996 lines. `n_self` is missing on every line. |

Columns in every file, comma-separated, in this order (the `.header` files do
not name them): `nu` (cm⁻¹), `sw` (cm⁻¹/(molec cm⁻²) at 296 K), `a` (s⁻¹),
`elower` (cm⁻¹), `gamma_air`, `n_air`, `delta_air`, `gamma_self`, `n_self`,
`gamma_CO2`, `n_CO2`, `delta_CO2`. A `#` marks a missing value. Widths are in
cm⁻¹/atm at 296 K.

Not yet checked: whether the `gamma_CO2` values come from Tan et al. 2022
(see the `iref` line references). The API key was not used: HAPI 1.3.0.0 does
not send one.
