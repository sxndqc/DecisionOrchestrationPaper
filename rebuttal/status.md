# 夜间工作状态（2026-11-28）

代码和结果在 SkillParseUMR 的 `claude/modest-cannon-mxazs5` 分支，`experiment/orchestration-v2/`（RST 在 `experiment/rst/`）。
结果表：`results/protocol2.md`、`results/umr_full.md`、`results/gepa.md`（GEPA 跑完后）、`experiment/rst/results.md`。
审计说明：`audit/a_sentence.md`、`audit/b_document.md`、`audit/c_parseme.md`。

## 按你的 10 条逐项

| # | 要求 | 状态 |
|---|---|---|
| 0 | 审计 orchestration 步骤 | 完成，修进新种子 `seeds2/`（旧种子 `seeds/` 保留，论文数字可复现） |
| 1 | 跳过 en-0000 | 完成 |
| 2 | baseline 整篇一次调用 | GPT-6.1-sol：英文完成；中文 15 篇答了 14 篇，最长的 zh-0026 因 OpenAI 余额用完没跑 |
| 3 | DSPy GEPA 优化 baseline 单 prompt | 四个设置都完成（任务模型是 Sonnet，走订阅）；迁到 gpt-6.2-sol 的测试因 OpenAI 余额中断 |
| 4 | Claude 全走订阅 | 完成（`src/openrouter.py` 按模型名路由；反思器的 OpenRouter 后备也改成等订阅） |
| 5 | OpenAI 全走 OpenAI key | 完成；OpenAI Decisions 也走直连。**key 余额已用完** |
| 6 | 每轮只反思一次、测试全量、重复测试 | 完成第一遍和 Jev / Microsoft 的两遍重复；luna 和 OpenAI Decisions 的重复只做了中文一遍（余额） |
| 7 | 反思允许改代码 | 本来就允许；这次把 reentrancy / antecedent 的代码也放开了 |
| 8 | 级联和 fragment 不用 OpenRouter | 完成：fragment 和级联用 gpt-6-luna 直连（账号里没有 "6.2-luna"）；Haiku fragment 走订阅，在跑 |
| 9 | 只用中英文 clean 测试集 | 完成：中文 15 篇 236 句，英文 4 篇 95 句，整篇解析、整篇打分，gold 用 release 的官方 test gold |
| 10 | RST | 完成（GCDT 测试 5 篇），结果对我们不利，见下 |

两处是我的理解，可纠正：
- "不需要 10 轮"：按每轮一次反思器调用、先跑 5 轮（25 句 gold）执行。closed 链很便宜，我又续到了 10 轮，V5 和 V10 都有。
- 审计是在 50 句训练句上诊断的（没看测试集），所以新种子在训练句上的 V0 不再是"盲"的；测试集数字不受影响。

## 0. 审计修了什么

只列结构性的（详见 audit/）。修复依据是 guideline 或通用语言工具，没有加从 gold 学来的词表。

UMR closed（Jev，50 句训练句，未经反思）：中文 31.3 → 35.1，英文 33.4 → 37.1。
- 英文词形还原：原来只做后缀剥离，谓词概念保留了变形（said、used；riding → rid）。换成 simplemma + PropBank 查找，英文事件概念正确率 0.54 → 0.73。
- 抽象谓词被选得太多：29 次里 24 次其实有 PropBank 能查到的动词中心词。
- 同一核心论元的第二段词被丢掉、改挂成 :mod（中文 45 处、英文 32 处）。
- 读不成日期/数量的片段一律当成名字（"41 days" 成了 name）。
- 中文数词和量词在一个 token 里（一个、16位）拆不开。
- 名词短语没有"名字作中心词"这个选项；名字被逐词切碎。
- discourse 的选项表比 registry 少；sent_type 的描述说条件句不算 discourse，discourse 却提供 have-condition-91。
- 文档级：时序关系的父节点是规则写死的，不是决策（中文 332 个时序单元里 123 个父节点错）；conceiver 的候选是任意实体；名词短语里的事件被当成实体，没有时序和模态；选项标签显示的是整段文字，模型按词面重合选。

PARSEME closed（Jev，50 句训练句）：中文 34.6 → 55.7，英文 30.8 → 57.5。
- VID 判定几乎全收：任何一个 VID 测试过 0.5 就算，而这些测试对非 gold 也答 yes（英文 65%，中文 97%）。按 guideline 第 1 步加了"非组合义"的前置判断。
- 问题里说"候选已标出"，实际没标。
- 英文 IAV 测试问的是"介词能否省略"，问反了。
- 候选召回：英文 69% → 88%，中文 74% → 82%（训练文件上，纯规则）。

没修、留给反思的：gold 约定（中文 V+為/到 标 MVC 等）、三个词以上的表达、英文 f_wiki（流程里没有能产出 Wikipedia 标题的节点）。

## 结果一：UMR 全量（整篇，juːmæʧ，官方 gold 和打分器）

