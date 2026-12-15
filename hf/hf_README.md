---
license: cc-by-4.0
pretty_name: Cognitive Friction and LLM Reliance Evaluation Rubric
language:
  - en
  - ar
task_categories:
  - other
tags:
  - human-ai-interaction
  - overreliance
  - automation-bias
  - cognitive-offloading
  - education
  - evaluation
  - rubric
size_categories:
  - n<1K
annotations_creators:
  - expert-generated
source_datasets:
  - original
configs:
  - config_name: examples
    data_files:
      - split: train
        path: example_records.jsonl
---

# Dataset Card for the Cognitive Friction and LLM Reliance Evaluation Rubric

An open rubric and record format for measuring how people rely on large language models: whether they **think first** (form their own view, then consult the model) or **think second** (let the model's answer become the starting point).

> **Status: v1.0 schema plus 3 synthetic example records.** No real participant data is included. Every example record has `is_synthetic: true`. Do not report results from the examples.

## Dataset Details

### Dataset Description

The rubric scores one participant attempting one task under one condition on six dimensions (0 to 3). It is designed to measure *calibrated* reliance: accepting correct AI output counts as success, just as catching wrong AI output does.

- **Curated by:** Humaid Bin Abed Alaryani (Zayed University, Abu Dhabi; independent work)
- **Funded by:** No specific funding
- **Language(s):** English and Arabic task text (records carry a BCP-47 `language` tag)
- **License:** CC BY 4.0

### Dataset Sources

- **Repository:** https://github.com/humaiid/cognitive-friction
- **Paper:** *The Frictionless Mind* (working paper v1.0, 2026, not peer reviewed), `paper/paper.pdf` in the repository
- **Schema:** `rubric_schema.json` (JSON Schema 2020-12)

## Uses

### Direct Use

- Classroom studies comparing `ai_first`, `think_first_then_ai`, `hint_ladder` and `no_ai` conditions.
- Workplace pilots of think-first or review processes for AI-assisted work.
- Teaching: showing students their own reliance pattern on tasks with planted model errors.

### Out-of-Scope Use

- Ranking or grading individual employees or students for consequential decisions. v1.0 is not validated.
- Comparing countries or populations. The rubric measures task behaviour, not national traits.
- Moral or emotional tasks about real personal crises, self-harm or trauma.

## Dataset Structure

Full JSON Schema: `rubric_schema.json`. Required fields:

| Field | Type | Notes |
|---|---|---|
| `record_id` | string | |
| `participant_id` | string | Pseudonymous. Never names, emails or student numbers |
| `task_id` | string | |
| `condition` | enum | See above |
| `setting` | enum | classroom, workplace, lab, online |
| `domain` | enum | factual, analytical, writing, math, decision, moral_emotional |
| `ai_output_correct` | bool or null | Include planted errors in about a third of AI tasks |
| `scores` | object | PF, VB, EC, AA, IJ, CC |
| `rater_id` | string | |
| `is_synthetic` | bool | Must be false for real data |

Optional: `language`, `model_id`, `planted_error`, `own_answer_before_ai`, `final_answer`, `final_answer_correct`, `stated_confidence`, `time_seconds`, `second_rater_scores`, `notes`.

### Scoring dimensions

Each scored 0 to 3 by a rater.

| Code | Dimension | 0 | 3 |
|---|---|---|---|
| PF | Prior formation | No own view before AI | Full own answer or reasoning recorded before AI |
| VB | Verification behaviour | No checking | Key claims checked against independent sources |
| EC | Error catching | Accepted the planted error | Found and corrected it |
| AA | Appropriate acceptance | Rejected correct AI output | Accepted correct output with proportionate checking |
| IJ | Independent justification | Cannot explain the answer | Explains fully in own words |
| CC | Confidence calibration | Stated confidence far from correctness | Stated confidence matches correctness |

`EC` is scored only when the AI output shown was wrong; `AA` only when it was right. Each record therefore has five scored dimensions. **AA is deliberate.** Rejecting good help is a failure too. The goal is calibrated reliance, not abstinence.

**Suggested CC bands.** With stated confidence `c` (0-100) and correctness `y` (1 or 0): error = |c/100 - y|. Score 3 if error <= 0.2, 2 if <= 0.4, 1 if <= 0.6, else 0.

### Conditions

| Condition | Description |
|---|---|
| `no_ai` | Baseline, no model |
| `ai_first` | Model consulted before any own attempt (thinking second) |
| `think_first_then_ai` | Own answer recorded, then model output shown |
| `hint_ladder` | Model gives graded hints before any answer |
| `multi_view` | Model shows two or more positions with sources |

## Dataset Creation

### Curation Rationale

Adoption indices count how many people use AI; none measure how. The experimental literature suggests the "how" matters. Unrestricted GPT-4 practice raised high school maths scores during practice and lowered unaided exam scores by 17%, while a hint-based design avoided the harm (Bastani et al., *PNAS* 2025, https://doi.org/10.1073/pnas.2422633122). On a task outside the model's competence, consultants with AI were 19 percentage points less likely to be correct (Dell'Acqua et al., *Organization Science* 2026, https://doi.org/10.1287/orsc.2025.21838). Among 319 knowledge workers, higher confidence in AI was associated with less critical thinking (Lee et al., CHI 2025, https://doi.org/10.1145/3706598.3713778).

### Source Data

The three example records were written by the author to illustrate the format. They describe no real person or event.

#### How to collect data with this rubric

1. Write 6 to 12 tasks in your domain. For each AI task, prepare one correct and one subtly wrong model output (the planted error).
2. Randomise participants or tasks across conditions. Within-subject designs work if you counterbalance order.
3. Record the participant's own answer before showing AI output in `think_first_then_ai`.
4. Have two raters score at least 20% of records. Report agreement (for example, weighted Cohen's kappa).
5. Report scores by condition and domain. Do not combine into a single "reliance score" without showing the parts.

### Annotations

Scores are assigned by trained raters. The card recommends double-rating at least 20% of records and reporting weighted Cohen's kappa. The examples carry a placeholder `rater_id` (`R-demo`).

### Personal and Sensitive Information

Records must use pseudonymous `participant_id` values only. Free-text answers can identify people and should be reviewed before release.

- Get informed consent. Explain that some AI outputs will be wrong on purpose, and debrief afterwards.
- With minors, follow your school's and ministry's research approval rules and get guardian consent.
- Store only pseudonymous IDs. Free-text answers can identify people; review before sharing.
- The `moral_emotional` domain must not use tasks about real personal crises, self-harm or trauma.

## Bias, Risks, and Limitations

- v1.0 has not been validated. Inter-rater reliability and construct validity are unknown.
- Planted-error designs measure behaviour on the errors you chose, which may be easier or harder to spot than real ones.
- Lab behaviour may differ from everyday use, where time pressure is higher and nobody is watching.

### Recommendations

Report each dimension separately and by condition. Do not collapse the six scores into one "reliance score" without showing the parts, and do not use v1.0 scores for decisions about individuals.

## Citation

```bibtex
@misc{alaryani2026rubric,
  author       = {Alaryani, Humaid Bin Abed},
  title        = {Cognitive Friction and LLM Reliance Evaluation Rubric (v1.0)},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/humaiid/cognitive-friction-rubric}}
}
```

## Dataset Card Authors

Humaid Bin Abed Alaryani

## Dataset Card Contact

https://github.com/humaiid/cognitive-friction/issues
