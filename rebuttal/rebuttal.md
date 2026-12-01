# Author response — Submission 12193

Limit: 5,000 characters per response (counted by `python3 rebuttal/count.py`). The General Response holds what all
three reviewers asked (tuned baselines, cost, authoring effort); each reviewer response follows the order of points
given by the authors. Notes for the authors are at the end and are not posted.

---

# General Response

We sincerely thank all three reviewers for their careful and constructive reviews. Two questions were raised by every reviewer; we answer them here.

**G1. Baselines that also learn from the 50 gold sentences.** Our stated contribution was that reflection on a few dozen sentences "outperforms simply-prompted larger model baselines", the situation of a new annotation project with a guideline and no data. We agree that once 50 gold sentences exist a baseline should use them too, so we gave five annotator models the same 50 sentences in two ways: DSPy GEPA prompt optimisation, and few-shot examples.

*UMR* (Table G): whole documents of the shared-task test sets, released gold: all 15 Chinese documents (236 sentences) and the four English ones annotated at all three levels (95 sentences; the fifth has sentence graphs only). Official juːmæʧ / AnCast++:

| Annotator | zh: guideline | + GEPA | + few-shot | en: guideline | + GEPA | + few-shot |
|---|---|---|---|---|---|---|
| Sonnet 5.5 | 24.0\* / 32.9 | 37.6\* / 42.4 | 45.6^ / 42.5 | 31.0 / 45.4 | 39.5^ / 50.9 | 39.9^ / 52.3 |
| GPT-6.1-sol | 22.6\* / 30.8 | 34.3\* / 42.8 | 42.2^ / 42.0 | 28.3\* / 43.6 | 37.5 / 54.4 | 40.4^ / 56.1 |
| Haiku 5.5 | 10.7\* / 17.7 | 30.4\* / 33.9 | 26.6\* / 33.2 | 27.6\* / 41.8 | 33.9 / 48.4 | 24.8\* / 37.2 |
| gpt-6.1-terra | 14.2\* / 28.2 | 26.9\* / 43.7 | 30.9\* / 39.1 | 19.0\* / 41.4 | 29.7\* / 53.1 | 34.1 / 52.4 |
| gpt-6-luna | 5.1\* / 14.9 | 14.8\* / 26.8 | 22.6\* / 33.8 | 11.8\* / 40.8 | 11.0\* / 43.8 | 11.1\* / 46.9 |
| Best shared-task system | 36.4\* / 30.9 | | | 27.3\* / 33.2 | | |
| **Ours** (Jev 1.13), no gold | 34.0 / 29.8 | | | 31.9 / 30.1 | | |
| **Ours**, reflection on the 50 | **40.7 / 35.0** | | | **34.4† / 28.2†** | | |

\* / ^: significantly below / above our reflected procedure on juːmæʧ (paired bootstrap over test sentences, 95%); unmarked: no significant difference. † trained on documents annotated like the test documents (response to Reviewer 6SVz, point 2); with the baselines' 50 sentences: 32.8 / 30.3.

On UMR, by the official metric: (i) no small or medium model reaches the procedure after GEPA or few-shot (10–26 points lower in Chinese; lower or not significantly different in English); (ii) GEPA on the two largest models is below the procedure in Chinese and at or above it in English; (iii) the two largest models with few-shot are above it, by 1.5–4.9 points in Chinese and 5.5–6.0 in English. AnCast++, which ignores node-to-token alignment, ranks large models higher; we report both.

*PARSEME.* The baselines ran on the submission's 100-sentence test sample. **Measured** MWE-based F on that sample (–: not run):

