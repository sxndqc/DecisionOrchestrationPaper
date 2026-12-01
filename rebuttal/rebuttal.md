# Author response — Submission 12193

Limit: 5,000 characters per response (counted by `python3 rebuttal/count.py`). Every number is measured; the only
open item is the authoring time, marked `[N]` (three places). Notes for the authors are at the end and are not posted.

---

# Response to Reviewer 6SVz

Thank you. We ran every experiment you asked for. UMR is now on the complete shared-task test set (whole documents, released gold): juːmæʧ / AnCast++.

| System (gold used) | Chinese | English |
|---|---|---|
| Best shared-task system | 36.4 / 30.9 | 27.3 / 33.2 |
| GPT-6.1-sol, whole guideline (none) | 22.6 / 30.8 | 28.3 / 43.6 |
| Sonnet 5.5, whole guideline (none) | 24.0 / 32.9 | 31.0 / 45.4 |
| Sonnet 5.5 + DSPy GEPA (50 sent.) | 37.6 / 42.4 | 39.5 / 50.9 |
| Sonnet 5.5 + 50 sent. as few-shot | 45.6 / 42.5 | 39.9 / 52.3 |
| Ours, Jev 1.13, seed (none) | 34.5 / 30.8 | 32.6 / 30.3 |
| Ours, as submitted, 10 rounds (50) | 36.6 / 32.4 | 32.8 / 30.3 |
| Ours, revised reflection (50) | 40.7 / 35.0 | 34.4† / 28.2† |

**1. Seed quality vs. the method; imperfect seeds; effort.**
- *Authoring vs. method* (Haiku 5.5, zh / en): the seed's instruction texts in one prompt 10.4 / 26.2; the same texts run as a procedure 20.9 / 28.8; after reflection 33.2 / 32.6. Good authoring alone does not give the result.
- *Imperfect seed.* After submission we audited the seeds and found real defects (a crude lemmatizer, shortened option lists). Reflection from the defective and from the audited seed (zh): 32.7 vs 34.5 before, 37.0 vs 36.6 after: the gap is recovered. In English two thirds are recovered (31.5 vs 32.8); the rest is missing rule-node tooling, which reflection does not rebuild. We will state this limit.
- *Effort*: about [N] person-hours per scheme: an LLM splits the guideline into one instruction file per decision, an author checks them and writes the rule nodes. No gold is used.
- Closed and fragment mode share the decomposition by design; we will present them as two ways of taking the same decisions, not as a comparison of decompositions.

**2. Model dependence; transfer to a new model and new data.**
- *New model*: Jev's reflected procedure answered by Microsoft-Decision-1 with no further reflection scores 34.9 / 32.4 (juːmæʧ), against 35.2 / 32.2 for the procedure reflected with that model.
- *New data*: the gains hold on the complete test sets and over three uncached repetitions (spread ≤ 0.2 zh, ≤ 0.7 en). A second, disjoint sample of 50 training sentences gives +3.6 instead of +6.6 (zh): the size of the gain depends on the sample, its direction does not.
- The unstable runs are fragment-mode runs, where edits were accepted unmeasured; all 12 closed-mode runs improve.
- *English* (†): of 580 released English documents 15 are fully annotated; those whose text is not in the test set are one dialogue and two news documents that align `name` nodes to tokens (49 of 49), while the test documents do not (20 of 124). The decision traces let us find this. Trained on documents that follow the test convention (always another text than the one tested), reflection gives 31.9 → 34.4; on the released ones it gives no gain.

**3. Generality.** We ran the unchanged framework on RST discourse parsing (GCDT, five test documents, gold EDUs). Reflection on 25 gold subtrees improves Span / Nuclearity / Relation F1 on unseen documents from 63.7 / 32.8 / 23.1 to 65.0 / 36.6 / 27.6, for $0.10. But GPT-6.1-sol with the whole guideline reaches 84.1 / 68.1 / 59.5, at the level of the second annotator. So the framework carries over to a recursive scheme and reflection still helps, but decisions that need the whole document do not decompose well. We will limit the generality claim accordingly and report RST in Limitations.

