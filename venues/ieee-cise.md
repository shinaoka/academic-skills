# Venue Rules: IEEE Computing in Science & Engineering (CiSE)

Target track: **Track 6 — Software Engineering** (`cise-software@computer.org`).

## Template & Structure
- Document class: `\documentclass[journal]{IEEEtran}` (two-column).
- Include short author biographies at the end using `\begin{IEEEbiographynophoto}{<Name>} ... \end{IEEEbiographynophoto}` (~50--70 words each, with affiliation, research focus, highest degree, and contact e-mail).
- Pure "software announcement" papers are out of scope; frame the article around engineering lessons, case studies, verification, performance, or portability.

## Hard Limits
- **Word limit:** At most **6,000 words total** (over-length submissions are returned without review). The total counts:
  - Title, abstract, keywords, body text, headings, bibliography, and author biographies, **plus**
  - **250 words per figure or table**.
- **References:** At most **12 references**, ordered in citation order (`\bibliographystyle{IEEEtran}`).
- **DOIs required:** Every reference must include a DOI. Because standard `IEEEtran.bst` does not print the BibTeX `doi` field, include `note = {doi: 10....}` on every entry (and use `@IEEEtranBSTCTL` with `CTLuse_forced_etal = "yes"`, `CTLmax_names_forced_etal = "3"`, `CTLnames_show_etal = "1"` to keep bibliography word count compact).
- Move non-DOI software repositories, documentation URLs, and web policies to inline `\url{...}` links or Supplemental Material rather than bibliography entries.

## Preprint & Supplemental Policy
- IEEE allows posting the submitted manuscript on arXiv at any time (with Supplemental Material as an appendix or companion PDF) and replacing it with the accepted manuscript (adding IEEE copyright notice and DOI) upon acceptance.
