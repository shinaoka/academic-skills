---
name: paper-writing
description: >-
  Venue-agnostic guidelines for drafting, revising, and auditing scientific and
  technical manuscripts (LaTeX or Markdown) in plain, rigorous academic English
  free of LLM clichés and punctuation tics. Use whenever editing papers,
  abstracts, or technical reports; pair with a separate venue file under
  venues/ for journal-specific limits and formatting.
---

# Academic Paper-Writing Skill (Venue-Agnostic)

Rules for producing calm, factual, rigorous scientific prose across physics, computational science, and software engineering manuscripts.
Keep venue-specific limits, templates, and notation rules in `venues/<venue>.md` rather than mixing them into these general guidelines.

## 1. Scientific Rigor & Fidelity
- **Preserve data and citations:** Never alter `\cite{...}` keys, numerical values, equations, benchmark counts, or technical nomenclature unless explicitly requested and verified against primary records.
- **Calibrate claims to evidence:** Do not inflate certainty (e.g., never change "suggests" or "indicates" to "proves" or "demonstrates"). Match every claim of scope, frequency, or magnitude to cited evidence.
- **No fabrication:** Never invent results, references, commit/PR links, or methodological details.

## 2. Structure, Logic, & Clarity
- **Keep opening paragraphs high-level:** Open the Abstract and Introduction with the overarching scientific or engineering motivation, problem, and main findings before introducing low-level implementation minutiae or specific reproduction numbers that belong in later sections.
- **State design trade-offs actively:** Explain *why* key methodological or architectural choices were made rather than presenting them only as passive limitations.
- **Clarify applicability boundaries:** When comparing against faster approximations, vendor libraries, or other languages, state honestly where they win and clearly identify the regimes where our approach is needed.
- **Define symbols and abbreviations on first use:** Explicitly define mathematical symbols and expand abbreviations on first appearance, and maintain uniform notation and terminology across LaTeX, Markdown, and Supplemental files.
- **Avoid unexplained forward references:** Give enough context whenever a problem, tool, or benchmark is first mentioned, even if full details appear in a later section or appendix.
- **Keep section roadmaps sequential:** Present paper outlines at the end of the Introduction in strict section order.
- **Keep topic continuity inside every paragraph:** Do not jump abruptly from the authors' own work to external policies or literature without an explicit logical bridge.
- **Separate main narratives from protocol minutiae:** Keep main-text sections focused on core ideas, scaling, and primary evidence; move exhaustive inventories, secondary sweeps, and protocol details to appendices or Supplemental Material.

## 3. Punctuation & Source Formatting
- **Avoid em-dashes (`---` / `—`):** Do not use em-dashes for parenthetical asides or clauses. Use commas, parentheses, or split into separate sentences instead.
- **Use en-dashes (`--`) only for standard LaTeX conventions:** Numeric/date ranges (`5--20`, `January--February`) and standard compound names (`Bose--Einstein`, `Runge--Kutta`).
- **Avoid excessive colons, semicolons, and stacked hyphens:** Prefer plain sentences over chained clauses linked by colons or semicolons, and avoid dense multi-word compound hyphens.
- **One sentence per line:** Place each sentence on its own line in `.tex` and `.md` files (blank lines separate paragraphs) so git diffs stay readable.

## 4. Eliminate AI Writing Patterns
- **Concrete facts over metaphors:** Replace business, PM, and tech-blog metaphors (`persistent friction`, `hit a scaling wall`, `the calculus flips`, `trade-offs invert`, `bloated`, `surged`, `codebase hygiene`) with the physical or engineering quantity actually meant.
- **Avoid inflated or promotional vocabulary:** Do not use *delve*, *tapestry*, *pivotal*, *crucial*, *robust*, *landscape*, *multifaceted*, *comprehensive*, *leverage*, *harness*, *paves the way*, *serves as a testament to*, or *"in recent years, X has garnered significant attention."*
- **No superficial trailing participle clauses:** Cut tacked-on `-ing` commentary at the end of sentences (*"...highlighting the importance of..."*, *"...underscoring the need for..."*, *"...demonstrating the potential of..."*).
- **Avoid mechanical "Rule of Three" lists:** Do not force examples, adjectives, or clauses into symmetric triplets unless the subject genuinely has three items.
- **Avoid formulaic contrast templates:** Do not overuse *"Not only X, but also Y"*, *"It is not X; it is Y"*, or *"While X, Y"* in consecutive sentences.
- **Strip empty transitional padding and journalistic signposts:** Remove *"It is important to note that"*, *"Crucially,"*, *"Notably,"*, *"Two findings stand out."*, *"The question is no longer hypothetical."*, and *"noted bluntly"*.
- **Plain descriptive noun-phrase headings:** Avoid pitch-deck or blog-essay headings (`Why X, and Why Now`), rhetorical questions (`Which Layer Caught What?`), or imperative slogans (`Own the Stack`).

## 5. Readability, Sentence Length, & Revision Highlighting
- **Target ~20--25 words per sentence on average:** Break up 45+ word multi-clause sentences into two or three clear declarative sentences.
- **Avoid numerical traffic jams and telegraphic ellipses:** Do not pack a dozen raw numbers or omit verbs via `"that of ..."` across clauses when comparing runs; state the takeaway first and give each comparison an explicit subject and verb.
- **Write in direct, concise, objective prose:** Vary sentence length naturally and prefer active voice and concrete subjects over abstract nominalizations.
- **Revision highlighting:** When asked to highlight revisions in red, define `\newcommand{\rev}[1]{\textcolor{red}{#1}}` (with `\usepackage{xcolor}`) during review, and strip `\rev{...}` back to black before pushing final commits.

## 6. Mechanical Prose Audit Workflow
1. Run the prose scanner on every edited `.tex` file:
   ```sh
   python3 skills/paper-writing/scripts/audit_prose.py <path-to-file.tex>
   ```
2. Rewrite flagged passages structurally (not just synonym swaps) so each sentence states one concrete fact, mechanism, or measurement.
3. Re-run the audit script and confirm `Flagged expressions: 0`, zero em-dashes, and low semicolon density.

## 7. Git Commit Messages
- Every commit message must explain in detail both **why** the changes were made (the problem, motivation, or review feedback) and **how** they were implemented (specific edits, structural changes, and verification performed).
- Use a concise imperative subject line followed by a blank line and structured body paragraphs or bullet points.