| Annotator | zh: guideline | + GEPA | + few-shot | en: guideline | + GEPA | + few-shot |
|---|---|---|---|---|---|---|
| Sonnet 5.5 | 19.8 | 60.0 | 62.1 | 57.9 | 51.4 | 54.5 |
| GPT-6.1-sol | 50.0 | – | – | 75.6 | – | – |
| Haiku 5.5 | 22.5 | 56.2 | 37.0 | 59.1 | 51.4 | 63.9 |
| gpt-6.1-terra | 44.0 | 75.5 | 78.6 | 66.7 | 67.7 | 68.2 |
| gpt-6-luna | 13.8 | 62.5 | 31.4 | 41.3 | 53.8 | 50.0 |
| **Ours**, Jev 1.13 (closed), reflected | **46.0** | | | **57.1** | | |
| **Ours**, GPT-6-luna (fragment), reflected | **75.5** | | | **58.1** | | |

The sample is balanced: half of its sentences contain an expression, against 18% (zh) / 11% (en) of the full test file, so false alarms weigh much less on the sample than on the full file. Our procedures were also run on the full file; the baselines were not. We therefore **estimate** the baselines' full-file F by reweighting the two halves of the sample to the file's proportions. On our own procedures, where both numbers are measured, this estimate has a mean absolute error of 4–6 points and a 95% interval of about ±12.

**Estimated** MWE-based F of the baselines on the full test file (3,462 zh / 3,965 en sentences); the two rows for our procedures are **measured** on that file:

| Annotator | zh: guideline | + GEPA | + few-shot | en: guideline | + GEPA | + few-shot |
|---|---|---|---|---|---|---|
| Sonnet 5.5 (estimate) | 17 | 51 | 50 | 39 | 34 | 31 |
| GPT-6.1-sol (estimate) | 38 | – | – | 42 | – | – |
| Haiku 5.5 (estimate) | 19 | 52 | 33 | 41 | 36 | 60 |
| gpt-6.1-terra (estimate) | 38 | 67 | 64 | 41 | 40 | 39 |
| gpt-6-luna (estimate) | 11 | 53 | 28 | 26 | 35 | 29 |
| **Ours**, Jev 1.13 (closed), reflected (measured) | **41.8** | | | **43.3** | | |
| **Ours**, GPT-6-luna (fragment), reflected (measured) | **57.8** | | | **43.2** | | |

By these estimates, in English the baselines' lead on the sample does not carry over to the full file (about 40 against our measured 43), except for few-shot Haiku; in Chinese tuned gpt-6.1-terra is above our procedures and the other tuned baselines are at or below our fragment procedure. We therefore claim rough parity with tuned baselines on PARSEME, not an advantage, and will replace the estimates by measured scores.

**Cost.** One pass over the Chinese UMR test set costs $1.19 with the decision model, against $5.2 (GPT-6.1-sol, guideline only) to $17.9 (Sonnet + few-shot) at list prices; tuning costs about $12 per reflection run, against $53.5 for GEPA with Sonnet.

**G2. Human effort for the seed.** The guideline is already organised by annotation step, so a seed does not rest on skilled authoring. Two annotators experienced in the scheme agreed on the kinds of steps an annotator takes; a large model extracted the guideline passages for each step and drafted the instructions; the annotators reviewed the draft. This took a few hours and used no gold annotation. The 50 gold sentences enter only in reflection and calibration, which are part of building the system and correct an imperfect seed.

We will release all procedures, decision traces and evaluation code.
---

# Response to Reviewer 6SVz

Thank you for the encouraging assessment and the concrete suggestions; we ran each of them. Shared results are in the General Response (Table G).

