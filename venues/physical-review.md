# Venue Rules: APS Physical Review (PRB / PRA / PRX)

## Template & Style
- Document class: `revtex4-2` (`aps`, `prb` / `pra` / `prx`, `twocolumn`, `superscriptaddress`).
- **Physics-first structure:** Open the Abstract and Introduction with the physical systems, phenomena, and scientific motivation before introducing numerical methods or algorithmic details.
- **Physical Review style conventions:**
  - Expand abbreviations in consistent lowercase on first appearance (e.g., `matrix product state (MPS)`, `matrix product operator (MPO)`).
  - Maintain uniform mathematical notation (e.g., `\mathcal{O}(...)`) from Introduction through Conclusion.
  - Specify governing equations and spatial dimensionality (1D, 2D) up front whenever a benchmark problem is first mentioned.
  - Pair theoretical bounds closely with their direct numerical validation, and consolidate technical appendices into 5--6 cohesive appendices rather than 8+ short fragments.

## Revision Highlighting in `revtex4-2`
- When highlighting revised text with `\newcommand{\rev}[1]{\textcolor{red}{#1}}`, include `\colorlet{RED}{red}` right after `\usepackage{xcolor}` so uppercased section headings containing `\rev{...}` compile cleanly.
