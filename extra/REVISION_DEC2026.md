# 2026 年 12 月修订：改动清单（对应 ARR 审稿意见与新数据）

所有新增或改写的文字在 PDF 中为蓝色（`main.tex` 里的 `\rev{}`；把宏改成 `#1` 即可去色）。文章框架未变：只新增了一个小节（§5.5）和三个附录小节。

## 一、凡涉及 PARSEME 优势/持平的说法（按你的要求逐处列出）

| 位置 | 原说法 | 现说法 |
|---|---|---|
| 摘要 | 反思后的程序“优于读全指南的更大模型” | 中文上优于读指南的更大模型；英文 UMR 持平、英文 PARSEME 低于它们；给同样 50 句后，PARSEME 上最好的调优模型比我们高 |
| 引言 倒数第二段 | 优于 simply-prompted 的大模型基线 | 限定为“中文、两个任务”；补一句：PARSEME 上调优后的 sol、terra 在中文高于我们，英文上除 luna 外所有基线模型（调优与否）都高于我们 |
| 引言 贡献 2 | 无限定 | 加上“中文上优于 frontier 模型” |
| §5.1/§5.2 | 样本上的比较 | 加限定语并指向 §5.5；未删原数字 |
| §5.5 新增 PARSEME 段 | — | 全量测试文件结论（见下）；明确写“PARSEME 上只对中文读指南的模型和调优后的 luna 声称优势” |
| §6 讨论（成本/竞争力） | “performance is competitive” | 限定为 UMR；PARSEME 上调优 sol、terra 两种语言都更准，Claude 模型在英文更准 |
| §6 反思的局限 | 英文 PARSEME 与 one-shot 有差距 | 给出数字：未调优的大/中模型在全量文件上比我们高 2.5–6.8 |
| 结论 | — | 调优 sol、terra 中文高 4–7；英文除 luna 外所有基线高 2–11，调优与否都如此 |
| Limitations | — | 同上一句的直接表述 |

全量文件上的数字（表 `tab:tuned-parseme`，三次均值）：

| | 中文 guideline / GEPA / few-shot | 英文 guideline / GEPA / few-shot |
|---|---|---|
| Sonnet 5.5（实测，200 句/次） | 9.0 / 43.0 / 42.6 | 45.8 / 49.7 / 49.6 |
| GPT-6.1-sol | 32.5 / 62.1 / 63.5 | 49.6 / 53.8 / 51.3 |
| Haiku 5.5（实测，200 句/次） | 10.4 / 47.3 / 26.8 | 49.3 / 49.3 / 49.3 |
| gpt-6.1-terra | 34.2 / 64.6 / 62.9 | 50.1 / 49.8 / 50.9 |
| gpt-6-luna | 8.8 / 50.1 / 27.3 | 35.3 / 39.6 / 38.6 |
| 我们：Jev 1.13 closed / GPT-6-luna fragment | 41.8 / 57.8 | 43.3 / 43.2 |

Sonnet、Haiku 两行原为估算（中文 17/51/50、19/52/33；英文 39/34/31、41/36/60），现已全部换成实测。英文估算偏低 7–19 分（Haiku few-shot 例外，估 60 实测 49.3）；中文估算偏高 5–9 分。

## 二、Table G（UMR，`tab:tuned-umr`）

按你的建议原样保留：单次运行 + 逐句配对 bootstrap 标记。稳定性在 §5.5 用一句话、附录 `app:tuned` 用一段交代。**注意这句话没有照抄“三次均值相差不超过 2.9”**，因为实测不完全成立：

- GPT-6.1-sol、gpt-6.1-terra、Sonnet 5.5：三次均值与表内单次相差不超过 2.9（Sonnet 不超过 2.2）。
- Haiku 5.5：GEPA 中文均值 25.6（表内 30.4），英文 30.3（表内 33.9，三次 26.2–35.4）；其余条件相差 0.1–3.6。
- gpt-6-luna 英文 few-shot：均值 16.6（表内 11.1）。这一条 rebuttal 的脚注里本来就有。
- 这些均值都仍低于我们的程序，结论不变。sol 英文 GEPA 那一格（37.5，另三次 38.9、39.3、40.8）在附录里点明，正文措辞 “at or above” 已涵盖。

## 三、按审稿意见新增/改写的其他内容