**4. Standard scorer.** juːmæʧ is the official scorer of the UMR shared task (we will say so at first mention); the table adds AnCast++. Reflection improves our procedures under both. The ranking against large models differs: under AnCast++ they are ahead. We found the reason. juːmæʧ pairs nodes through the node-to-token alignment, AnCast++ ignores alignment. Our rule nodes write the alignment in code (alignment precision 75–78% vs 69–71% for the large models, zh); on paired nodes all systems are level (triple F 57–59, zh). Our advantage is anchoring graphs to tokens, which an annotation tool needs. We will report both scorers.

**5. Prompt-compilation baselines.** Done, with DSPy GEPA and with the same 50 sentences as few-shot examples. Both change our claim and we will rewrite it: a large model given the same gold is better than our procedures (table). What remains: (i) with no gold, a decision-model procedure is above large models reading the whole guideline and close to (zh) or above (en) the best shared-task system on the official scorer; (ii) it annotates the Chinese test set for $0.7–1.2, against $5 (GPT-6.1-sol) to $12–18 (Sonnet 5.5, list price); (iii) every decision is logged and revisable. GEPA's instruction grows to 17–35k characters and memorises: on a text it was optimised on it scores 54.7 juːmæʧ, on unseen text 39.1; our reflected procedure 35.7 vs 34.4.

---

# Response to Reviewer 9J4c

Thank you. We ran the baselines and statistics you asked for; they change one claim, which we now state precisely.

**W1. Same gold for the baseline; SOTA under the same settings.** Complete shared-task test set, whole documents, released gold, official scorer for every system (juːmæʧ; 236 zh / 95 en sentences):

| System (gold used) | Chinese | English |
|---|---|---|
| Best shared-task system, released output | 36.4 | 27.3 |
| GPT-6.1-sol, whole guideline (none) | 22.6 | 28.3 |
| Sonnet 5.5, whole guideline (none) | 24.0 | 31.0 |
| Sonnet 5.5 + DSPy GEPA (50 sent.) | 37.6 | 39.5 |
| GPT-6.1-sol + 50 sent. as few-shot | 42.2 | 40.4 |
| Sonnet 5.5 + 50 sent. as few-shot | 45.6 | 39.9 |
| Ours, Jev 1.13, seed (none) | 34.5 | 32.6 |
| Ours, as submitted, 10 rounds (50) | 36.6 | 32.8 |
| Ours, revised reflection (50) | 40.7 | 34.4 |

With equal gold, large models are better than our decision-model procedures; with no gold, the procedure is 10–12 points above them in Chinese and 2–4 in English, close to (zh) or above (en) the best shared-task system. We will rewrite the claim accordingly: the contribution is the no-gold level, the cost (Chinese test set: $0.7–1.2 for ours, $5 for GPT-6.1-sol, $12–18 for Sonnet 5.5 at list price) and decisions that are logged and revisable; not higher accuracy than a large model given the same gold. Under AnCast++, which ignores node-to-token alignment, large models are further ahead (our response to Reviewer 6SVz gives both scorers and the reason). "Revised reflection": the reflector also reads counts of the node and relation types we over- or under-produce (five rounds of ten sentences). The English 34.4 uses training documents annotated like the test documents; on the released ones reflection gives no English gain (32.8).

**W2. Statistics.**
- *Complete test sets*: UMR as above; PARSEME 3,462 zh / 3,965 en sentences (the full official test file). PARSEME, Jev 1.13, seed → ten rounds: 38.1 → 41.8 (zh), 31.2 → 43.3 (en).
- *Repeated runs*: every V0 and V10 test of the closed procedures three times without the answer cache. Spread ≤ 0.2 F (UMR zh), ≤ 0.7 (UMR en), ≤ 0.9 (PARSEME).
- *Confidence intervals* (paired bootstrap, 10,000 resamples) on the submission's samples: 12 of 16 runs have a gain whose 95% interval is above zero; for the other 4 we claim no gain.
- *Another training sample*: a disjoint set of 50 sentences gives +3.6 instead of +6.6 (zh). We will report this range rather than one number.
- The Chinese UMR and all PARSEME gains are far outside this spread; the English UMR gain on the released training data is not, and we will say so.

