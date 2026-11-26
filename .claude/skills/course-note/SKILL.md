---
name: course-note
description: Assemble the PHYS1002 course note (sections A-D) as LaTeX from log/notebook.md, log/prompts.md and log/prompts_2026-11-26_planning.md. Use when Hannes asks for the course note, research note for the course, or AI-use report. Not for the RNAAS submission.
---

# Build the course note

Output: `note/course_note.tex` (LaTeX, compiles with pdflatex). Mark it as a
draft until Hannes approves it.

1. **Header:** name, title of the paper, and a `\studentid{}` placeholder that
   Hannes fills in locally. Never write his student ID into the repository.
2. **A. Scientific problem and contribution:** final question and scope, why
   it matters, the gap relative to the closest work (baseline paper), the
   contribution, and how the question developed (decisions and revisions
   in the notebook).
3. **B. Target journals and proposed length:** leading journals for the
   field, the chosen journal and article type with a link to the
   current author guidelines, representative articles from
   `references.bib`, proposed and final length and what each count includes.
   Ask Hannes for any number you cannot derive from the files.
4. **C. AI tools and prompts:** tools and exact model IDs from the session
   entries; the role of each. Prompts grouped by stage (topic, literature,
   data, modelling, validation, writing), copied verbatim from `log/prompts.md`
   and `log/prompts_2026-11-26_planning.md`; full log as an appendix. Add short response summaries
   only for interactions behind a decision or revision, linked to their IDs
   and to paper sections.
5. **D. Iteration and research decisions:** preliminary approach, then each
   revision R1, R2, ... with issue, AI use, evidence or test, decision,
   effect, and how it fed the next step. At least two substantive ones.
6. Copy facts from the logs; do not invent prompts, quotes or numbers. Flag
   any gap for Hannes instead of filling it.
7. After Hannes approves the content, run `humanizer` and
   `watermarks-remover:clean-user-facing-text` on the prose, leaving prompts
   and quotations unchanged.