| 系统 | 中文（15 篇 236 句） | 英文（4 篇 95 句） |
|---|---|---|
| shared task 最好系统 Orange | 36.35 | 27.33 |
| shared task 第二 Sema | 25.78 | 21.43 |
| GPT-6.1-sol + 整本 guideline，整篇一次调用 | 20.16（14 篇，缺 zh-0026） | 29.30 |
| Haiku + 整本 guideline，整篇一次调用 | 5.41 | 13.69 |
| Sonnet + 整本 guideline，整篇一次调用 | 24.0 | 31.0 |
| **同上 + GEPA 用 50 句 gold 优化 prompt** | **37.6** | **39.5** |
| 论文旧链 Jev V0 → V10 | 32.66 → 36.97 | 29.61 → 31.46 |
| 新种子 Jev V0 → V5 → V10 | 34.49 → 35.95 → 36.63 | 32.59 → 33.32 → 32.84 |
| 新种子 Microsoft V0 → V5 → V10 | 33.89 → 34.63 → 35.18 | 32.06 → 32.46 → 32.16 |
| 新种子 OpenAI Decisions V0 → V5 → V10 | 34.13 → 35.13 → 35.65 | 29.07 → 29.64 → 28.92 |
| 新种子 gpt-6-luna fragment V0 → V5 | 19.90 → 32.02 | 20.02 → 25.83 |
| 新种子 Haiku fragment（订阅）V0 → V5 | 21.84 → 31.83 | 30.33 → 32.79 |
| Jev V10 + gpt-6-luna 级联 | **38.01** | **34.55** |
| Jev V10 的流程由 Microsoft 来答 | 34.93 | 32.41 |

同样 14 篇上（去掉 zh-0026）：GPT-6.1-sol 20.16，Jev V10 37.60，级联 38.80。

怎么读：
- **和 SOTA**：这是真正同数据、同打分器、整篇对整篇的比较。英文所有 closed 链都高于 Orange 约 5 分；中文 Jev V10 与 Orange 持平，加级联高 1.7 分。
- **和 GPT-6.1-sol**：整篇一次调用时它在中文上只有 20，英文 29.3；我们分别高 16 分和 3–5 分。
- **审计的效果**：抬高了起点（中文 +1.8，英文 +3.0），但没有抬高终点：中文新旧链的 V10 差不多（36.6 对 37.0）。
- **反思的效果在 closed 链上很小**：中文 10 轮 +2.1，英文在全量上基本为零（+0.3，后 5 轮还降）。fragment 链的反思收益大（luna 中文 +12、英文 +6），但绝对值低于 closed 链。
- **GEPA 的结果要重视**：Sonnet 单 prompt 用同样 50 句 gold 优化后，中文 24.0 → 37.6，英文 31.0 → 39.5。中文与我们持平（Jev V10 36.63，级联 38.01），英文比我们最好的结果高约 5 分。"同等监督下 procedure 比大模型单 prompt 更准"不成立，只能说精度相当或略低、成本低一到两个数量级、可检查、可在决策模型间迁移。`rebuttal.md` 已按这个口径重写。
- GEPA 在 PARSEME 样本上：中文 19.8 → 60.0（Sonnet 起点很低），英文 57.9 → 51.4（过拟合，训练 67 → 91）。优化后的 UMR 指令长到 17–19k 字符，引用了训练句特有的内容；没有测试集文本。
- GEPA 用的是 Sonnet（订阅，383 次调用，标价约 $236）而不是 gpt-6.2-sol：实测 OpenAI 对 12 万 token 的 guideline 前缀没有给缓存折扣，每次调用 $0.3，超出预算。

重复测试（不读缓存重问，每个版本共 3 次）：Jev 中文 V0 34.47–34.51，V10 36.49–36.64；Jev 英文 V0 32.59–33.24，V10 32.47–33.11；Microsoft 中文 V10 35.13–35.37，英文 V10 32.16–32.45；OpenAI Decisions 两次完全相同；luna fragment 中文两次差 0.2。PARSEME 全量：Jev 英文 V10 43.31–44.05，中文 V10 41.69–41.77。也就是说同一版本重跑的波动在中文约 0.2、英文约 0.7 以内，9J4c 要的"重复运行"可以直接报这个。注意英文 UMR 上 V0 和 V10 的区间重叠，反思在英文全量上没有可靠提升。

## 结果二：PARSEME 全量（官方测试文件，MWE-based F）

| 链 | 中文 V0 → V5 → V10 | 英文 V0 → V5 → V10 |
|---|---|---|
| 旧种子 Jev（V0 → V10） | 21.8 → 50.0 | 8.4 → 34.1 |
| 新种子 Jev | 38.1 → 41.7 → 41.8 | 31.2 → 40.7 → 43.3 |
| 新种子 Microsoft | 19.8 → 29.7 → 30.5 | 20.6 → 34.8 → 37.1 |
| 新种子 gpt-6-luna fragment（到 V5） | 42.8 → 57.8 | 38.7 → 43.2 |

