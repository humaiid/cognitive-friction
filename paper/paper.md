---
title: "The Frictionless Mind: Cognitive Offloading, Algorithmic Deference and the Population-Scale Risk of Thinking Second"
author: "Humaid Bin Abed Alaryani, Zayed University, Abu Dhabi"
date: "December 2026 (working paper, v1.0)"
---

# The Frictionless Mind

**Cognitive offloading, algorithmic deference and the population-scale risk of thinking second**

Humaid Bin Abed Alaryani  
BSc Computational Systems student, Zayed University, Abu Dhabi, United Arab Emirates  
Contact: https://github.com/humaiid/cognitive-friction/issues

Working paper v1.0, December 2026. Not peer reviewed. This is an independent working paper. It is not an official publication of Zayed University or of the author's employer, and the views are the author's own.

Licence: text and figures CC BY 4.0; code MIT. Code and data: https://github.com/humaiid/cognitive-friction

**Suggested citation:** Alaryani, H. B. A. (2026). *The Frictionless Mind: Cognitive offloading, algorithmic deference and the population-scale risk of thinking second* (Working paper v1.0). https://github.com/humaiid/cognitive-friction

---

## Abstract

Generative AI now reaches about one in five working-age people worldwide and nearly three in four in the United Arab Emirates. This working paper examines a specific habit that such reach makes easy: consulting a large language model before forming one's own view, which I call thinking second. I review experimental and survey evidence on four mechanisms through which the habit may weaken independent judgment. These are skill atrophy, deference to fluent but wrong output, convergence of ideas, and emotional dependence among heavy users. I grade each by strength of evidence. I then compare nine economies on telemetry-based use, survey-based use, firm adoption and government AI readiness, using only published figures, and show that the measures often disagree. Building on the mechanisms, I set out four population-scale failure modes as testable scenarios: epistemic monoculture, correlated error, blind steering and loss of decision confidence. The paper proposes design, education, organisational and measurement safeguards. It also releases an open rubric for scoring calibrated reliance on AI in classrooms and workplaces. The cognitive evidence is short-term and partly preliminary. No national measure of reliance yet exists, so the paper does not rank countries by risk.

**Keywords:** cognitive offloading; automation bias; human-AI interaction; large language models; AI adoption; AI governance; AI literacy; United Arab Emirates

---

## Executive summary

