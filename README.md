# academic-skills

Personal skills and writing guidelines for drafting, auditing, and polishing scientific and technical manuscripts with AI coding agents.

General writing rules are kept strictly separate from venue-specific formatting and policy rules.

## Repository Layout

- `skills/paper-writing/SKILL.md` — Venue-agnostic academic writing, structure, anti-AI-isms, punctuation, readability, revision highlighting, and commit-message rules.
- `skills/paper-writing/scripts/audit_prose.py` — Mechanical prose scanner for em-dash density, semicolon density, and LLM/tech-blog clichés.
- `venues/` — Venue-specific templates, word/page/reference limits, and style conventions:
  - `venues/ieee-cise.md` — IEEE *Computing in Science & Engineering* (CiSE), Track 6: Software Engineering.
  - `venues/physical-review.md` — APS *Physical Review* (PRB / PRA / PRX, `revtex4-2`).
  - `venues/cacm-practice.md` — *Communications of the ACM* (CACM), Practice section.

## Using From a Paper Repository

Link to this repository from a paper repository's `AGENTS.md` (and optionally vendor or symlink `skills/paper-writing/scripts/audit_prose.py`), keeping only project-specific build commands and constraints in the paper's own `AGENTS.md`:

```markdown
Follow the general paper-writing skill at
https://github.com/shinaoka/academic-skills/blob/main/skills/paper-writing/SKILL.md
and the venue rules at
https://github.com/shinaoka/academic-skills/blob/main/venues/ieee-cise.md.
```