- 新种子的 V0 高很多；英文终点也高（43.3 对 34.1）。
- 中文 Jev 新链的终点（41.8）低于旧链（50.0）：新协议每轮只反思一次、不做 retry，且起点不同，走到了不同的地方。两条链都只跑了一次，这个差距里有多少是偶然我没法分开。
- 中文 fragment（luna）57.8 是目前全量上最高的。
- 级联在 PARSEME 训练句上没有带来提升，没有采用。

## 结果三：RST（GCDT 测试 5 篇，gold EDU，原版 Parseval micro F1）

| 系统 | Span | Nuc | Rel | Full |
|---|---|---|---|---|
| 右分支 | 6.5 | 0.5 | 0.1 | 0.1 |
| Jev 流程 V0 → V5 | 63.7 → 65.0 | 32.8 → 36.6 | 23.1 → 27.6 | 21.3 → 25.8 |
| 同一流程由 gpt-6-luna 答，V0 | 70.6 | 43.4 | 34.6 | 32.6 |
| GPT-6.1-sol + 整本 guideline，每篇一次调用 | 84.1 | 68.1 | 59.5 | 58.3 |
| 第二位人工标注者对 gold | 84.3 | 66.2 | 57.8 | 56.1 |

大模型一次调用就到了人工一致性水平，流程差 20–30 分；反思有小幅提升。设计是自顶向下递归切分（split → nuclearity/relation → 两边各自递归），用的是通用 runner 和 registry 格式。
这个结果不支持"方法可推广到篇章这类模糊任务"，放进 rebuttal 等于自己给出反例。我的建议：rebuttal 里不主动引用，把 generality 的说法收窄到两个任务；如果你想如实报告，就作为"方法的边界"写进 Limitations。

## 花费

- OpenRouter（只付 Jev / Microsoft 决策模型）：本轮 $25.2，余 $27.2。
- OpenAI：日志里能对上的约 $33（GPT-6.1-sol 和 6.2-sol 整篇调用 $20.7，gpt-6-luna fragment 和级联约 $12），另有两笔没记录：OpenAI Decisions 的调用，以及一次事故的重复计费。key 现在报 "no credits remaining"。
- Claude：全部订阅。

事故说明：GPT-6.1-sol 整篇调用里 en-0006 这一篇生成特别慢，超过了 10 分钟的 HTTP 超时，客户端反复重试了一个多小时才被我发现；每次重试都可能在 OpenAI 侧计费（带 12 万 token 的 guideline）。我已把超时改成可配置并放宽，但 OpenAI 余额很可能就是被这个吃掉了一块。

## 需要你做的

1. **OpenAI 充值**（建议 $30）。停在那里的：GPT-6.1-sol 中文最后一篇、GEPA prompt 迁到 gpt-6.2-sol 的测试、luna 和 OpenAI Decisions 的英文重复测试。都有缓存，续跑只付没答过的。
2. **决定 RST 怎么处理**（见上）。
3. **决定论文主表用哪套数字**：旧种子旧协议（论文现状）还是新种子新协议。我的建议是主表换成全量测试集上的数字（两套都有全量结果），旧 20-chunk 样本的数字进附录。
4. **rebuttal 的口径要改**：GEPA 之后，"小模型加流程超过大模型"只能对"未优化的大模型单 prompt"说；对"同样 gold 优化后的大模型"是持平。我会按这个改 `rebuttal.md`，你醒来看一下是否同意。

## 2026-11-29: 100-sentence example reflection, luna cascade, cost (UMR, full test, whole documents)

Reflection skill with examples written into option descriptions, 100 clean training sentences, 3 rounds, Jev 1.13.
Cascade: questions whose top probability is below tau go to gpt-6-luna; tau chosen on training sentences (zh 0.6, en 0.8).

| system | zh juːmæʧ | zh AnCast | zh test cost | en juːmæʧ | en AnCast | en test cost |
|---|---|---|---|---|---|---|
| Jev, seed (V0) | 34.49 | 30.82 | $0.7 | 32.58 | 30.26 | $0.11 |
| Jev, V3 | 41.80 | 34.20 | $0.7 | 34.21 | 33.25 | $0.14 |
| Jev V3 + luna cascade | 42.67 | 34.80 | $1.27 | 35.07 | 34.31 | $0.36 |
| GPT-6.1-sol, one call per document | 18.6–22.6 | 27.9 | $5.2 | 29.3 | 42.6 | $1.32 |
| Sonnet 5.5 + GEPA prompt | 37.59 | 42.42 | ≈$9 list (estimate; run on subscription) | 39.52 | 50.94 | ≈$2.5 list (estimate) |
| GEPA prompt on GPT-6.1-sol | 34.27 | 42.81 | ≈$5 | 37.55 | 54.35 | ≈$1.3 |

- 100 sentences did not beat 50 sentences for zh (50 sentences, 3 rounds: 42.36 / 34.59).
- en: train AnCast 48.0 → 64.0, test 30.3 → 33.3; all 100 clean en training sentences come from one document (english_umr-0004).
- zh round 3 was cut short in its retry step (disk full); V3 = the edits kept until then.
- Learning cost: both reflections together about $11.6 of decision-model money (OpenRouter) plus reflector calls on the
  Claude subscription (not metered). GEPA: 383 Sonnet calls for four tasks, about $236 at list price (about $59 per task).