**1. Seed quality, imperfect seeds, effort.** The effort is a few hours and no gold (G2), so the result does not test authoring skill; the seed is a starting point that reflection corrects. We ran the ablation you suggest. After submission we audited the seeds against the guideline and found real defects (a crude lemmatiser, shortened option lists). Defective vs. audited seed on Chinese UMR: 32.7 vs 34.5 before reflection, 37.0 vs 36.6 after: the gap is recovered. In English two thirds of it are recovered (31.5 vs 32.8); the remainder is rule-node tooling that reflection does not rebuild, which we will state. Authoring alone does not give the result either (one model, Haiku 5.5, on the submission's test sample, zh / en): the seed's instructions in a single prompt score 10.4 / 26.2, the same text run as a procedure 20.9 / 28.8, after reflection 33.2 / 32.6. We will present closed and fragment mode as two ways of taking the same decisions rather than as a comparison of decompositions.

**2. Does the tuned procedure transfer to a new model or new data?** We tested both.

*A new model.* We took the procedure that had been reflected with Jev and, without any further reflection, had its decisions answered by a different decision model, Microsoft-Decision-1. It scores 34.9 (zh) / 32.4 (en), almost the same as the procedure that was reflected with Microsoft-Decision-1 itself (35.2 / 32.2). The edits are therefore not tied to the model they were made with.

*New data.* The gains hold on the whole test documents (Table G) and are stable over three repetitions without the answer cache (the scores vary by at most 0.2 in Chinese and 0.7 in English). We also repeated reflection with a second, disjoint sample of 50 training sentences: the Chinese gain is +3.6 instead of +6.6, so its size depends on the sample while its direction does not. As for the instability you noticed, those runs are in fragment mode, where edits were accepted without being measured; all 12 closed-mode runs improve.

*English, and the † in Table G.* The English result needs an explanation. Reflection learns the conventions of the sentences it is given, so it can only help if those sentences are annotated like the test set. For English they are not. Only 15 of the 580 released English training documents are annotated at all three levels, and those among them that share no text with the test set follow a different convention from the test documents: for example, they align every `name` node to its tokens (49 of 49), whereas the test documents leave most of them unaligned (20 of 124 are aligned). Reflection on such sentences teaches the procedure a convention that the test set penalises, and we see no gain (32.6 before, 32.8 after). We could trace the problem to this cause because every node of the output is linked to the decision that produced it. To check that the method itself works for English, we repeated reflection on training documents that do follow the test convention. Because these documents overlap in text with some test documents, we used two folds, so that a procedure is never tested on a text it was trained on. In this setting reflection improves English from 31.9 to 34.4, which is the number marked † in Table G. We will report both settings in the paper, including the one without a gain.

**3. Generality.** You are right that two schemes do not establish generality, so we tested a fuzzy and highly recursive one, as you suggest: RST discourse parsing (GCDT, five test documents, gold EDUs). The framework was reused unchanged, with a top-down procedure written for RST. Reflection on 25 gold subtrees improves Span / Nuclearity / Relation F1 on unseen documents from 63.7 / 32.8 / 23.1 to 65.0 / 36.6 / 27.6, for $0.10. Here, however, GPT-6.1-sol reading the whole guideline is much stronger (84.1 / 68.1 / 59.5). We will therefore limit the claim and report RST in the Limitations: the framework carries over and reflection keeps helping, but decisions that need the whole document decompose less well than the sentence-level decisions of UMR and PARSEME.

**4. Scorer.** juːmæʧ is the official metric of the UMR shared task (we will say so at first mention); Smatch is defined for AMR and does not cover UMR's alignment and document-level layers. Published UMR systems are therefore comparable only under juːmæʧ, and we keep it as the main metric. As a reference we add AnCast++ throughout (Table G). It does not read the node-to-token alignment, which our rule nodes write in code, and it ranks large models higher; in Chinese reflection improves our procedure under both metrics (29.8 → 35.0 on AnCast++).

**5. Prompt-compilation baselines.** We ran DSPy GEPA with five annotator models on the same 50 sentences (General Response). On UMR it helps every model, but it depends on the size of the model: with Haiku, gpt-6.1-terra and gpt-6-luna it stays 10–26 points below the procedure in Chinese and is level at best in English; with Sonnet and GPT-6.1-sol it reaches 34.3–37.6 in Chinese (below the procedure) and 37.5–39.5 in English (above it). On PARSEME it overfits the 50 sentences (training F 84–97, sample test 51–76) and lowers Sonnet and Haiku in English; by our full-file estimates only GEPA-tuned gpt-6.1-terra in Chinese ends above our procedures. It is also several times more expensive: $53.5 to optimise against about $12, and $12.8 against $1.19 for each pass over the Chinese test set, because every call carries the whole guideline and a 17–22k-character instruction. We will add these baselines and the cost comparison to the paper.

---

# Response to Reviewer 9J4c

Thank you for the detailed review. Each weakness led to a new experiment; shared results are in the General Response (Table G).

**1. Baselines with the same gold data.** As you asked, we gave the baseline the ability to learn from the same 50 sentences, with DSPy GEPA and as few-shot examples, on five annotator models, and we report juːmæʧ and AnCast++ (Table G). This goes beyond the contribution we claimed (outperforming simply-prompted larger models): on UMR, by the official metric, the procedure is also above every small and medium model after tuning, by 10–26 points in Chinese and with no significant difference at worst in English, and above GEPA-tuned large models in Chinese. The two largest models with few-shot are ahead (1.5–4.9 points in Chinese, 5.5–6.0 in English), at up to 15 times the cost per pass. On PARSEME (General Response; sample scores and full-file estimates) tuned gpt-6.1-terra is above the procedures in Chinese and few-shot Haiku in English; the other tuned baselines are level with or below them. We will rewrite the claim in exactly these terms. The SOTA comparison is now under identical settings: whole documents, released gold, official scorer (36.4 / 27.3 for the best shared-task system against 40.7 / 34.4).

**2. Statistical evidence.** *Larger test sets*: UMR on whole shared-task test documents (236 zh / 95 en sentences, see the General Response); PARSEME on the full official test files (3,462 zh / 3,965 en sentences), where Jev 1.13 goes from 38.1 to 41.8 (zh) and from 31.2 to 43.3 (en) over ten rounds. *Repeated runs*: every seed and final version three times without the answer cache; spread ≤ 0.2 F (UMR zh), ≤ 0.7 (UMR en), ≤ 0.9 (PARSEME). *Significance*: paired bootstrap over test sentences; the marks in Table G show which systems differ from ours at 95%. Our reflection gain is significant in both languages (zh +6.5, interval 5.1–7.8; en +2.9, 1.2–4.7). *Another training sample*: a disjoint set of 50 sentences gives +3.6 instead of +6.6 in Chinese; we will report the range.

**3. Sources of improvement.** We separated the three effects with one model throughout (Haiku 5.5, UMR, juːmæʧ; measured on the submission's test sample of five-sentence chunks, so not comparable with Table G):

| Condition | zh | en |
|---|---|---|
| Whole guideline, one call | 8.3 | 15.8 |
| The seed's instructions in one prompt | 10.4 | 26.2 |
| The same instructions run as a procedure | 20.9 | 28.8 |
| After reflection | 33.2 | 32.6 |

Condensing the guideline adds +2 / +10, running it as a procedure +10 / +3, reflection +12 / +4. Engineering effort is isolated by two seeds, the submitted one and one audited against the guideline afterwards: the audited seed starts 2 points higher and both end level after reflection (37.0 vs 36.6, zh). We also traced what reflection changes: it rewrites option descriptions and thresholds (3 of 332 options added), and the gain comes from labels and conventions (entity types, aspect, spurious coreference 707 → 74 relations against 68 in gold), not from a different decomposition.

**4. Cost and adaptation to a new scheme.** *Model cost*: one reflection run costs $1.4 in decision calls plus about $11 for the Sonnet 5.5 reflector; GEPA with Sonnet costs $53.5. Annotation costs are in the General Response. *Human cost*: a few hours per scheme (G2). *What is task-specific*: the instruction files, the rule nodes and the list of units to compare; execution, traces and the reflection loop are shared. *A new scheme*: we applied the framework to RST discourse parsing (GCDT). Only the instruction files and rule nodes were written anew; execution, traces and the reflection loop were reused unchanged. Reflection again improves the scores on unseen documents, but the procedure stays below a large model there; the numbers and the limit we draw from them are in our response to Reviewer 6SVz (point 3).

**5. Table 3 labels.** Thank you, the labels are wrong: the Sonnet rows are V2 (UMR, on 5 of the 20 chunks) and V3 (PARSEME), and the GPT-6-luna UMR row is V2 on the same 5 chunks. We will relabel them, mark the subset, and no longer bold the English UMR 42.5.

**6. "First work".** Thank you for the pointer; we will cite Chun and Xue (2024) and qualify the claim. Their work is a pipeline that bridges AMR and UMR through rule-based conversion. Ours decomposes the annotation task itself along the guideline's own decisions, which is a different kind of step, and revises those steps from a few annotations without training.

**7. Typos.** All corrected, thank you. In the Limitations the numbers are the ranges 95–100 and 57–59 (the symbol was lost in typesetting).

---

# Response to Reviewer y4Vj

Thank you for checking the claims so closely; your points make the paper more accurate. Shared results are in the General Response (Table G).

**1. English PARSEME and the abstract.** You are right, and we will correct the abstract: on the submission's sample the English PARSEME baseline is better (75.6 vs 58.2). Part of the gap comes from the balanced sample you criticise in your third point: reweighted to the full test file, the baseline is estimated at about 42 (±12), level with our measured 43.3 (General Response). Our reading remains that large models are strongest where pretraining is richest, and that the procedure stands better the less that is so: on Chinese PARSEME our fragment procedure is above the same baseline (75.5 vs 50.0 on the sample; 57.8 measured vs an estimated 38 on the full file); on Chinese UMR it is 10–11 points above large models reading the guideline, against 1–4 in English. The abstract will claim an advantage only for Chinese and parity for English.

**2. Tuned and few-shot baselines.** We ran both, with the same 50 sentences, on five annotator models (General Response). On UMR your concern is confirmed for the largest models: GPT-6.1-sol and Sonnet 5.5 with few-shot are above our procedure by 1.5–4.9 points in Chinese and 5.5–6.0 in English on the official metric. Tuned small and medium models are not (10–26 points lower in Chinese, lower or not significantly different in English), and GEPA-tuned large models are below it in Chinese. On PARSEME, by full-file estimates (General Response), tuned gpt-6.1-terra is above our procedures in Chinese and few-shot Haiku in English; the rest are level with or below them. We will state the claim in these terms, together with the cost ($1.19 against $5.2–17.9 per pass over the Chinese test set).

**3. Mismatched data in the SOTA comparison.** This was a real flaw of the submission and we have replaced the comparison. UMR is now evaluated on whole documents of the shared-task test sets (all 15 Chinese documents; the four English ones annotated at all three levels), against the released gold and with the official scorer, and the best shared-task system's released output is scored on the same documents: 36.4 (zh) / 27.3 (en), ours 40.7 / 34.4. A five-sentence chunk loses the document-level relations that cross its boundary; on the same documents our chunk-wise and whole-document scores differ by about one point. PARSEME is now the full official test file (3,462 zh / 3,965 en sentences): 38.1 → 41.8 (zh) and 31.2 → 43.3 (en). These are lower than on our sample because the sample was balanced (half of its sentences contain an expression), while in the full file 18% (zh) and 11% (en) do. The full file becomes the main PARSEME result; the baselines ran on the sample only, so for them we give full-file estimates (General Response) and will measure them for the revision.

**4. Human time.** A few hours per scheme and no gold annotation; the process is described in the General Response (G2).

**5. Rule nodes limit recall.** This is a real limitation, and it propagates: a candidate the code does not propose cannot be recovered later. Rule code is open to reflection, which changed the candidate rules 2–6 times per PARSEME run, but reflection does not rebuild a weak rule node. We now quantify it: the submitted seed's candidate rules proposed 69% (en) / 74% (zh) of the training expressions; a rewrite against the guideline raises this to 88% / 82% and the seed's score on the full English test from 8.4 to 31.2. We will report candidate recall for every version and name this as the main limit of closed mode.

**6. Validation of the judge.** The judge makes no quality judgment that could disagree with a human: it is a deterministic comparison that aligns the prediction with the gold annotation and counts, unit by unit (a concept, an attribute value, a relation, an expression), whether they are equal. The human judgment is the gold annotation itself. Two checks: across 44 test runs per language its total correlates with the official juːmæʧ at r = 0.79 (zh) and 0.74 (en); and reflection does not depend on it: a variant that reads only gold, prediction and decision trace gains as much (34.0 → 40.7 in Chinese). We will describe the judge as a computed metric so that it is not read as an LLM grading the output.

**7. Your questions.**
- *Prompt tuning or few-shot for GPT-6.1-sol?* Yes, both, on UMR; and for four further models on UMR and PARSEME (point 2, General Response).
- *Revise the abstract?* Yes (point 1).
- *Chunks vs. whole documents?* About one point on the same documents; all comparisons are now on whole documents (point 3).
- *Human time?* A few hours per scheme (point 4).
- *Human validation of the judge?* It is computed from the gold annotation, so there is no human rating to compare; we checked it against the official scorer (point 6).

---

# Notes for the authors (not posted)

- Human effort is written as "a few hours" with the process you described (two annotators, a large model drafts, review).
- Table G marks: paired bootstrap over test sentences at the sentence level (document-level relations left out, since a
  relation to another sentence cannot be scored on one sentence). SkillParseUMR `code/boot_systems.py`.
- English "34.4" is the cross-text experiment (fold A trained on english_umr-0001 + 0003, tested on en-0005 + en-0007;
  fold B trained on english_umr-0005, tested on en-0006 + en-0008). With the released 50 sentences the submitted protocol
  gives 32.8 (now in the table's footnote); against that number Haiku + GEPA (33.9) and gpt-6.1-terra few-shot (34.1) are
  about one point higher, not significantly, and GPT-6.1-sol + GEPA becomes significantly higher (it is unmarked now).
- Untuned Sonnet and GPT-6.1-sol in English are 31.0 / 45.4 and 28.3 / 43.6 here (the first baseline runs); a second run
  of the same prompts gave 31.9 / 45.7 and 28.7 / 43.7.
- Arapaho is left out of the responses (authors' decision); the results are in `status.md` and `results/arapaho.md`.
- RST is reported in the response to Reviewer 6SVz (point 3) as a limit and only referred to in the response to
  Reviewer 9J4c. To drop it, replace 6SVz point 3 by the sentence that limits the claim to the two schemes studied.
- GPT-6.1-sol's GEPA instruction is the one optimised with Sonnet; the three small models were optimised themselves.
- Cost: Jev and GPT-6.1-sol (guideline) are amounts charged; Sonnet is the list cost in the call logs. GPT-6.1-sol with
  GEPA or few-shot ran on a subscription (about $5.5 and $7–9, estimated from total tokens) and is not quoted.
- PARSEME table: for the baselines the number after the slash is an estimate (sample halves reweighted to the full file,
  `code/parseme_extrapolate.py`; checked on 12 versions of our procedures per language: mean absolute error 4.1 zh, 5.8 en,
  one English outlier of +18.6). Our rows are the chains measured on both: Jev 1.13 with the audited seed after ten rounds,
  GPT-6-luna fragment after five. With the submitted seed Jev scores 63.4 on the sample and 50.0 on the full file (zh).
  The response promises measured full-file baselines for the revision.
- PARSEME baselines: 100-sentence sample; GEPA budget 80 for Sonnet, Haiku and gpt-6-luna and 36 for gpt-6.1-terra; the
  GPT-6.1-sol GEPA and few-shot runs were stopped (8 to 18 minutes per call). SkillParseUMR `results/parseme_baselines.md`.
- Not in the responses: the cascade (no threshold beats no cascade on the training sentences for the latest versions);
  the procedure reads more tokens in total than a baseline (28.4M against 2.7–3.4M on the Chinese test set).
- Sources: SkillParseUMR `experiment/orchestration-v2/results/` (small_models.md, ancast_full.md, arapaho.md,
  reflection_analysis.md, english_crosstext.md, judge_vs_official.md), `experiment/rst/results.md`, `rebuttal/status.md`.
