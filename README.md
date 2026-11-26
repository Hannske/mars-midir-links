# Mid-infrared windows for Mars surface-to-orbit laser links

Does moving a Mars surface-to-orbit laser link from 1.55 µm into the 4–5 µm
mid-infrared window reduce its atmospheric loss during dust storms? This
project models Martian gas absorption (CO₂, CO, H₂O, line by line) and dust
extinction (Mie theory) at both wavelengths and compares the resulting link
margins with a published 1.55 µm link budget.

**Status:** work in progress; essay due 30 November 2026. Research essay for
PHYS1002 at HKUST, with a Research Note of the AAS planned.

## Reproduce

Python 3.10 or newer.

```bash
pip install -r requirements.txt
python -m pytest        # checks the reproduced baseline link budget
python src/link.py      # prints the 1.55 µm baseline budget
```

Downloaded data are not stored here; `data/README.md` says where each dataset
comes from and how to get it.

## Layout

| Path | Contents |
| --- | --- |
| `src/` | Model code |
| `tests/` | Checks that the code reproduces known numbers |
| `explore/` | Early feasibility checks that shaped the research question |
| `data/` | Download instructions; raw data stay local |
| `log/prompts.md` | Every prompt given to AI tools, verbatim |
| `log/prompts_2026-11-26_planning.md` | Prompts from the planning session on 26 Nov 2026 |
| `log/notebook.md` | Sessions, decisions, revisions and evidence |
| `references.bib` | Bibliography |
| `CLAUDE.md`, `.claude/` | Instructions, skills, review agents and the logging hook for Claude Code |

## AI use

This project uses AI assistance (Claude, by Anthropic) for planning,
literature search, code and text editing, under the author's supervision and
following the [AAS guidelines on the use of LLMs](https://journals.aas.org/author-llm-guidelines).
Every prompt is logged verbatim in `log/prompts.md`; decisions, revisions and
evidence are recorded in `log/notebook.md`. The author verifies every
reference, number and figure and is responsible for the content.

## License

Code: MIT (see `LICENSE`). Third-party data keep their own terms; see
`data/README.md` for sources and how to cite them.