## 2026-11-30: output inventory against gold, revised reflection (reflect4), second set of 50 sentences

Diagnosis (SkillParseUMR `experiment/orchestration-v2/results/inventory.md`): counting what each system outputs
against gold by type shows systematic gaps that sentence-by-sentence reflection did not fix. English: 64% of gold
events produced (58% after the 100-sentence reflection), 57% of :ARGn edges, :mod 3.2x gold. Chinese: and/or nodes
39% of gold, person/thing 5.4x, identity-91 10 of 86. Most are gold conventions that differ from the guideline
(English adjectives and derived nouns as PropBank predicates, zh have-org-role-91, unaligned entity types).
Same questions answered by GPT-6.1-sol and by Jev (20 training sentences): per-question accuracy is about equal;
role labels are 8-9% of argument errors, boundaries and attachment the rest.

Seed `seeds5` (guideline/resource fixes only: PropBank noun/adjective aliases, :degree, relative clauses kept whole,
numbered words) and `reflect4.py` (GEPA loop, 50 sentences, 5 rounds x 10; the reflector also reads counts over all
training sentences; one proposal per node may edit prompts and code together; prompt length capped). Jev 1.13.

| run | train | test juːmæʧ | test AnCast | test cost |
|---|---|---|---|---|
| zh seed5 | 37.1 | 34.04 | 29.80 | $0.96 |
| zh reflect4, baseline's 50 sentences | 45.3 | 40.68 | 35.02 | $1.19 |
| zh reflect4, another 50 sentences | 40.3 (seed 34.0) | 37.62 | 32.70 | $1.29 |
| en seed5 | 42.8 | 31.91 | 30.13 | $0.22 |
| en reflect4, baseline's 50 sentences (0004, 0578, 0579) | 52.0 | 28.81 | 28.02 | $0.27 |
| en reflect4, another 50 sentences (0004 only, clean) | 55.7 (seed 47.2) | 31.95 | 28.82 | $0.25 |

Train: zh mean of juːmæʧ and AnCast, en AnCast. English does not transfer to the test set under any of the four
reflection strategies tried; cause not found (removing :refer-number, :wiki, :aspect, :refer-person from the output
changes the test score by less than 0.5). Training cost of one run: zh about $1.4, en about $0.5.

## 2026-11-30: English with training data annotated like the test documents (cross-text protocol)

Why: of the 580 English documents in the training release, 15 are fully annotated; the ones that follow the test
documents' conventions (news, name nodes unaligned, wiki) are other annotation versions of the test texts. The
non-overlapping ones are english_umr-0004 (dialogue, 4.6 nodes per sentence) and 0578 / 0579 (name nodes aligned, the
opposite of the test documents). With 0578 / 0579 in training, reflection learned to align name nodes and lost every
name triple on the test set (un-aligning the 91 name nodes moves the score from 28.81 back to 31.64).

Protocol: fold A trains on english_umr-0001 + 0003 (landslide, Pope; 37 sentences) and tests on en-0005 + en-0007
(Putin); fold B trains on english_umr-0005 (29 sentences) and tests on en-0006 + en-0008. Not the shared task's
standard setting. SkillParseUMR `experiment/orchestration-v2/results/english_crosstext.md`.

| system | fold A juːmæʧ / AnCast | fold B juːmæʧ / AnCast (en-0008) | four documents juːmæʧ | AnCast comp., 3 documents | AnCast sentence F, 4 documents |
|---|---|---|---|---|---|
| Jev seed5 (no gold) | 28.05 / 23.25 | 37.61 / 43.89 | 31.91 | 26.02 | 31.96 |
| Jev, reflected | 31.07 / 23.80 | 39.01 / 36.90 | 34.37 | 25.56 | 31.81 |
| Sonnet 5.5 untuned | 29.03 / 34.69 | 36.23 / 67.61 | 31.93 | 39.11 | 46.81 |
| Sonnet 5.5 + GEPA | 34.03 / 38.95 | 46.32 / 77.32 | 39.09 | 44.10 | 55.24 |
| GPT-6.1-sol untuned | 25.62 / 33.12 | 33.12 / 64.94 | 28.69 | 37.39 | 45.21 |
| GPT-6.1-sol + Sonnet's GEPA instruction | 30.49 / 40.78 | 45.75 / 76.99 | 36.70 | 45.64 | 56.09 |

en-0008 is the guideline's worked example (the baselines read the whole guideline). On the text it was trained on,
Sonnet + GEPA scores 54.7 juːmæʧ / 83 AnCast, Jev reflected 35.7 / 30.7.

## 2026-11-30: cascade on the latest reflected versions

Jev -> gpt-6-luna (ChatGPT subscription), tau chosen on the training sentences (juːmæʧ): zh reflect4 best 44.91 without
cascade, 44.58 / 43.52 / 42.83 at tau 0.6 / 0.7 / 0.8; en fold A 41.28 against 40.65 / 40.16 / 40.39; en fold B 30.83
against 30.08 / 30.80 / 30.24. No tau is chosen, so the cascade is not applied on the test set. The cascade's gain has
shrunk from version to version (paper: +1.4 zh, +1.7 en with Haiku; 100-sentence reflection: +0.9 / +0.9 with luna).