**W3. Sources of improvement.** One model throughout (Haiku 5.5), UMR zh / en:

| Condition | zh | en |
|---|---|---|
| Whole guideline, one call | 8.3 | 15.8 |
| Seed's instruction texts in one prompt | 10.4 | 26.2 |
| The same texts run as a procedure (V0) | 20.9 | 28.8 |
| After reflection (V10) | 33.2 | 32.6 |

Condensing the guideline adds +2 / +10, running it as a procedure +10 / +3, reflection +12 / +4. Engineering effort is isolated by two seeds: the submitted one and one audited against the guideline afterwards (real defects fixed). The audited seed starts 2–3 points higher; after reflection both end level in Chinese (37.0 vs 36.6). For PARSEME in fragment mode this decomposition does not hold, and we will say so.

**W4. Cost and adaptation to a new scheme.**
- *Model cost*: one reflection run costs $1.4 in decision-model calls plus about $11 of Sonnet 5.5 at list price; GEPA on the single-call annotator needs about $83. Annotation costs are in W1.
- *Human cost*: about [N] person-hours per scheme (an LLM splits the guideline into one file per decision; an author checks them and writes the rule nodes).
- *Task-specific*: instruction files, rule nodes, the list of units to compare. *Shared*: execution, traces, the reflection loop.
- *A new scheme*: we applied the unchanged framework to RST discourse parsing (GCDT). Reflection improved all three metrics on unseen documents (Relation F1 23.1 → 27.6), but a large model with the whole guideline is far better there (59.5). We will report this as a limit: decisions that need the whole document do not decompose well.

**C1.** The labels are wrong, thank you: the Sonnet rows are V2 (UMR, on 5 of the 20 chunks) and V3 (PARSEME), the GPT-6-luna UMR row is V2 on the same 5 chunks. We relabel them, mark the subset, and no longer bold the English UMR 42.5.

**C2.** We will cite Chun and Xue (2024) there and narrow the claim: they chain trained parsers and converters; our steps are the guideline's own decisions, revised from a few annotations without training.

**C3.** Corrected, thank you. In the Limitations the numbers are the ranges 95–100 and 57–59 (the symbol was lost in typesetting).

We will release the seed procedures, every reflected version, the decision traces and the evaluation code.

---

# Response to Reviewer y4Vj

Thank you for checking the claims closely. Each of your five questions is answered with a new experiment, and two of them change what we claim.

**1. The abstract.** You are right; we will correct it. The abstract will say only what the complete test sets support: (i) with no gold, a procedure answered by a decision model scores above large models reading the whole guideline and close to (zh) or above (en) the best shared-task UMR system, on the official scorer; (ii) reflection on 50 gold sentences adds 2–7 points in Chinese; (iii) a large model given the same 50 sentences is better (next point), at 4–25 times the cost; (iv) on English PARSEME the large model remains better.

**2. Prompt tuning and few-shot for the baseline.** We ran both, with the same 50 gold sentences, on the complete UMR test set (whole documents, official juːmæʧ):

| System (gold used) | Chinese | English |
|---|---|---|
| GPT-6.1-sol, whole guideline (none) | 22.6 | 28.3 |
| GPT-6.1-sol + GEPA-optimised prompt (50) | 34.3 | 37.6 |
| GPT-6.1-sol + 50 sent. as few-shot | 42.2 | 40.4 |
| Sonnet 5.5, whole guideline (none) | 24.0 | 31.0 |
| Sonnet 5.5 + DSPy GEPA (50) | 37.6 | 39.5 |
| Sonnet 5.5 + 50 sent. as few-shot | 45.6 | 39.9 |
| Ours, Jev 1.13, seed (none) | 34.5 | 32.6 |
| Ours, as submitted, 10 rounds (50) | 36.6 | 32.8 |
| Ours, revised reflection (50) | 40.7 | 34.4 |

