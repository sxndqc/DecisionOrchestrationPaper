# Full-data baseline runs (subscriptions; –: not run)

OpenAI models: run outside this repository from `HANDOFF.md` (3 Dec 2026), 170 runs, 11,581 calls, none failed or
empty; `results/full_baselines_codex.md` is the report written by that run. Claude models: `HANDOFF_CLAUDE.md`.
`runs/full/*/score.json` are the scores of every run.
Each cell: mean of three runs (lowest–highest). GPT-6.1-sol's GEPA instruction is the one optimised with Sonnet.
The run also asked each model to repair outputs the scorer rejected; those repaired scores are not used here
(a second model attempt, and another rule for failed documents than in the other tables).

## PARSEME zh, full test file, MWE-based F, 50 sentences per call

| Annotator | guideline | + GEPA | + few-shot | estimate before the run |
|---|---|---|---|---|
| claude-sonnet-5.5 | 12.3 | 47.3 | 48.2 | 17 / 51 / 50 |
| gpt-6.1-sol | 32.5 (31.7–33.3) | 62.1 (62.0–62.1) | 63.5 (63.0–63.9) | 38 / – / – |
| claude-haiku-5.5 | 12.3 | 48.8 | 28.4 | 19 / 52 / 33 |
| gpt-6.1-terra | 34.2 (33.6–35.0) | 64.6 (64.1–65.2) | 62.9 (62.4–63.3) | 38 / 67 / 64 |
| gpt-6-luna | 8.8 (7.8–10.5) | 50.1 (49.6–50.8) | 27.3 (25.9–28.4) | 11 / 53 / 28 |

## PARSEME zh, full test file, unseen-MWE F, 50 sentences per call

| Annotator | guideline | + GEPA | + few-shot |
|---|---|---|---|
| claude-sonnet-5.5 | 16.9 | 42.9 | 41.1 |
| gpt-6.1-sol | 31.7 (31.2–32.0) | 51.6 (51.1–52.0) | 53.1 (52.5–53.8) |
| claude-haiku-5.5 | 15.0 | 45.4 | 23.5 |
| gpt-6.1-terra | 34.7 (34.3–34.9) | 59.1 (58.4–59.5) | 54.0 (53.9–54.1) |
| gpt-6-luna | 9.9 (8.8–11.0) | 42.6 (40.4–44.9) | 23.3 (22.2–24.6) |

## PARSEME zh, full test file, MWE-based F, 200 sentences per call

| Annotator | guideline | + GEPA | + few-shot | estimate before the run |
|---|---|---|---|---|
| claude-sonnet-5.5 | 9.0 (7.8–10.1) | 43.0 (42.4–43.6) | 42.6 (40.5–45.0) | 17 / 51 / 50 |
| claude-haiku-5.5 | 10.4 (9.0–12.4) | 47.3 (46.1–48.5) | 26.8 (23.9–28.6) | 19 / 52 / 33 |

## PARSEME zh, full test file, unseen-MWE F, 200 sentences per call

| Annotator | guideline | + GEPA | + few-shot |
|---|---|---|---|
| claude-sonnet-5.5 | 12.5 (9.6–14.2) | 40.8 (39.7–42.0) | 39.2 (36.0–41.0) |
| claude-haiku-5.5 | 15.0 (12.7–18.9) | 44.1 (42.2–46.0) | 25.9 (24.1–27.1) |

Ours on the same file (zh): Jev 1.13 closed 41.8, GPT-6-luna fragment 57.8.

## PARSEME en, full test file, MWE-based F, 50 sentences per call

| Annotator | guideline | + GEPA | + few-shot | estimate before the run |
|---|---|---|---|---|
| claude-sonnet-5.5 | 48.4 | 49.9 | 48.6 | 39 / 34 / 31 |
| gpt-6.1-sol | 49.6 (49.6–49.8) | 53.8 (53.6–54.1) | 51.3 (50.9–51.9) | 42 / – / – |
| claude-haiku-5.5 | 49.4 | 51.5 | 48.6 | 41 / 36 / 60 |
| gpt-6.1-terra | 50.1 (49.9–50.3) | 49.8 (49.0–50.5) | 50.9 (50.8–51.0) | 41 / 40 / 39 |
| gpt-6-luna | 35.3 (34.2–36.2) | 39.6 (38.6–40.2) | 38.6 (38.0–39.5) | 26 / 35 / 29 |

## PARSEME en, full test file, unseen-MWE F, 50 sentences per call