## 2026-11-30: few-shot baselines, rebuttal rewritten to the 5,000-character limit

Few-shot baseline: the baseline prompt (whole guideline) plus the same 50 gold training sentences as annotated examples,
one call per test document, full UMR test set (juːmæʧ / AnCast comprehensive). Claude and OpenAI through subscriptions.

| model | zh untuned -> few-shot | en untuned -> few-shot |
|---|---|---|
| Claude Sonnet 5.5 | 24.0 / 32.9 -> 45.6 / 42.5 | 31.9 / 45.4 -> 39.9 / 52.3 |
| GPT-6.1-sol | 22.6 / 30.8 -> 42.2 / 42.0 | 28.7 / 43.6 -> 40.4 / 56.1 |

With the same gold, a few-shot large model is above every procedure of ours on both scorers (ours: zh 40.7 / 35.0).
List cost of the Sonnet few-shot pass over the Chinese test set: $17.9 (227k prompt tokens per call).

`rebuttal.md` now has one response per reviewer under 5,000 characters (`python3 rebuttal/count.py`), all [PENDING]
filled; the authoring time `[N]` is the only open item. Corrections to earlier notes: the +1.4 / +1.7 cascade gain is the
audited seed's V10 on the full test set with gpt-6-luna; the submission's cascade (Claude Haiku 5.5, test samples) gains
+0.5 / +0.8 on V10 and +1.6 / +1.6 on V0. Judge totals against the official scorer: r = 0.79 (zh), 0.74 (en), 44 test runs each.

## 2026-12-01: post-correction of the procedure's output by GPT-6.1-sol (no guideline, no gold)

One call per test document: the tokens, the procedure's annotation and its decision trace (pieces, each closed
question, the option chosen, top probabilities); the model returns the corrected document. No guideline, no gold
example; only the file format is described. ChatGPT subscription. Full test set, juːmæʧ / AnCast comprehensive.
SkillParseUMR `experiment/orchestration-v2/code/post_correct.py`, `results/post_correction.md`.

| corrected output | before | after |
|---|---|---|
| zh seed5 (no gold anywhere) | 34.04 / 29.80 | 39.22 / 39.18 |
| zh reflect4 | 40.68 / 35.02 | 43.15 / 40.91 |
| zh 100-sentence reflection | 41.80 / 34.20 | 42.67 / 40.56 |
| zh 100-sentence reflection + luna cascade | 42.67 / 34.80 | 44.94 / 41.38 |
| en seed5 (no gold anywhere) | 31.91 / 30.13 | 42.36 / 41.01 |
| en 100-sentence reflection | 34.21 / 33.25 | 42.59 / 41.02 |
| en 100-sentence reflection + luna cascade | 35.07 / 34.31 | 41.75 / 40.26 (2 sentences the scorer cannot read) |

Controls (one run each):

| | zh | en |
|---|---|---|
| annotation without the trace (zh reflect4, en 100-sentence) | 40.32 / 40.30 | 42.83 / 40.30 |
| the same model, tokens only: no procedure output, no guideline | 16.72 / 20.25 | 29.28 / 33.00 |
| GPT-6.1-sol with the whole guideline, untuned (earlier baseline) | 22.6 / 30.8 | 28.3 / 43.6 |

- No failed call, no sentence without an answer. English AnCast is the mean of three documents.
- The tokens-only control wrote English concepts in 8 of the 15 Chinese documents. On the 7 where it wrote Chinese
  concepts it scores 21.50 / 27.23; the corrected outputs on the same 7: seed 37.11 / 40.88, reflect4 43.19 / 41.73,
  cascade 45.46 / 43.16.
- Without any gold: seed + correction is zh 39.2 / 39.2 and en 42.4 / 41.0, against the untuned large models reading
  the guideline (GPT-6.1-sol zh 22.6 / 30.8, en 28.3 / 43.6; Sonnet zh 24.0 / 32.9, en 31.0 / 45.4). English AnCast
  stays below those baselines.
- In English the corrected score does not depend on the version corrected (42.4 to 42.6 from seed and reflected);
  in Chinese it does (39.2 seed, 42.7 to 43.2 reflected, 44.9 cascade).
