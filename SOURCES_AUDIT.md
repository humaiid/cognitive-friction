# Sources audit

Numbering matches the reference list in the paper (34 references). Every reference was re-checked on 15 December 2026; see `REFERENCE_VERIFICATION.md` for what was checked and what changed. Stanford's AI Index 2026 was dropped in v1.0.1 because the paper never cited it.

Every number in `paper/paper.md`, `docs/index.html` and `data/country_metrics_curated.csv` traces to one of the sources below. Last checked: 14 December 2026.

## How to read the grades

**Reliability**
- **A**: official statistics or peer-reviewed randomized experiment with a large sample.
- **B**: peer-reviewed observational study, large well-documented survey, transparent modelled estimate, or established think-tank report.
- **C**: preprint, small sample, or self-report only. Usable as a signal, not as a finding.

**Method**: telemetry / survey / controlled experiment / field experiment / composite index / review / legal text.

**Status**
- `verified_primary`: the figure was read on the publisher's own page, PDF or data file in this session.
- `verified_secondary`: figure seen only on consistent secondary mirrors; confirm before publishing.
- `from_citation`: bibliographic details are the standard citation of a well-known paper and were not re-fetched; check the DOI resolves.
- `VERIFY`: open item. Do not publish the figure until resolved.

## A. Adoption, readiness and survey data

