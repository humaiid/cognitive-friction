# Reference verification, 15 December 2026

Every reference in `paper/paper.md` was checked against its publisher, an official registry (PubMed, dblp, DOAJ, RePEc, arXiv, DataCite) or, for laws, an official government or parliamentary page. Two checks per reference:

1. **Is it real?** Title, authors, year, venue and identifier match the record.
2. **Does it say what the paper says it says?** Each number or finding the paper attributes to it was found in the source or its official abstract.

**Result: all 34 references are real.** None were invented. Nine needed corrections, listed below and already applied.

## Corrections made

| # | What was wrong | Fix |
|---|---|---|
| 1 | The link pointed to a Microsoft PDF address that had been built by guessing its pattern, never confirmed | Replaced with Microsoft's published blog post (21 Sep 2026, Juan Lavista Ferres) and the report link it gives (aka.ms/AIDiffusionGlobal) |
| 3 | Last author written as "Ferres, J. L." | Corrected to "Lavista Ferres, J." as on arXiv |
| 7 | Missing DOI; sample given as "more than 48,000" | Added DOI 10.26188/28822919; exact n = 48,340 |
| 8 | Paper said 65% of UAE respondents were "willing to trust AI" | The source says 65% would be "willing to rely on information provided by an AI system". Wording corrected and no longer compared directly with the global 46% "willing to trust" measure |
| 10 | ACM DOI missing (flagged) | Added 10.1145/3706598.3713778, CHI '25 Article 1121 |
| 12 | Did not mention the published correction | Added: correction in *Societies* 15(9), 252, 10 Sep 2025 |
| 17 | Author list had 10 names; arXiv lists 11 | Added Samantha W. T. Chan |
| 18 | "et al." after three authors while other entries list everyone | All 19 authors listed, for a consistent style |
| 24 | Regulation number and dates flagged as unconfirmed | Confirmed: Regulation (EU) 2026/1744, signed 8 Jul 2026, OJ 24 Jul 2026, in force 27 Jul 2026 (European Parliament legislative train) |

Other changes found during the check:

- **Ireland's firm adoption figure** came from an unconfirmed mirror (19.6%). Ireland's Central Statistics Office publishes 20.2% for 2025, so the paper now uses the CSO figure and cites it as a new reference [33].
- **France's 18.2%** matches Insee's official 18% (Insee Première no. 2120), so it is now confirmed and Insee is cited as [32].
- **Two unsourced sentences were removed**: a KPMG "could not complete work without AI" claim (only an Australian figure exists) and a sentence about US survey estimates with no named survey.
- **Section 3.3 had a wrong citation**: the Eurostat household figures for Norway and Denmark were also attributed to Microsoft [2]. Now cited to Eurostat [6] only.

## Full list