| Annotator | guideline | + GEPA | + few-shot |
|---|---|---|---|
| claude-sonnet-5.5 | 41.9 | 41.4 | 42.3 |
| gpt-6.1-sol | 43.4 (43.1–43.5) | 47.8 (47.4–48.0) | 45.0 (44.4–45.3) |
| claude-haiku-5.5 | 41.2 | 43.0 | 40.4 |
| gpt-6.1-terra | 43.9 (43.7–44.1) | 43.5 (42.6–44.4) | 44.2 (44.1–44.4) |
| gpt-6-luna | 28.5 (27.1–29.5) | 31.2 (30.1–32.0) | 31.6 (31.4–31.9) |

## PARSEME en, full test file, MWE-based F, 200 sentences per call

| Annotator | guideline | + GEPA | + few-shot | estimate before the run |
|---|---|---|---|---|
| claude-sonnet-5.5 | 45.8 (43.8–48.1) | 49.7 (49.2–50.4) | 49.6 (48.4–50.7) | 39 / 34 / 31 |
| claude-haiku-5.5 | 49.3 (48.4–50.5) | 49.3 (48.2–50.8) | 49.3 (48.0–51.2) | 41 / 36 / 60 |

## PARSEME en, full test file, unseen-MWE F, 200 sentences per call

| Annotator | guideline | + GEPA | + few-shot |
|---|---|---|---|
| claude-sonnet-5.5 | 40.9 (39.2–43.7) | 41.3 (40.8–41.9) | 43.5 (42.1–45.4) |
| claude-haiku-5.5 | 42.0 (40.9–43.7) | 41.6 (40.1–43.4) | 41.4 (39.6–43.9) |

Ours on the same file (en): Jev 1.13 closed 43.3, GPT-6-luna fragment 43.2.

## PARSEME: does the number of sentences per call matter?

Mean of the runs. Full file with 200, 50 and 20 per call; 100-sentence sample with 5, 50 and 100 per call.

| lang | Annotator | condition | full, 200 | full, 50 | full, 20 | sample, 5 | sample, 50 | sample, 100 |
|---|---|---|---|---|---|---|---|---|
| zh | claude-sonnet-5.5 | guideline | 9.0 | 12.3 | – | 22.5 | 14.9 | 15.2 |
| zh | claude-sonnet-5.5 | gepa | 43.0 | 47.3 | – | 64.1 | 62.5 | 61.1 |
| zh | claude-sonnet-5.5 | fewshot | 42.6 | 48.2 | – | 56.5 | 61.1 | 47.8 |
| zh | gpt-6.1-sol | guideline | – | 32.5 | 33.7 | 46.5 | 39.1 | – |
| zh | gpt-6.1-sol | gepa | – | 62.1 | 62.1 | 73.3 | – | – |
| zh | gpt-6.1-sol | fewshot | – | 63.5 | 63.2 | 80.0 | 80.0 | – |
| zh | claude-haiku-5.5 | guideline | 10.4 | 12.3 | – | 12.7 | 11.0 | 17.9 |
| zh | claude-haiku-5.5 | gepa | 47.3 | 48.8 | – | 51.2 | 54.8 | 42.5 |
| zh | claude-haiku-5.5 | fewshot | 26.8 | 28.4 | – | 37.6 | 30.8 | 43.4 |
| zh | gpt-6.1-terra | guideline | – | 34.2 | – | 45.6 | 50.5 | – |
| zh | gpt-6.1-terra | gepa | – | 64.6 | – | – | – | – |
| zh | gpt-6.1-terra | fewshot | – | 62.9 | – | 73.7 | 77.2 | – |
| zh | gpt-6-luna | guideline | – | 8.8 | 10.3 | 15.6 | 18.4 | – |
| zh | gpt-6-luna | gepa | – | 50.1 | 50.3 | – | – | – |
| zh | gpt-6-luna | fewshot | – | 27.3 | 30.0 | 32.3 | 31.2 | – |
| en | claude-sonnet-5.5 | guideline | 45.8 | 48.4 | – | 54.2 | 48.6 | 60.6 |
| en | claude-sonnet-5.5 | gepa | 49.7 | 49.9 | – | 61.1 | 58.3 | 53.2 |
| en | claude-sonnet-5.5 | fewshot | 49.6 | 48.6 | – | 55.3 | 58.2 | 56.9 |
| en | gpt-6.1-sol | guideline | – | 49.6 | 49.5 | 76.1 | 74.8 | – |
| en | gpt-6.1-sol | gepa | – | 53.8 | 53.7 | 73.4 | – | – |
| en | gpt-6.1-sol | fewshot | – | 51.3 | 51.2 | 76.1 | 76.3 | – |
| en | claude-haiku-5.5 | guideline | 49.3 | 49.4 | – | 62.1 | 54.5 | 61.4 |
| en | claude-haiku-5.5 | gepa | 49.3 | 51.5 | – | 61.0 | 64.6 | 57.7 |
| en | claude-haiku-5.5 | fewshot | 49.3 | 48.6 | – | 58.8 | 57.7 | 50.0 |
| en | gpt-6.1-terra | guideline | – | 50.1 | – | 67.2 | 69.2 | – |
| en | gpt-6.1-terra | gepa | – | 49.8 | – | – | – | – |
| en | gpt-6.1-terra | fewshot | – | 50.9 | – | 68.2 | 71.9 | – |
| en | gpt-6-luna | guideline | – | 35.3 | 33.6 | 34.3 | 45.7 | – |
| en | gpt-6-luna | gepa | – | 39.6 | 40.5 | – | – | – |
| en | gpt-6-luna | fewshot | – | 38.6 | 39.5 | 53.6 | 48.6 | – |