- **§1**：“first work” 加上对 Chun & Xue 2024 的限定；新增一句说明调优基线与完整测试数据。
- **§4 Setup**：完整测试数据（UMR 中文 15 篇 236 句、英文 4 篇 95 句；PARSEME 3,462 / 3,965 句）；五个基线模型与 GEPA、few-shot；seed 的人工投入（几小时、未看 gold）；修订后的反思流程；judge 是按公式计算的度量（与官方分数相关 0.79 / 0.74）；原“shared-task 系统无法在同一数据上重评”一句换成重评结果（36.4 / 27.3）。
- **Table 3（`tables/main.tex`）**：按 9J4c 的意见重新标注。GPT-6-luna 与 Sonnet 的 UMR 格加 ‡（20 个测试块中的 5 个、版本为 V2/V3 而非 V10）；Sonnet 的 42.5 不再加粗；Haiku 英文 UMR 32.6 加粗。
- **§5.5（新小节）**：Complete Test Data and Baselines Given the Same Gold，含两张表和 UMR、PARSEME 各一段。
- **§6**：成本对比（一次测试 $1.19 对 $5.2–17.9；调优约 $12 对 $53.5）；候选规则召回（69/74% → 88/82%，英文 seed 8.4 → 31.2）；英文 UMR 的标注习惯问题。
- **结论与 Limitations**：UMR 与 shared-task 最佳系统在同一批整篇文档上比较（40.7 对 36.4，34.4 对 27.3）；第二个 50 句样本只涨 3.6（原 6.6）；英文 cross-text；RST。
- **附录**：`app:tuned`（基线条件、100 句样本表、每次调用句数对照表、UMR 稳定性、成本表）；`app:ablation`（Haiku 四条件消融、带错 seed、反思改了什么、换决策模型/换数据、英文 cross-text 两折）；`app:rst`（GCDT 结果）。
- **参考文献**：新增 `peng2022gcdt`（已对照 ACL Anthology 核实）。
- **顺手改的笔误**：`method.tex`、`related.tex` 各一处（“annoations”、`\citep` 前空格）。

## 四、我自己做的判断，请确认

1. Table 3 里 GPT-6-luna 的 V0 UMR 格也加了 ‡（同样是 5 块子集）。
2. PARSEME 表里 Claude 两行用的是 200 句/次的三次均值（handoff 的 A、C 段），OpenAI 三行是 50 句/次。50 句/次的 Claude 单次结果放在附录表 `tab:tuned-batch`：Sonnet 中文高 3–6 分（12.3 / 47.3 / 48.2），其余格相差不超过 2.6，与我们的高低关系一格都不变。如果你更想让主表统一成 50 句/次（Claude 只有单次），换两行数字即可。
3. 附录的 100 句样本表保留 rebuttal 里的数字；这次重跑的 5 句/次结果与它最多差 10 分，附录里写了这一点，并以此说明为什么用全量文件比较。

## 五、篇幅

正文现在到第 11 页才开始 Limitations（约 10 页），超过 ARR 长文 8 页。我没有删任何原有内容。最省事的办法是把 §5.5 的两张表之一和图 5、图 6 中的一张移到附录。

## 六、Claude 基线实验（HANDOFF_CLAUDE.md）

A、B、C、D 五段两个模型全部跑完：120 个运行，2,202 次调用，失败调用 0，空答案 0，没有需要重跑的。并发为每个模型 25（合计 50）。没有改 `code/full_baselines.py`、`src/openrouter.py`，也没有改指南、任务文本、提示或评分器；全程只用订阅，未设任何 API key。交回文件在 `extra/claude-baselines-handback/`：

- `full_baselines.md`：`code/full_report.py` 重新生成的报告。
- `claude_run_notes.md`：每个运行的调用数、失败数、空答案数、prompt/completion tokens、list cost。合计 prompt 375.3M、completion 26.9M tokens，list cost 约 $730（订阅内，未按 key 计费）。
- `claude_baselines_handback.zip`：以上两个文件加 120 个 `runs/full/*claude*/score.json`，可直接解压进 SkillParseUMR 的 `experiment/orchestration-v2/`。

异常情况：UMR 上 Haiku 每次有 0–8 句被评分器拒收（按规则记为空，未重试）；英文 AnCast++ 有 1 句失败是预期的 en-0006，Haiku 有一次是 2 句、一次是 0 句。200 句/次的调用没有中途放弃的，但后半段给出的表达式比前半段少约 10%。
