# The Frictionless Mind

Research package for a working paper on what happens when people, and then whole populations, start consulting large language models before they think for themselves.

**Author:** Humaid Bin Abed Alaryani, Zayed University, Abu Dhabi
**Status:** working paper v1.0, December 2026. Not peer reviewed. Independent work; not an official publication of Zayed University.
**Paper:** [`paper/paper.md`](paper/paper.md) (also `paper.tex`, `paper.pdf`)
**Site:** https://humaiid.github.io/cognitive-friction/
**Rubric dataset:** https://huggingface.co/datasets/humaiid/cognitive-friction-rubric

## The short version

In June 2026, 18.8% of the world's working-age population used a generative AI product. In the UAE it was 73.3%, in Singapore 64.3%. Those numbers come from Microsoft's telemetry-based estimates. The paper asks a narrower question than "is AI good or bad". It looks at one habit, which it calls *thinking second*: asking the model before forming your own view. It reviews the experimental evidence on what that habit does to skills, judgment and creativity. Then it works out what could go wrong when millions of people do it with the same few models.

## What is in here

```
cognitive-friction/
├── paper/
│   ├── paper.md              # the paper (source of truth)
│   ├── paper.tex             # generated from paper.md
│   ├── paper.pdf             # compiled
│   └── tex_header.tex        # LaTeX preamble additions
├── data/
│   ├── raw/microsoft_ai_diffusion_q2_2026.csv   # Microsoft's published file, unmodified (MIT, notice alongside)
│   ├── country_metrics_curated.csv              # other documented metrics, one row per value
│   ├── sources.csv                              # source registry used by the script
│   └── processed/                               # written by the script
├── src/
│   ├── adoption_risk_model.py  # builds tables and charts
│   ├── build_paper.py          # paper.md -> paper.tex (-> pdf)
│   └── build_claims_ledger.py  # regenerates CLAIMS_LEDGER.md
├── outputs/
│   ├── figures/   # fig1 to fig4, PNG and SVG
│   └── tables/    # focal country table (CSV, Markdown), values still to verify
├── rubric/
│   ├── rubric_schema.json      # JSON Schema for the reliance rubric
│   └── example_records.jsonl   # three illustrative records (synthetic, labelled as such)
├── hf/hf_README.md             # Hugging Face dataset card
├── docs/index.html             # GitHub Pages microsite
├── SOURCES_AUDIT.md            # every source graded
├── CLAIMS_LEDGER.md            # every numeric or cited sentence mapped to its source
├── REFERENCE_VERIFICATION.md   # how each of the 34 references was checked, and what was corrected
├── PUBLISHING_CHECKLIST.md     # 15-minute release steps
├── CITATION.cff
├── requirements.txt
└── LICENSE                     # MIT (code); paper text CC BY 4.0
```

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/adoption_risk_model.py            # uses the bundled Microsoft file
python src/adoption_risk_model.py --refresh  # re-downloads it from GitHub
```

The script prints the SHA-256 of the raw file so you can confirm you are working from the same data. It writes:

- `outputs/tables/focal_country_table.csv` and `.md`
- `outputs/tables/values_to_verify.csv` (every curated value not yet confirmed on the publisher's own page)
- `outputs/figures/fig1_diffusion_focal` to `fig4_trajectories` (PNG and SVG)

To rebuild the paper: `python src/build_paper.py --pdf` (needs pandoc and xelatex). After editing the paper, run `python src/build_claims_ledger.py` so the claims ledger stays in sync.

## Data rules

1. **No invented values.** Missing stays missing. The script never imputes.
2. **Every claim names its source.** Citations in the paper are clickable, and `CLAIMS_LEDGER.md` maps every sentence that carries a number or reference to its source.
3. **Every value names its source.** `country_metrics_curated.csv` has a `source_id` for every row, checked against `sources.csv` at run time.
4. **Every value has a status.** `verified_primary` (read on the publisher's own page), `verified_secondary` (consistent across independent republishers and the national statistics office) or `not_stated_in_report`. Anything not `verified_primary` is listed with its reason in `outputs/tables/values_to_verify.csv`.
5. **Different definitions are never mixed in one column.** Telemetry diffusion, survey use and firm adoption are kept apart.
6. **No composite risk score.** Section 3.4 of the paper explains why.

## Licence

Code: MIT (see `LICENSE`). Paper text, figures and rubric: CC BY 4.0. Microsoft's diffusion data remain subject to Microsoft's terms in its repository; Eurostat data are reused under the Commission's reuse policy (CC BY 4.0).

## Cite

```bibtex
@misc{alaryani2026frictionless,
  author       = {Alaryani, Humaid Bin Abed},
  title        = {The Frictionless Mind: Cognitive Offloading, Algorithmic Deference and the Population-Scale Risk of Thinking Second},
  year         = {2026},
  month        = dec,
  howpublished = {Working paper v1.0, not peer reviewed},
  url          = {https://github.com/humaiid/cognitive-friction},
  note         = {Independent working paper; not an official publication of Zayed University}
}
```