## UMR zh, whole test documents: juːmæʧ / AnCast++, three runs

| Annotator | guideline | + GEPA | + few-shot | single run reported before (juːmæʧ) |
|---|---|---|---|---|
| claude-sonnet-5.5 | 23.6 (23.3–23.9) / 32.9 (32.4–33.7) | 35.8 (35.6–36.0) / 42.1 (41.7–42.5) | 45.4 (45.2–45.7) / 42.3 (42.0–42.5) | 24.0 / 37.6 / 45.6 |
| gpt-6.1-sol | 22.2 (21.0–23.1) / 30.3 (29.2–31.3) | 36.0 (35.8–36.2) / 44.0 (43.7–44.2) | 42.8 (42.7–43.0) / 40.7 (40.4–41.0) | 22.6 / 34.3 / 42.2 |
| claude-haiku-5.5 | 12.1 (9.8–14.1) / 16.6 (14.5–17.9) | 25.6 (24.7–26.4) / 29.3 (26.4–32.5) | 26.5 (23.6–28.5) / 32.1 (29.7–33.9) | 10.7 / 30.4 / 26.6 |
| gpt-6.1-terra | 13.1 (11.6–14.2) / 28.6 (24.8–31.5) | 26.8 (26.3–27.2) / 44.1 (43.8–44.5) | 33.3 (32.5–34.2) / 41.6 (40.4–42.4) | 14.2 / 26.9 / 30.9 |
| gpt-6-luna | 5.5 (5.4–5.6) / 15.4 (14.3–16.4) | 16.6 (15.8–17.1) / 31.1 (30.0–32.2) | 21.4 (21.2–21.6) / 32.5 (32.2–33.0) | 5.1 / 14.8 / 22.6 |

## UMR en, whole test documents: juːmæʧ / AnCast++, three runs

| Annotator | guideline | + GEPA | + few-shot | single run reported before (juːmæʧ) |
|---|---|---|---|---|
| claude-sonnet-5.5 | 30.1 (29.4–30.9) / 45.3 (44.7–46.0) | 39.8 (39.6–40.0) / 52.1 (51.6–52.4) | 42.1 (41.4–43.0) / 53.7 (53.3–54.3) | 31.0 / 39.5 / 39.9 |
| gpt-6.1-sol | 28.4 (28.2–28.7) / 43.9 (43.8–44.0) | 39.7 (38.9–40.8) / 53.3 (51.4–55.3) | 39.8 (38.1–41.1) / 56.0 (55.0–56.9) | 28.3 / 37.5 / 40.4 |
| claude-haiku-5.5 | 24.0 (20.1–26.2) / 39.9 (38.8–41.8) | 30.3 (26.2–35.4) / 48.9 (47.6–51.0) | 21.9 (21.3–22.8) / 28.8 (21.8–37.6) | 27.6 / 33.9 / 24.8 |
| gpt-6.1-terra | 21.9 (20.8–22.6) / 43.0 (41.7–44.3) | 30.1 (28.9–30.9) / 53.3 (52.5–54.3) | 32.1 (31.0–33.4) / 53.3 (52.9–53.6) | 19.0 / 29.7 / 34.1 |
| gpt-6-luna | 12.4 (12.3–12.6) / 38.7 (37.5–39.8) | 12.7 (4.2–19.4) / 39.6 (25.9–48.0) | 16.6 (14.5–19.9) / 44.5 (44.1–44.9) | 11.8 / 11.0 / 11.1 |

AnCast++ leaves out en-0006 for every system (the scorer cannot read it), as in `results/ancast_full.md`.