- The corrector changes about 40% of the triples (juːmæʧ of the corrected file against the procedure's file: 53 to
  65; a tokens-only annotation against the procedure's file: 21 zh, 28 en).
- The trace: no difference in English; +2.8 juːmæʧ and +0.6 AnCast in Chinese. Without the trace the corrector aligns
  nodes the procedure left unaligned (unaligned 23.5% -> 16.1%; with the trace 21.8%; gold 32.5%), which juːmæʧ
  penalises. The difference sits in 3 documents, a fourth moves 10 points the other way; single runs.
- Size of the correction calls: zh 1.0 to 1.5 M tokens with the trace, 0.43 M without; en 0.26 to 0.39 M, 0.10 M
  without (subscription: no split into input and output). At list prices roughly $3 to $8 for the Chinese test set,
  the order of GPT-6.1-sol annotating it directly ($5.2). Not in `rebuttal.md`.

## 2026-12-01: AnCast of the Sonnet few-shot run on English

AnCast had read one of the four English documents of Sonnet 5.5 + few-shot. Cause: in en-0005 and en-0007 (the same
text) the prediction has one alignment line with two spans, `s4b: 7-7,9-9` ("backed ... up"), a notation the gold
training examples in the prompt use four times; AnCast's reader stops on it (`int('7,9')`). AnCast does not use the
alignment for matching, so `ancast_full.py` now keeps the first span of such a line in a copy (first span or covering
span: identical scores). Result: comprehensive 39.23, 40.88 and 76.77, mean 52.29 over the three documents every
system is averaged on (en-0006 fails for all systems: an empty coreference cluster). No other system was affected.

## 2026-12-01: Arapaho (a language without frame files; clean training and test in the shared-task package)

Data (UMR 2.2 shared-task package): clean training 1 document, 53 sentences (its first 50 are the training
sentences); test 2 documents, 55 sentences, 274 tokens, raw words only. No text overlap. Navajo has 5 clean training
sentences, Czech 103 (test 220); Italian and Latin have no clean training. SkillParseUMR
`experiment/orchestration-v2/seeds-arp/umr-closed`, `results/arapaho.md`.

Procedure: sent_type and predicate rewritten. An event is <verb stem>-00 with the general participant roles
(guidelines, Stage 0); the persons a verb's inflection indexes are participants; quoted speech is read off the
quotation marks. A word is read through `arapaho.py`: word, affix and stem lists compiled from the interlinear lines
(morphemes, glosses, parts of speech) of the three training files, no UMR graph; the document being parsed is left
out of the lists. On held-out training text the analyser gets about half of the stems right; 28% of the test word
tokens occur in the training texts.

Full test set, juːmæʧ / AnCast sentence F (AnCast's comprehensive score exists for arp-0005 only: on arp-0003 it stops
for every system, an empty coreference cluster in the gold):

| system | juːmæʧ | AnCast sentence F |
|---|---|---|
| shared task: orange, sema | 7.81, 11.14 | 23.02, 14.48 |
| Sonnet 5.5, whole guideline | 18.77 | 17.80 |
| GPT-6.1-sol, whole guideline | 26.88 | 22.55 |
| Sonnet 5.5 + 50 gold sentences (few-shot, with their interlinear lines) | 33.47 | 32.10 |
| Sonnet 5.5 + 50 gold sentences + our word analysis | 41.69 | 35.95 |
| GPT-6.1-sol + 50 gold sentences | 51.67 | 46.01 |
| ours, first seed (no gold graph) | 24.49 | 22.38 |
| ours, first seed, 5 rounds of reflection (best on training) | 22.70 | 21.77 |
| ours, revised seed (no gold graph) | 27.59 | 20.70 |
| ours, revised seed, 5 rounds of reflection (best on training) | 30.62 | 23.90 |
| ours, revised seed reflected + GPT-6.1-sol post-correction (trace, no guideline) | 38.34 | 35.62 |
| control: GPT-6.1-sol, words only, no guideline | 13.94 | 5.15 |

- Decision-model cost: $0.03 to $0.04 per pass over the test set; $0.47 for both reflection runs and every test.
- First seed: reflection raised the training score 23.3 -> 27.3 and not the test score (24.5, 23.1, 24.7, 22.7 over
  the candidates).
- The seed was revised after reading its outputs on the test documents (inputs and predictions, no gold): a quotation
  was cut word by word, unknown words were dropped as grammar, a role was given to two phrases, a demonstrative
  headed a phrase, a capital at the start of a sentence made a name. Training unchanged (22.9), test 27.6. Since the
  revision saw the test input, both seeds are reported.
- Revised seed: reflection gives 27.6 -> 30.6 on test (the other candidates 26.9, 30.1, 29.1).
- Bootstrap over the 55 sentences (sentence level): each system's 95% interval is about +-5. Reflected against the
  revised seed +2.6 (0.7 to 4.6); against GPT-6.1-sol with the guideline +3.9 (-2.1 to +9.9); against Sonnet few-shot
  -4.9 (-10.7 to +0.8); against GPT-6.1-sol few-shot -23.0 (-29.3 to -16.9); against the shared-task systems +21.
- Our word analysis given to the baselines: no gain without examples (GPT-6.1-sol 26.9 -> 19.1, Sonnet 18.8 -> 19.0);
  with the 50 examples Sonnet gains (33.5 -> 41.7), GPT-6.1-sol does not (51.7 -> 48.1).
- Gold concepts also found in the output: GPT-6.1-sol few-shot 62%, Sonnet with the guideline 51%, our revised seed 42%:
  the large models cut Arapaho words better than the rule analyser does.
- The test documents are arapaho_umr-0003 and -0005 of the public UMR 2.0 release (53 of 55 gold graphs identical). The
  same holds for English (95 of 95 test sentences in UMR 2.0, 87 identical graphs) and for 5 of the 15 Chinese
  documents (96 sentences); 10 Chinese documents (140 sentences) are new. No sign of copying: GPT-6.1-sol few-shot
  reproduces 1 of 55 Arapaho graphs exactly, none with four or more nodes; on Chinese no baseline scores higher on the
  5 public documents than on the 10 new ones.
- Before writing the first seed I had seen the annotation of the first training sentence and the role-label shares of
  the training and test files. Not in `rebuttal.md`.

## 2026-12-01: what reflection changes and where it stops; the cascade; which decision is wrong most often

Chinese, reflect4 (seeds5 -> V03, test 34.04 -> 40.68). SkillParseUMR `experiment/orchestration-v2/results/reflection_analysis.md`,
`code/decision_errors.py`.

- Added: prompt text 26.1k -> 41.7k characters, 105 option descriptions rewritten, 3 options added and 3 removed of 332,
  ten thresholds changed, +110 / -42 lines of code. In the output: and / or nodes 98 -> 217 (gold 276), individual-person
  0 -> 119 (100), aspect performance 261 -> 541 (414).
- Removed: document-level coreference 707 -> 74 (gold 68), invented person / thing nodes 363 -> 101 (50), aspect process
  303 -> 151 (26), aligned nodes 3782 -> 3600 (3231).
- Where the gain is: correct triples 4765 -> 5629 with about the same number predicted. By the judge: entity concept or
  type +296, aspect +103, non-core relation labels +95, modal relations +74; spurious coreference 949 -> 116.
- Where it is not: core arguments of events 166 -> 206 correct (402 still lost), dependents of entities 114 -> 145 (812),
  reentrancy 46 -> 51 (564), temporal relations 117 -> 162 (1066), event senses 848 -> 855 (231 wrong).
- Training sentences 37.4 -> 49.2 (sentence level), test 34.0 -> 40.5. Gold types a named person as individual-person 15
  times and person 5 times in training; the reflector changed that rule in every round.
- Decisions against gold on the 50 training sentences, right before -> after reflection (wrong answers after):
  predicate.role 44% -> 52% (258, a third of all wrong answers), sent_type.type 68% -> 71% (136), np_phrase.mod 30% -> 33%
  (116), predicate.head 68% -> 70% (80), predicate.aspect 56% -> 67% (61), np_phrase.head 61% -> 64% (59),
  predicate.concept 75% -> 73% (58). predicate.role is 77% right when the clause it is asked about is the gold clause and
  38% when the piece and the gold clause differ (59% of its questions): the loss comes from the cut above it.
- Cascade on the reflected version (training, tau 0.6, gpt-6-luna): 398 answers changed, 509 of 2,279 tree nodes are a
  different piece, 10 sentences better, 13 worse, 27 unchanged; 44.91 -> 44.58. A cascade answer is a hard choice while
  ten thresholds were set on Jev's probabilities (read from the code, not tested separately).

## 2026-12-01: baselines with small annotator models (Haiku 5.5, gpt-6.1-terra, gpt-6-luna)

Same 50 training sentences, full test sets, subscriptions only; juːmæʧ / AnCast comprehensive. GEPA optimised with each
model as the annotator (reflection Sonnet 5.5, budget 80). SkillParseUMR `results/small_models.md`.

| annotator | zh guideline | zh + GEPA | zh + few-shot | en guideline | en + GEPA | en + few-shot |
|---|---|---|---|---|---|---|
| Sonnet 5.5 | 24.0 / 32.9 | 37.6 / 42.4 | 45.6 / 42.5 | 31.9 / 45.7 | 39.5 / 50.9 | 39.9 / 52.3 |
| GPT-6.1-sol (Sonnet's GEPA instruction) | 22.6 / 30.8 | 34.3 / 42.8 | 42.2 / 42.0 | 28.7 / 43.7 | 37.5 / 54.4 | 40.4 / 56.1 |
| Haiku 5.5 | 10.7 / 17.7 | 30.4 / 33.9 | 26.6 / 33.2 | 27.6 / 41.8 | 33.9 / 48.4 | 24.8 / 37.2 |
| gpt-6.1-terra | 14.2 / 28.2 | 26.9 / 43.7 | 30.9 / 39.1 | 19.0 / 41.4 | 29.7 / 53.1 | 34.1 / 52.4 |
| gpt-6-luna | 5.1 / 14.9 | 14.8 / 26.8 | 22.6 / 33.8 | 11.8 / 40.8 | 11.0 / 43.8 | 11.1 / 46.9 |
| ours, Jev 1.13 reflected | | | 40.7 / 35.0 | | | 34.4 / 28.2 (cross-text) |

- Chinese: no small model reaches the procedure on juːmæʧ (best 30.9 against 40.7); on AnCast gpt-6.1-terra is above it
  (39.1 to 43.7 against 35.0), Haiku and gpt-6-luna below.
- English: on juːmæʧ gpt-6.1-terra few-shot (34.1) and Haiku + GEPA (33.9) are level with the procedure (34.4); on AnCast all
  three small models are far above it (37 to 53 against 28).
- gpt-6-luna on English: wrong token alignment (aligned token sets 36 to 45) and, in two of three runs, en-0006 without a
  usable graph; AnCast sees neither. gpt-6.1-luna is not on the ChatGPT subscription.
- Arapaho (juːmæʧ, guideline -> few-shot): Haiku 7.0 -> 27.0, gpt-6-luna 0.9 -> 3.5, gpt-6.1-terra 0.0 -> 12.3 (it declines to
  annotate from the words alone). Ours 30.6. Not in `rebuttal.md`.

## 2026-12-01: cost and prompt length, the procedure against the large-model baselines (official juːmæʧ only)

juːmæʧ, full test sets, same 50 training sentences unless noted:

| system | zh | en |
|---|---|---|
| ours, Jev 1.13 reflected | 40.7 | 34.4 (cross-text training); 32.8 with the standard 50 (submitted protocol); 34.2 with 100 sentences |
| Haiku 5.5: + GEPA / + few-shot | 30.4 / 26.6 | 33.9 / 24.8 |
| gpt-6.1-terra: + GEPA / + few-shot | 26.9 / 30.9 | 29.7 / 34.1 |
| gpt-6-luna: + GEPA / + few-shot | 14.8 / 22.6 | 11.0 / 11.1 |
| GPT-6.1-sol: + GEPA (Sonnet's instruction) / + few-shot | 34.3 / 42.2 | 37.5 / 40.4 |
| Sonnet 5.5: + GEPA / + few-shot | 37.6 / 45.6 | 39.5 / 39.9 |

Chinese: the three small models stay 10 points or more below the procedure; the two large models pass it only with
few-shot (with GEPA they are below). English: Haiku + GEPA and gpt-6.1-terra few-shot are level with the procedure
(within 1.5 points either way, depending on which of its versions is taken); the two large models are 3 to 6 above.

One pass over the test set:

| system | zh (236 sentences) | en (95 sentences) | source |
|---|---|---|---|
| ours, Jev 1.13 | $1.19 | $0.15 to $0.17 | charged by the decision service |
| Sonnet 5.5 + GEPA | $12.84 | $4.44 | list cost in the call log |
| Sonnet 5.5 + few-shot | $17.87 | $4.65 | list cost in the call log |
| GPT-6.1-sol, whole guideline | $5.21 | $1.09 | charged by the API |
| GPT-6.1-sol + GEPA / + few-shot | about $5.5 / $7 to $9 | about $1.2 / $1.4 to $1.6 | estimated from total tokens (subscription) |

Tuning, once: procedure, Chinese reflection $1.35 of decisions and about $11 of Sonnet reflector (estimated list);
Sonnet GEPA $53.5 (zh) and $40.8 (en), list cost in the call log; few-shot needs none.

What the annotator reads: a baseline call (one per document) holds the whole guideline, 365.7k characters, plus the
GEPA instruction (21.6k zh, 16.7k en) or the 50 examples (124.7k zh, 70.7k en): 177k tokens per call with GEPA and 227k
with few-shot (Sonnet, zh). The procedure holds no guideline at run time: 41.7k characters of prompts (zh; 37.4k en) in
seven files and about 1,500 lines of code; a request is 2.8k tokens. It makes 43 requests per Chinese sentence (15 per
English sentence): 28.4M input tokens over the Chinese test set against 2.65M to 3.41M for Sonnet. It reads more tokens
and costs less because of the decision model's price.

## 7 Dec 2026: full-data baseline runs received (OpenAI models, subscription)

- Source: the user's local run of `HANDOFF.md` (finished 3 Dec), 170 runs, 11,581 calls, none failed or empty. Scores are
  in SkillParseUMR `experiment/orchestration-v2/runs/full/*/score.json`, tables in `results/full_baselines.md`.
- PARSEME full file, MWE-based F, mean of three runs (guideline / GEPA / few-shot): GPT-6.1-sol 32.5 / 62.1 / 63.5 (zh),
  49.6 / 53.8 / 51.3 (en); gpt-6.1-terra 34.2 / 64.6 / 62.9, 50.1 / 49.8 / 50.9; gpt-6-luna 8.8 / 50.1 / 27.3,
  35.3 / 39.6 / 38.6. Ours: 41.8 and 57.8 (zh), 43.3 and 43.2 (en).
- Consequence: the earlier estimates were 1–6 too high in Chinese and 5–12 too low in English. English PARSEME is not
  parity: GPT-6.1-sol and gpt-6.1-terra are 6–11 above our procedures in every condition. Rebuttal changed in the
  General Response, 9J4c points 1, 2, 5 and y4Vj points 1, 2.
- UMR three runs: means within 2.9 juːmæʧ of the single runs in Table G for GPT-6.1-sol and gpt-6.1-terra; Table G and
  its significance marks were not recomputed.
- Not used: the run's "repair once" scores (each model was asked to fix outputs the scorer rejected).
- Still estimates: Sonnet and Haiku on the PARSEME full file.