Your concern is confirmed: a tuned or few-shot large model is above our procedures. "Structure beats a larger model" holds only when neither uses gold (34.5 vs 22.6–24.0 in Chinese). We restate the contribution as (a) that no-gold level, (b) cost: the Chinese test set costs $0.7–1.2 with a decision model, $5 with GPT-6.1-sol, $12–18 with Sonnet 5.5 (list price), and (c) decisions that are logged and locally revisable. "Revised reflection": the reflector also reads counts of the node and relation types we over- or under-produce. The English 34.4 uses training documents annotated like the test documents; on the released ones reflection gives no English gain. Under AnCast++, which ignores alignment, large models are further ahead (see our response to Reviewer 6SVz).

**3. Chunks vs. whole documents.** It made the scores incomparable, so we replaced the comparison. A five-sentence chunk loses the document-level relations that cross its boundary. Now both sides are whole documents scored against the released gold with the official scorer: best shared-task system 36.4 (zh) / 27.3 (en); ours 36.6–40.7 / 32.8–34.4. On the same documents our chunk-wise and whole-document scores differ by about one point. PARSEME is now the full test file (3,462 / 3,965 sentences): Jev 1.13, 38.1 → 41.8 (zh) and 31.2 → 43.3 (en). These are lower than on our sample because the sample was balanced (50 sentences with an expression, 50 without), while in the full file only 18% (zh) and 11% (en) of sentences contain one. The full file becomes the main PARSEME number.

**4. Human time.** About [N] person-hours per scheme. An LLM splits the guideline into one instruction file per decision; an author checks each file against the guideline and writes the rule nodes (format, inventories, candidate extraction). No example and no gold is used.

**5. Rule nodes limit recall.** True, and we now quantify it. Reflection may edit rule-node code and changed the candidate rules 2–6 times per PARSEME run, but it does not rebuild a weak rule node. The submitted seed's candidate rules proposed 69% (en) / 74% (zh) of the training expressions; a rewrite by hand against the guideline raises this to 88% / 82% and the seed's score on the full English test from 8.4 to 31.2. We will report candidate recall for every version and name this as the main limit of closed mode.

**6. Validation of the judge.** The judge makes no quality judgment that could disagree with a human: it aligns the prediction with the gold annotation and counts, unit by unit (a concept, an attribute value, a relation, an expression), whether they are equal. The human judgment is the gold itself. Two checks: (a) across 44 test runs per language, the judge's total correlates with the official juːmæʧ at r = 0.79 (zh) and 0.74 (en); (b) reflection does not depend on it: the revised reflection reads only the gold, the prediction and the decision trace, without the judge, and gains more (34.0 → 40.7 in Chinese). We will describe the judge as a deterministic comparison so that it is not read as an LLM grading the output.

With these changes every claim rests on complete test sets, repeated runs and tuned baselines. We will release the seed procedures, every reflected version, the decision traces and the evaluation code.

---

# Notes for the authors (not posted)

- `[N]` person-hours for writing a seed: three places (6SVz point 1, 9J4c W4, y4Vj point 4). Only you know this number.
- English "34.4" is the cross-text experiment (fold A trained on english_umr-0001 + 0003 and tested on en-0005 + en-0007;
  fold B trained on english_umr-0005 and tested on en-0006 + en-0008). On the released training documents the revised
  reflection gives 28.8 (name-node alignment conflict) and the submitted protocol 32.8. AnCast for the cross-text row
  (28.2) is the mean of the three readable documents, as for the other rows; it is below the seed's 30.1–30.3.
- Few-shot baselines (same 50 gold sentences appended to the baseline prompt as examples), full test set:
  Sonnet 5.5 zh 45.6 / 42.5, en 39.9 / 52.3 (one multi-span alignment line per document, "7-7,9-9", is cut to its first span so that AnCast reads the file); GPT-6.1-sol zh 42.2 / 42.0, en 40.4 / 56.1.
- Not in the response: the cascade (no threshold beats no cascade on the training sentences for the latest versions).
- Sources: SkillParseUMR `experiment/orchestration-v2/results/` (ancast_full.md, inventory.md, english_transfer.md,
  english_crosstext.md, cascade_latest.md, judge_vs_official.md), `experiment/rst/results.md`, and `rebuttal/status.md`.
