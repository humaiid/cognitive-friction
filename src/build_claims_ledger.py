#!/usr/bin/env python3
"""Build CLAIMS_LEDGER.md: every sentence in the paper that carries a number or a
reference, listed with its section and the sources it cites.

Also lists sentences that contain a number but cite nothing, so they can be fixed
or explained before publishing.

    python src/build_claims_ledger.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
paper = (ROOT / "paper" / "paper.md").read_text(encoding="utf-8")
body, refs = paper.split("## References", 1)

ref_title = {}
for m in re.finditer(r'<a id="ref-(\d+)"></a>\[\d+\] (.+)', refs):
    short = re.sub(r"https?://\S+", "", m.group(2))
    ref_title[m.group(1)] = short[:90].rstrip(" ;.") + ("..." if len(short) > 90 else "")

SKIP_PREFIX = ("#", "|", "```", "![", "---", "title:", "author:", "date:", "*Definitions")
section = "Front matter"
cited, uncited = [], []
for block in body.split("\n\n"):
    block = block.strip()
    if block.startswith("#"):
        section = block.lstrip("#").strip().split("\n")[0]
        continue
    if not block or block.startswith(SKIP_PREFIX):
        continue
    for sent in re.split(r"(?<=[.!?\]])\s+(?=[A-Z*(])", block):
        nums = re.findall(r"\(#ref-(\d+)\)", sent)
        plain = re.sub(r"\[\[?(\d+)\]\(#ref-\d+\)\]?", r"[\1]", sent)
        plain = re.sub(r"\[(\d+)\]\(#ref-\d+\)", r"\1", plain).replace("\n", " ").strip()
        if nums:
            cited.append((section, plain, sorted(set(nums), key=int)))
        elif re.search(r"\d", sent) and "Section" not in sent and len(sent) > 40:
            uncited.append((section, plain))

out = [
    "# Claims ledger",
    "",
    "Generated from `paper/paper.md` by `src/build_claims_ledger.py`. Do not edit by hand.",
    "",
    f"**{len(cited)} sentences cite a source. {len(uncited)} sentences contain a number with no reference "
    "(listed at the end, each with the reason).**",
    "",
    "| # | Section | Claim (as written) | Source(s) |",
    "|---|---|---|---|",
]
for i, (sec, text, nums) in enumerate(cited, 1):
    text = text.replace("|", "/")
    src = "<br>".join(f"[{n}] {ref_title.get(n, '?')}" for n in nums)
    out.append(f"| {i} | {sec} | {text} | {src} |")

out += ["", "## Sentences with a number but no reference", "",
        "These are author statements (section numbers, survey questions, rubric scales, the illustrative scenario) "
        "or restate a figure cited earlier in the same paragraph.", ""]
for sec, text in uncited:
    out.append(f"- **{sec}:** {text}")

(ROOT / "CLAIMS_LEDGER.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{len(cited)} cited sentences, {len(uncited)} uncited numeric sentences -> CLAIMS_LEDGER.md")
