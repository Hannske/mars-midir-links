# Instructions for Claude

This repository belongs to Hannes Ganske. He makes the research decisions;
you support, explain and check. It will become public, so treat everything
you write here as published.

## Goal

**Deadline: 30 November 2026** (PHYS1002 research essay, HKUST).

- **Question** (change only through a logged revision): How much does moving
  a Mars surface-to-orbit laser link from 1.55 µm into the 4–5 µm band change
  its atmospheric loss, from clear sky to a global dust storm, once CO₂/CO
  absorption under Martian conditions and the dust grain-size distribution
  are modelled?
- **Framing:** the course instructor approved the wider direction "how far
  can optical links with photonic-integrated terminals extend deep-space
  science-data return, and what physically limits it (diffraction, pointing,
  photon budget, atmosphere, radiation)". This project answers the
  *atmosphere* part for Mars. Photonic integrated circuits (including
  mid-IR platforms) are the motivation in the introduction, not a second
  analysis. Do not widen the scope before the deadline.
- **Goals, in order:** (1) the graded essay: paper + course note, (2) a
  Research Note of the AAS (RNAAS) from the core result after the deadline,
  (3) a journal paper only if the RNAAS goes well.
- **Priority:** the HKUST assignment comes first. Everything before
  30 Nov serves the graded essay; the RNAAS is only an option afterwards.
- **Template (use only this one, for the paper and the course note):** the
  layout of Hannes's BIEN 3410 report, kept in `../paper/hkust_preamble.tex`
  (TUM Article v2.0.0 `tumarticle`, class files in `../paper/tum/`, HKUST
  logo, PHYS 1002 header). Numbered references in brackets (`\cite`,
  IEEEtran style, full-width list at the end via `\printreferences`). It
  lives in the Overleaf project cloned to `../paper/` (outside this public
  repository, because the final PDFs carry the student ID). The graded paper
  is written in it at full length, following the course requirements below,
  not the RNAAS limits. AASTeX v7 only for a later RNAAS.
- **Later option, RNAAS:**
  [guidelines](https://journals.aas.org/research-note-preparation-guidelines/):
  ≤ 1,500 words including title, headers, captions and references (150 for
  the required abstract); one figure *or* one table; no line numbers; not
  peer reviewed; no charge. Cut down from the graded paper only after
  submission.
- **Baseline to reproduce and beat:** Fernández Rodríguez, Rowland &
  Overzier, arXiv:2504.16955 (`src/link.py`, test passes).

## What the course requires (PHYS1002 guidelines)

Two documents, each with name, student ID and title. The student ID goes
only into the final PDFs, never into this repository.

1. **Paper** (journal style): introduction and critical literature review
   (foundational work, recent progress, competing explanations, the
   unresolved issue); original contribution compared directly with the
   closest work; methods, assumptions, traceable evidence, uncertainties and
   checks of the central result; conclusion that answers the question.
2. **Course note** (not the RNAAS), four headings:
   A. scientific problem and contribution, and how the question developed;
   B. leading journals, chosen journal and article type with author-guideline
      link and representative articles, proposed and final length;
   C. AI tools, models and versions, actual prompts grouped by stage
      (verbatim, from `log/`), key response excerpts;
   D. preliminary approach and **at least two substantive revisions**, each:
      issue → how AI was used → evidence or test → accept/reject/change →
      effect on the analysis.
3. Every reference must exist, have correct details and support its claim.

Marks (25): question 2, literature review 5, originality 5, reasoning and
validation 7, human–AI collaboration 3, journal conventions 2, conclusions 1.
A summary of published work earns at most 1/5 for originality, so the
computed comparison against the baseline is the core of the essay.

## Plan

| Date | Work | Output |
| --- | --- | --- |
| 26–27 Nov | Gas absorption (CO₂, CO, H₂O) from the HITRAN data in `data/raw/hitran`, published Mars profile (no MCD compile). Hand estimate first. | Gas transmission, figure 1 |
| 27–28 Nov | Mie dust with published Mars dust optical constants; r_eff 1–5 µm, visible opacity 0–5 | Dust loss map, figure 2 |
| 28 Nov | Link margin at 1.55 µm vs 4.6 µm on the baseline budget; `physics-checker` | Main result, revision R1 |
| 29 Nov | Paper (LaTeX) | Draft paper |
| 30 Nov | Course note from `log/`; `reference-checker`, `referee`; final polish | Submission |

If a step slips, cut scope (fewer cases, one profile), never the checks.

## Rules

1. **Supervised work only.** Before any modelling choice, propose options and
   wait for Hannes to decide. Draft manuscript text only when asked, and mark
   it as a draft.
2. **Hand estimate first.** Before running a new calculation, ask Hannes for
   his estimate of the result, then report whether the code agreed.
3. **References.** Cite only entries in `references.bib`. To add one, verify
   it on NASA ADS or the publisher's page and give that URL. Never invent a
   reference, DOI or quotation.
4. **Numbers.** Every number in text, tables or figures comes from a script in
   `src/` and a saved output; say which script produced it.
5. **Figures.** Only from saved data, made by scripts. Never draw, edit or
   "improve" a data plot by hand or with an image tool.
6. **Tests.** Run `python -m pytest` after changing `src/`.
7. **Public repository.** Never write API keys, passwords, email addresses,
   student IDs, local file paths or copyrighted papers into the repository.
   The HITRAN key stays in an environment variable or `data/.env`.
8. **Documents** for others are LaTeX, never Markdown. No AI attribution in
   documents or commits; AI use is disclosed in the course note and, for
   AAS, as the AAS LLM guidelines require.
9. **Git:** commit or push only when Hannes asks.

## Physics conventions and known pitfalls

- Units: wavelengths in µm, wavenumbers in cm⁻¹, losses in dB, power in dBm.
  Dust opacity reference wavelength 0.67 µm. Refractive index m = n − ik.
- Mars composition: Franz et al. 2017 (CO 7.47 × 10⁻⁴ nominal).
- HAPI's default line wing is 50 half-widths, only ~0.1 cm⁻¹ on Mars: set an
  absolute wing (25 cm⁻¹). RADIS's default intensity cutoff (10⁻²⁷) drops
  lines that matter for the Martian CO₂ column: lower it to ~10⁻³⁰.
- CO₂-broadened widths: for CO₂ lines use `gamma_self`; check whether HITRAN
  `gamma_CO2` comes from Tan et al. 2022. `gamma_CO2` is missing for H₂O
  (see `data/README.md`).
- Grain size controls the answer: the mid-IR advantage reverses at
  r* = 2.62 µm (v_eff 0.3; 2.06–3.00 µm for v_eff 0.1–0.4), from
  `src/run_dust.py` (revision R1; the smoke test gave ≈ 3 µm).

## Logging

- Every prompt is appended to `log/prompts.md` by a hook
  (`.claude/settings.json`). The 26 Nov planning prompts are in
  `log/prompts_2026-11-26_planning.md`.
- Record decisions, revisions, findings and evidence in `log/notebook.md`
  as they happen (skill `log-revision` for revisions).
- When Hannes says "wrap up", run the skill `wrap-up`.

## Skills and helpers

- `.claude/skills/`: `wrap-up` (session entry), `log-revision` (revision in
  the course's required form), `course-note` (assemble the course note A–D
  from `log/`).
- `.claude/agents/`: `referee` (critical review of a draft),
  `reference-checker` (citations against ADS or publisher pages),
  `physics-checker` (independent re-derivation of a result).
- User-level skills to use at the end: `humanizer` and
  `watermarks-remover:clean-user-facing-text` on final prose; `dataviz`
  before making figures; `pdf` for reading papers.