| # | Reference | Real? | Checked against | Finding(s) checked |
|---|---|---|---|---|
| 1 | Lavista Ferres 2026, Microsoft Q2 2026 diffusion | Yes | blogs.microsoft.com | 18.8% world; UAE 73.3, Singapore 64.3, Ireland 49.9, France 49.6, Norway 49.4; China revision note |
| 2 | Microsoft AI_Diffusion_Q22026_Update.csv | Yes | github.com/microsoft (MIT licence) | All 147 values read directly from the file |
| 3 | Misra et al. 2025 | Yes | arXiv 2511.02781 | Method; strong correlation with GDP |
| 4 | Oxford Insights GAIRI 2025, corrected edition | Yes | oxfordinsights.com PDF | Ranks; four overall scores; correction footnote |
| 5 | Eurostat enterprises 2025 | Yes | ec.europa.eu news release | EU 20.0%; Denmark 42.0% |
| 6 | Eurostat individuals 2025 | Yes | Statistics Explained PDF; news release | EU 32.7%; Denmark 48; Norway 56; ages 16-24 63.8% |
| 7 | Gillespie et al. 2025 | Yes | DataCite DOI; Melbourne Business School | 66% use; 46% trust; 66% rely without checking; 56% mistakes |
| 8 | Melbourne and KPMG, UAE insights | Yes | KPMG press release; WAM | 97% use; 65% willing to rely on AI information |
| 9 | Chatterji et al. 2025, NBER w34255 | Yes | NBER; OpenAI PDF | 18bn messages/week; ~10% of adults; non-work 53% to 70%+ |
| 10 | Lee et al. 2025, CHI | Yes | Microsoft Research; dblp | n = 319, 936 examples; confidence finding |
| 11 | Kosmyna et al. 2025 | Yes | arXiv; MIT Media Lab | n = 54, 18 in session 4; connectivity, recall |
| 12 | Gerlich 2025 | Yes | MDPI; DOAJ; RePEc | n = 666; offloading mediation; age effect |
| 13 | Bastani et al. 2025, PNAS | Yes | RePEc; SSRN; Wharton | ~1,000 students; +48% practice; -17% exam; tutor design |
| 14 | Dell'Acqua et al. 2026, Org. Science | Yes | INFORMS; SSRN | 758 consultants; 19 pp; persuasive errors |
| 15 | Doshi and Hauser 2024, Sci. Adv. | Yes | PubMed; PMC | More creative, more similar; social dilemma |
| 16 | Anderson, Shah, Kreminski 2024, C&C | Yes | arXiv; author PDF; SCU | 36 participants; less semantically distinct |
| 17 | Phang et al. 2025 | Yes | arXiv | Affective use rare; heavy-use correlations |
| 18 | Sharma et al. 2024, ICLR | Yes | arXiv; ICLR; OpenReview | Five assistants; preference data |
| 19 | Kahn, Probasco, Kinoshita 2024, CSET | Yes | cset.georgetown.edu | Automation bias; HITL limits; case studies |
| 20 | Risko and Gilbert 2016, TiCS | Yes | PubMed; UCL | Definition of cognitive offloading |
| 21 | Sparrow, Liu, Wegner 2011, Science | Yes | PubMed; Columbia | Google effects on memory |
| 22 | Parasuraman and Manzey 2010, Hum. Factors | Yes | PubMed; SAGE; dblp | Complacency and automation bias |
| 23 | European Commission, AI literacy page | Yes | digital-strategy.ec.europa.eu | Art. 4 applied 2 Feb 2025 |
| 24 | Regulation (EU) 2026/1744 | Yes | European Parliament; Commission Q&A | Dates; no specific literacy level |
| 25 | WAM, UAE AI curriculum | Yes | wam.ae | K-12, 2025-26; ~1,000 teachers (WAM, 23 Aug 2025) |
| 26 | CAC labelling measures 2025 | Yes | CAC link via China Law Translate | Published 14 Mar 2025; effective 1 Sep 2025 |
| 27 | Bjork and Bjork 2011 | Yes | Bjork lab PDF; BibSonomy | pp. 56-64; editors |
| 28 | Bechara et al. 1997, Science | Yes | PubMed; Univ. of Iowa | Card task; choices before awareness |
| 29 | Microsoft H2 2025 report | Yes | microsoft.com PDF; blog | Early-investment explanation; DeepSeek in China; US remark |
| 30 | Microsoft Q1 2026 report | Yes | microsoft.com PDF | Local-language performance and diffusion |
| 31 | Tversky and Kahneman 1974, Science | Yes | PubMed; JSTOR | Anchoring and adjustment |
| 32 | Insee Première 2120 | Yes | insee.fr | France 18% (2025, 10+ employees) |
| 33 | CSO Ireland, Business in Ireland 2025 | Yes | cso.ie | Ireland 20.2%; on par with EU average |
| 34 | Maia and McClelland 2004, PNAS | Yes | PMC; Stanford PDF | Challenge to the unconscious interpretation of [28] |

A note on [28]: later work questioned how unconscious the effect in this study really is. Publishing norms call for citing a known challenge to a source you lean on, so the paper now says so in Section 1.3 and cites the critique as [34].
