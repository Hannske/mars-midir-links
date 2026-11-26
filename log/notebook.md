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

## Revisions

Each revision: issue → how AI was used → evidence or test → decision → effect.

| ID | Date | First approach | Issue | AI use and test | Decision | Effect |
| --- | --- | --- | --- | --- | --- | --- |

## Findings

| ID | Finding | Evidence |
| --- | --- | --- |
| F1 | The dust k values at 4–5 µm are the least constrained input. Wolff et al. 2009 (CRISM) reach only 3.2 µm; Wolff & Clancy 2003 fit TES data redward of 5 µm, and their starting k there is the Clancy et al. 1995 palagonite (Roush et al. 1991). The table in use gives k = 0.0114 at 4.60 µm. To check against the papers' figures. | `data/raw/optical_constants/Dust_Refractive_Indicies.txt`; Wolff & Clancy 2003 §3 |
| F2 | CO₂-broadened widths for H₂O are not served by HITRANonline (0 of 7,000+ lines in four bands, HAPI 1.3 and API v2), although Tan et al. 2022 (Table 6) list them. A substitute is needed. | E1; `data/README.md` |

## Evidence

| ID | What it shows | File | Check |
| --- | --- | --- | --- |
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
