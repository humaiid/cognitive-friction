# 15-minute publishing checklist

Work top to bottom. Times are targets, not promises. Each step says what "done" looks like.

## 0. Before you start (1 min)

- [ ] Python 3.10+, git, pandoc and a TeX install with xelatex (TeX Live, MacTeX, or MiKTeX on Windows).
- [ ] Accounts: GitHub `humaiid`, Hugging Face `humaiid`.
- [ ] Repo folder unzipped as `cognitive-friction/`.

## 1. Before any later revision (1 min)

Every reference was checked against its publisher or registry on 15 December 2026 (see `REFERENCE_VERIFICATION.md`). Nothing is open (checked 15 December 2026; Microsoft's Q2 2026 data was still the latest that day). Before any later revision:

- [ ] **Microsoft diffusion.** Open https://github.com/microsoft/ai-diffusion-report/tree/main/data. If a file newer than `AI_Diffusion_Q22026_Update.csv` exists (Q3 2026 or later), change `MSFT_URL` in `src/adoption_risk_model.py`, run `python src/adoption_risk_model.py --refresh`, and update every Q2 2026 figure in `paper/paper.md`, the abstract and `docs/index.template.html` (the four stat tiles are typed by hand).

```bash
grep -rn "VERIFY" paper/paper.md
```

## 2. Rebuild everything (2 min)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/adoption_risk_model.py
python src/build_paper.py --pdf
```

- [ ] Script prints 147 economies and the SHA-256 of the raw file.
- [ ] `paper/paper.pdf` opens, figures appear, references wrap inside the margins.
- [ ] Open `docs/index.html` in a browser. Table sorts. Theme toggle works.

## 3. Publish to GitHub (2 min)

```bash
git init
git add .
git commit -m "The Frictionless Mind v1.0: paper, data, rubric, site"
git branch -M main
git remote add origin https://github.com/humaiid/cognitive-friction.git
git push -u origin main
```

(Create the empty public repo `cognitive-friction` on github.com first, with no README, so the push does not conflict.)

- [ ] Add a release: Releases, Draft new release, tag `v1.0`, attach `paper/paper.pdf`.
- [ ] **Get a DOI (recommended).** Before you tag the release, sign in at https://zenodo.org with GitHub, open GitHub settings in Zenodo and switch on `humaiid/cognitive-friction`. When you publish the `v1.0` release, Zenodo archives it and mints a DOI. Add that DOI to the README, `CITATION.cff` and the paper's suggested citation.

## 3b. Where to post the paper itself (know this before you try)

- **arXiv (cs):** not possible yet. Since 31 October 2025, arXiv's computer science section only considers review and position papers that have already passed peer review at a journal or conference. This paper is a review plus position paper, so it would be turned away. Submit it after a venue accepts it.
- **Zenodo:** yes. The GitHub release above gives it a DOI. This is the cleanest option for an application.
- **SSRN or OSF Preprints (SocArXiv):** yes, both take working papers in policy and social science. Use the 198-word abstract and keywords from the paper's front page.
- **A peer-reviewed venue later:** journals in this area usually want a shorter abstract (the front-page one fits), a declarations section (already included) and a citation style of their own. Expect to cut Section 3 if the journal is about cognition rather than policy.

## 4. Publish the site on GitHub Pages (1 min)

- [ ] Repo Settings, Pages, Source "Deploy from a branch", branch `main`, folder `/docs`. Save.
- [ ] Wait about a minute, then open https://humaiid.github.io/cognitive-friction/
- [ ] Check that the "Read the paper" button works. It points to `paper/paper.pdf` on GitHub.

## 5. Publish the rubric on Hugging Face (2 min)

```bash
pip install -U huggingface_hub
huggingface-cli login
huggingface-cli repo create cognitive-friction-rubric --type dataset
git clone https://huggingface.co/datasets/humaiid/cognitive-friction-rubric hf-rubric
cp hf/hf_README.md hf-rubric/README.md
cp rubric/rubric_schema.json rubric/example_records.jsonl hf-rubric/
cd hf-rubric && git add . && git commit -m "Rubric v1.0" && git push
```

- [ ] The dataset page renders the card, and the viewer shows 3 rows marked synthetic.

## 6. Fill in an application or portfolio form (2 min)

The same fields come up on most research, scholarship and graduate application forms. Copy from here and adjust the length to the form's limit.

| Field | What to enter |
|---|---|
| Project title | The Frictionless Mind: Cognitive Offloading, Algorithmic Deference and the Population-Scale Risk of Thinking Second |
| Type | Independent working paper with open data, code and evaluation rubric |
| Your role | Sole author: research design, literature review, data pipeline, writing, rubric design |
| Affiliation | Zayed University, BSc Computational Systems (expected May 2027) |
| Date | December 2026 |
| Links | Paper and code: https://github.com/humaiid/cognitive-friction ; site: https://humaiid.github.io/cognitive-friction/ ; rubric: https://huggingface.co/datasets/humaiid/cognitive-friction-rubric |
| Status | Working paper, not peer reviewed. Say this plainly. If you minted a Zenodo DOI, give it. |
| Methods (one line) | Structured review of experimental and survey evidence, plus a reproducible comparison of national AI adoption, readiness and enterprise-use data from Microsoft, Eurostat and Oxford Insights |

**Short abstract (about 100 words):**

> In June 2026, nearly one in five working-age people worldwide used generative AI, and in the UAE almost three in four did. This working paper examines a specific habit, consulting an LLM before forming one's own view, and reviews experimental evidence that it can weaken skill learning, increase deference to persuasive errors and make ideas more alike. It then models how these effects could compound at population scale in the highest-adoption countries, without inventing any national figures. It releases a reproducible country dataset, a graded source audit and an open rubric for measuring calibrated reliance on AI in classrooms and workplaces.

Honesty rules for forms:

- [ ] Call it a working paper. Do not write "published" unless it has been accepted somewhere.
- [ ] If the form asks about AI use, say that AI tools helped with search and drafting and that every figure was checked against its source (the paper's Limitations section says the same).
- [ ] Do not claim the rubric is validated. It is v1.0 with synthetic examples only.

## Done

- [ ] No `VERIFY` tags left that you have not consciously kept.
- [ ] PDF, site and dataset links all open from a phone.