| # | Source | Year | Exact metric used | Method | Rel. | Status | URL / DOI |
|---|---|---|---|---|---|---|---|
| 1 | Lavista Ferres (Microsoft AI Economy Institute), "The continued state of global AI diffusion in 2026" (blog presenting the Q2 2026 report) | 2026 | Share of people aged 15-64 who used a generative AI product in the period. World 18.8% (June 2026); Global North 28.8%, South 16.2%; next report to widen coverage, with larger projected increases in China | Telemetry, modelled to population | B | verified_primary (blog, 21 Sep 2026). Full report at aka.ms/AIDiffusionGlobal; an earlier draft of this audit gave a direct PDF address that was never confirmed, now removed | https://blogs.microsoft.com/on-the-issues/2026/09/21/the-continued-state-of-global-ai-diffusion-in-2026/ |
| 2 | Microsoft, AI_Diffusion_Q22026_Update.csv | 2026 | Same metric, 147 economies, H1 2025 to Q2 2026. UAE 73.3, Singapore 64.3, Ireland 49.9, France 49.6, Norway 49.4, UK 43.7, US 33.0, Denmark 32.4, China 17.5 | Telemetry | B | verified_primary (file downloaded; SHA-256 4a076d6aded6d8c9e60ddfff8a28476a72bb94e5293ae8feaa40c6bda06bd92a) | https://github.com/microsoft/ai-diffusion-report/blob/main/data/AI_Diffusion_Q22026_Update.csv |
| 3 | Misra et al., Measuring AI Diffusion | 2025 | Methodology only | Methods paper (preprint) | B | verified_primary | https://doi.org/10.48550/arXiv.2511.02781 |
| 4 | Oxford Insights, Government AI Readiness Index 2025 (corrected Jan 2026 edition) | 2026 | Overall rank of 195. US 1 (88.36), France 2 (80.81), UK 3 (77.75), Singapore 7, China 8, Norway 10, Denmark 11, Saudi Arabia 15 (71.57), Ireland 17, UAE 19 | Composite index, 69 indicators | B | verified_primary for ranks and the four scores shown; other overall scores VERIFY | https://oxfordinsights.com/wp-content/uploads/2026/01/Government-AI-Readiness-Report-2025-1.pdf |
| 4a | Oxford Insights, December 2025 release (withdrawn) | 2025 | Not used. Report footnote says it contained incorrect scores and rankings | Composite index | n/a | Excluded | https://oxfordinsights.com/wp-content/uploads/2025/12/2025-Government-AI-Readiness-Index-2.pdf |
| 5 | Eurostat, enterprises using AI (isoc_eb_ai) | 2025 | % of enterprises with 10+ employees using at least one AI technology. EU 20.0, Denmark 42.0 | Official enterprise survey | A | verified_primary | https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2 |
| 5a | Same dataset, country values | 2025 | France 18.2 (matches Insee 18% [32]); Norway 28.9 (consistent with Statistics Norway "three in ten"); Ireland now taken from CSO [33] as 20.2 (Eurostat mirrors show 19.6) | Official enterprise survey | A | France and Norway verified_secondary; Ireland replaced | https://ec.europa.eu/eurostat/statistics-explained/index.php/Use_of_artificial_intelligence_in_enterprises |
| 6 | Eurostat, use of AI by individuals (isoc_ai_iaiu) | 2026 | % of individuals 16-74 using generative AI tools in previous 3 months, 2025. EU 32.7 (33), Denmark 48, Norway 56; ages 16-24: 63.8 | Official household survey | A | verified_primary | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/145512.pdf ; https://ec.europa.eu/eurostat/web/products-eurostat-news/w/edn-20260210-1 |
| 7 | Gillespie, Lockey, Ward, Macdade, Hassed, Trust, attitudes and use of AI: global study 2025 (Univ. of Melbourne and KPMG) | 2025 | 66% use AI regularly; 46% willing to trust (defined as willingness to rely on output or share information); among employees using AI at work, 66% relied on output without evaluating accuracy, 56% made mistakes due to AI. n = 48,340, 47 countries | Online survey, representative sampling | B | verified_primary (DOI, figshare record, MBS key findings) | https://doi.org/10.26188/28822919 |
| 7a | Same study, "could not complete work without AI" | 2025 | Not used. The sentence was removed because only an Australian country figure could be found | Survey | B | Removed | n/a |
| 8 | University of Melbourne and KPMG, UAE insights | 2025 | 97% of UAE respondents used AI for work, study or personal purposes; 65% willing to rely on information provided by an AI system (earlier draft said "willing to trust", corrected) | Online survey, country cut | B | verified_primary (KPMG press release, WAM) | https://assets.kpmg.com/content/dam/kpmg/ae/pdf-2025/05/trust-attitudes-and-use-of-ai-uae-snapshot.pdf |
| 9 | Chatterji et al., How People Use ChatGPT, NBER WP 34255 | 2025 | Non-work messages grew from 53% to more than 70% of consumer use; "Asking" is the largest category | Telemetry, classified sample | B | verified_primary | https://doi.org/10.3386/w34255 |
| 29 | Microsoft AI Economy Institute, Global AI Adoption in 2025 (H2 2025 report) | 2026 | Leaders invested early in digital infrastructure, AI skilling and government adoption; DeepSeek dominant inside China; US innovation lead has not by itself produced broad adoption | Telemetry + narrative | B | verified_primary (DeepSeek's China share, 89%, seen on a secondary summary; the paper does not quote the number) | https://www.microsoft.com/en-us/research/wp-content/uploads/2026/01/Microsoft-AI-Diffusion-Report-2025-H2.pdf |
| 30 | Microsoft AI Economy Institute, Global AI Diffusion Q1 2026 | 2026 | Better non-English model performance (MMMLU) linked with faster diffusion | Telemetry + benchmark comparison | B | verified_primary | https://www.microsoft.com/en-us/research/wp-content/uploads/2026/05/Microsoft-AI-Diffusion-Report-2026-Q1.pdf |
| 32 | Insee, Insee Première no. 2120 | 2026 | 18% of French enterprises with 10+ employees used at least one AI technology in 2025 | Official enterprise survey | A | verified_primary | https://www.insee.fr/fr/statistiques/9025878 |
| 33 | Central Statistics Office Ireland, Business in Ireland 2025 (released 24 Mar 2026) | 2026 | 20.2% of enterprises (10+ persons engaged) used AI in 2025; on par with EU average | Official enterprise survey | A | verified_primary | https://www.cso.ie/en/releasesandpublications/ep/p-biistit/businessinireland2025-sustainabilitythroughinnovationandtechnology/digitalsustainabilityandartificialintelligenceadoption |

## B. Cognitive science and HCI evidence

| # | Source | Year | Finding used | Method | n | Rel. | Status | DOI / URL |
|---|---|---|---|---|---|---|---|---|
| 10 | Lee, Sarkar, Tankelevitch, Drosos, Rintel, Banks, Wilson, CHI '25, Article 1121 | 2025 | Confidence in GenAI associated with less critical thinking; self-confidence with more | Survey, self-report | 319 workers, 936 tasks | B | verified_primary (Microsoft Research page, dblp) | https://doi.org/10.1145/3706598.3713778 |
| 11 | Kosmyna et al. (MIT Media Lab), Your Brain on ChatGPT | 2025 | Lowest EEG connectivity, recall and ownership in LLM group; order effect in session 4 | Lab study with EEG, preprint | 54 (18 in session 4) | C | verified_primary | https://doi.org/10.48550/arXiv.2506.08872 |
| 12 | Gerlich, Societies 15(1):6 (correction: Societies 15(9):252, 10 Sep 2025) | 2025 | Negative correlation between AI use and critical thinking, mediated by offloading; younger users more dependent | Survey + interviews, correlational | 666 | B | verified_primary (MDPI, DOAJ) | https://doi.org/10.3390/soc15010006 |
| 13 | Bastani et al., PNAS 122(26) | 2025 | Unrestricted GPT-4: +48% practice, -17% unaided exam vs control. Tutor design: +127% practice, no exam harm | Field experiment (Türkiye) | ~1,000 students | A | verified_primary | https://doi.org/10.1073/pnas.2422633122 |
| 14 | Dell'Acqua et al., Organization Science 37(2) | 2026 | Outside model competence, AI users 19 pp less likely correct, answers more persuasive | Preregistered RCT | 758 consultants | A | verified_primary | https://doi.org/10.1287/orsc.2025.21838 |
| 15 | Doshi and Hauser, Science Advances 10(28) | 2024 | AI ideas raise individual creativity ratings, increase similarity across stories | Online experiment | see paper | A | verified_primary | https://doi.org/10.1126/sciadv.adn5290 |
| 16 | Anderson, Shah, Kreminski, C&C '24 | 2024 | Less semantically distinct ideas across ChatGPT users | Comparative user study | 36 | C | verified_primary | https://doi.org/10.1145/3635636.3656204 |
| 17 | Phang, Lampe, Ahmad, Agarwal, Fang, Liu, Danry, Lee, Chan, Pataranutaporn, Maes (OpenAI, MIT Media Lab) | 2025 | Affective use rare; very high use associated with loneliness, emotional dependence | Platform analysis (4M+ conversations) + RCT over 28 days | ~1,000 (RCT) | B | verified_primary (arXiv; author list corrected to 11 authors) | https://doi.org/10.48550/arXiv.2504.03888 |
| 18 | Sharma et al. (19 authors, Anthropic), ICLR 2024 | 2024 | Sycophancy in five AI assistants; human preference data partly favours it | Model evaluations | n/a | A | verified_primary (arXiv, ICLR, OpenReview) | https://doi.org/10.48550/arXiv.2310.13548 |
| 19 | Kahn, Probasco, Kinoshita (Georgetown CSET) | 2024 | Automation bias framework; limits of human-in-the-loop | Case studies, policy report | n/a | B | verified_primary | https://cset.georgetown.edu/publication/ai-safety-and-automation-bias/ |
| 20 | Risko and Gilbert, Trends in Cognitive Sciences 20(9) | 2016 | Definition of cognitive offloading | Review | n/a | A | verified_primary (PubMed or publisher record) | https://doi.org/10.1016/j.tics.2016.07.002 |
| 21 | Sparrow, Liu, Wegner, Science 333 | 2011 | Expecting future access reduces recall of content | Experiments | see paper | A | verified_primary (PubMed or publisher record) | https://doi.org/10.1126/science.1207745 |
| 22 | Parasuraman and Manzey, Human Factors 52(3) | 2010 | Automation complacency and bias | Review | n/a | A | verified_primary (PubMed or publisher record) | https://doi.org/10.1177/0018720810376055 |
| 27 | Bjork and Bjork, desirable difficulties | 2011 | Desirable difficulty concept | Book chapter | n/a | B | verified_primary (pp. 56-64, eds. Gernsbacher, Pew, Hough, Pomerantz; Bjork lab PDF) | (book chapter, no DOI) |
| 28 | Bechara, Damasio, Tranel, Damasio, Science 275 | 1997 | Somatic signals precede explicit knowledge in decisions | Experiment | small clinical sample | B | verified_primary (PubMed or publisher record) | https://doi.org/10.1126/science.275.5304.1293 |
| 34 | Maia and McClelland, PNAS 101(45) | 2004 | Challenge to the unconscious-signal reading of [28] | Experiment | see paper | A | verified_primary (PMC) | https://doi.org/10.1073/pnas.0406666101 |
| 31 | Tversky and Kahneman, Science 185 | 1974 | Anchoring and insufficient adjustment | Experiments | see paper | A | verified_primary (PubMed or publisher record) | https://doi.org/10.1126/science.185.4157.1124 |

## C. Policy and legal sources

| # | Source | Year | Fact used | Type | Status | URL |
|---|---|---|---|---|---|---|
| 23 | European Commission, AI literacy (AI Act Art. 4) | 2025 | Art. 4 applied from 2 Feb 2025 | Official page | verified_primary | https://digital-strategy.ec.europa.eu/en/policies/ai-talent-skills-and-literacy |
| 24 | Regulation (EU) 2026/1744 (Digital Omnibus on AI); Commission Q&A on amended Art. 4 | 2026 | Signed 8 Jul 2026, OJ 24 Jul 2026, in force 27 Jul 2026; Art. 4 keeps a literacy duty but no specific level is mandated | Regulation; official page | verified_primary (European Parliament legislative train; Commission Q&A) | https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai |
| 25 | WAM, UAE MoE AI curriculum | 2025 | AI a formal subject K-12 in public schools from 2025-26; ~1,000 teachers | Official news agency | verified_primary (headline); teacher count from Gulf News reports of MoE statements | https://www.wam.ae/en/article/bji6z2n-ministry-education-introduces-curriculum-public |
| 26 | CAC, MIIT, MPS, NRTA, Measures for Labeling AI-Generated Synthetic Content (+ GB 45438-2025) | 2025 | Published 14 Mar 2025; explicit and implicit labels required from 1 Sep 2025 | Regulation | verified_primary (CAC source link via China Law Translate; law-firm summaries agree) | https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm |

## D. Open items before publishing

None on the data. Microsoft's Q2 2026 release was still the latest on 15 December 2026; re-check before any later revision. Norway's 28.9% is marked verified_secondary (same value on several independent republishers of `isoc_eb_ai`, consistent with Statistics Norway). Oxford Insights overall scores for six countries are not stated in the report text, so the paper uses ranks only.

Resolved on 15 December 2026: Lee et al. DOI; Bjork and Bjork pages; Digital Omnibus reference; France, Ireland and Norway firm figures; KPMG "could not complete work" sentence (removed); US survey sentence (removed); Microsoft latest-release check.

## E. Claim-by-claim ledger

See `CLAIMS_LEDGER.md`: every sentence in the paper that carries a number or a reference, with the source it rests on. Regenerate it with `python src/build_claims_ledger.py`.
