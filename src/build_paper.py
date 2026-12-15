#!/usr/bin/env python3
"""Regenerate paper/paper.tex (and optionally paper.pdf) from paper/paper.md.

    python src/build_paper.py          # writes paper/paper.tex
    python src/build_paper.py --pdf    # also runs xelatex twice

Needs pandoc. The PDF step needs a TeX distribution with xelatex and the
DejaVu fonts (TeX Live full, or MiKTeX on Windows).
"""
import argparse
import re
import subprocess
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1] / "paper"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()

    s = (PAPER / "paper.md").read_text(encoding="utf-8")
    # The markdown carries a visible title block for GitHub readers; LaTeX uses the YAML title.
    # Drop only the visible title and subtitle (LaTeX takes them from YAML); keep byline, disclaimer, citation.
    start = s.index("# The Frictionless Mind")
    end = s.index("Working paper v1.0, December 2026. Not peer reviewed.", start)
    s = s[:start] + s[end:]  # byline/ORCID live in the YAML title block for LaTeX
    s = s.replace(
        'date: "December 2026 (working paper, v1.0)"',
        'date: "Working paper v1.0, December 2026"',
    )
    i = s.index("## References")
    body, refs = s[:i], s[i:]
    refs = re.sub(r"(?<![<(`])(https?://[^\s`]+)", r"<\1>", refs)  # make reference URLs breakable links
    # GitHub uses <a id> anchors; pandoc/LaTeX needs bracketed spans as link targets
    refs = re.sub(r'<a id="(ref-\d+)"></a>', r"[]{#\1}", refs)
    src = PAPER / "_paper_tex_src.md"
    src.write_text(body + refs, encoding="utf-8")

    subprocess.run(
        [
            "pandoc", str(src), "-s", "-o", str(PAPER / "paper.tex"),
            "-V", "geometry:margin=2.2cm", "-V", "fontsize=11pt",
            "-V", "mainfont=DejaVu Serif", "-V", "monofont=DejaVu Sans Mono",
            "-V", "colorlinks=true", "-V", "linkcolor=blue", "-V", "urlcolor=blue",
            "-H", str(PAPER / "tex_header.tex"),
        ],
        check=True,
        cwd=PAPER,
    )
    src.unlink()
    if args.pdf:
        for _ in range(2):
            subprocess.run(["xelatex", "-interaction=nonstopmode", "paper.tex"], cwd=PAPER, check=False)
    print("Wrote", PAPER / "paper.tex")


if __name__ == "__main__":
    main()
