#!/usr/bin/env python3
"""Audit a Markdown or LaTeX manuscript for LLM-isms, tech-blog jargon, and em-dash overuse."""

from __future__ import annotations

import re
import sys
from pathlib import Path

# Tech-blog metaphors, LLM cliches, and puffery words inappropriate for plain scientific prose.
BANNED_PATTERNS: list[tuple[str, str]] = [
    (r"\bfriction\b", "tech-blog metaphor; state the concrete difficulty or cost"),
    (r"\bbedrock\b", "cliche metaphor; use 'standard', 'established', or name what is used"),
    (r"\bvigilance\b", "melodramatic; use 'care' or state what must be checked"),
    (r"\bsurged?\b", "journalistic verb; give the numbers with 'rose' or 'increased'"),
    (r"\bbloated?\b", "informal blog verb; state size or time growth"),
    (r"\bscaling wall\b", "tech-blog cliche; state the bottleneck directly"),
    (r"\bcalculus flips\b", "essay cliche; state how the cost or trade-off changed"),
    (r"\binvert(?:s|ed)?\b", "check if used as 'trade-offs invert' cliche"),
    (r"\berodes?\b", "metaphorical verb; state the direct effect"),
    (r"\bhygiene\b", "dev-blog buzzword; use 'maintenance' or 'consistency'"),
    (r"\bdefense in depth\b", "security buzzword; say 'independent checks'"),
    (r"\bimpedance[- ]matching\b", "jargon metaphor; say 'adapter' or 'conversion'"),
    (r"\bbattle[- ]tested\b", "cliche; say 'mature' or 'widely used'"),
    (r"\bnotoriously\b", "editorializing adverb; drop or cite evidence"),
    (r"\binevitably\b", "unsupported universal; use 'often' or drop"),
    (r"\bbluntly\b", "journalistic adverb; drop"),
    (r"\birreplaceable\b", "overstated; say 'necessary' or explain why"),
    (r"\bgame[- ]changer\b", "hype phrase; remove"),
    (r"\bdelve(?:s|d)?\b", "LLM cliche; use 'examine' or 'analyze'"),
    (r"\btapestry\b", "LLM cliche; remove"),
    (r"\btestament to\b", "LLM cliche; remove"),
    (r"\bpivotal\b", "puffery; drop or state consequence"),
    (r"\bcrucial(?:ly)?\b", "often puffery; drop or use 'important'/'necessary'"),
    (r"\bseamlessly\b", "marketing adverb; state how integration works"),
    (r"\bdramatically\b", "unmeasured intensifier; give numbers instead"),
    (r"\bsubstantially\b", "avoid without quantitative backing"),
    (r"\bstand out\b", "LLM signpost ('Two findings stand out'); state the point directly"),
    (r"\bno longer hypothetical\b", "LLM filler; delete"),
    (r"\bit is worth noting\b", "verbose filler; delete"),
    (r"\bat its core\b", "essay filler; delete"),
    (r"\bin the realm of\b", "LLM filler; delete"),
    (r"\bworking memory\b", "cognitive metaphor when applied to issues/files; use 'notes' or 'records'"),
]


def audit_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Count words (excluding markdown horizontal rules and code blocks roughly)
    words = re.findall(r"\b[\w\-']+\b", text)
    word_count = max(len(words), 1)

    # Count prose em-dashes and semicolons (excluding horizontal rules, tables, and frontmatter/refs)
    emdash_lines: list[tuple[int, int, str]] = []
    semi_lines: list[tuple[int, int, str]] = []
    total_emdashes = 0
    total_semis = 0
    in_refs = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped == "## References":
            in_refs = True
            continue
        if stripped.startswith("## ") and stripped != "## References":
            in_refs = False
        if stripped == "---" or stripped.startswith("|") or stripped.startswith("**Authors:**") or in_refs:
            continue
        c = line.count("—") + len(re.findall(r"(?<!-)---(?!-)", line))
        if c > 0:
            total_emdashes += c
            emdash_lines.append((idx, c, stripped[:90]))
        sc = line.count(";")
        if sc > 0:
            total_semis += sc
            semi_lines.append((idx, sc, stripped[:90]))

    emdash_per_1k = total_emdashes * 1000.0 / word_count
    semi_per_1k = total_semis * 1000.0 / word_count

    findings: list[tuple[int, str, str, str]] = []
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            if "?" in stripped:
                findings.append((idx, "?", "avoid question headings; use a descriptive noun phrase", stripped[:95]))
            if re.search(r"\bWhy\b.*,\s*and\s+Why\b", stripped, flags=re.IGNORECASE):
                findings.append((idx, "Why..., and Why", "pitch-deck heading cliche; use a noun phrase", stripped[:95]))
            if re.search(r"^#{1,4}\s+(?:\d+\.\s+)?[A-Z]\w+\s+When\s+", stripped):
                findings.append((idx, "<Noun> When <Clause>", "essay-style heading; use a descriptive noun phrase", stripped[:95]))
        for pat, advice in BANNED_PATTERNS:
            for m in re.finditer(pat, line, flags=re.IGNORECASE):
                findings.append((idx, m.group(0), advice, line.strip()[:95]))

    print(f"File: {path}")
    print(f"Words: {word_count}")
    print(f"Em-dashes: {total_emdashes} ({emdash_per_1k:.2f} per 1,000 words; target <= 2.00)")
    print(f"Semicolons (prose): {total_semis} ({semi_per_1k:.2f} per 1,000 words; target <= 1.50)")

    if emdash_lines and emdash_per_1k > 2.0:
        print("\nLines with em-dashes:")
        for ln, cnt, snippet in emdash_lines:
            print(f"  L{ln} (x{cnt}): {snippet}")

    if semi_lines and semi_per_1k > 1.5:
        print("\nLines with semicolons:")
        for ln, cnt, snippet in semi_lines:
            print(f"  L{ln} (x{cnt}): {snippet}")

    if findings:
        print(f"\nFlagged expressions ({len(findings)}):")
        for ln, matched, advice, snippet in findings:
            print(f"  L{ln}: '{matched}' -> {advice}")
            print(f"       {snippet}")
    else:
        print("\nFlagged expressions: 0 (clean)")

    failed = bool(findings) or (emdash_per_1k > 2.0) or (semi_per_1k > 1.5)
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 audit_prose.py <manuscript.md|manuscript.tex>", file=sys.stderr)
        sys.exit(2)
    sys.exit(audit_file(Path(sys.argv[1])))