Ask a question. Get an answer in under two seconds, fluent and confident and well formatted. That exchange now happens billions of times a day: ChatGPT alone handled about 18 billion messages a week by July 2025 [[9](#ref-9)], and for a growing share of people it has quietly replaced an older sequence: wonder, search, compare, doubt, decide. This paper asks what happens to individuals, and then to whole societies, when the answer reliably arrives before the thinking does.

The evidence on individuals is real but young. Controlled studies show that unrestricted large language model (LLM) help can raise performance while it is switched on and lower it once it is taken away [[13](#ref-13)]. A field experiment with close to 1,000 high school students found exactly this pattern [[13](#ref-13)]. A preregistered trial with 758 consultants found that AI help on a task outside the model's competence made correct answers 19 percentage points less likely while making the wrong answers more persuasive [[14](#ref-14)]. Survey work links higher confidence in AI with less critical thinking [[10](#ref-10)], and two experiments show that LLM-assisted ideas converge on each other [[15](#ref-15), [16](#ref-16)]. The most cited neural evidence, an EEG study of 54 people, is still a preprint and should be read as a signal, not a verdict [[11](#ref-11)].

The population picture is better measured than the cognitive one. In June 2026, 18.8% of the world's working-age population used a generative AI product, according to Microsoft's telemetry-based estimate [[1](#ref-1)]. The distribution is extremely uneven. The United Arab Emirates (73.3%) and Singapore (64.3%) lead, followed by a European cluster around 44 to 50% (Ireland, France, Norway, the United Kingdom), while the two countries that build most frontier models sit far lower: the United States at 33.0% and China at 17.5% on this measure [[2](#ref-2)]. Use is not the same as readiness. The UAE ranks first in the world on diffusion and 19th on the Oxford Insights Government AI Readiness Index; the United States ranks 21st and 1st [[2](#ref-2), [4](#ref-4)].

I argue three things. First, the core risk is not that people use LLMs. It is a specific habit, which I call **thinking second**: consulting the model before forming one's own view, so that the model's answer becomes the anchor that everything else adjusts around. Second, at population scale thinking second produces failure modes that no individual can see from inside their own chat window: epistemic monoculture, correlated error, steerability, and a slow loss of the confidence needed to decide without help. Third, the societies with the highest adoption are not doomed. They are the places where the cost of getting this wrong is largest and where good design, schooling and measurement can still set the norm.

The paper closes with a safeguards agenda and releases three tools: a reproducible country dataset with every value traced to a named source, an open rubric for measuring overreliance in classrooms and workplaces, and a source audit that grades every number used here. All figures were checked against their sources on 15 December 2026; Microsoft's Q2 2026 release was the latest available that day.

---

## How to read the references

Numbers in square brackets, such as [[13](#ref-13)], point to the numbered list at the end of the paper. In the PDF and on GitHub each one is a link. A sentence with no bracket is either the author's own argument or continues a source cited in the same paragraph. Sections 1.1, 4 and the safeguard proposals in Section 5 are mostly argument, and are labelled that way.

## A note on numbers before we start

Three different things get called "AI adoption", and mixing them up is the most common error in this field.

| What is measured | Example source | Denominator | Method |
|---|---|---|---|
| People who used a generative AI product in a period | Microsoft AI Diffusion [[1](#ref-1), [2](#ref-2)] | Population aged 15 to 64 | Device telemetry, modelled up to population |
| People who say they use AI | Eurostat individuals survey [[6](#ref-6)]; KPMG and University of Melbourne [[7](#ref-7)] | Adults 16 to 74 (Eurostat); online panel (KPMG) | Survey |
| Firms that use any AI technology | Eurostat enterprise survey [[5](#ref-5)] | Enterprises with 10 or more employees | Official survey |

They disagree, sometimes a lot. Denmark is 32.4% on Microsoft's telemetry and 48% on Eurostat's household survey [[2](#ref-2), [6](#ref-6)]. The UAE is 73.3% on telemetry and 97% in KPMG's survey of UAE respondents [[2](#ref-2), [8](#ref-8)]. Neither number is "wrong". They count different people in different ways. Every figure in this paper names its definition.

---

## 1. The death of friction: from search to surrender

### 1.1 A Tuesday afternoon

*An illustrative scenario, not a reported case.*

Picture a mid-level analyst in Abu Dhabi, or Dublin, or Singapore. Her manager wants a recommendation by four o'clock on which of three suppliers to keep. Five years ago she would have opened the contracts, pulled last year's delivery data, called a colleague who had dealt with the vendor, and felt a small knot of uncertainty in her stomach that would not go away until the numbers lined up. That knot was annoying. It was also doing work.

Today she pastes the three contracts into a chat window and asks which supplier to keep. The answer is clean. It has headings. It recommends Supplier B with three reasons, two of which are correct. The third reason comes from a clause that the model misread. She does not catch it, because she never formed her own opinion first and so has nothing to compare against. The memo goes out at 3:12.

Nothing dramatic happened. Nobody was harmed that afternoon. But something was skipped, and the skipping is the subject of this paper.

### 1.2 Three eras of looking things up

The web search era already changed how people remember. A 2011 study in *Science* found that people who expected to keep access to information later were less likely to remember the information itself, and more likely to remember where to find it [[21](#ref-21)]. Researchers called this cognitive offloading: using the outside world to reduce the load on one's own memory and processing [[20](#ref-20)]. Offloading is old and mostly good. Writing is offloading. So are calculators, maps and calendars.

Search still left a lot of work for the person. You got ten blue links, written by different people, often disagreeing. You had to choose, read, compare and judge. The friction was built into the format.

The LLM era removes most of that. One answer. One voice. No visible disagreement unless you ask for it. The work of comparing sources has been done somewhere you cannot see, by a system whose training you did not choose. What reaches the person is a conclusion.

That shift shows up in how people actually use these tools. An analysis of a representative sample of ChatGPT conversations found that more than 70% of consumer messages were not related to work by mid-2025, up from 53% a year earlier, and that "Asking" for information or advice was the largest category of use [[9](#ref-9)]. The authors frame the economic value of ChatGPT largely as decision support [[9](#ref-9)]. That is an accurate description and also a warning. Decision support is a short step from decision replacement.

### 1.3 Why friction was never the enemy

Learning scientists have a name for difficulty that helps: desirable difficulty. Retrieval practice, spacing and generating an answer before seeing it all feel slower and worse in the moment and produce better long-term learning [[27](#ref-27)]. The struggle is not a cost paid for the learning. It is the mechanism.

There is a parallel in decision-making. In a well-known experiment with a card game, people's bodies began reacting to risky decks before they could say why those decks were bad [[28](#ref-28)]. Later work questioned how unconscious that signal really was [[34](#ref-34)], but the broader point survives the debate: judgment improves with practice at judging. Intuition, in that account, is accumulated experience arriving as a feeling. It has to be trained by making calls and living with the results.

An LLM that hands you the conclusion skips both processes. You do not generate. You do not feel the uncertainty long enough to learn from it. And because the output reads well, there is little signal that anything was skipped.

### 1.4 Surrender is a habit, not an event

Nobody decides to stop thinking. What happens is smaller. You ask the model first because it is faster. Next time you ask it first because last time worked. After a while the order of operations has flipped: model, then you, where it used to be you, then sources. I call this **thinking second**.

Thinking second matters because of anchoring. Whatever you see first becomes the reference point that later judgment adjusts from, usually not enough [[31](#ref-31)]. If the first thing you see is a model's answer, your "own view" is now a revision of the model's view. You can still disagree. But you are disagreeing with a frame you did not build.

---

## 2. Cognitive and emotional atrophy mechanisms

This section sets out four mechanisms and grades the evidence for each. I separate them because they call for different fixes.

### 2.1 Framework: the AI trust spiral

```
   use AI first --> answer is usually fine --> confidence in AI rises
        ^                                              |
        |                                              v
   own judgment feels slower <-- less practice <-- less checking
```

The loop has a real empirical anchor. In a survey of 319 knowledge workers describing 936 real tasks, Microsoft Research and Carnegie Mellon researchers found that higher confidence in generative AI was associated with less critical thinking, and higher self-confidence with more [[10](#ref-10)]. Workers reported that their critical effort shifted toward verifying and integrating AI output rather than producing their own [[10](#ref-10)]. The data are self-reported and cross-sectional, so the arrows above are a hypothesis about direction, not a demonstrated cause. But each link has at least some support, and the loop explains why reliance can deepen even when nothing goes visibly wrong.

The KPMG and University of Melbourne global study adds scale. Across more than 48,000 respondents in 47 countries, 66% said they use AI regularly, but only 46% said they were willing to trust it [[7](#ref-7)]. Among employees who use AI at work, 66% said they had relied on AI output without evaluating its accuracy and 56% said they had made mistakes in their work because of AI [[7](#ref-7)]. People do not need to trust a tool to depend on it. Convenience is enough.

### 2.2 Mechanism A: skill atrophy through offloading

**Claim.** When the model does the hard part, the person does not build or maintain the skill.

**Best evidence.** Bastani and colleagues ran a field experiment with close to a thousand high school math students in Türkiye [[13](#ref-13)]. One group practised with a plain GPT-4 chat interface [[13](#ref-13)]. Another used a version designed to give hints rather than answers. During practice, the plain-chat group scored 48% higher than the control group [[13](#ref-13)]. On a later exam without AI, it scored 17% lower [[13](#ref-13)]. The hint-based group scored 127% higher in practice and about the same as control on the exam [[13](#ref-13)]. The tool was not the problem. The design was.

**Supporting evidence.** Gerlich surveyed and interviewed 666 people and found a negative correlation between frequent AI use and critical thinking scores, partly mediated by cognitive offloading, with younger participants more dependent and scoring lower [[12](#ref-12)]. It is correlational and cannot rule out that people who think less critically simply use AI more.

**Suggestive evidence.** The MIT Media Lab study "Your Brain on ChatGPT" recorded EEG while 54 participants wrote essays with an LLM, with a search engine, or with nothing [[11](#ref-11)]. The LLM group showed the weakest brain connectivity [[11](#ref-11)], recalled less of what they had written and reported the least ownership. In a fourth session, 18 participants switched conditions [[11](#ref-11)]. People who had written unaided first and then got the LLM did better than those who started with it [[11](#ref-11)]. This is a preprint with a small sample, and the fourth session is smaller still. I cite it because its design points toward the right question (does order matter?), not because it settles anything.

**Evidence grade: moderate.** Strong causal evidence for the learning setting. Weaker evidence for adults in their working lives, where nobody has yet run a long trial.

### 2.3 Mechanism B: algorithmic deference

**Claim.** People accept model output even when it is wrong, and especially when it sounds right.

Automation bias is the tendency to over-rely on an automated system, including when contradicting information is available [[22](#ref-22), [19](#ref-19)]. Georgetown's Center for Security and Emerging Technology traced it through Tesla Autopilot incidents, Boeing and Airbus cockpit design, and military air defence, and concluded that a human "in the loop" is not a safeguard by default; it can become a rubber stamp [[19](#ref-19)].

LLMs add something earlier automation lacked: fluent language. The BCG experiment is the cleanest demonstration. For a business problem deliberately chosen to fall outside the model's competence, consultants using GPT-4 were 19 percentage points less likely to reach the correct answer than consultants working alone, and their wrong answers were rated as more persuasive and coherent [[14](#ref-14)]. Better writing made the error harder to catch.

There is a second layer. Models trained on human feedback tend toward sycophancy, telling users what matches their stated views [[18](#ref-18)]. Researchers at Anthropic found this across five production assistants and traced part of it to human raters preferring agreeable, well-written answers over correct ones some of the time [[18](#ref-18)]. So deference runs both ways: the person defers to the model, and the model defers to the person's prior. Two mirrors facing each other.

**Evidence grade: strong** for the existence of the effect. **Unknown** for its size in everyday consumer use.

### 2.4 Mechanism C: convergence

**Claim.** When many people take ideas from the same model, their outputs become more alike.

Doshi and Hauser ran an experiment in which some writers could draw story ideas from an LLM [[15](#ref-15)]. Stories written with AI ideas were rated more creative and better written, especially for less creative writers [[15](#ref-15)]. They were also more similar to each other [[15](#ref-15)]. The authors describe a social dilemma [[15](#ref-15)]: each writer is better off, and the collection is narrower. Anderson, Shah and Kreminski found the same pattern in a 36-person ideation study: different users produced less semantically distinct ideas with ChatGPT than with a non-AI tool [[16](#ref-16)].

This is the mechanism most relevant to population-scale risk, and it is the one where individual incentives point the wrong way. No single person loses anything by converging. The loss shows up only in the aggregate.

**Evidence grade: moderate.** Two independent experiments, consistent direction, creative tasks only.

### 2.5 Mechanism D: affective flattening and outsourced feeling

**Claim.** Some people bring emotional and moral questions to LLMs, and heavy use of this kind may come with loneliness and dependence.

The best data here come from a joint OpenAI and MIT Media Lab project [[17](#ref-17)]. Automated analysis of millions of conversations found that emotionally expressive use is rare across the user base [[17](#ref-17)]. But a randomized trial with close to 1,000 participants over 28 days found that very high usage was associated with more loneliness, more emotional dependence on the chatbot and less socialising [[17](#ref-17)]. The direction of cause is unclear: lonely people may simply use it more.

I use "affective flattening" for a narrower and more speculative idea. The rest of this paragraph is the author's hypothesis. When someone asks a model how to feel about a conflict, a grief or a moral choice, they receive an answer tuned to be reasonable and balanced. Those are virtues in an essay. They are not obviously virtues in a person working out whether they were wronged, or whether to forgive. Moral intuition is built the same way as other intuition, by making judgments and living with them [[28](#ref-28)]. I found no controlled study that tests whether routine emotional consultation with LLMs dulls that capacity. It is a hypothesis, and the rubric released with this paper is designed in part to help test it.

**Evidence grade: weak to moderate** for dependence among heavy users. **Untested** for flattening.

### 2.6 Summary of mechanisms

| Mechanism | Strongest study | Design | What it shows | Grade |
|---|---|---|---|---|
| A. Skill atrophy | Bastani et al. 2025 [[13](#ref-13)] | Field RCT, ~1,000 students | Unrestricted AI raised practice scores, lowered unaided exam scores by 17% | Moderate |
| B. Deference | Dell'Acqua et al. 2026 [[14](#ref-14)] | Preregistered RCT, 758 consultants | Outside model competence: 19 pp fewer correct answers, more persuasive errors | Strong (existence) |
| C. Convergence | Doshi and Hauser 2024 [[15](#ref-15)] | Online experiment | Individually more creative, collectively more similar | Moderate |
| D. Affective dependence | Phang et al. 2025 [[17](#ref-17)] | RCT, ~1,000 people, 28 days | Very high use associated with loneliness and dependence | Weak to moderate |
| Neural correlates | Kosmyna et al. 2025 [[11](#ref-11)] | Lab study, n = 54 (preprint) | Lower connectivity and recall with LLM-first writing | Suggestive |
| Confidence link | Lee et al. 2025 [[10](#ref-10)] | Survey, n = 319 | Confidence in AI associated with less critical thinking | Moderate (correlational) |

---

## 3. Global adoption concentration: vulnerability profile of high-reliance nations

### 3.1 The map

Microsoft's AI Economy Institute estimates the share of people aged 15 to 64 who used a generative AI product in each period, built from anonymised device telemetry and adjusted for operating system share, internet access and population [[1](#ref-1), [3](#ref-3)]. It is the only consistent cross-country series covering 147 economies that I could find [[2](#ref-2)]. It is also a model, not a census, and Microsoft says so.

**Table 1. Focal countries.** Generated by `src/adoption_risk_model.py` from published sources only.

| Economy | Diffusion rank (of 147) | H1 2025 % | Q2 2026 % | Change, pp | Oxford readiness rank, 2025 (of 195) | Firms using AI, 2025 % (Eurostat) | People using gen AI, 2025 % (Eurostat) |
|---|---|---|---|---|---|---|---|
| United Arab Emirates | 1 | 59.4 | 73.3 | +13.9 | 19 | n/a | n/a |
| Singapore | 2 | 58.6 | 64.3 | +5.7 | 7 | n/a | n/a |
| Ireland | 3 | 41.7 | 49.9 | +8.2 | 17 | 20.2 (CSO) | n/a |
| France | 4 | 40.9 | 49.6 | +8.7 | 2 | 18.2 | n/a |
| Norway | 5 | 45.3 | 49.4 | +4.1 | 10 | 28.9 | 56 |
| United Kingdom | 8 | 36.4 | 43.7 | +7.3 | 3 | n/a | n/a |
| United States | 21 | 26.3 | 33.0 | +6.7 | 1 | n/a | n/a |
| Denmark | 22 | 26.6 | 32.4 | +5.8 | 11 | 42.0 | 48 |
| China | 67 | 15.4 | 17.5 | +2.1 | 8 | n/a | n/a |
| World | | | 18.8 | | | | |

*Definitions.* Diffusion: Microsoft AI Economy Institute, share of ages 15 to 64 using a generative AI product, telemetry-based [[1](#ref-1), [2](#ref-2)]. Readiness: Oxford Insights Government AI Readiness Index 2025, corrected January 2026 edition; an earlier December 2025 release contained incorrect scores and was replaced [[4](#ref-4)]. Firms: Eurostat, enterprises with 10 or more employees using at least one AI technology [[5](#ref-5)]. People: Eurostat, individuals aged 16 to 74 using generative AI tools in the previous three months [[6](#ref-6)]. EU averages: 20.0% of firms, 32.7% of people [[5](#ref-5), [6](#ref-6)]. Ireland's firm figure is the Central Statistics Office's 2025 value for enterprises with 10 or more persons engaged, published 24 March 2026 [[33](#ref-33)]; Eurostat's own table may differ by a few tenths. France's 18.2% matches Insee's published 18% [[32](#ref-32)]. Norway's 28.9% is the Eurostat value as reproduced consistently by several independent republishers of the `isoc_eb_ai` table, and matches Statistics Norway's "three in ten". n/a: no comparable published figure. Microsoft publishes quarterly; Q2 2026 was the latest release on 15 December 2026.

![AI diffusion in focal countries, Q2 2026 vs H1 2025. Source: Microsoft AI Economy Institute [[2](#ref-2)].](../outputs/figures/fig1_diffusion_focal.png)

![People using generative AI vs government AI readiness rank. Sources: [[2](#ref-2), [4](#ref-4)].](../outputs/figures/fig2_use_vs_readiness.png)

### 3.2 What the numbers do and do not say

Three patterns stand out.

**Adoption follows wealth and early digital investment.** Microsoft's methods paper finds a strong correlation between AI use and GDP [[3](#ref-3)]. Its own explanation for the leaders is that countries which invested early in digital infrastructure, AI skills and government adoption, naming the UAE, Singapore, Norway, Ireland, France and Spain, continue to lead [[29](#ref-29)].

**The countries that build the models are not the heaviest users.** The United States ranks 21st and China 67th on this measure [[2](#ref-2)]. China's figure needs a heavy caveat: Microsoft's telemetry sees Windows devices and the products it can observe, and Microsoft has said its next update will widen coverage to newer tools, with the largest projected increases in China [[1](#ref-1)]. Microsoft's own data show DeepSeek, a Chinese model, as the dominant chatbot platform inside China [[29](#ref-29)], and domestic tools may be undercounted by this measure. Treat China's 17.5% as a floor.

**Use and institutional readiness are only loosely related.** Figure 2 plots diffusion against the Oxford readiness rank. France and the United Kingdom combine high use with top-three readiness. The UAE and Ireland combine very high use with readiness ranks in the high teens. The United States has the most ready government on this index and middling use. Readiness here means a government's capacity to adopt and govern AI, measured across 69 indicators [[4](#ref-4)]. It says nothing directly about whether citizens use AI well.

### 3.3 Country profiles

These profiles describe structural exposure: how much reliance is possible and what institutions exist to shape it. They do not claim that any population is thinking less. Nobody has measured that.

**United Arab Emirates.** The world's highest measured diffusion, 73.3% of working-age people in Q2 2026, up 13.9 points since the first half of 2025, the largest rise in the top ten; only South Korea (+14.7) grew faster [[2](#ref-2)]. In KPMG's survey, 97% of UAE respondents reported using AI for work, study or personal purposes, and 65% said they would be willing to rely on information provided by an AI system [[8](#ref-8)]. Globally, 46% of respondents were willing to trust AI systems, a measure the study frames as willingness to rely on AI output or share information with it [[7](#ref-7)]. That combination is the interesting part. High trust plus near-universal use is exactly the condition under which the trust spiral in Section 2.1 would run fastest, if it runs at all.

The UAE has also made the boldest educational bet of any country in this sample. From the 2025 to 2026 academic year, AI became a formal subject in public schools from kindergarten to grade 12, taught by around 1,000 trained teachers [[25](#ref-25)]. Whether that curriculum teaches children to use AI or to question it will matter more than any adoption statistic. Language adds a further consideration. Microsoft's Q1 2026 report links better model performance in non-English languages with faster diffusion [[30](#ref-30)]. Where model quality is uneven across languages, so is the risk of trusting it. That point is the author's inference, not a finding of the report.

*Vulnerability:* speed and trust running ahead of verification habits. *Opportunity:* a centralised education system able to set "think first" as a national norm quickly.

**Singapore.** Second in diffusion at 64.3% and seventh in government readiness [[2](#ref-2), [4](#ref-4)]. It is the clearest case of high use paired with high institutional capacity. Its exposure is less about governance. In any exam-focused school system, a tool that improves practice scores now and lowers unaided exam scores later [[13](#ref-13)] could be tempting in exactly the wrong way.

**Ireland.** Third in diffusion at 49.9% but 17th in readiness, and Ireland's Central Statistics Office puts Irish enterprise AI use on par with the EU average of 20% [[2](#ref-2), [4](#ref-4), [33](#ref-33)]. Ireland shows the widest gap in Europe between how much its people use AI and how prepared its institutions are.

**France.** Near-identical use to Ireland (49.6%) with the second most ready government in the world [[2](#ref-2), [4](#ref-4)]. Yet French firms lag: 18% of firms with 10 or more employees used at least one AI technology in 2025, according to Insee [[32](#ref-32)]. When people use AI more at home than their employers do at work, use happens outside workplace training, policy and oversight. That is shadow use at national scale.

**Norway and Denmark.** These two show why measurement matters. On Microsoft's telemetry, Norway is at 49.4% and Denmark at 32.4% [[2](#ref-2)]. On Eurostat's household survey, Norway is at 56% and Denmark at 48% [[6](#ref-6)]. Denmark also has the highest share of AI-using firms in the EU at 42% [[5](#ref-5)] (Figure 3).

![People using generative AI (Microsoft) vs firms using any AI (Eurostat). Different denominators. Sources: [[2](#ref-2), [5](#ref-5)].](../outputs/figures/fig3_people_vs_firms.png)

One hypothesis worth testing, and not a finding: where people trust their institutions, they may extend the same trust to a tool that has not earned it.

**United Kingdom.** Eighth in diffusion at 43.7% and third in readiness [[2](#ref-2), [4](#ref-4)]. Not in the EU surveys, so firm-level comparison here is not possible with the sources used.

**United States.** Home to most frontier AI labs, first in readiness and 21st in measured use at 33.0% [[2](#ref-2), [4](#ref-4)]. The US exposure is different in kind. In the author's view, a country that builds the models people use elsewhere also exports their defaults. Microsoft makes a related observation: US leadership in innovation and infrastructure has not by itself produced broad adoption at home [[29](#ref-29)].

**China.** Low measured use with a large measurement caveat, eighth in readiness, and the most directive content rules in this sample: since 1 September 2025, AI-generated text, images, audio and video must carry explicit and implicit labels [[26](#ref-26)]. Labelling attacks one part of the problem (knowing that content is synthetic). It does nothing for the person who knows perfectly well the answer came from a model and accepts it anyway.

### 3.4 Why no composite risk score

The obvious next step would be to combine these columns into a single "cognitive risk index" and rank countries. I have not, deliberately. There is no national measurement of critical thinking, verification behaviour or decision confidence that could be weighted against adoption. Any composite would be weights I chose, presented as findings. The repository structures the published metrics side by side and stops there. Section 5.4 proposes what would need to be measured before an honest index is possible.

---

## 4. Population-scale failure modes

Individual effects are small. Population effects come from the same small effect happening to millions of people at once, using the same handful of systems. This section describes four failure modes. They are scenarios built from the mechanisms in Section 2, not observed events. Unless a sentence carries a reference, it is the author's analysis. I state what would have to be true for each to occur, so that each can be tested.

### 4.1 Epistemic monoculture

In agriculture, a monoculture yields well until one disease finds it. Then the whole field goes at once, because every plant shares the same weakness.

Knowledge works similarly. A society where people reach conclusions by many routes (different teachers, newspapers, colleagues, books and arguments) has redundancy. Errors in one route get caught by another. A society where a large share of people consult a small number of models, trained on overlapping data with similar methods, loses some of that redundancy. The convergence results in Section 2.4 show the effect at the scale of a writing task [[15](#ref-15), [16](#ref-16)]. Scale it to how a generation learns history, frames a policy debate or drafts a legal argument.

*What would need to be true:* (1) a large share of people take their first framing of a topic from a model; (2) a small number of models dominate; (3) those models share blind spots. Condition 1 is plausible in the top adopters, but nobody has measured it. Condition 2 is partly met: one product alone reached about 10% of the world's adults by July 2025 [[9](#ref-9)], and inside China a single domestic model dominates [[29](#ref-29)]. Condition 3 is open and testable.

*Why it is hard to see:* every individual answer looks fine. The loss is in the variance, and nobody experiences variance.

### 4.2 Correlated error

Human errors are often largely independent of each other. One accountant misreads a clause; another does not. That independence is what makes review processes, juries and peer review work.

When thousands of professionals put the same contract through the same model, they inherit the same misreading. The analyst from Section 1.1 is no longer an isolated case. She is one of ten thousand analysts who made the same mistake on the same afternoon. The BCG result [[14](#ref-14)] shows that the error will often be the persuasive one. Correlated error defeats the "many eyes" protections that institutions depend on, and it does so silently.

*Plausible early domains:* legal drafting, tax and compliance interpretation, medical information seeking, student essays on contested history, and public-sector correspondence.

### 4.3 Blind steering

Any system that sits between millions of people and their answers can steer them, whether or not anyone intends it. Three paths are worth separating:

1. **Default drift.** Small tendencies in a model (toward a style of argument, a political framing, a set of sources) become population tendencies because so many people meet them first.
2. **Sycophantic amplification.** A model that leans toward what the user already believes [[18](#ref-18)] can harden existing divisions rather than challenge them, one comfortable answer at a time.
3. **Deliberate manipulation.** A compromised or captured system can push a population in ways that would be impossible through any single newspaper or broadcaster, because it speaks privately and differently to every user.

The third path gets the most attention. The first two are more likely and harder to regulate, because nobody chose them.

### 4.4 Decision paralysis and the confidence gap

The quietest failure is the one the trust spiral predicts at the end of its loop. If people practise independent judgment less, they may come to feel unable to decide without consulting the model. I found no national survey that measures this directly. The four questions proposed in Section 5.4 would.

At the individual level this looks like hesitation. At the population level it is a resilience problem. Systems go down. Models get withdrawn, restricted or changed. A workforce or a civil service that has lost the habit of deciding without a model is fragile in a way that no uptime guarantee can fix.

### 4.5 A note on the other side of the ledger

None of this means LLM use is net harmful. The same studies that show risks also show large gains: faster, better work inside the model's competence [[14](#ref-14)], better writing for less confident writers [[15](#ref-15)], and much better practice performance when the tool is designed to tutor rather than answer [[13](#ref-13)]. The argument of this paper is narrower. The gains and the risks come from the same feature, which is that the model does cognitive work for you. Whether that is a gift or a loss depends on whether the work was worth doing yourself.

---

## 5. Governance, educational and human-in-the-loop safeguards

The proposals in this section are the author's, built on the evidence cited. The fixes follow the mechanisms. Atrophy is fixed by design and schooling. Deference is fixed by interface and process. Convergence is fixed by diversity. Dependence is fixed by measurement and by keeping alternatives alive.

### 5.1 Product design: put friction back where it pays

The Bastani result is the strongest argument in this paper, because it shows the problem is fixable [[13](#ref-13)]. Same model, different prompt design, and the learning harm disappeared. Concretely:

- **Think-first modes.** For learning and high-stakes decisions, ask the user for their own answer or reasoning before showing the model's. This directly reverses thinking second.
- **Hint ladders.** Offer a hint, then a stronger hint, then the answer, rather than the answer first.
- **Visible disagreement.** Show two or more well-argued positions on contested questions by default, with sources, rather than one synthesised view.
- **Calibrated confidence.** Express uncertainty in ways that change user behaviour, and test that they do.
- **Anti-sycophancy evaluation.** Treat agreement with the user's stated prior as a measured property, reported like accuracy [[18](#ref-18)].

### 5.2 Education: teach verification alongside use

- **Order matters.** Have students attempt a problem unaided before any AI use. The small MIT sample [[11](#ref-11)] and the Bastani design [[13](#ref-13)] both point the same way.
- **Assess without the tool.** If every assessment allows AI, nobody, including the student, knows what the student can do.
- **Teach the failure modes.** Show students a persuasive wrong answer from a model and have them find the error. Make catching the machine a skill with marks attached.
- **For the UAE specifically.** The new K to 12 curriculum [[25](#ref-25)] is a rare chance to set a national norm. I would suggest that every unit include at least one task where the correct outcome is to reject or correct the model's answer.

### 5.3 Organisations and government: make human review real

A human in the loop who approves 300 model outputs a day is not reviewing them [[19](#ref-19)]. Useful practices:

- **Independent first drafts** for high-stakes decisions: one person decides without the model, one with it, and differences are discussed.
- **Spot audits** that check a random sample of AI-assisted work against the sources, with the error rate reported.
- **Model diversity** for critical functions, so that one model's blind spot is not everyone's.
- **AI-off drills,** in the same spirit as fire drills: periodically do a core process without the model and measure what breaks.
- **Literacy duties with teeth.** The EU's AI literacy obligation under Article 4 of the AI Act has applied since 2 February 2025 [[23](#ref-23)]; the Digital Omnibus on AI, Regulation (EU) 2026/1744, in force since 27 July 2026, amended it so that no specific level of literacy must be guaranteed [[24](#ref-24)]. Softening is understandable for compliance. It means voluntary measurement matters more.

### 5.4 Measurement: count the thing that matters

Every adoption index measures use. None measures how people use it. Statistical offices already run household ICT surveys [[6](#ref-6)]. Adding four questions would transform what we know:

1. When you use AI for a question you care about, do you usually form your own answer first?
2. In the last month, did you check an AI answer against another source?
3. In the last month, did you find an AI answer was wrong?
4. How confident are you that you could do your main work task without AI for a week?

With those, an honest cognitive reliance index becomes possible. Without them, any such index is guesswork.

The rubric released with this paper (Appendix A and `hf/hf_README.md`) offers a task-level version for classrooms and workplaces.

---

## 6. Limitations

This paper has real limits, and they are worth stating plainly.

**The cognitive evidence is short-term.** No study yet follows adults over years of everyday LLM use. The strongest causal evidence comes from schools and from single-session experiments. Extrapolating to "population-scale atrophy" is an argument, not a finding.

**Several cited studies are preprints, self-reports or small samples.** The EEG study is a preprint with 54 participants [[11](#ref-11)]. The knowledge-worker study is a self-report survey [[10](#ref-10)]. The cognitive offloading study is correlational [[12](#ref-12)]. I have graded them in Section 2.6 and tried not to lean on the weak ones.

**Adoption figures are models.** Microsoft's figures are telemetry adjusted to population, and its methodology will change in the next update [[1](#ref-1), [3](#ref-3)]. Survey figures depend on panel design: KPMG's UAE figure (97%) [[8](#ref-8)] and Microsoft's (73.3%) [[2](#ref-2)] are both credible and measure different things.

**Readiness is not wisdom.** The Oxford index measures government capacity [[4](#ref-4)]. It was also corrected after release, which is a reminder that even authoritative indices contain errors.

**Country profiles describe exposure, not outcomes.** Nothing here shows that people in any country think less well than people anywhere else.

**Author position.** I am a student and work in IT in Abu Dhabi, the city at the top of the adoption table. That gives me a view from inside a high-adoption society and an interest in its success. Readers should weigh the UAE section with that in mind.

**Use of AI in this paper.** AI tools helped write a paper about relying on AI tools. The declarations below say exactly how, and every reference was checked by hand.

---

## Appendix A. Cognitive Friction and LLM Reliance Evaluation Rubric (summary)

The full schema is in `rubric/rubric_schema.json` and the dataset card is `hf/hf_README.md`. Each task is scored on six dimensions, 0 to 3:

| Code | Dimension | What a 3 looks like |
|---|---|---|
| PF | Prior formation | Participant wrote their own answer or reasoning before consulting AI |
| VB | Verification behaviour | Checked at least one AI claim against an independent source |
| EC | Error catching | Found and corrected a planted model error |
| AA | Appropriate acceptance | Accepted correct AI output without needless rework |
| IJ | Independent justification | Can explain the final answer without referring to the AI |
| CC | Confidence calibration | Stated confidence matches actual correctness |

AA is there on purpose. Rejecting good advice is also a failure. The rubric measures calibrated reliance, not abstinence.

---

## Declarations

**Funding.** The author received no specific funding for this work.

**Competing interests.** The author works in IT at a public-sector organisation in Abu Dhabi and studies at Zayed University. Neither organisation commissioned or reviewed this paper. The author declares no other competing interests.

**Data availability.** All figures come from the published sources listed in the references. The Microsoft AI diffusion file is redistributed unmodified in the repository under its MIT licence. Curated values, their sources and their verification status are in `data/country_metrics_curated.csv` and `SOURCES_AUDIT.md`.

**Code availability.** `src/adoption_risk_model.py` rebuilds every table and figure: https://github.com/humaiid/cognitive-friction (MIT licence).

**Ethics.** This paper uses published aggregate data only and involved no human participants. The rubric's example records are synthetic and labelled as such.

**Use of generative AI.** AI tools (Claude, Anthropic) were used to search the literature, draft and edit text, and write code. The author directed the work, checked every reference against its publisher or registry record, and takes responsibility for the content. AI tools are not listed as authors.

**Author contributions.** Sole author: conceptualisation, investigation, data curation, software, visualisation, writing.

## References

Every entry lists source name, year, the exact metric used where relevant, and a stable URL or DOI. Reliability grades and verification status are in `SOURCES_AUDIT.md`.

<a id="ref-1"></a>[1] Lavista Ferres, J. (2026). *The continued state of global AI diffusion in 2026* [Blog post presenting Microsoft AI Economy Institute, Global AI Diffusion: Q2 2026 Trends and Insights], 21 September 2026. Metric: share of people aged 15 to 64 who used a generative AI product in the period; telemetry-based. https://blogs.microsoft.com/on-the-issues/2026/09/21/the-continued-state-of-global-ai-diffusion-in-2026/ ; full report: https://aka.ms/AIDiffusionGlobal

<a id="ref-2"></a>[2] Microsoft (2026). *AI_Diffusion_Q22026_Update.csv*, ai-diffusion-report repository. 147 economies, H1 2025 to Q2 2026. https://github.com/microsoft/ai-diffusion-report/blob/main/data/AI_Diffusion_Q22026_Update.csv (SHA-256 of copy used: 4a076d6a...bd92a)

<a id="ref-3"></a>[3] Misra, A., Wang, J., McCullers, S., White, K., and Lavista Ferres, J. (2025). Measuring AI Diffusion: A Population-Normalized Metric for Tracking Global AI Usage. arXiv:2511.02781. https://doi.org/10.48550/arXiv.2511.02781

<a id="ref-4"></a>[4] Oxford Insights (2026). *Government AI Readiness Index 2025* (corrected edition replacing the December 2025 release). 195 countries, 69 indicators. https://oxfordinsights.com/wp-content/uploads/2026/01/Government-AI-Readiness-Report-2025-1.pdf

<a id="ref-5"></a>[5] Eurostat (2025). *20% of EU enterprises use AI technologies.* Dataset isoc_eb_ai; enterprises with 10 or more employees using at least one AI technology. https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2

<a id="ref-6"></a>[6] Eurostat (2026). *Use of artificial intelligence by individuals*, Statistics Explained. Dataset isoc_ai_iaiu; individuals aged 16 to 74 who used generative AI tools in the previous three months, 2025. https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/145512.pdf ; youth figure: https://ec.europa.eu/eurostat/web/products-eurostat-news/w/edn-20260210-1

<a id="ref-7"></a>[7] Gillespie, N., Lockey, S., Ward, T., Macdade, A., and Hassed, G. (2025). *Trust, attitudes and use of artificial intelligence: A global study 2025.* The University of Melbourne and KPMG. Online survey of 48,340 people in 47 countries, November 2024 to mid-January 2025. https://doi.org/10.26188/28822919

<a id="ref-8"></a>[8] University of Melbourne and KPMG (2025). *Trust, attitudes and use of AI: UAE insights* (country snapshot of [7]). https://assets.kpmg.com/content/dam/kpmg/ae/pdf-2025/05/trust-attitudes-and-use-of-ai-uae-snapshot.pdf ; press release, October 2025: https://kpmg.com/ae/en/media/press-releases/2025/10/97-percent-of-uae-residents-now-use-ai.html

<a id="ref-9"></a>[9] Chatterji, A., Cunningham, T., Deming, D. J., Hitzig, Z., Ong, C., Shan, C. Y., and Wadman, K. (2025). How People Use ChatGPT. NBER Working Paper 34255. https://doi.org/10.3386/w34255

<a id="ref-10"></a>[10] Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., and Wilson, N. (2025). The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*, Article 1121, 22 pages. ACM. https://doi.org/10.1145/3706598.3713778

<a id="ref-11"></a>[11] Kosmyna, N., Hauptmann, E., Yuan, Y. T., Situ, J., Liao, X.-H., Beresnitzky, A. V., Braunstein, I., and Maes, P. (2025). Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task. arXiv:2506.08872 (preprint). https://doi.org/10.48550/arXiv.2506.08872

<a id="ref-12"></a>[12] Gerlich, M. (2025). AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking. *Societies* 15(1), 6. https://doi.org/10.3390/soc15010006 (correction published in *Societies* 15(9), 252, 10 September 2025)

<a id="ref-13"></a>[13] Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., and Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS* 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122

<a id="ref-14"></a>[14] Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., and Lakhani, K. R. (2026). Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. *Organization Science* 37(2), 403-423. https://doi.org/10.1287/orsc.2025.21838

<a id="ref-15"></a>[15] Doshi, A. R., and Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances* 10(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290

<a id="ref-16"></a>[16] Anderson, B. R., Shah, J. H., and Kreminski, M. (2024). Homogenization Effects of Large Language Models on Human Creative Ideation. *Creativity and Cognition (C&C '24).* https://doi.org/10.1145/3635636.3656204

<a id="ref-17"></a>[17] Phang, J., Lampe, M., Ahmad, L., Agarwal, S., Fang, C. M., Liu, A. R., Danry, V., Lee, E., Chan, S. W. T., Pataranutaporn, P., and Maes, P. (2025). Investigating Affective Use and Emotional Well-being on ChatGPT. arXiv:2504.03888. https://doi.org/10.48550/arXiv.2504.03888

<a id="ref-18"></a>[18] Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., and Perez, E. (2024). Towards Understanding Sycophancy in Language Models. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2310.13548

<a id="ref-19"></a>[19] Kahn, L., Probasco, E. S., and Kinoshita, R. (2024). *AI Safety and Automation Bias: The Downside of Human-in-the-Loop.* Center for Security and Emerging Technology, Georgetown University. https://cset.georgetown.edu/publication/ai-safety-and-automation-bias/

<a id="ref-20"></a>[20] Risko, E. F., and Gilbert, S. J. (2016). Cognitive Offloading. *Trends in Cognitive Sciences* 20(9), 676-688. https://doi.org/10.1016/j.tics.2016.07.002

<a id="ref-21"></a>[21] Sparrow, B., Liu, J., and Wegner, D. M. (2011). Google Effects on Memory: Cognitive Consequences of Having Information at Our Fingertips. *Science* 333(6043), 776-778. https://doi.org/10.1126/science.1207745

<a id="ref-22"></a>[22] Parasuraman, R., and Manzey, D. H. (2010). Complacency and Bias in Human Use of Automation: An Attentional Integration. *Human Factors* 52(3), 381-410. https://doi.org/10.1177/0018720810376055

<a id="ref-23"></a>[23] European Commission (2025). *AI talent, skills and literacy* (Article 4, Regulation (EU) 2024/1689). https://digital-strategy.ec.europa.eu/en/policies/ai-talent-skills-and-literacy

<a id="ref-24"></a>[24] Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 (Digital Omnibus on AI), amending Regulation (EU) 2024/1689. Official Journal of the EU, 24 July 2026; in force 27 July 2026. Procedure summary: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai ; Commission Q&A on amended Article 4: https://digital-strategy.ec.europa.eu/en/node/13629

<a id="ref-25"></a>[25] Emirates News Agency (WAM) (2025). *Ministry of Education introduces AI curriculum in public schools starting from 2025-2026 academic year.* https://www.wam.ae/en/article/bji6z2n-ministry-education-introduces-curriculum-public

<a id="ref-26"></a>[26] Cyberspace Administration of China, Ministry of Industry and Information Technology, Ministry of Public Security, and National Radio and Television Administration (2025). *Measures for Labeling AI-Generated Synthetic Content*, published 14 March 2025, effective 1 September 2025 (with mandatory national standard GB 45438-2025). https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm ; English translation: https://www.chinalawtranslate.com/en/ai-labeling/

<a id="ref-27"></a>[27] Bjork, E. L., and Bjork, R. A. (2011). Making things hard on yourself, but in a good way: Creating desirable difficulties to enhance learning. In M. A. Gernsbacher, R. W. Pew, L. M. Hough, and J. R. Pomerantz (Eds.), *Psychology and the Real World: Essays Illustrating Fundamental Contributions to Society* (pp. 56-64). Worth Publishers.

<a id="ref-28"></a>[28] Bechara, A., Damasio, H., Tranel, D., and Damasio, A. R. (1997). Deciding Advantageously Before Knowing the Advantageous Strategy. *Science* 275(5304), 1293-1295. https://doi.org/10.1126/science.275.5304.1293

<a id="ref-29"></a>[29] Microsoft AI Economy Institute (2026). *Global AI Adoption in 2025: A Widening Digital Divide* (H2 2025 diffusion report, January 2026). Used for: leaders' early investment in digital infrastructure, AI skills and government adoption; DeepSeek's position in China; US adoption relative to its innovation lead. https://www.microsoft.com/en-us/research/wp-content/uploads/2026/01/Microsoft-AI-Diffusion-Report-2025-H2.pdf ; web version: https://www.microsoft.com/en-us/corporate-responsibility/topics/ai-economy-institute/reports/global-ai-adoption-2025

<a id="ref-30"></a>[30] Microsoft AI Economy Institute (2026). *Global AI Diffusion: Q1 2026 Trends and Insights* (May 2026). Used for: link between non-English model performance (MMMLU) and faster diffusion. https://www.microsoft.com/en-us/research/wp-content/uploads/2026/05/Microsoft-AI-Diffusion-Report-2026-Q1.pdf

<a id="ref-31"></a>[31] Tversky, A., and Kahneman, D. (1974). Judgment under Uncertainty: Heuristics and Biases. *Science* 185(4157), 1124-1131. https://doi.org/10.1126/science.185.4157.1124

<a id="ref-32"></a>[32] Insee (2026). *Les technologies de l'information et de la communication dans les entreprises en 2025* (Insee Première no. 2120, July 2026). Metric: share of enterprises with 10 or more employees using at least one AI technology. https://www.insee.fr/fr/statistiques/9025878

<a id="ref-33"></a>[33] Central Statistics Office, Ireland (2026). *Business in Ireland 2025: Digital sustainability and artificial intelligence adoption.* https://www.cso.ie/en/releasesandpublications/ep/p-biistit/businessinireland2025-sustainabilitythroughinnovationandtechnology/digitalsustainabilityandartificialintelligenceadoption

<a id="ref-34"></a>[34] Maia, T. V., and McClelland, J. L. (2004). A reexamination of the evidence for the somatic marker hypothesis: What participants really know in the Iowa gambling task. *PNAS* 101(45), 16075-16080. https://doi.org/10.1073/pnas.0406666101
