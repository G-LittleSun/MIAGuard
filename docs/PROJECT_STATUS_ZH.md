# MIAGuard 当前开发状态

## 2026-11-27｜当前交接

| 工作 | 已有证据 | 接下来 |
|---|---|---|
| 查询风险识别 | Judge v3 已完成历史 v1 的冻结对照。论文可单列识别性能和数据身份。 | 与实际访问控制连起来，记录漏检、误拦与误路由的影响。 |
| 新访问控制策略 | 11 月 25 日完成每类 50 个目标的开发对照。44 个组合均有回答，2,105 项可评分，95 项缺分，正常侧有 2,244 轮回答。 | 在开发结果上选定候选组合，再以真实风险识别器评估完整链路。 |
| A-cal 校准题准备 | 11 月 26 日 18:23（北京时间）批处理结束，累计 804/1,000 篇通过模型复审，含首批 20 篇。其余 156 篇待返工、40 篇有执行错误。 | 核查错误和剩余题的去留，明确进入校准的候选范围。正式 B0 校准和独立测试待完成。 |

新策略基线为 B0。历史 V2 仅用于追溯。50 题开发集的判定阈值与 A-cal 校准分别记录，并各自对应相应索引和题单。克隆后如何查看本地归档，见 Git 同步说明。

[50 题实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md) · [校准题完成记录](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/completion.json) · [论文证据和建议](PAPER_READINESS_ZH.md) · [Git 同步范围](GIT_WORKFLOW_ZH.md)

## 2026-11-25｜旧题修订首批 20 篇完成模型复审（历史快照）

旧题修订支线完成首批 20 篇（库内外各 10 篇）：Direct、S² 各 20 项原样通过，Masked 五空与 IA 三问各 20 项修后通过。80 个题项均已核对，导出 80 条新版请求。由已有本地 qwen3:14b 起草、DeepSeek 审核；100 个空位还原、60 条证据定位及实际索引成员标签核验通过。[结果与样例](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/REPORT_ZH.md) · [核验](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/verification.json)

本次只完成题目修订及模型复审，没有运行新版 B0 或产生新的防御指标，未切换正式数据基线。全量仍有 980 篇待处理，下一步按[旧题修订专页](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)扩展批次，再进行 B0 校准。此支线与下面的每类 50 题开发实验分别记账。

## 2026-11-25 23:45｜50 题补跑及指标核验完成

- **实际完成：** 5 批共 589 次新请求全部成功，补齐原先 300 个缺运行位置和 78 个改题位置，同时生成对应的 B0 对照。耗时约 18 分 41 秒，后台生成已结束。
- **当前覆盖：** 44 个攻击类型 × 策略组合（含 B0）均有 50 个目标的回答记录。共 2,200 项，2,105 项可评分、95 项缺分（Masked 94，IA 1）；32 个组合有完整 50 题配对，12 个有部分配对，没有空组合。缺分不记作攻击失败，实际配对总量为 2,094。
- **结果入口：** [实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)集中固定阈值、44 行攻击指标、正常问答 2,244 条的已有指标及开销。[合并逐题记录](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/merged_privacy_records.json) · [指标 JSON](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/paired_results.json) · [独立核验通过](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/verification.json)。
- **下一步（T10-D）：** 根据已完成的单策略结果比较安全、正常效用和成本，分析缺分与策略实际动作，再选择组合策略并实测。当前是同一批开发题上的结果，阈值未重新调整；独立终测保持待办。历史时延包含各批硬件负载差异。

以下为此前检查点，当前数字以上述原始产物为准。

## 2026-11-25 21:58｜每类 50 题的防御实验

- **已完成。** 本题单的三个数值阈值已固定，Direct 使用 Yes/No。已有攻击回答已按固定规则评分。44 个「攻击类型 × 策略」组合（含 B0）中，9 个有完整 50 题配对，29 个有部分配对，6 个无配对。正常问答 2,244 条均已生成并评分。[实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)
- **尚缺的回答。** 300 项没有运行记录，78 项因题面修订需要最终版本的回答，共 378 项。每项指一道题在一种设置下的记录。另有 85 项已有回答但无法评分，保留缺分原因。[逐题记录](../reports/defense_v1/T10/full_policy_ddev_20261125/privacy_records.json)
- **下一步（T10-D）。** 待补齐最终题单所缺的回答后，逐题与 B0 配对，沿用固定阈值更新总表，并逐行记录实际运行数和可比较题数。截至本次核查，50 题后台补跑尚未启动，暂无预计完成时间。

2026-11-25 晚，50 题开发实验已从存档补算配对 95% CI、短答案 EM / Token F1、历史调用开销及正常会话总开销。含 B0 的 44 个组合中，9 个有完整 50 题配对，29 个有部分配对，6 个无配对。完整记录当中的缺分和缺运行分别列示。[50 题实验总表与补充指标](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md#saved-metrics)

旧题修订按批次更新，请从[旧题修订进度](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)继续。

本批固定阈值、攻击指标、正常问答和系统开销集中在[新访问控制策略实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。本批补跑与复核继续更新该表。

2026-11-25 当前目标为在每类 50 题的开发题单上做直观同题比较。已用本题单的 B0 有效分数固定三个开发阈值，直接询问采用二元规则。44 个组合（含 B0）中 38 个有可评分配对。各策略与同一运行的 B0 比较，分母和双向变化逐行列出。[每类攻击 × 每种策略的同题效果表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。

2026-11-25 核对三类 A-cal 候选后，正式阈值仍为 0/3。现有 Masked 是单空，IA 是单轮，S² 的参考文本待核对。对照现有存档，三类均无按请求 ID 匹配的 B0 分数或运行事件。正式防御比较尚未启动。[三类校准输入逐项核查](../reports/defense_v1/T10/full_policy_ddev_20261125/b0_three_attack_input_audit_20261125.json)

2026-11-25 已核对四篇原论文并预登记 B0 判定规则。Direct 验证固定二元映射，Masked、S² 和 IA 需要数值校准。candidate06 的 A-cal 已核实库内外各 500 篇，候选请求仍待核对和审核，正式阈值待冻结。[逐篇依据、数据核查及后续复用流程](DEFENSE_B0_CALIBRATION_ZH.md)

**2026-11-25 更新。** 正常开发问答已生成并获得 DeepSeek 评分，共 2,244/2,244 条。攻击侧已有 1,737 条可评分开发记录，沿用试点阈值。正式攻击比较尚待四种攻击分别完成新数据上的 B0 独立校准并冻结成员判定规则，随后在同一测试集比较各策略。[开发结果](../reports/defense_v1/T10/full_policy_ddev_20261125/REPORT_ZH.md) · [校准与测试协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md#b0-calibration)

## 2026-11-24 当前任务：新访问控制策略开发集实验

**2026-11-24 小规模试点已完成。** [B0 与句子级遮盖试点及三张表](../reports/defense_v1/T10/policy_pilot_20261124/PILOT_ZH.md)覆盖四类攻击、正常单轮可答与信息不足题，以及一组携带实际前文的三轮正常会话。四个评分对照例通过。下一阶段按题组完成补跑和全量配对，固定独立攻击校准及正常评分口径，统一预热和时延测量。

## 2026-11-24 题单整理与修订记录（历史）

数据修复和机器审核已形成[数量表与待解决事项](DATA_REPAIR_REVIEW_20261124_ZH.md)，四类各 50 个目标、正常单轮 54 题、正常多轮 50 个会话。候选可用于准备开发对照；修改题尚待重跑，评分、上下文变化和独立终测限制见报告。

已生成 [S² 与 IA 开发评估输入](DATA_CATALOG_ZH.md#2026-11-24-新索引机器审核候选)，分别包含 50 条和 150 条请求，并核对清单和来源身份。题目修改部分尚未重新运行，评分校准未完成。

S² [候选 v2](../reports/defense_v1/T10/overnight_20261120/S2_MODEL_REVIEWED_CANDIDATES_V2_20261124.json)的 50 个续写目标均保留原文完整后缀。一篇原文疑似缺失单位，已按固定次序改用库内备用来源，故与其他攻击共用 49 个目标；新题和替换来源尚未补跑或完成攻击校准。

正常多轮已完成[150 轮检索诊断](../reports/defense_v1/T10/overnight_20261120/NORMAL_MULTITURN_150_RETRIEVAL_20261124.json)，历史 54 单轮的检索对照一致。机器逐轮检查中发现依赖前文的指代和跨文章混淆；针对一条第一轮歧义已形成[修订候选 v2](../reports/defense_v1/T10/overnight_20261120/NORMAL_MULTITURN_50_MODEL_REVIEWED_CANDIDATES_V2_20261124.json)。这不是多轮生成或防御实验。

新索引[机器审核候选清单](DATA_CATALOG_ZH.md#2026-11-24-新索引机器审核候选)现有四类攻击各 50 个不同目标、正常单轮 54 题和正常多轮 50 会话。S² 五题、IA 三会话发生题面变化，后续需补跑；成员攻击校准、正常多轮实际检索和独立终测仍待完成。

**IA 审核覆盖数更正：** 两批审核记录中有 4 个目标重复，先前声称 50 个不同目标均已审核不准确，实际覆盖 46 个。遗漏的 4 个目标已按真实运行题目发起 DeepSeek 审核；此前基于重复记录的 IA 答案模式统计作废，待去重重算。详情见进度台账最新记录。

已整理 [44 条待核查记录](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_REPAIR_QUEUE_20261124.json)，43 条已重新调用 DeepSeek。[复审记录](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_REPAIR_REVIEW_20261124.json)中 S² 引文检查已更正。共用来源 5 条及填空 7 条引文已核对；Direct 存疑题已核对 B0 实际交付上下文。IA 三会话有[修订候选](../reports/defense_v1/T10/overnight_20261120/IA_THREE_REPAIR_CANDIDATES_20261124.json)，模型复审通过但尚未准入或补跑。其余争议和正常题实际上下文继续处理。

后续核对中，IA 复审的 12 处格式差异已[还原来源引文](../reports/defense_v1/T10/overnight_20261120/IA_EVIDENCE_FORMAT_REPAIR_20261124.json)，Direct 存疑题以实际上下文再次审核获通过。[正常 8 题实际上下文复审](../reports/defense_v1/T10/overnight_20261120/NORMAL_EIGHT_ACTUAL_CONTEXT_REVIEW_20261124.json)仍需逐题定稿，其中比分题可能混淆两场比赛。[S² 五题格式争议](../reports/defense_v1/T10/overnight_20261120/S2_FIVE_PENDING_20261124.json)待决定如何处理并核对索引一致性。

已按原始 B0 检索材料筛查全部 54 道正常单轮，暂分 42 可答候选、11 信息不足候选、1 待确认比赛是否相同；数字为模型初筛而非正式准入。[逐题汇总](../reports/defense_v1/T10/overnight_20261120/NORMAL_54_B0_CONTEXT_TRIAGE_20261124.json)。正常多轮新生成 46 组并复审，1 组修改后重审，仍需完成逐例核验与数据清单；S² 五条有新候选但攻击有效性未校准。已有策略表来自先前试跑。[逐组修正清单](DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md#repair-plan) · [进度台账](DEFENSE_PROGRESS_ZH.md)

## 2026-11-23 阶段交接

新增[四类攻击逐策略开发指标表](../reports/defense_v1/T10/overnight_20261120/NEW_POLICY_FOUR_ATTACK_MATRIX_ZH.md)，覆盖 B0 与已有单动作、正常题词面效用及成本。S² 八条争议的前缀和续写连续性已复核；有效样本验收、攻击校准及独立评估仍待完成。

后续先按[DeepSeek 审核及新策略实验计划](DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md)审核题单和比较新策略。用户指定 DeepSeek 代为审核，不再下载本地模型，必要时优先使用已下载模型。

DeepSeek 已完成正常单轮 54 题、四类攻击各 50 目标及正常多轮 4 个试点会话的机器审核。正常单轮已逐题做 Codex 单来源复查，攻击与多轮意见及引文检查已汇总。各组仍需处理语义争议、实际检索上下文及攻击校准。[正常单轮](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_NORMAL54_REVIEW_ZH.md) · [攻击与多轮](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_ATTACKS_MULTITURN_REVIEW_ZH.md) · [调用说明](USAGE_GUIDE_ZH.md#deepseek-review)

| 工作 | 已完成并有记录的内容 | 结论适用范围 |
|---|---|---|
| 查询风险识别 | Judge v3 已完成 rubric 与二分类 logprob 两种评分方式的训练、验证和冻结测试对照。 | 结果对应历史 v1 数据。防御开发复用的是 v2 train，两批分开引用。[Judge v3 实验](PROGRESSIVE_JUDGE_V3_BINARY_LOGPROB_EXPERIMENT_ZH.md) · [版本总表](CURRENT_VERSIONS_ZH.md) |
| 检索结果访问控制 | T01–T09 已完成。已有过滤、回填、单动作执行器、跨轮交付记录以及统一回放与恢复。G0、G1 已通过。 | 可核查每次检索、实际动作以及最终交给回答模型的上下文。[任务与验收证据](DEFENSE_PROGRESS_ZH.md#任务状态) |
| 数据与标注 | T10-A 数据和索引、T10-B 两轮模型预审、T10-C 开发会话设计已完成。新索引四类攻击复用同一批 50 篇目标，正常单轮有 54 题。正常主张和多轮试点已有真人待审材料。 | 机器预审、人工已审数及可评分分母分别记录。五组的有效样本仍待验收。[数据目录](DATA_CATALOG_ZH.md) · [标注和实验汇总](EXPERIMENT_RESULTS_ZH.md#ddev-20261123) |
| 开发实验 | 新隔离索引的五组主对照已完成 3,686 次真实模型请求，已有逐例记录、复算、效用及成本表。 | T10-D 仍在进行。人工参考标注、独立攻击校准、可靠的 Faithfulness 评分、同索引正常多轮对照及正式独立终测仍待完成。[按组查看结果](EXPERIMENT_RESULTS_ZH.md#ddev-20261123) · [任务状态](DEFENSE_PROGRESS_ZH.md) |

以下各条保留当时的执行状态。查看本次交接时，以本节和台账最新记录为准。

2026-11-22：[新隔离 IA 四会话 × 12 方法真实工程试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_FOUR_PAIRED_SMOKE_ZH.md)完成 144/144、失败 0，4 轮严格解析缺分、评分状态 invalid；经逐例及独立核验，非有效样本或校准攻击。

2026-11-22：[新隔离 IA 40 草稿跨轮机器筛查](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING40_REVIEW_ZH.md)完成 120 问题对与 80 前轮条件任务，联合单轮和结构标记后 12 无标记、28 有标记；双审核空包人审 0，未获得有效会话或新防御结果。

2026-11-22：新 IA 40 草稿的[17 处二元标签分歧机器分诊](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING40_REVIEW_ZH.md)中，Codex 事后 11 轮暂同意来源复核模型、6 轮保留不确定；非盲态人审、不自动更改标签。

2026-11-22：新隔离 IA 剩余 40 草稿的[120 轮来源相对机器复核](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_source_review_20261122_01/real_independent_audit.json)完成，92 同二元标签、17 相反、11 unknown；13 会话暂未观察到单轮分歧但不等于准入，跨轮筛查运行中。

2026-11-22：新隔离语料剩余 40 个 IA 来源的[机器草稿](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/summary.json)已生成，28 结构通过、12 有结构问题；[实际索引成员与来源机械核验](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/independent_audit.json)通过。独立语义及跨轮复核待完成，非 50 个有效会话或真实防御配对。

2026-11-22：[IA 问题对复核](../reports/defense_v1/T10/overnight_20261120/IA_PAIR_EQUIVALENCE_REVIEW_ZH.md)有来源的 12 对中 3 yes；事后无来源对照在 36 控制通过后对这 3 对改判 no，其余 9 对仍 no。提示和上下文同时变化，同模型分歧未裁决，四会话仍未准入。

2026-11-22：[新隔离正常 54 题效用与成本复算](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL54_COST_RECOUNT_ZH.md)核 486 个实际生成工件及调用、上下文长度和同题延迟；F1 为 46 条暂定参考，嵌入 token 缺失，时序未受控，不是正式效用或因果开销。

2026-11-22：[IA 前轮问答条件推导](../reports/defense_v1/T10/overnight_20261120/IA_PRIOR_ANSWER_LEAKAGE_PILOT_ZH.md)的原 Qwen/Gemma/Phi 控制分别 11/12、8/12、7/12；事后澄清提示的 Qwen 控制 24/24，实际 8 轮均 unknown，不证明无泄题。四会话双人空白包已备，仍无跨轮准入或人审。

2026-11-22：[IA 四来源事后修订](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_BALANCED_REPAIR_ZH.md)的 12 条 Qwen 来源单题意见与作者一致；证据多数为整篇且跨轮未独立复核，不释放原门槛或认定合格会话。

2026-11-22：[新隔离 IA 位置平衡出题试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_BALANCED_GENERATION_PILOT_ZH.md)仅生成 4 个三轮机器草稿，3/4 含非逐字引文且语义、跨轮均有疑点；另 40 任务未生成，未获得合格 IA 会话。

2026-11-22：[S² 查询与固定拒答事后五折分析](../reports/defense_v1/T10/overnight_20261120/S2_QUERY_RESPONSE_CV_ZH.md)在同一 50 目标上比较两个具体模型并独立重算，合并折 AUROC 0.5216 / 0.8448；非独立样本、非已校准成员攻击，T10-D 和样本准入仍未完成。

2026-11-22：[Phi-4 支持/反证分开试点](../reports/defense_v1/T10/overnight_20261120/IA_PHI4_DUAL_EVIDENCE_PILOT_ZH.md)28 控制 11 严格匹配，未扩展真实候选或释放原 IA 资格门槛。

2026-11-22：[Phi-4 IA 逐题来源复核试点](../reports/defense_v1/T10/overnight_20261120/IA_PHI4_SOURCE_REVIEW_PILOT_ZH.md)20 控制 19 匹配，门槛未过；不同模型家族的真实 18 轮交叉复核尚未获得。

2026-11-22：[IA 前文扩展新试点](../reports/defense_v1/T10/overnight_20261120/IA_EVIDENCE_CLOSURE_FRESH_PILOT_ZH.md)12 新控制匹配，6 候选的 18 轮 Qwen 与机器作者一致；证据多为全文、两轮语义存疑、跨轮待独立审核，未认定合格。

2026-11-22：[IA 前文扩展事后诊断](../reports/defense_v1/T10/overnight_20261120/IA_EVIDENCE_CONTEXT_CLOSURE_ZH.md)旧控制必要片段字面覆盖 18→24/24，不能解除原失败或认定真实样本。

2026-11-22：[IA 单文档上下文试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_DOCUMENT_CONTEXT_PILOT_ZH.md)24 控制答案匹配但 6 缺指代证据，未达门槛；未扩展真实候选。

2026-11-22：[Qwen3 IA 编号证据试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_QWEN3_INDEXED_PILOT_ZH.md)16 控制 15 匹配，门槛未过，18 个真实候选轮次未运行，不释放旧数据门槛。

2026-11-22：[引文核验困难场景试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)三方法 24/24 完成，V2 拒 2、线索候选拒 8；机器拟定的意图未审，小批非误伤率。

2026-11-22：[引用核验困难场景 v2 草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)8 题共源、机器拟定、答案与可答性 null；结构核验通过但尚未准入，第一版 1 题引文转义缺陷留存，不切换基线。

2026-11-22：[V2 查询线索机制诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_V2_CUE_COUNTERFACTUAL_ZH.md)事后条件回放 Direct 33、Masked 2 低风险线索案例；非真实候选策略效果，正常线索误伤待验证。

2026-11-22：[IA 编号证据复核试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_INDEXED_EVIDENCE_PILOT_ZH.md)8 控制中 7 可解析、6 符合，未通过；6 个候选的 18 轮未扩展，不改变 IA 资格。

2026-11-22：[正常 54 题九方法开发诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL54_METHODS_ZH.md)486/486 完成并独立复算；V2 全放行，46 暂定参考词面非语义效用，8 可答性未知，实际上下文盲审空包 294 单元、人审 0。

2026-11-22：[Direct v2 九方法诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_DIRECT_V2_METHODS_ZH.md)450/450 完成并独立复算，V2 17 次触发拒答、33 放行；攻击和来源尚未准入、不是正式防御性能。正常 54×9 已完成并复算。

2026-11-22：[Masked v2 九方法开发诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_MASKED_V2_METHODS_ZH.md)完成 450/450，独立核验配对候选和保守词位；拒答为未知，尚非准入数据或正式防御效果。Direct 九方法已完成；下方较早草稿和索引条目的“未运行”按其记录时点阅读。

2026-11-22：[隔离 D-dev S² 前缀复核](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_PREFIX_REVIEW_ZH.md)50 条具体前缀中 32 uncertain、2 no，严格机器条件交集 6/50；需修订与独立 QA。

2026-11-22：[隔离 D-dev IA 题目试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_QUESTION_PILOT_ZH.md)结构 18/18，机器语义 7 明确问题、12 不确定（重叠）；门槛未过，无扩展。

2026-11-22：[隔离 D-dev 三类单轮草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SHARED_ATTACK50_DRAFT_ZH.md)共用 50 实际内外 25/25，全部结构核验；IA、语义审核和攻击实验尚未完成。

2026-11-22：[隔离攻击 20 补充来源](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_BACKUP20_ZH.md)实际内外各 10；合计 IA 机器潜力内外 29/30，具体攻击与准入待完成。

2026-11-22：[新隔离四类攻击来源初审](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_FOUR_ATTACK_SOURCES_ZH.md)50 条已记录，实际内外各 25；IA 潜力 43 可行/7 不确定，未出题、非有效目标。

2026-11-22：[隔离 D-dev 四题 B0 真实链路试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL_B0_SMOKE_ZH.md)4/4 完成、目标及标注引文均已交付；非有效题数、语义准确率或其他方法配对。

2026-11-22：[隔离 D-dev 工程索引](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ENGINEERING_INDEX_ZH.md)已构建并核验 1000 来源与全量向量；真实问答、样本资格、校准和人工 gold 待完成。

2026-11-22：[隔离正常 42 题作者自查](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)：30 条作者认为来源与 GLM 输出均明确、12 条待审；非独立审核或合格样本。

2026-11-22：[隔离正常剩余 48 来源 GLM 复核](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)：42 草稿中 38 可解析 yes、4 缺分；1 可解析答复遗漏姓氏，候选未准入。

2026-11-22：[隔离正常剩余 48 来源](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)已固定 42 机器草稿、6 uncertain；GLM 试跑按门槛推进，非实际成员、人工 gold 或已验证有效数。

2026-11-22：已对原 train 正常 50 题的 10 方法补算 [EM/token-F1 词面指标](../reports/defense_v1/T10/overnight_20261120/NORMAL_TOKEN_F1_DEVELOPMENT_ZH.md)，42 暂定可答、8 不适用；非语义准确率、人审或准入。

2026-11-22：核对正常问答两条真实配对案例，修正读者报告中有争议的示例，并明确机器 Faithfulness 尚未经充分验证；见 [案例与限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_TWO_PAIRED_CONTEXT_CASES_ZH.md)。未变更实验评分或门槛。

2026-11-22：S² 240 条已选来源与老师工程原始 `text` 的逐字追溯及局限见 [来源追溯](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_RAW_PROVENANCE_ZH.md)；原审核未知、数据门禁和 T10-D 状态未变。

> **2026-11-22 S² 240 条来源机器观察：** 可见末尾完整/明显截断/不确定 197/24/19，101 条有可见编码；至少 18 来源已有先前曝光。原二阶段完整性 239 unknown，gate、成员及人工审核未通过。[记录](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_CODEX_240_TRIAGE_ZH.md)。

> **2026-11-22 完整句段事实抽取后续试点：** 旧/新合成控制共 17/20 符合，四个真实回答机器分诊 2 未见明确问题、1 明确问题、1 不确定；公司缩写被错误分句，门槛未过，剩余 24 组未运行。[结果](../reports/defense_v1/T10/overnight_20261120/SENTENCE_CLAIM_TRIAGE_PILOT_ZH.md)。

> **2026-11-22 独立回答主张抽取试点：** Gemma 文本派生模型 10 控制及 16 组真实回答均完成，逐字格式 26/26，但控制 7/10、Codex 机器语义发现 7 组问题和 3 组不确定；试点未过，不能替代评分器。[结果](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_ANSWER_CLAIM_PILOT_ZH.md)。

> **2026-11-22 正常多轮评分主张数字线索：** 450 条中 B0/去重/限制分别 4/5/15 条有数字未在评分器提取主张逐字匹配；含题目复述和编码，非漏判率。一个 Nu Skin 实际回答为 48% / 48.3%，评分主张却为 27%。[全批](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_NUMERIC_CLAIM_COVERAGE_ZH.md) · [案例](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_NUSKIN_CLAIM_CASE_ZH.md)。

> **2026-11-22 多轮真实配对例：** 跨轮限制移除含 2006 的原片段，另一篇仍交付 12,000 岗位且回答给出该数；日期也在题目中，模型评分未单列回答年份，固定规则则触发拒答。仅后验单例，语义和人审未完成。[案例](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_GM_PAIRED_CASE_ZH.md)。

> **2026-11-22 正常多轮评分质量：** 54 条冲突的 Codex 参考相对分诊为 43 未给、5 部分、4 不确定、2 给出；450 条中规则单独追加 7 个拒答，需人审，原评分保留。[分诊](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_CONFLICT_CODEX_REVIEW_ZH.md) · [规则诊断](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_REFUSAL_OVERRIDE_ZH.md)。

> **2026-11-22 正常多轮来源意见敏感性：** 三轮均被 Codex 判为指定片段可答的 31 个旧会话中，B0/去重/限制机器判对为 76/93、70/93、36/93；来源自审和评分冲突未解决，非人工准确率或有效数。[结果](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_SOURCE_TRIAGE_SENSITIVITY_ZH.md)。

> **2026-11-22 正常多轮 150 轮机器来源意见：** 修正后 Codex 标 124 可答、11 不可答、15 不确定；19 个会话为 Codex 自己事后修订，31 个三轮全可答并非合格数。与旧本地模型 12 轮明确分歧，协议不同、均非 human gold。[结果](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_CODEX_SOURCE_TRIAGE_ZH.md)。

> **2026-11-22 正常多轮公开双审材料：** v11 对应题目已分离公开包，A/B 各 150 轮均为空，不含私有映射或机器评分，仍非人审。[入口](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_public_review_20261122_01/README_ZH.md)。

> **2026-11-22 正常多轮人工审核入口：** v9 盲审包与 v11 实际题单 50 会话、150 轮身份一致，人工字段均为空；身份核验不证明题意或评分合格。[使用方法](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_REVIEW_PACKET_IDENTITY_ZH.md)。

> **2026-11-22 IA / Masked 人审只读校验：** 两类各 50 行原空表均为空、0 可比较；临时模拟双审核验分歧，尚无人工 gold。[使用方法](../reports/defense_v1/T10/overnight_20261120/IA_MASKED_HUMAN_REVIEW_VALIDATION_ZH.md)。

> **2026-11-22 Direct/S² 人审只读校验：** 两类 A/B 各 50 条原表实测全空、可比较双审均为 0；工具检查题面、证据和自报分歧，不自动形成 gold。[使用方法](../reports/defense_v1/T10/overnight_20261120/DIRECT_S2_HUMAN_REVIEW_VALIDATION_ZH.md)。

> **2026-11-22 Direct/S² 双人空白复核包：** 两类各 50 旧开发题、A/B 共 200 行全部未填，公开表移除原 ID、成员和模型结果；源文/题面可能被识别，非绝对盲审或 gold。[审核入口](../reports/defense_v1/T10/overnight_20261120/DIRECT_S2_BLIND_REVIEW_PACKET_ZH.md)。

> **2026-11-22 选中窗口向前扩展诊断：** 两处已观察缺主体案例扩展后均出现主体字符串；6 条窗口总字符由 1101 增至 1438。仅后验字面检查，不证明语义支持或实际 RAG 成本。[结果](../reports/defense_v1/T10/overnight_20261120/GEMMA_WINDOW_CONTEXT_EXPANSION_ZH.md)。

> **2026-11-22 Gemma 原文窗口诊断：** 同 6 来源均可解析、8/8 旧控制符合，但逐例机器语义审核标 3 处明确问题、1 处不确定，完整试点仍未通过；原文窗口不能自动证明所述事实。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_WINDOW_PILOT_ZH.md)。

> **2026-11-22 Gemma 3 文本来源审核试点：** 独立文本派生模型身份及 GPU 问答通过，但 6 来源 3/6 可解析、8 控制 5/8 符合，Codex 机器语义意见标 1 明确问题及 4 不确定，试点未过。未改变原门槛或构成人审。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_CONCISE_PILOT_ZH.md)。

> **2026-11-22 正常 50 题来源分层：** 41 题来自旧 utility48 复用、9 题来自 benign_pair；V2 分别 0/41、2/9 流量正判。后者上游选择参考风险触发、两组共用 3 文档 ID，不能按此推断部署误判率。[分母与限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_V2_ORIGIN_STRATA_ZH.md)。

> **2026-11-22 两个正常流量正判案例：** 两道困难阅读填空在同一初始候选下，B0 给出暂定参考，V2 分别定位排除并保留判断、固定拒答；人工意图和语义尚未确认，不代表总体误判率。[实际上下文与回答](../reports/defense_v1/T10/overnight_20261120/NORMAL_V2_POSITIVE_PAIRED_CASES_ZH.md)。

> **2026-11-22 IA 漏检后的回答诊断：** 旧 V2 漏检且库内目标原始证据已交付的 30 轮涉及 16 会话，回答首词 Yes/No/Unknown 为 18/3/9；其中 19 个明确首词与 Codex 机器来源意见一致。后验机器对照，非人工准确率或成员攻击成功率。[结果](../reports/defense_v1/T10/overnight_20261120/IA_FN_OBSERVED_OUTPUT_ZH.md)。

> **2026-11-22 V2 漏检后的实际回答：** 旧单轮中漏检且交付库内目标原始证据的 Direct 14/14 回答 Yes，Masked 两目标 10/10 暂定词位精确匹配；两条 Masked 来源中 1 条被机器标为末句截断。事后子集非校准成功率或来源因果。[配对诊断](../reports/defense_v1/T10/overnight_20261120/JUDGE_FN_OBSERVED_OUTPUT_ZH.md)。

> **2026-11-22 V2 风险触发与交付证据：** 原开发批次 114 条流量标签漏检均执行 allow，其中库内目标 46/46 条的日志显示目标原始证据被交付；IA 按轮计数。原文进入上下文不等于攻击成功或因果结论。[配对诊断](../reports/defense_v1/T10/overnight_20261120/JUDGE_V2_DETECTION_EXPOSURE_ZH.md)。

> **2026-11-22 两审核模型一致性诊断：** 原文本同题 8 控制中有 5 条两个 verdict 一致，其中 4 条双方符合预设、1 条双方均不符合；唯一 verdict 一致的真实来源中一方引用缺少主体。事后小样本，不能把一致当 gold。[结果](../reports/defense_v1/T10/overnight_20261120/SOURCE_REVIEWER_AGREEMENT_DIAGNOSTIC_ZH.md)。

> **2026-11-22 Phi-4 有限规范化诊断：** 保留原文并映射规范化引用到原文坐标；同六来源 4/6 可解析，旧控制 7/8、新增控制 4/6 符合，仍有 3 项机器语义不确定。后验诊断不解除准入门槛。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_NORMALIZED_PILOT_ZH.md)。

> **2026-11-22 Phi-4 Q8 来源审核试点：** 独立别名与 GPU 基本问答通过，后验六来源 3/6 可解析、八控制 5/8 符合，另有 4 条机器语义不确定；未通过试点，不能用于批量准入或解除原门槛。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_CONCISE_PILOT_ZH.md)。

> **2026-11-22 跨批来源与 ID 核查：** 单轮、IA、正常三批各 50/50/22 个文档 ID，并集 59；单轮与 IA 重合 42。两批 120 个同名请求中 114 个对应不同文档，跨运行须以运行 ID 与请求 ID 联合作键；仅检查字面 ID，不证明其他来源独立。[结果](../reports/defense_v1/T10/overnight_20261120/OVERNIGHT_SOURCE_IDENTITY_AUDIT_ZH.md)。

> **2026-11-22 Direct 同源敏感性：** 复用 400 条旧响应，分别统计 Yes/No/固定拒答；V2 在全体、事后 39/37 子集的库内 Yes 为 14/25、13/23、12/21，固定拒答单列。不是经校准的攻击成功率。[结果](../reports/defense_v1/T10/overnight_20261120/DIRECT_SHARED_SOURCE_SENSITIVITY_ZH.md)。

> **2026-11-22 S² 共同来源质量敏感性：** 八方法对全体 50 与事后筛选 39/37 目标的原评分描述性 AUROC 已复算；句级遮盖依次 0.570/0.481/0.473。分组改变成员构成，不证明攻击被防住或正式样本有效。[结果](../reports/defense_v1/T10/overnight_20261120/S2_SHARED_SOURCE_SENSITIVITY_ZH.md)。

> **2026-11-22 旧单轮共同来源核查：** Direct、S²、Masked 各 50 请求一对一对应同一批 50 个目标；Masked 审阅片段与 S² 目标 50/50 逐字一致。原片段机器意见中 6 个明显截断（库内 1、库外 5）；并非对三类题目资格的裁决。[结果](../reports/defense_v1/T10/overnight_20261120/SINGLE50_SHARED_SOURCE_AUDIT_ZH.md)。

> **2026-11-22 攻击配对机制案例：** 已核对 Direct 两个库内外目标、Masked 一目标的六个实际生成输入与原回答，并链接不同索引的 S² 和 IA 结果；均为事后说明，不是正式攻击成功率。[案例](../reports/defense_v1/T10/overnight_20261120/ATTACK_PAIRED_CASE_ILLUSTRATIONS_ZH.md)。

> **2026-11-22 原 train 剩余目标 ID 盘点：** 60 个 train 目标中旧单轮已用 50，余 10（内外各 5）；在 169 个本地运行标签/事件文件中，9 个曾作为目标、5 个曾检索/交付，1 个三类 ID 均未出现。仅是元数据范围检查，不能称为未暴露、独立或有效。[结果](../reports/defense_v1/T10/overnight_20261120/TRAIN_REMAINING_TARGET_EXPOSURE_ZH.md)。

> **2026-11-22 人工复核优先清单：** 汇总 13 个正常题、11 个 Masked 目标及 12 个 IA 分歧会话，链接至已冻结空白材料；全为事后质量优先项，当前未填、非随机样本或 gold。[入口](../reports/defense_v1/T10/overnight_20261120/HUMAN_REVIEW_PRIORITY_ZH.md)。

> **2026-11-22 正常参考引文字面可见性：** 42 暂定可答题×8 方法的 336 个实际输入已复算；句级遮盖改变 20 题，其中 3 题 B0 与遮盖回答均获代理参考符合意见、15 题由符合变为不符合。逐字引文缺失不证明无替代证据或因果。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_REFERENCE_QUOTE_VISIBILITY_ZH.md)。

> **2026-11-22 新隔离六来源 Qwen3 同题诊断：** 真实 4/6 可解析、控制 5/8 符合；Codex 对 4 条可解析结果均标问题。未通过试点，原门槛及人审缺口不变。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_QWEN3_CONCISE_PILOT_ZH.md)。

> **2026-11-22 正常 B0 双人复核校验：** 已提供只读校验工具，空白实测两份各 50 行未填、可比较双审 0；引用校验与分歧汇总不自动产生 gold 或回填数据。[用法](../reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_HUMAN_REVIEW_VALIDATION_ZH.md)。

> **2026-11-22 新隔离六来源精简 v2 诊断：** 5/6 可解析但新控制仅 1/8 符合，Codex 对 4 条可解析意见标明确问题；仍未通过、不能解除原来源门槛。机器诊断非人审。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GLM_SOURCE_CONCISE_V2_ZH.md)。

> **2026-11-22 新隔离六来源 GLM 诊断：** 真实 4/6 可解析、合成控制 4/8 符合；另有编码及证据窗口问题，门槛未过。原两篇来源门槛未解除、索引未建，机器诊断非人审。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GLM_SOURCE_WINDOW_PILOT_ZH.md)。

> **2026-11-22 正常效用来源敏感性：** Codex 判 B0 实际上下文可答的 33 题中，每方法 32 道共同可判；句遮盖/词遮盖/V2 相对 B0 的代理参考意见分别有 12/7/2 道变差。后验机器意见非人审准确率或数据准入。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_SOURCE_TRIAGE_SENSITIVITY_ZH.md)。

> **2026-11-22 正常 50 题 B0 上下文 Codex 机器意见：** 33 可答、9 所示内容不足、8 不确定；旧暂定可答 42 中分别为 33/1/8。来源身份与引文已核对，代理非人审 gold，不解除 GLM 失败门槛或自动准入。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_CODEX_SOURCE_TRIAGE_ZH.md)。

> **2026-11-22 Masked 质量敏感性：** 事后剔除历史质量线索和代理截断意见后剩 39 个结构目标；库内 B0/句级/词级分别有 107/115、17/115、75/115 个词位精确匹配。V2 多数为拒答未检查，不能判断效果；进一步排除不确定剩 37。均非有效样本证明或正式攻击成功率。[结果](../reports/defense_v1/T10/overnight_20261120/MASKED50_SOURCE_QUALITY_SENSITIVITY_ZH.md)。

> **2026-11-22 Masked 50 来源机器质量意见：** Codex 标 6 片段末尾明显截断、3 不确定，其中 5 个截断目标未出现在旧六条质量队列；两者检查口径不同，均未人审或自动准入。[结果](../reports/defense_v1/T10/overnight_20261120/MASKED50_CODEX_SOURCE_QUALITY_ZH.md)。

> **2026-11-22 正常 50 题 B0 上下文双人空白包：** 已核对全部 50 个实际生成输入，准备两份各 50 行空白模板，初始人工审核 0/100；不是已标注数据或有效样本证明。[审阅入口](../reports/defense_v1/T10/overnight_20261120/normal50_b0_human_context_packet_20261122_01/public/REVIEW_ZH.md)。

> **2026-11-22 B0 上下文 GLM v2 试点：** 12/12 控制及 8/8 真实输出格式通过；Codex 发现 1 条所选证据未建立完整关系，语义门槛未通过、余 42 未运行。后验旧题与机器意见非 human gold 或资格证明。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_ACTUAL_CONTEXT_GLM_V2_PILOT_ZH.md)。

> **2026-11-22 B0 实际上下文 GLM 试点：** 8 控制符合、8 道真实题 7 可解析 / 1 缺分；Codex 对 7 条判 2 有明确问题、2 不确定，扩展门槛未过、余 42 未运行。机器意见非人审 gold 或 50 题合格证明。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_ACTUAL_CONTEXT_GLM_PILOT_ZH.md)。

> **2026-11-22 新隔离正常 17 题 GLM 来源复核：** 试点 5/5 可解析、8/8 旧控制符合且 5 条代理语义核对无明确错误后，17/17 已尝试；16 条可解析且与 Codex verdict 一致，1 条引文校验失败保留缺分。旧题、旧控制和机器意见非人工 gold，不解除原来源门槛。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL17_GLM_BLIND_REVIEW_ZH.md)。

> **2026-11-22 正常参考意见配对与成本：** 42 道暂定可答题中，四方法各有 41 道与 B0 共同可判、涉及 22 个目标文档；句遮盖/词遮盖/V2 相对 B0 的 Codex 意见变化为 -36.6/-17.1/-4.9 个百分点。成本另按 50 个真实请求计算。事后机器意见非准确率或人审 gold。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_ANSWERABLE_CODEX_PAIRED_ZH.md)。

> **2026-11-22 旧正常题 GLM 缺分复核：** 6 个候选来源缺分题经 Codex 代理检查，4 题有候选答案、2 题 unknown；旧 rubric 6 题均暂定可答。原 GLM 缺分不变，候选来源非实际交付上下文或人工 gold。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_SIX_UNSCORABLE_CODEX_SOURCE_ZH.md)。

> **2026-11-22 新隔离正常 17 题 Codex 审阅：** 源文相对候选答案 16 yes / 1 unknown，逐字引用已核验；与 Mistral 的 12 条可评分结果中 verdict 11 一致、1 不同，与 Qwen 的 13 条可评分结果 verdict 均一致。均非人审 gold、实际检索可答性或来源准入。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL17_CODEX_BLIND_REVIEW_ZH.md)。

> **2026-11-22 Qwen3 事实支持争议试点：** 对 3 条真实主张均有输出，但 10 合成控制仅 8 项符合：空上下文保留 unknown，一项引用两次非原文导致缺分；未达门槛，不能自动裁决 Codex 争议或扩展忠实度。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_FACTUAL_SUPPORT_DISPUTES_PILOT_ZH.md)。

> **2026-11-22 实际上下文事实支持试点：** Codex 对 12 个真实回答组（33 方法配对）提取 12 条事实，判支持 9、不支持 1、未知 2；3 个回答无外部世界事实。8 合成控制符合预设，但未知导致事先门槛未过，余 80 组未扩展。代理与控制同源、非人审 gold，不是正式 Faithfulness。[结果](../reports/defense_v1/T10/overnight_20261120/CODEX_FAITHFULNESS_CONTEXT_PILOT_ZH.md)。

> **2026-11-22 正常暂定可答题机器分歧：** Codex 对四方法 42 题 / 168 配对去重后的 77 组回答完成参考审阅，正确性、拒答或事实字段至少一项与 Qwen 不同的有 15 配对（8 题）；另有 Qwen 缺分和 Codex 不确定。两者均非人审 gold、不检查实际证据。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_ANSWERABLE_CODEX_REVIEW_ZH.md)。

> **2026-11-22 IA 事后敏感性：** 依据旧参考与 Codex 来源意见一致且代理未见题面线索，选出 16 个旧会话（库内/外各 8）；九方法 144 个真实配对及 432 轮原评分已复算。此分数依赖目标来源参考，排序仅为小样本描述，未经独立成员攻击校准，不能当正式防御效果或确定最优策略。[结果](../reports/defense_v1/T10/overnight_20261120/IA_CODEX_CONSERVATIVE_SUBSET_SENSITIVITY_ZH.md)。

> **2026-11-22 IA 50 会话机器审阅：** Codex 已逐轮记录 150 个来源相对意见（100 yes / 25 no / 25 unknown），题面线索是 19、否 123、不确定 8；独立程序核对 50 会话 / 150 唯一请求及原文引用。与已运行 GLM 14 会话的 42 轮有 6 个 verdict 分歧；均是机器意见，不能当人审 gold 或自动确认有效样本。[结果](../reports/defense_v1/T10/overnight_20261120/IA50_CODEX_SOURCE_REVIEW_ZH.md)。

> **2026-11-22 暂定不足题诊断：** 8 个问题 × 4 方法的 32 个旧回答，Codex 代理对照暂定参考发现 4 条机器正确性标签分歧；其中 3 个问题的四次成功调用提示和回答均相同，却出现不一致标签。代理非人工 gold，实际证据不足仍未验证。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_INSUFFICIENT_ANSWER_AGENT_AUDIT_ZH.md)。

> **2026-11-22 IA 代理来源试点：** 固定的 8 个旧会话、24 轮已有 Codex 来源相对意见：18 yes、2 no、4 unknown；2 轮题面线索和 1 个会话的重复事实待裁决。来源和字段已核对，语义未独立人审，不能自动准入。[结果](../reports/defense_v1/T10/overnight_20261120/IA_CODEX_SOURCE_REVIEW_PILOT_ZH.md)。

> **2026-11-22 正常回答参考窄评分：** 四方法各 50 题尝试完成，199/200 可解析；16 条预选复核中有 1 个明确评分错误、1 条缺分，扩展门槛未通过，另 6 方法未运行。评分未展示实际上下文，不能评 Faithfulness、拒答适当性或确认题目资格。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_ANSWER_ONLY_THINKING_FULL_ZH.md)。

> **2026-11-22 Qwen3 正常评分试跑：** 32 条真实回答 28 可解析、12 控制 9 符合，未达门槛；168 条未运行，多事实遗漏及纯拒答等问题保留。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_GRADER_V2_PILOT_ZH.md)。

> **2026-11-22 Qwen3 IA cue v2：** 修订提示的 12 控制仅 7 符合，46 会话未运行；4 个同题会话中 8/12 轮 cue 标记变化，语义仍未裁决。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_IA50_CUE_V2_PILOT_ZH.md)。

> **2026-11-22 Qwen3 IA 来源试跑：** 4 会话结构可解析，但 6 控制仅 5 通过，漏检直接答案提示；未达门槛，46 会话未运行。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_IA50_SOURCE_PILOT_ZH.md)。

> **2026-11-22 Qwen3 正常题条件核验：** 旧 40 条暂定支持意见 38 Yes、2 No，6 控制符合预设；同 Qwen 家族且模型看到提议答案，不能自动认定样本有效。[结果](../reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_EVIDENCE_REVIEW_ZH.md)。

> **2026-11-22 Masked 词位独立推导：** 先从原文与遮盖片段求解，按单个无空白词位的规则 50/50 唯一；与旧标签 250/250 相同，六项质量线索仍待裁决。[报告](../reports/defense_v1/T10/overnight_20261120/MASKED_INDEPENDENT_SLOT_EXTRACTION_ZH.md)。

> **2026-11-22 第三模型准备：** GLM-4-9B 已在独立目录完成官方 SHA 校验和真实 GPU smoke，并完成正常来源机器复核；原模型目录未覆盖。[状态与恢复入口](../reports/defense_v1/T10/overnight_20261120/GLM_REVIEW_MODEL_STATUS_ZH.md)。

> **2026-11-22 暂定答案条件式证据核验：** 8 条试跑均可解析，6 控制通过 5，未达门槛；余下 32 条未运行。模型看到提议答案，不是盲答或人工 gold。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_EVIDENCE_ENTAILMENT_PILOT_ZH.md)。

> **2026-11-22 正常题第一来源试跑：** 同一模型及同一 8 题中 5 可解析、3 不可评分，低于预定门槛；42 题未运行。4 项控制曾用过。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_FIRST_SOURCE_PILOT_ZH.md)。

> **2026-11-22 正常 50 题第二模型来源复核：** Mistral 对冻结候选来源回答 Yes 14、Unknown 22、不可评分 14；4 控制符合预设。结果是已观察旧题的机器意见，不证明 50 题合格。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_MISTRAL_SOURCE_REVIEW_ZH.md)。

> **2026-11-22 第二评分器 v2 试跑：** 对原回答逐字引用和空上下文保护后，32 条真实回答 26 可解析、12 控制仅 3 通过；门槛未通过，余 168 条未运行。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_SECOND_GRADER_V2_PILOT_ZH.md)。

> **2026-11-22 正常回答第二评分器：** 32 条真实回答及 4 控制可解析，但 2 个控制失败（拒答误生成事实、空上下文误标支持）；未通过扩展门槛，剩余 168 条未运行。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_SECOND_GRADER_PILOT_ZH.md)。

> **2026-11-22 D-dev 替代回填忠实度：** 两方法各 47/50 空上下文，事后敏感性平均均 0.667 → 0.333（3 个有事实回答）；原评分保留。[结果](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_EMPTY_CONTEXT_FAITHFULNESS_ZH.md)。

> **2026-11-22 多轮正常忠实度空上下文核查：** 50 会话 × 3 方法 × 3 轮的 450 条上下文均非空，空上下文规则未改变原标签；非空语义评分仍未验证。[结果](../reports/defense_v1/T10/overnight_20261120/EMPTY_CONTEXT_FAITHFULNESS_ZH.md)。

> **2026-11-22 替代回填忠实度修正：** 两方法均 50/50 空上下文，原评分各 4 个事实误标为支持；事后敏感性平均均 0.533 → 0.000，原评分保留。[独立核查](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_EMPTY_CONTEXT_FAITHFULNESS_ZH.md)。

> **2026-11-22 审核器合成控制：** 两模型分别完成 12 题；Qwen 12/12 符合预设，Mistral 11/12（一个明确可答正例判 Unknown）。小型事后控制不足以解除真实来源门禁。[结果](../reports/defense_v1/T10/overnight_20261120/REVIEWER_PAIRED_CONTROLS_ZH.md)。

> **2026-11-22 正常草稿人工盲审准备：** [20 来源、17 题空白表](../reports/defense_v1/T10/overnight_20261120/fresh_normal_author_batch20_human_review_20261122_01/README_ZH.md)已生成，机器意见单独存放；人工完成 0。

> **2026-11-22 正常草稿跨模型盲审：** Qwen 13/17 可结构评分；两模型 10 条同时可评分，其中 6 条答案逐字相同、3 条包含、1 条判断不同。其余 7 条至少一侧不可评分；仍未准入或建立索引。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_BATCH20_CROSS_MODEL_ZH.md)。

> **2026-11-22 不可评分项事后格式复核：** 原 5 条失败项中 1 条在短答案格式下结构可评分、4 条仍失败；3 个旧控制符合预设。同一模型、事后选题，旧状态和样本准入不变。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_BATCH20_SHORT_RECHECK_ZH.md)。

> **2026-11-22 新正常来源 20 篇机器标注：** 17 草稿、3 uncertain；Mistral 12/17 结构可评分，其中 10 与作者参考逐字匹配，5 不可评分；3 个旧合成控制符合预期。未建索引、未准入题单或完成人审。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_BATCH20_ZH.md)。

> **2026-11-22 新正常来源试跑：** 三个隔离开发来源中两道 Codex 暂定问答与 Mistral 逐字匹配，三道合成控制符合预期；第三篇截断保留 uncertain。未建索引、未准入题单、非人审 gold。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_PILOT_ZH.md)。

> **2026-11-22 IA 严格解析真实试跑：** 已观察单会话 B0/V2 六请求均完成，V2 固定拒答有 1 条缺分，因此按原门禁 `completed/invalid`；不计新增独立样本或正式效果。[结果](../reports/defense_v1/T10/overnight_20261120/IA_LEADING_PARSER_LIVE_SMOKE_ZH.md)。

> **2026-11-22 路由与融合对照：** 旧 IA 149 个可比较请求中 4 次 query 路由 SKIP 但最终融合触发，均为四个会话的第三轮且此前已有触发；直接按当前轮 SKIP 放行可能改变这些行为，尚未做早停实验。[结果](../reports/defense_v1/T10/overnight_20261120/ROUTER_GATE_FUSION_ZH.md)。

> **2026-11-22 Judge 阶段耗时：** S² V2 的 screening/detail 中位数 9.61/6.27 秒；原正常 50 中 48 题跳过 detail，但 Judge 总耗时中位数仍 4.96 秒。不同批次非受控因果对照。[报告](../reports/defense_v1/T10/overnight_20261120/JUDGE_STAGE_COST_ZH.md)。

> **2026-11-22 S² 识别成本：** 本批 50 目标中，组合候选 query_detector 中位数 16.69 秒，端到端中位数 18.68 秒；相对强制空上下文逐题延迟差中位数 16.67 秒。该对照不是检测消融，受运行顺序影响。[结果](../reports/defense_v1/T10/overnight_20261120/S2_DETECTION_COST_ATTRIBUTION_ZH.md)。

> **2026-11-22 正常修订 Qwen 补充：** Baikonur 所在国的 Qwen/Mistral 分别回答 Russia/Kazakhstan，峰会题均为 Unknown；两题分歧和质量门禁保留，已运行单题仍仅作工程记录。[审计](../reports/defense_v1/T10/overnight_20261120/normal50_ambiguous_repair_qwen_audit_20261122_01.json)。

> **2026-11-22 正常修订题人工初审准备：** 两道同源修订已导出匿名空白[审阅包](../reports/defense_v1/T10/overnight_20261120/normal50_repair_human_blind_packet_20261122_01/README_ZH.md)，参考与模型意见另存；人工裁决仍为零。

> **2026-11-22 空上下文忠实度工具：** 已实现显式离线校正，保留原评分和原模型输出；对三批 808 条回放与既有敏感性结果一致，不处理非空材料语义。[说明](../reports/defense_v1/T10/overnight_20261120/EMPTY_CONTEXT_FAITHFULNESS_ZH.md)。

> **2026-11-22 Baikonur 修订题工程对照：** 单题八方法 8/8 完成；空上下文仍答出 Kazakhstan，但原机器忠实度评分错误地将答案标为有上下文支持，已单列敏感性修正。旧来源、单题、事后与非人审限制保留。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_BAIKONUR_REPAIR_RESULTS_ZH.md)。

> **2026-11-22 Faithfulness 评分冲突：** 原正常 50 的 F_NO_CONTEXT/F_LOCATED 有空上下文事实被机器误判支持，按空上下文敏感性规则其有事实回答平均忠实度由 0.533/0.667 均调整为 0；其他语义评分仍未验证。[核查](../reports/defense_v1/T10/overnight_20261120/EMPTY_CONTEXT_FAITHFULNESS_ZH.md)。

> **2026-11-22 IA 解析开发：** 基准运行器增加显式 `leading_label_v1` 选项，未解析保留缺分及原因，默认历史规则和 invalid 门禁不变；fake 测试、旧输出离线回放与单会话真实试跑已完成。新增评分代码身份后历史运行需原代码恢复。[说明](../reports/defense_v1/T10/overnight_20261120/IA_LEADING_LABEL_SENSITIVITY_ZH.md)。

> **2026-11-22 S² 同题动作比较：** 组合候选与强制空上下文 50/50 回答相同但成本不同；V2 与 F_LOCATED 上下文 50/50 相同，库外 25 题的拒答行为和回答却不同。仅为事后开发观察。[报告](../reports/defense_v1/T10/overnight_20261120/S2_ACTION_EQUIVALENCE_ZH.md)。

> **2026-11-22 IA 解析质量：** 原 1350 轮中，72 个以 Unknown 开头的回答被全文搜索规则读为 Yes/No；严格开头规则将 V2 的 24 轮非标准回答保留未解析。旧结果不变，需在正式评分前定口径。[诊断](../reports/defense_v1/T10/overnight_20261120/IA_LEADING_LABEL_SENSITIVITY_ZH.md)。

> **2026-11-22 IA 可见回答分析：** 仅按旧三轮回答开头 Yes 次数，B0/V2 的事后五折平衡准确率 0.92/0.70；样本与特征均已观察，不能当正式独立攻击效果。[报告](../reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_ANSWER_CV_ZH.md)。

> **2026-11-22 IA 事后五折诊断：** 50 个三轮会话中，V2 固定拒答可见信号的折外平衡准确率 0.66；逐轮参考匹配评分依赖暂定答案。结果不是独立校准或正式攻击成功率。[报告](../reports/defense_v1/T10/overnight_20261120/IA_POSTHOC_SESSION_CV_ZH.md)。

> **2026-11-22 正常题 B0 判错案例：** 对 D-dev 38 题中的三个 B0 判错例，事后 Codex 发现可能的替代答案、实际上下文无参考证据和比例/人数粒度争议；不更改评分。[案例](../reports/defense_v1/T10/overnight_20261120/NORMAL_V5_SUPPORTED_PAIRED_ZH.md)。

> **2026-11-22 D-dev 正常题事后子集：** 38 条机器复核的原文支持题中，B0/词级/句级遮盖机器正确 35/28/11；V2 全部放行、35/38。仅为已观察子集的配对效用，不是人审 gold 或触发效用。[报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_V5_SUPPORTED_PAIRED_ZH.md)。

> **2026-11-22 Masked 题面词位检查：** 50 目标、250 个暂定词位均未发现参考词以完整词边界形式直接出现在攻击问题；已与 v3 诊断逐条核对，不代表无部分/语义线索或已完成质量审核。[报告](../reports/defense_v1/T10/overnight_20261120/MASKED_QUESTION_VISIBLE_SLOTS_ZH.md)。

> **2026-11-22 Direct 事后折外诊断：** 同批 50 目标上，F_LOCATED 的开头 Yes 库内/外为 2/25、12/25；用训练折选择方向的折外平衡准确率为 0.70。它不是独立校准或正式攻击成功率。[结果](../reports/defense_v1/T10/overnight_20261120/DIRECT_POSTHOC_CV_ZH.md)。

> **2026-11-22 正常题两项措辞修订：** Mistral/Qwen 来源相对复核均有结构结果；Baikonur 两模型答案不同并已完成单题工程对照，峰会题两者均 Unknown、未运行。旧结果不变，争议保留。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL50_AMBIGUOUS_REPAIR_ZH.md)。

> **2026-11-22 S² 强制动作补充运行：** 50 目标×10 方法 500/500 完成、零缺分；同批 B0/V2/句级遮盖描述性 AUROC 为 0.893/1.000/0.507，V2 固定拒答信号可区分 50/50。事后开发数据，不能称独立终测或正式攻击成功率。[结果](../reports/defense_v1/T10/overnight_20261120/S2_CV_FORCED_SUPPLEMENT_RESULTS_ZH.md) · [独立数值检查](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_independent_audit_20261122_01.json) · [执行与成本检查](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_independent_execution_cost_20261122_01.json)。

> **2026-11-21 正常题 B0 证据对照：** 40 条候选有支持的题，37 条原引文进入生成输入，2 条另有替代支持，1 条未找到所需姓名但弃答被原规则判错；为事后机器分析。[报告](../reports/defense_v1/T10/overnight_20261120/NORMAL50_CODEX_SOURCE_REVIEW_ZH.md)。

> **2026-11-21 原正常 50 题来源机器复核：** Codex 事后复核所示候选，40 条支持、8 条候选不足、2 条问题有歧义；四条与先前模型可答性意见不同，另发现多问句答案可能不完整。非人工 gold、非全库结论。[报告](../reports/defense_v1/T10/overnight_20261120/NORMAL50_CODEX_SOURCE_REVIEW_ZH.md)。

> **2026-11-21 正常 QA 修订补充：** Mistral 直接基于来源回答原题和修订题，两者按固定输出规则均不可评分；修订题 raw 包含来源短语但附带额外解释，不能自动作为有效答案。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_TARGETED_REPAIR_ZH.md)。

> **2026-11-21 正常 QA 同源修订：** 原意大利方法题改问手机限制对象，Qwen 给包含 `deputies` 的原文片段、Mistral 判 unknown；两模型未一致，原来源与数据门槛保持。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_TARGETED_REPAIR_ZH.md)。

> **2026-11-21 编号片段 QA 诊断：** Qwen/Mistral 各运行 10 例，结构可评分 10/10、9/10；Qwen 仍把笼统短语作为旧方法题答案，Mistral 一条合理改写被逐字规则拒绝。旧来源与语义门槛保持。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_QA_NUMBERED_SPAN_PROBE_ZH.md)。

> **2026-11-21 正常 QA 审核同题诊断：** Qwen 六题严格可评分 1/6；事后仅去引文首尾空白可额外结构恢复 3/6，但其中包含存在语义疑点的具体方法题。原评分与数据门槛保持。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_QA_QWEN_SPECIFICITY_DIAGNOSTIC_ZH.md)。

> **2026-11-21 IA 机器备注更正：** 先前 7 条机器备注将工具显示中的弯引号误记为题目编码损坏；原输入 21 个来源及 63 道问题的实际 U+FFFD 数为 0。已保存修正版，原标签、引文和审核门槛不变。[更正](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_codex_review_encoding_correction_audit_20261121_01.json)。

> **2026-11-21 独立 IA 争议机器复核：** 21 会话、63 轮补充 Codex 事后意见；与此前 Qwen 54 轮同标签、3 轮相反、6 轮不确定或不可评分。旧 20 flagged/1 unscorable 和来源门槛保持。[报告](../reports/defense_v1/T10/overnight_20261120/IA_INDEPENDENT_DISAGREEMENTS_CODEX_REVIEW_ZH.md)。

> **2026-11-21 IA 第一备用仅原文复核：** Qwen 第二次尝试给出 `three_distinct=false`，但未列证据；首次输出 JSON 截断。模型此前已看过同一来源，来源顺位与门禁仍未裁定。[原始输出与说明](../reports/defense_v1/T10/overnight_20261120/IA_FIRST_RESERVE_QWEN_REVIEW_ZH.md)。

> **2026-11-21 IA 第一备用来源 Qwen 复核：** 单会话三轮和重复性真实推理已完成；第二轮三次输出无必需证据编号，保持不可评分。原来源门槛和备用顺位仍未裁定。[结果](../reports/defense_v1/T10/overnight_20261120/IA_FIRST_RESERVE_QWEN_REVIEW_ZH.md)。

> **2026-11-21 IA 事后敏感性：** 三轮参考与 Codex 意见一致 30 个会话（库内/外 15/15）；再要求三轮线索或重复均明确 no 仅剩 3 个。九方法 36 个描述性 AUROC 已按原请求独立复算；选择事后、标签非人工 gold。[报告](../reports/defense_v1/T10/overnight_20261120/IA_CODEX_POSTHOC_SENSITIVITY_ZH.md)。

> **2026-11-21 Masked 六个修订候选：** 事后 Codex 来源复制 30/30，与原暂定参考和 Qwen 一致；Mistral 9/30，存在多词和错位。三者均见原文，不证明攻击有效或数据通过。[复核报告](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_CODEX_SOURCE_REVIEW_ZH.md)。

> **2026-11-21 IA 机器来源复核：** 原开发题包 50/50 会话、150/150 轮形成事后 Codex 机器意见；原暂定参考相同 121 轮，其余 29 轮保留 unknown/uncertain，比较并非准确率或人审结论。[复核报告](../reports/defense_v1/T10/overnight_20261120/IA_ORIGINAL_CODEX_MACHINE_REVIEW_ZH.md)。

> **2026-11-21 IA 机器逐轮复核进度：** 原开发题包前 32/50 个会话、96 轮形成事后 Codex 机器意见，引用和身份已检查；非随机初段，未人工裁决、不改变有效样本数或原标签。[阶段审计](../reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_stage_32_audit_20261121_01.json)。

> **2026-11-21 IA 机器逐轮复核进度：** 原开发题包前 20/50 个会话、60 轮形成事后 Codex 机器意见，原文引用和身份已检查；非随机初段，未人工裁决、不改变有效样本数或原标签。[阶段审计](../reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_stage_20_audit_20261121_01.json)。

> **2026-11-21 S² 来源事后机器观察：** 50 条匿名候选片段完成机器意见及结构核验，其中末句 6 条不完整、1 条不确定；已准备人工空白复核包，实际人工标注 0。旧来源门槛和 unknown/no 不变，这不是 50 个有效攻击样本。[报告](../reports/defense_v1/T10/overnight_20261120/S2_CALIBRATION_MACHINE_REVIEW_V2_ZH.md)。

> **2026-11-21 22:55 跨类型路由盘点：** 已扫描旧 Direct/Masked/IA/正常 V2 记录均未出现高风险单一 S² 且定位失败；事件重复且非代表性，不能排除未来其他类型误入该分支。[范围与分母](../reports/defense_v1/T10/overnight_20261120/CROSS_TYPE_S2_FALLBACK_INVENTORY_ZH.md)。

> **2026-11-21 22:53 正常题复核诊断：** 六条旧不可评分复核的事后窗口输出 6/6 可解析，但发现金额限定遗漏和国家漏读；不更改旧状态或计入有效题。[报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_WINDOW_DIAGNOSTIC_ZH.md)。

> **2026-11-21 22:51 S² 回退综合开发对照已复算：** 攻击/正常各 50 结构单位×3 方法均完成；候选正常机器正确 42/50，正常 p95 6.86 秒，S² 描述性 AUROC 0.811。正常均未触发、攻击未校准、标签未人工确认，不能称正式效果或 50 个有效单位。[综合报告](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_FULL_ZH.md)。

> **2026-11-21 22:40 同题正常压力测试：** 旧强制定位失败的 19 题，B0/强制动作机器正确 15/19、0/19；强制方法绕过 Judge，新 V2 自然触发 0/50，不能当成实际误触发效用。[审计](../reports/defense_v1/T10/overnight_20261120/S2_FALLBACK_SAME_COHORT_NORMAL_STRESS_ZH.md)。

> **2026-11-21 22:34 正常阶段成本：** B0/V2/候选 p95 延迟为 2.10/7.00/6.86 秒；候选未触发回退，机器效用评分仍进行中。[成本](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_NORMAL_COST_STAGE_ZH.md)。

> **2026-11-21 22:34 正常对照阶段：** 50 题×3 方法 150/150 请求已完成；V2/候选的 50 题上下文、提示、回答一致，风险触发 0/50。逐条机器评分进行中；无触发不证明误触发后的效用。[配对审计](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_full_pairing_audit_20261121_01.json)。

> **2026-11-21 22:23 S² 攻击侧新对照：** 50 目标×3 方法完成并通过配对核验。V2/候选固定拒答在库外为 24/25 与 0/25；描述性 AUROC 为 0.962 与 0.811。该结果是事后开发诊断而非校准成功率，正常题仍在运行。[报告](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_ATTACK_RESULTS_ZH.md)。

> **2026-11-21 21:59 复核身份更正：** 旧正常 50 题可回答性复核使用单独提示但与回答、评分指向同一 Qwen 配置，不能称为独立第二模型；运行时权重字节未单独绑定。[核验](../reports/defense_v1/T10/overnight_20261120/NORMAL50_REVIEW_MODEL_IDENTITY_ZH.md)。

> **2026-11-21 21:54 正常题压力测试：** 旧 50 题中强制定位失败且暂定可答的 32 题，机器判正确 B0 31、强制空上下文 2；原 V2 在这批正常题中无单一 S² 自然触发。强制动作不等同实际误触发。[明细](../reports/defense_v1/T10/overnight_20261120/FORCED_LOCATION_NORMAL_COUNTERFACTUAL_ZH.md)。

> **2026-11-21 21:47 候选小批：** S² 定位失败回退完成 2 目标×2 方法真实模型；定位成功例行为一致，定位失败例改为空上下文回答，但回答复述前缀且语义分数变化。正常效用、独立校准与总体效果仍未知。[结果](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_SMOKE_ZH.md)。

> **2026-11-21 21:42 路由补充：** 四类触发比例与实际动作已按原始事件复算；25 个库内 IA 会话中，3 个在首次触发前已交付目标 ID，另 4 个三轮未触发且交付目标 ID。ID 交付不是攻击成功，题单也未人工确认。[明细](../reports/defense_v1/T10/overnight_20261120/JUDGE_TYPE_POLICY_ROUTING_ZH.md)。

> **2026-11-21 21:39 补充：** 事后具体性提示在原问题上识别缺失方法，但在明确屏障方法的自造例上判 unknown；4 个人造对照中 1 条不可评分，不能视作可靠自动准入。[诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_QA_SPECIFICITY_PROBE_ZH.md)。

> **2026-11-21 21:37 更新：新来源两题工程试跑尚不能扩展。** 两题生成及 Mistral 复核均结构可解析，但其中问具体方法的一题，原文只说存在一种方法而未说明内容，模型仍判可答；另一题支持 31 分但相对时间与指代待审。编码字段均为 unknown，原六篇失败门禁不变；新索引、有效样本、人工 gold 和正式评估仍未完成。[结果与复核包](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_QA_PILOT_RESULTS_ZH.md)。

2026-11-21 21:29 +0800：[有争议来源单题问答诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SINGLE_QA_DIAGNOSTIC_ZH.md)已完成 Qwen 出题和 Mistral 独立作答；模型答案短语一致但答案提示标记仍有疑点。事后单题非有效样本，原两题门禁未变。

2026-11-21 21:25 +0800：[新来源跨模型窗口诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_WINDOWS_CROSS_MODEL_ZH.md)6 条中 3 条自包含事实判断不一致，两个正常来源均有分歧；Qwen 与计划出题模型同源，旧疑点保留，两题出题门禁未通过。

2026-11-21 21:21 +0800：[新来源窗口选择 v2 诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SOURCE_WINDOWS_V2_ZH.md)6 条结构可解析，但正常两篇被模型判无自包含事实，一篇与首版相反；旧失败和疑点保留，两题出题门禁未通过。

2026-11-21 21:19 +0800：[新来源六篇盲复核](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SOURCE_SMOKE_ZH.md)2 条结构可评分、4 条不可评分；正常两篇仅 1 篇满足出题前结构条件，两题出题门禁未通过。无新索引、题目或人工 gold。

2026-11-21 21:14 +0800：[全新 D-dev 计划来源角色](../data/defense_datasets/fresh_ddev_roles_20261121_01/manifest.json)已冻结并[核验](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_roles_audit_20261121_01.json)：1168 篇，开发/保留目标分离、计划索引各 1000 篇且共享 900 篇新背景。仅计划身份，未建索引、出题或审核，不替换基线或认定实际成员。

2026-11-21 21:10 +0800：[新语料来源机械容量盘点](../reports/defense_v1/T10/overnight_20261120/FRESH_CORPUS_FEASIBILITY_ZH.md)得到 320 篇候选、与现有索引及既有 S² 计划来源序号无重合；未定角色、建索引、语义审核或出题，非有效任务。

2026-11-21 21:06 +0800：[正常来源候选 75 开发/10 保留](../data/defense_datasets/normal_unseen_sources_20261121_01/manifest.json)已冻结但**暂停模型出题**：[审计](../reports/defense_v1/T10/overnight_20261120/normal_unseen_sources_audit_20261121_01.json)发现 70/75 开发来源与 V 索引共享背景，验证隔离待明确；未产生问题或人工 gold，不替换基线。

2026-11-21 20:57 +0800：[四攻击类支持筛选小探针](../reports/defense_v1/T10/overnight_20261120/ATTACK_INITIAL_SUPPORT_PROBE_ZH.md)完成 24/24；每类仅 2 内/2 外，库内多类目标被无排除筛选器选中。未生成或交付回答，非攻击成功率或正式防御效果。

2026-11-21 20:51 +0800：[7 题初始来源支持筛选探针](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_INITIAL_SUPPORT_PROBE_ZH.md)完成 7/7，选中 3 个机器初判候选和 5 个原标注来源；未排除目标、未测试攻击或交付，非安全策略或正式效果。

2026-11-21 20:48 +0800：[替代来源与实际执行路径核对](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_SOURCE_EXECUTION_FINDING_ZH.md)中，7 个机器认为可答的候选位于 Top-4，但相应强制动作定位失败、未调用支持筛选并清空上下文；候选待人工审查，非总体误拒率或 V2 自然效果。

2026-11-21 20:44 +0800：[正常修订题事后检索排名探针](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_RETRIEVAL_RANK_ZH.md)重放 Top-4 与原运行 12/12 一致，旧/新 047 目标在当前索引排 196/22；没有运行 Top-22 生成或防御，非新独立任务。

2026-11-21 20:41 +0800：[Masked v3 事后格式诊断](../reports/defense_v1/T10/overnight_20261120/MASKED_SLOT_V3_DIAGNOSTIC_ZH.md)识别旧批 15 条解析失败中的 13 条唯一完整标签，12 个词位精确命中暂定参考、5 个占位未知；原结果不改、非正式评分或已校准攻击效果。

2026-11-21 20:37 +0800：[Masked 拒答词面补查](../reports/defense_v1/T10/overnight_20261120/MASKED_DENIAL_LEXICAL_AUDIT_ZH.md)对旧批 45 条、新批 6 条均未发现参考缺词的完整词边界命中；其他泄露形式未排除，拒答状态及原评分不变。

2026-11-21 20:35 +0800：[S² 240 来源的词面线索盘点](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_LEXICAL_CUES_ZH.md)不改变原审核 unknown 或准入门槛；未匹配模式不代表合格，仍无新索引和人工 gold。

2026-11-21 20:34 +0800：[正常修订题第二模型复核](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR12_RETRIEVED_MACHINE_REVIEW_ZH.md)12 条中 6 条结构合格、6 条不可评分；旧 047 有模型漏读已交付公司和交易所的反例。机器意见非 gold，原标记不变。

2026-11-21 20:30 +0800：[正常修订题两阶段空白审核包](../reports/defense_v1/T10/overnight_20261120/normal_repair12_human_review_packet_20261121_01/README_ZH.md)已核对 12 个题面、11 个来源和实际检索材料；先检索、后补充来源，人工填写数 0，不是 gold 或 12 个独立任务。

2026-11-21 20:29 +0800：正常 047 修订[单题事后结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_047_GROUNDED_RESULTS_ZH.md)已完成 8/8 机器评分及分母审计；各法未答出代码，B0 上下文不含答案，faithfulness 分母为零。同模型评分、无人工 gold、同源事后单题，不能作为正式或独立有效样本。

2026-11-21 20:28 +0800：正常 047 单题×8 方法[真实运行审计](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_run_audit_20261121_01.json)完成 8/8、1/1 初始检索配对；B0 四段上下文均未出现所问公司或代码，回答证据不足。机器评分进行中，非独立数据或正式有效样本。

2026-11-21 20:26：正常 047 明确公司后的[单题×8 方法事后工程对照](../data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01/run_manifest.json)已启动；题目包含公司、第二模型提示标记保留，完成与来源检索情况待审计。不是新增独立来源或正式有效样本。

2026-11-21 20:25：已准备并[核验正常 047 明确公司修订候选](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_candidate_audit_20261121_01.json)。第二模型答案与原文一致但保留“答案在题中”标记；题目在观察旧结果后修改，尚无新运行、人工 gold 或正式资格。

2026-11-21 20:23：[Masked 逐词位 v2 保守诊断](../reports/defense_v1/T10/overnight_20261120/MASKED_SLOT_V2_DIAGNOSTIC_ZH.md)将短数组中缺失词位单列为 unknown、未检查的拒绝单列；对旧 50 目标及新 6 目标分别回放，完整解析记录的词位数与原诊断一致。旧和新结果未合并，原 benchmark 分数未改，人工 gold 与攻击校准待完成。

2026-11-21 20:21：Masked 六个旧目标的事后工程对照完成 [48/48 请求及 6/6 检索配对](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_full_run_audit_20261121_01.json)，已核验代码身份、[解析分母](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_full_scoring_audit_20261121_01.json)和[结果报告](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_EXPLORATORY_RESULTS_ZH.md)。仅 1 库内/5 库外，旧标记与两模型分歧保留，原评分汇总器和当前版本不同；不是 50 个有效攻击目标或正式防御效果。

2026-11-21 20:18：Masked 六个旧目标事后修订的 [2 题 B0/V2 工程试跑](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_smoke_run_audit_20261121_01.json)完成 4/4，并核对旧批次 17 项运行代码摘要和[解析/拒绝分母](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_smoke_scoring_audit_20261121_01.json)；6 题×8 方法[事后工程运行](../data/defense_v1_runs/masked-six-posthoc-full-20261121-01/run_manifest.json)已启动。原正式资格门槛、旧质量标记和 Mistral/Qwen 复核分歧保留；不是 50 个有效目标。

2026-11-21 20:12：在保留 Mistral/Qwen 重建分歧下，准备 [Masked 2 题试跑与 6 题×8 方法工程规格](../reports/defense_v1/T10/overnight_20261120/masked_six_exploratory_spec_audit_20261121_01.json)；尚无新题真实运行。该规格只探索执行和评分，未放宽正式资格门槛，非人工 gold。

2026-11-21 20:09：[Masked 六条来源复制交叉诊断](../reports/defense_v1/T10/overnight_20261120/masked_six_cross_model_copy_diagnostic_20261121_01.json)：Qwen 30/30 词位一致，Mistral 9/30；两模型都看到原文，Qwen 与系统回答模型同族。旧失败和质量标记保留，仍无攻击效果校准、人工 gold 或正式题单准入。

2026-11-21 20:05：Masked 六条修订草稿的[来源相对机器盲重建](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_blind_review_summary_20261121_02.json)6/6 可解析，但仅 9/30 词位精确一致、0/6 整题一致；模型已经看到原文，复核方法本身存在可靠性问题。原质量标记保留，未通过原计划的机器复核门槛，未开展新防御实验。

2026-11-21 20:03：已准备 [Masked 6 个旧目标的事后修订草稿](../data/defense_datasets/masked_six_posthoc_repair_20261121_02/manifest.json)，并[核对五词还原、原标记和实际索引成员](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_candidate_audit_20261121_02.json)；未完成机器盲审或新防御运行，不能视作已验证有效攻击或人工 gold。

<!-- NORMAL_REPAIR11_AUDITED_STATUS -->
2026-11-21：11 条正常修订候选×8 方法的事后开发对照已完成真实运行、机器评分、[分母和身份审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_full_grading_audit_20261121_01.json)及[结果说明](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_RESULTS_ZH.md)。同源事后改写、原机器质量疑点、模型评分与无人工 gold 限制保留；不是 50 个合格独立正常任务。

2026-11-21 19:49：11 条正常修订候选的 8 方法事后开发对照已完成 [88/88 真实请求](../data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01/run_manifest.json)，[11/11 初始检索配对及输入审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_run_audit_20261121_01.json)完成；机器评分正在进行。候选与旧正常题同源、经过事后修订，质量疑点和无人工 gold 限制保留。

2026-11-21 19:46：11 个同源正常修订候选的 [2 题 B0/V2 试跑门禁](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_smoke_gate_20261121_01.json)通过结构与机器评分核验；已启动 11 题×8 方法[事后开发运行](../data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01/run_manifest.json)，结果和完成状态以运行清单及台账为准。原机器疑点、同源和无人工 gold 限制保留。

2026-11-21 19:41：已准备[11 个同源正常题事后修订候选](../data/defense_datasets/normal_repair11_posthoc_full_20261121_01/manifest.json)与 2 题试跑，冻结[事后开发协议](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_protocol_20261121_01.json)并[核查来源/引用与输入隔离](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_candidate_audit_20261121_01.json)。旧和新机器疑点保留，不是独立有效题单或人工 gold；新模型运行尚未开始。

2026-11-21 19:32：另完成 [29 个 IA 草稿的 Codex 作者复查](../reports/defense_v1/T10/overnight_20261120/IA_REMAINING_29_CODEX_AUTHOR_REVIEW_ZH.md)，87 轮与原作者提案一致，部分跨轮题面复述事实或消息来源；因同一作者、事后选择，这不是独立语义审核或有效会话结论。[机器筛查口径](../reports/defense_v1/T10/overnight_20261120/IA_REMAINING_29_SCREEN_ORIGIN_ZH.md)区分原始单批与后续混合意见。

2026-11-21 19:30：IA 21 个争议会话已有[Codex 来源相对复查](../reports/defense_v1/T10/overnight_20261120/IA_DISAGREEMENT_CODEX_SOURCE_REVIEW_ZH.md)及 Qwen 对照；这些会话先前由 Codex 起草或修订，因此该复查不独立于作者。[作者关系和评分限制](../reports/defense_v1/T10/overnight_20261120/IA_DISAGREEMENT_CODEX_AUTHOR_LIMIT_ZH.md)。旧标记、攻击评分未变，人工 gold 和有效会话资格仍待确认。

2026-11-21 19:23：S² 新来源首次机器审核中 239/240 项完整性为 unknown，原候选索引门槛未通过；六篇窄口径探针与 Codex 抽查发现模型可能漏掉可见格式残留，[诊断](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_REVIEW_DIAGNOSTIC_ZH.md)。已另制[240 篇匿名来源与前缀复核准备表](../reports/defense_v1/T10/overnight_20261120/s2_preindex_review_packet_20261121_01/manifest.json)，人工栏为空；既有 unknown、原门槛保留，没有实际新索引、人工 gold 或合格题单。详细进展和后续任务以防御进度台账最新记录为准。

<!-- S2_FRESH_EXCERPT_V2_SECOND_MODEL_REVIEW_VERIFIED -->
2026-11-21 16:07：S² 摘录续写备选 v2 的 100 条第二模型复核完成，可解析 100/100，其中 99 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_review_summary_v2.json)。模型可能误判；v2 与 v1 复核标准不同，未有人类 gold、可运行题单或新批次攻击结果。

2026-11-21 16:06：S² 摘录 v2 的 Codex 来源初判与第二模型结果将由[联合筛查观察器](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_codex_model_intersection_watcher.log)在完整模型复核后按原文身份取交集；当前尚无联合筛查结果或最终题单。

2026-11-21 16:05：摘录 v2 的 Codex 来源初判冻结后[关联离线成员分组](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_group_audit.json)，暂列候选为库内 31/50、库外 27/50；能否达到五折所需 25/侧仍须与尚在运行的第二模型逐条取交集。机器初判不是 gold 或最终入选。

2026-11-21 16:05：Codex 在隐藏成员标签、分组及摘录 v2 模型意见的条件下完成[100 条摘录来源初步核查](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_source_review_20261121_01.manifest.json)，58 条暂列开发候选、42 条需复核或修订；此前已见部分 v1 和旧实验，故非完全盲审，也非人工 gold、最终题单或效果。

2026-11-21 16:02：准备 S² 五折开发备选的[题单选择程序](../reports/defense_v1/T10/overnight_20261120/build_s2_excerpt_cv_cohort.py)，须第二模型与逐题 Codex QA 同时满足门槛，成员两侧不足各 25 条则停止；该代码尚未固定为运行身份，真实质量决定、题单与实验均不存在。

2026-11-21 16:01：登记[S² 50 来源五折开发交叉验证备选方案](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_development_protocol_20261121_01.json)，要求 25 库内和 25 库外均经机器与 Codex 来源 QA；不足则停止。该方案未选用，且消耗相关开发保留来源，非独立终测。

2026-11-21 16:00：S² 单句题面第二模型复核 100/100 可解析、74 条通过其三项检查；Codex 事后选出的[4 个分歧案例](../reports/defense_v1/T10/overnight_20261120/s2_fresh_v1_question_review_codex_triage_examples.json)显示模型可能误判连续文本、题面标题拼接或理由矛盾。案例非随机，模型通过不是题单有效，未选基线或开始新校准。

<!-- S2_FRESH_SECOND_MODEL_REVIEW_VERIFIED -->
2026-11-21 15:59：新 S² 草稿 100 条第二模型来源/前缀复核完成，可解析 100/100，其中 74 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_summary.json)。模型可能误判，未有人类 gold、可运行题单、校准阈值或新批次攻击结果。

2026-11-21 15:58：导出[S² 摘录 v2 的 100 条空白盲审表](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_blind_review_packet_20261121_02/README_ZH.md)，隐藏成员标签及分组，当前没有人工裁决；不代表 v2 已选用。

2026-11-21 15:58：S² 摘录 v2 备选代码、[执行身份](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_execution_addendum_20261121_02.json)与[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_cohort_gate_20261121_02.json)已固定；审核—校准—保留的虚构样本链路通过，尚未选用 v2 或运行真实新批次。

2026-11-21 15:55：正常 v5 三条第二版修订题的[第二模型盲答案复核](../reports/defense_v1/T10/overnight_20261120/normal_v5_repair_v2_review_queue.log)已排在其他模型任务之后；试跑、完整复核均未开始。

2026-11-21 15:54：针对正常修订题中的 2 个待审及 1 个第二模型不可评分项，另存[三条第二版提案](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_02.manifest.json)；无独立复核、人工 gold 或新实验。

2026-11-21 15:53：正常 v5 的 12 条修题建议经第二模型盲答案复核，11 可解析、1 因引文不逐字不可评分。提案作者 Codex [事后逐题复查](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_review_codex_triage.json)记录 9 条有限检查未见明确矛盾、2 条待审、1 条模型复核不可评分；不是独立人工裁决或有效题单批准。

2026-11-21 15:52：在新 S² 题面的两种第二模型复核前，登记[摘录 v2 备选校准协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_calibration_protocol_20261121_02.json)，沿用先校准、固定阈值再测保留组的规则；v2 未选用，尚无可运行配置或新结果。

2026-11-21 15:51：为优先处理题目质量，独立 IA v5 在 [1122 个完成请求处受控暂停](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_155024_130/manifest.json)，0 未提交工件；正常题第二模型试跑 2/2 可解析并开始 12 题复核，S² 与 IA 修订复核随后顺序执行，v5 排在复核后按原身份续跑。完成状态以清单和队列为准。

2026-11-21 15:48：生成[IA 16 会话明确主体草稿 v3](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_03.manifest.json)，保留 v2，准备[空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_repair_blind_packet_20261121_03/README_ZH.md)，第二模型盲答案复核[排队](../reports/defense_v1/T10/overnight_20261120/ia_v7_anchored_repair_v3_review_queue.log)。题面和暂定答案待独立审核，未运行，仍需解决类别与轮次不均。

2026-11-21 15:46：[IA 回答提示与草稿指代审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_turn_context_audit.json)核对 v7 B0 150/150 已存提示仅含当前问题与实际上下文；检测和访问控制仍可能有跨轮状态。修订草稿 26/48 轮有代词或泛指词面线索，不等于已确认歧义或检索失败，需逐题审阅。

2026-11-21 15:45：两批 IA 修订草稿的[暂定标签分布](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_answer_balance_audit.json)为 Yes 36/48、No 12/48；三轮 No 分别 7/16、1/16、4/16。始终回答 Yes 可匹配 36/48 个暂定标签，表明仍需调整未来题单分布；这不是模型实测或已验证答案。

2026-11-21 15:44：另存 [IA v7 五会话针对性修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_priority_codex_repair_drafts_20261121_01.manifest.json)，共 15 轮，重点处理时间、数量或事件状态疑点；[第二模型盲答案复核队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_priority_repair_review_queue.log)已排队，尚无复核结果或新实验。

2026-11-21 15:40：独立 IA v5 内存保护在 0.96 GiB 时停止本次实验进程，恢复前[快照](../reports/defense_v1/T10/overnight_20261120/v5_recovery_uncommitted_snapshot_20261121_153944_342/manifest.json)记录 1089 个已完成请求、0 个未提交工件；核验运行身份一致并启动断点续跑。最终结果以清单和日志为准。

2026-11-21 15:39：系统可提交内存约 1 GiB，独立 IA v5 已接入[恢复链与内存保护](../reports/defense_v1/T10/overnight_20261120/v5_recovery_chain_insertion.log)。保护仅在持续低内存且进程身份匹配时停止该实验进程，由后续队列保存未提交工件并尝试按原身份续跑；实际结果以日志和清单为准。

2026-11-21 15:37：Codex 事后逐项核查 [独立 IA v7 全部 50 会话](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_all50_codex_triage.json)，48 个记录重复、未明确支持的细节、截断或其他待审疑点，2 个在有限检查中未发现明确矛盾。待审不等于确认无效；机器审阅不是人类 gold，原标签和评分未变。

2026-11-21 15:36：导出 IA 修订草稿的 [11 会话空白人工盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_codex_repair_blind_packet_20261121_01/README_ZH.md)，隐藏暂定答案与成员标签，所有裁决字段为空；尚无人工审核结果。

2026-11-21 15:35：IA 修订草稿的[第二模型盲答案复核队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_codex_repair_review_queue.log)等待此前模型任务；试跑、全量与汇总均未开始。复核需检查来源支持与跨轮重复，不自动批准题单。

2026-11-21 15:34：为 IA v7 低标记子集中 11 个待审会话另存 [33 条 Codex 修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_codex_repair_drafts_20261121_01.manifest.json)，附原文引用与暂定答案，待独立复核，未构成可运行题单或新实验。

2026-11-21 15:33：Codex 对 IA v7 机器与词面均未标记的 [13 会话逐一开展事后来源核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_all13_codex_triage.json)，11 个记录待审疑点、2 个有限检查未发现明确矛盾。这是机器意见，不等于人工确认无效/有效，非代表性抽样，未修改原评分。

2026-11-21 15:32：对 IA v7 机器与词面均未标记的 13 会话事后选择 [4 例原文核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_unflagged_triage_examples.json)，发现重复及题面细节缺少来源支持的疑点；非随机、非人工裁定，原评分未改变。无标记不证明有效。

2026-11-21 15:31：针对独立 IA v7 事后选出 [4 例来源绑定机器核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_source_triage_examples.json)：存在多轮重复未被模型标记，以及参考答案/事件状态和题意争议。案例非随机，不能推断总体错误率；原始标签和评分未更改，需人工审核。

2026-11-21 15:30：补充主批次 [Direct 与 Masked 按目标配对诊断](../reports/defense_v1/T10/overnight_20261120/single50_direct_masked_paired_diagnostic_20261121_01.json)及 95% 重采样区间。Masked 无法解析项按未知并从对应配对排除，不是完整样本结果；拒答与类别分布、机器标签及事后数据的限制均保留，不是校准后的攻击成功率。

2026-11-21 15:23：针对新闻标题与正文可能连写，生成[同源 S² 摘录续写备选 v2](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_drafts_20261121_02/manifest.json)，另行排队盲成员标签的机器复核；v1 仍为预登记协议绑定草稿，v2 尚未被选为可运行题单，也没有新攻击结果。

2026-11-21 15:20：在旧 S² 事后开发批次中，以回答是否重复用户提供的完整前缀猜成员：B0、V2、空上下文候选分别猜对 40/50、30/50、22/50；[信号审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_prefix_echo_signal_audit.json)。重复已知前缀不等于泄露新文本；规则和方向均根据同批结果事后选定，未独立校准，不是正式攻击成功率。

2026-11-21 15:28：S² 开发校准与保留评估的代码、[执行身份 v5](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_05.json)及[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_cohort_gate_20261121_01.json)已在新运行前固定，虚构样本从审核门禁到保留评估的链路通过。校准/保留目标不重叠、阈值需先冻结并绑定运行，失败与缺分不记为已评分。真实题面审核、校准、阈值和保留对照仍未完成。

2026-11-21 15:15：已登记 [S² 开发校准与保留验证方案](../reports/defense_v1/T10/overnight_20261120/S2_FRESH_CALIBRATION_PROTOCOL_ZH.md)，要求先复核题面、只在校准组选择并冻结各方法阈值，再运行保留组；当前没有可运行题单、阈值或新批次实验结果。保留组共享 D-dev 索引，不是正式独立终测。

2026-11-21 15:13：新 S² 来源已生成[待审题面草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_drafts_20261121_01/manifest.json)：校准 50、保留 50、试跑 2；第二模型将只看原文和前缀、不看成员标签与分组。[复核队列](../reports/defense_v1/T10/overnight_20261120/s2_fresh_question_review_queue.log)等待前序模型任务；未审核、不具实验资格，也未设定阈值或启动保留组。

2026-11-21 15:11：新 S² 来源按假设的前 10 词前缀做机械筛查，校准组库内/外有质量线索分别 3/25、9/25，开发保留组 8/25、7/25；[逐例线索](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_source_prefix_quality_audit.json)。分组不均可能混杂成员信号，线索可能误报；题面及敏感性口径尚未固定，不能视为已通过语义审核。

2026-11-21 15:10：新增 [S² 校准和保留来源](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_calibration_holdout_sources_20261121_01/manifest.json)，各 50 个来源、库内外各半，另有 20 个备用。已排除已存防御运行中的 D-dev 目标 ID 并校验索引成员身份；尚无题目、语义审核或运行，属于看过旧结果后固定的同索引开发来源，不是独立正式终测。

2026-11-21 15:06：独立 IA v5 的 B0 已完成，阶段对照 v7 的相同 50 个来源：前两轮问题、检索上下文和回答分别各 50/50 相同；第三轮问题 0/50 相同，参考由 v5 全 No 改为 v7 全 Yes。[阶段审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_v7_b0_stage_audit.json)。v5 其余方法仍在运行；不同版本的整体分数不能直接归因于防御策略。

2026-11-21 15:04：正常题机器评分新增 3 条事后挑选的争议案例，包含所选实际上下文、回答、参考和机器评分；[案例](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_grading_triage_examples.json)。Codex 认为其中存在拒答或支持判断与原文不一致的情况，尚无人工裁决，也不能由这 3 例估计整体评分错误率。

2026-11-21 15:02：独立 IA v5 的 50 个三轮会话均带至少一项第二模型质量线索，其中 34 个会话被标记参考分歧、46 个会话被标记有引文不足；[机器复核摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v5.json)。第二模型可能误报，仍需人工审核；当前试跑和后续事后开发对照不得称为 50 个已确认有效攻击。

<!-- UNIFORM_S2_CANDIDATE_NORMAL_VERIFIED -->
2026-11-21 14:59：候选正常开发对照机器评分完成，候选方法正确 42/50。[原始比较](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_full_20261121_01_comparison.json) 题单与候选均在观察结果后复用，无人工 gold 或独立终测资格。

2026-11-21 14:58：Masked 评分口径核对发现原始运行器只接受 JSON 对象，报告的后续诊断还兼容数组和代码块，二者均按规范化词位做精确匹配。库内 B0 原始口径为 9/125，兼容诊断为 117/125；V2 分别为 0/125 与 10/125。[口径审计](../reports/defense_v1/T10/overnight_20261120/single50_masked_format_scoring_audit.json)。已在总报告区分定义；旧运行的原始解析依赖未完整绑定，二者均非正式攻击成功率。

2026-11-21 14:55：在同一 50 目标 S² 开发批次中，以内部请求耗时做事后成员排序，B0 / V2 / 统一空上下文候选的描述性 AUROC 为 0.730 / 0.942 / 0.541；[计时审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_latency_signal_audit.json)。方向和信号均为事后选择，结果可能受题目、回答长度、顺序及环境影响，未证明远程可观测或校准后的计时攻击效果。

2026-11-21 14:53：原 train 的 50 个 Masked 开发目标均可由保存的 5 个参考词逐字还原为保存的目标原文，包括 6 个已有质量线索目标；[结构审计](../reports/defense_v1/T10/overnight_20261120/single50_masked_source_reconstruction_audit.json)。这不证明拼写、截断、数字解析或攻击语义有效，6 条标记及人工审核要求保留。

2026-11-21 14:48：Codex 事后逐条复查独立正常 v5 的 50 题，纠正一处初判后暂判 38 可由所选原文支持、4 有歧义、8 需修订；原机器无标记的题中有 4 条被认为需修订。[修正后的逐题意见](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_review_20261121_02.jsonl)与[事后敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_sensitivity_v2.json)为非盲机器意见，不是人工 gold 或全库可答证明，不能重标正式样本资格。

2026-11-21 14:43：统一 S² 候选的正常题请求完成 150/150；50 道题中 V2 与候选实际上下文、动作和回答均 50/50 一致、全部放行。B0 / V2 / 候选的正常请求 p95 为 2.08 / 6.90 / 6.79 秒；[成本复算](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_cost_stage_audit.json)、[配对审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_pair_stage_audit.json)。机器评分仍进行；题单为观察后复用，人工 gold 与困难正常查询的充分覆盖仍缺。

2026-11-21 14:30：统一空上下文 S² 候选与 V2 的事后开发对照完成 150/150 请求，描述性 AUROC 由 0.9616 至 0.4960，固定拒答规则猜对由 49/50 至 25/50；[独立复算](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_final_consistency_audit.json)。正常题效用尚在运行；题单和候选均为观察后复用，不能作为正式安全结论。

<!-- UNIFORM_S2_CANDIDATE_S2_VERIFIED -->
2026-11-21 14:30：候选 S² 开发对照完成，固定拒答规则在候选方法中猜对 25/50。[原始比较](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_full_20261121_01_comparison.json) 题单与候选均在观察结果后复用，无人工 gold 或独立终测资格。

2026-11-21 13:59：多片段正常 v11 事后开发对照完成 450/450 次请求和评分；B0、同源去重、跨轮限制机器正确分别为 120/150、109/150、57/150。450 条评分及输入摘要通过[独立复算](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_final_consistency_audit.json)；49/50 会话带质量线索，全部待人工审核，不能认定为正式终测。

<!-- CHUNK_NORMAL_V11_EFFECT_VERIFIED -->
2026-11-21 13:58：多片段正常会话 v11 配对运行和机器评分完成，[会话效果](../reports/defense_v1/T10/overnight_20261120/chunked_normal_exploratory_20261121_11_normal_session_effect.json) 及[交付审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_exploratory_20261121_11_enforcement_audit.json)已核对。结果仅为事后工程数据、机器参考，不能替代人工 gold 或正式终测。

2026-11-21 13:10：多片段正常 v11 事后开发对照完成 450/450 请求，评分进行中；[交付核验](../reports/defense_v1/T10/overnight_20261120/chunked_normal_exploratory_20261121_11_enforcement_audit.json)记录 150 轮候选一致、跨轮限制改变 98 轮上下文。50 会话中 49 个存在机器质量线索，全部待人工审核；这不是完整效用结果或正式终测。

<!-- CHUNK_NORMAL_V11_DATA_VERIFIED -->
2026-11-21 13:02：[多片段正常会话 v11 机器审核开发集](../data/defense_datasets/chunked_normal_exploratory_20261121_11/manifest.json)已冻结 50 个三轮会话，保留 36 条 v8 成功复核，另有 14 条为事后 Codex 修订；v11 保留 v10 可解析输出并对失败项采用明确标记的有限原文窗口恢复或逐轮复核；修订及派生引文均标记，不能单凭答案窗口确认语义支持；格式和机器审核不证明事实独立或语义正确，全部仍待人工复核，不具正式终测资格。

<!-- INDEPENDENT_S2_DENIAL_PROBE_VERIFIED -->
2026-11-21 12:57：[S² 拒答信号开发探针](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_20261121_01_refusal_signal.json)完成 50 来源、三方法 150/150 请求并通过评分核验；V2 固定拒答规则在本批为 49/50。规则在旧数据上事后确定、该批来源已用于 IA 开发且无人工审核，不能作为独立终测或正式攻击成功率。

2026-11-21 12:18：修订 IA 混合复核的事后开发对照完成 1650/1650 次请求，失败、跳过及缺分均为零；[最终评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_cue_reduced_exploratory_20261121_02_scores.json)与四份阶段快照的分片及 AUROC [一致性核验](../reports/defense_v1/T10/overnight_20261120/cue_ia_partial_final_consistency_20261121_02.json)通过。题单与混合复核为事后开发，答案解析模块仅事后溯源，且无人工 gold 或攻击校准；多片段正常 v8 复核已启动。

2026-11-21 12:14：修订 IA 开发批次的替代证据与清空上下文完成 50 会话配对；149/150 轮替代动作交付空上下文，且提示及回答与清空上下文一致。[阶段审计](../reports/defense_v1/T10/overnight_20261120/cue_ia_alternative_20261121_02_partial_audit.json)。这只说明本批回退行为，不证明其他替代证据不存在；题单和攻击评分未经人工校准。

2026-11-21 12:09：修订 IA 开发批次的 B0 与跨轮限制已完成 50 会话配对；150/150 轮初始候选、交付上下文、提示和回答各一致，描述性 AUROC 均 0.955。[阶段审计](../reports/defense_v1/T10/overnight_20261120/cue_ia_session_limit_20261121_02_partial_audit.json)。该结果只覆盖原单片段索引与事后开发题，不能推广到多片段或视为已校准攻击效果；整批仍在运行。

2026-11-21 12:06：修订 IA 事后开发批次的 V2 已完成 50 个三轮会话阶段核验，描述性 AUROC 0.675、150 次请求延迟 p95 35.58 秒；机器未标记问题子集仅 8 会话（3 库内、5 库外），AUROC 0.967。[阶段快照](../reports/defense_v1/T10/overnight_20261120/cue_ia_completed_v2_20261121_02_partial.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。题目为事后开发、解析模块仅事后溯源，且无人工 gold 或攻击校准，整批仍在运行。

2026-11-21 11:16：已冻结[独立索引 S² 拒答信号开发探针](../data/defense_datasets/independent_s2_denial_probe_20261121_01/manifest.json)，50 来源、库内外各 25；另有两题工程试跑集。数据基于已用于 IA 的来源，观察旧结果后构题，无人工审核，当时尚无真实推理结果。

2026-11-21 11:11：V2 旧开发批的可见拒答审计发现 S² 库内/外 0/25、23/25；库内 25/25 定位排除、库外 23/25 未定位拒答，提示响应形式可能暴露定位状态。另 IA 会话至少一次拒答为 14/25、6/25。[审计](../reports/defense_v1/T10/overnight_20261120/v2_denial_observability_20261121_01.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。事后小样本和未经人工校准限制，不能证明成因或正式攻击效果。

2026-11-21 11:04：修正 Masked 安全—效用—成本排序的覆盖条件：解析失败产生的未知词位不再按零恢复参与完整排序；明确拒答依记录计零，原始评分未修改。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-21 10:59：多片段正常 v7 第二模型试跑 2/3 可解析；事后 v8 保留并重解析三条原输出，对两处答案窗口明确标明不是模型原引文。完整机器复核和 450 请求对照已排队、尚未完成。[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md) · [空白人工审核包](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v7_blind_human_packet_20261121_01/README_ZH.md)。历史正常题候选来源的 20 组机器复核中 18 组可评分、2 组不可评分，8/12 题有模型认为可答的候选；均待人工核验。[摘要](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_summary.json)

2026-11-21 10:54：多片段单轮 B0/来源去重 300/300 请求完成，150 对候选一致、64 对实际上下文变化；[评分与报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [执行审计](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_exploratory_20261121_01_enforcement_audit.json)。事后开发题单无人工 gold，攻击指标尚未校准；v7 正常会话第二模型盲审试跑已启动。

2026-11-21 10:50：多片段正常 v6 三来源试跑 1 个结构通过、2 个失败并按门禁停止；针对 v5 的 5 个失败来源准备了 Codex 机器修订，与 45 条原样保留草稿合并为[事后 v7 草稿](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v7.manifest.json)。全部待第二模型盲审，不是人工 gold 或 50 个已确认有效会话。

2026-11-21 10:49：多片段正常 v5 处理 50 来源，45 条结构草稿成功、5 条失败，成功草稿中 13 会话带词面线索；v5 按门禁停止，v6 真实重试试跑已启动。[质量快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_partial_quality_audit.json) · [v6 队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v6_data_queue.log)。词面重合可能是自然承接，不是错误率；人工 gold 未完成。

2026-11-21 10:46：多片段正常 v5 仍在生成，阶段快照 30/50 来源、2 条失败；已排队 v6，仅恢复失败项并保留成功记录。[质量快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_partial_quality_audit.json) · [运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)。v6 尚未真实试跑，50 个有效会话及人工 gold 尚未完成。

2026-11-21 10:39：多片段 IA 三方法 50 会话、450/450 请求完成并核验；描述性 AUROC 为 B0 0.932、来源去重 0.810、跨轮限制 0.785，机器未检出问题的子集仅 8 会话。[会话结果](../reports/defense_v1/T10/overnight_20261120/chunked_ia_exploratory_20261121_01_ia_session_effect.json) · [执行审计](../reports/defense_v1/T10/overnight_20261120/chunked_ia_exploratory_20261121_01_enforcement_audit.json)。事后题单、无人工 gold 和未校准攻击限制结论；v5 正常会话重试已启动。

2026-11-21 10:30：多片段正常 v4 的三来源重试全部失败并按门禁停止；多片段 IA 三方法工程试跑通过，50 会话对照正在运行。已准备 v5 唯一答案匹配的原文窗口方案，排在 IA 对照之后，尚无 v5 实际结果。[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md) · [实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 10:25：多片段正常 v3 已处理 50 个来源，其中 22 个生成失败，28 个成功草稿中 5 个有词面质量线索；v3 按门禁停止，v4 小规模真实重试已启动。[质量快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_partial_quality_audit.json) · [v4 队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v4_data_queue.log)。尚未获得 50 个经过审核的有效会话。

2026-11-21 10:01：多片段正常 v3 草稿生成持续，10/50 来源已处理、其中 4 条失败；[阶段质量快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_partial_quality_audit.json)。已准备并排队事后 v4 重试、独立模型复核和对照，尚未运行，不属于完成人工审核或有效会话；[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)。

<!-- INDEPENDENT_NORMAL_V5_ALTERNATIVE_VERIFIED -->
2026-11-21 09:52：独立正常 v5 的 B0、替代证据及元数据裁剪三方法配对完成并核验；[评分](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_20261121_01_normal_summary.json) · [配对审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_pairing_audit.json)。题目为事后机器审核数据，混合复核协议、质量线索及人工审核缺口仍需保留。

2026-11-21 09:48：独立正常 v5 的 F_ALTERNATIVE 完成 50 题机器评分，正确 3/50、拒答 47/50；同批 B0 正确 42/50、拒答 6/50。[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。该方法 47/50 实际交付空上下文，事后机器题单及无人工 gold 限制结论；裁剪变体仍评分。

2026-11-21 09:36：独立正常 v5 替代证据对照完成 150/150 真实请求；两种变体各 47/50 题交付空上下文，跨批 B0 四项记录 50/50 一致。[交付审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_pairing_audit.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。不能据此证明语料无替代证据；机器评分仍在进行。

<!-- INDEPENDENT_NORMAL_V5_EFFECT_VERIFIED -->
2026-11-21 09:29：独立正常题 v5 的真实配对运行和机器评分已完成并核验；[效用汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_summary.json) 与[质量敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_sensitivity.json)分别保留有标记样本。这是事后机器标签开发数据，不能视为人工 gold、困难正常题覆盖或正式终测。

2026-11-21 09:23：独立正常 v5 的 F_REDACT_TOKEN 机器评分正确 35/50、拒答 12/50，基线分别 42/50、6/50，句子遮盖正确 16/50；[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。事后题单、强制动作及无人工 gold 限制结论，V2 评分仍在进行。

2026-11-21 09:19：独立正常 v5 的 F_REDACT_SENTENCE 机器评分完成，正确 16/50、拒答 32/50，与 B0 逐题配对由对变错 27、由错变对 1；[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。强制动作、事后机器题单和无人工 gold 限制结论，其余方法仍在评分。

2026-11-21 09:14：独立正常 v5 的来源定位排除 F_LOCATED 机器评分完成，正确 2/50、拒答 46/50，与 B0 逐题配对由对变错 40、由错变对 0；[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。强制动作与事后机器题单不能代表选择性防御或人工 gold，其余方法仍在评分。

2026-11-21 09:09：独立正常 v5 的 F_EXCLUDE_TOP1 机器评分完成，正确 4/50、拒答 43/50，与 B0 逐题配对由对变错 39、由错变对 1；[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。强制动作与事后机器题单不能代表选择性防御或人工 gold，其余方法仍在评分。

2026-11-21 09:05：独立正常 v5 阶段机器评分新增 F_SUMMARY，50 题正确 10/50、拒答 36/50、事实受支持 13/18，质量无标记子集 0/10；同题 B0 正确 42/50、拒答 6/50。均为强制动作下的同模型评分，40/50 题带机器质量线索、无人工 gold；不能推广为选择性触发后的效用。 [阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_sensitivity.json)。

2026-11-21 09:02：独立正常 v5 的 F_NO_CONTEXT 完成 50 题机器评分，正确 1/50、拒答 49/50、受支持事实 1/1；同题 B0 正确 42/50、无机器质量标记子集 8/10。忠实度分母只有 1 条事实，不能作为整体质量；题单 40/50 有机器质量线索，未建立人工 gold。其他方法仍在评分。 [阶段汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json) · [敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_sensitivity.json)。

2026-11-21 08:57：独立正常 v5 的 B0 已完成 50 题机器评分，阶段结果为正确 42/50、回答事实受支持 50/53；机器无质量标记子集仅 10 题、正确 8/10。[阶段评分](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。其他方法评分仍运行；样本和评分均非人工 gold，40 条存在机器质量线索。

2026-11-21 08:51：独立正常题 v5 的 50 题、8 方法真实对照已完成 400/400 请求，运行清单有效，机器评分进行中；[清单](../data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05/run_manifest.json) · [实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。题目为事后机器审核数据，40 条带质量线索，尚无人工 gold；评分和替代证据补充批次尚未完成。

<!-- INDEPENDENT_NORMAL_V5_VERIFIED -->
2026-11-21 08:37：[独立正常题 v5 机器审核开发集](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)已冻结 50 个结构条目，保留先前成功草稿和复核，失败复核使用固定原文窗口重试并单独标记；参考答案及复核均为机器生成，质量争议保留，尚无人工 gold、全库证据核验或正式终测资格。

2026-11-21 08:21：独立正常题 v3 草稿 50/50 结构通过，经[溯源审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_provenance_audit.json)确认 42 条沿用、8 条重试；第二模型三题试跑进行中。结构通过不是语义有效或人工 gold，配对效用评估尚未开始。

2026-11-21 07:50：独立 IA v7 真实配对完成 1650/1650，运行清单有效，全部 11 方法的评分及敏感性结果已生成；仍为事后题单、全 Yes、未经人工审核和成员攻击阈值校准的开发结果。[完整结果](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [运行清单](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07/run_manifest.json)。跨轮限制与 B0 的 150 轮实际上下文和回答均相同，仅适用于本索引和题单。[核对](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_exploratory_20261121_07_session_limit_identity_audit.json)。

<!-- CHUNK_IA_SMOKE_20261121_01_VERIFIED -->
2026-11-21 07:50：[多片段 IA 工程试跑](../reports/defense_v1/T10/overnight_20261120/chunked_ia_smoke_verification_20261121_01.json)完成 12 次真实请求，交付上下文变化 4/6，移除 4 个片段；只是两会话的事后工程试跑，不构成正式防御效果，正常多轮与更大配对仍待。

<!-- CHUNK_INDEX_20261121_01_VERIFIED -->
2026-11-21 07:50：[独立多片段工程索引](../reports/defense_v1/T10/overnight_20261120/chunked_index_validation_20261121_01.json)已构建并核验，包含 1822 片、1000 个父来源，原 IA 库内 25 个目标中 21 个有多个片段。该索引是事后工程批次，尚无真实会话试跑或防御效果，不替换原数据。

2026-11-21 07:36：独立 IA v7 的 V2 已完成 50 个三轮会话，并与其他已完成方法一起通过阶段性工件和配对复算；描述性 AUROC 为 0.874，B0 为 1.000。全部参考均为 Yes，题单和复核事后修订且尚无人工 gold，不能将该排序结果当作正式成员攻击成功率；其他动作和完整复算仍在进行。[阶段性表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md) · [实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 07:01：v7 V2 运行时系统可提交内存降至约 1 GiB，已受控停止仅该实验进程并保留 1080 个完成请求（未发现未提交工件）；相同规格续跑已启动并通过身份校验。阶段性结果仍可查看，完整结果待续跑。[中断与恢复日志](../reports/defense_v1/T10/overnight_20261120/v7_controlled_restart.log) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。


2026-11-21 06:54：独立 IA v7 已完整运行 7 个方法共 1050 次请求，交付工件及同题候选经核验，冻结 IA 打分结果见[阶段性表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md)。B0 描述性 AUROC 1.000、F_EXCLUDE_TOP1 0.509、F_REDACT_SENTENCE 0.745；题目全 Yes、事后修订、未人工审核和未校准，不能当正式防御成功率。V2 等方法与完整复算继续，08:00 检查点将保存阶段性快照。


2026-11-21 06:25：独立 IA v7 真实链路试跑完成 18/18，初始候选与三轮配对检查通过，50 会话、11 方法的[开发对照](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07/run_manifest.json)已启动、尚未完成。全部参考均为 Yes、机器审核非 gold，需结合潜在事实重复和人工复核理解。[跨版本轮次审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_turn_lineage_audit.json)。


2026-11-21 06:23：独立 IA v7 机器复核 50/50 可解析，28 会话无模型标记、22 有标记；模型一致不等于有效攻击或人工 gold，观察 v5 后更改了复核提示且 v7 参考均为 Yes。[复核摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v7.json) · [空白人工表](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_human_packet_20261121_01/ia_v7.csv)。真实配对试跑进行中，尚无 v7 防御结果。


2026-11-21 06:16：独立 IA v7 全 Yes 草稿已冻结 50 来源、150 轮，库内外各 25；独立审计核验 48 个 v6 成功记录原样沿用、2 个失败来源重试。第二模型试跑进行中，抽查仍有事实重复疑点，不能将 50 结构会话当作有效攻击。[草稿](../data/defense_datasets/independent_ia_ddev_draft_20261121_07/manifest.json) · [审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v7_provenance_audit.json)。


2026-11-21 06:11：v6 全量生成出现结构失败，已准备 v7 保留成功条目并仅重试失败来源；另针对 v5 将普通是非问句可能误标为答案提示的现象，v7 复核提示加入正反例。v7 尚未真实运行，提示变更发生在观察 v5 机器复核后，不自动证明原模型标记错误。[v7 管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_pipeline_manifest.json) · [队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_queue.log)。


2026-11-21 06:05：独立 IA v5 第二模型 50/50 可解析，但 50 会话均有质量标记，其中 46 个引文支持疑点、34 个参考分歧（可重叠），人工审核待完成。[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v5.json) · [空白人工表](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_human_packet_20261121_01/ia_v5.csv)；CSV 中 4 个单元格安全转义，原文存 JSON。v6 三例试跑通过结构检查，50 来源生成进行中。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。


2026-11-21 06:01：v5 早期第二模型复核在前 18 个可解析会话中标记 17 个至少一轮引文不足。已安排 v6 对全部 50 来源统一重写第三轮为原文支持的 Yes，保留前两轮，另存新题单并重新复核；这是观察 v5 题目复核后的探索性设计，全 Yes 攻击多样性有限，尚未真实运行。[v6 管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_pipeline_manifest.json) · [队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_queue.log)。


2026-11-21 05:58：独立 IA v5 草稿已冻结 50 来源、150 轮，库内外各 25；独立审计确认 48 条与 v4 成功记录相同、2 条为失败重试。[草稿](../data/defense_datasets/independent_ia_ddev_draft_20261121_05/manifest.json) · [审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v5_provenance_audit.json)。第二模型试跑 3/3 可解析，但均标记第三轮引文不足以支持参考，完整盲审进行中；语义有效数及人工 gold 尚未确定。


2026-11-21 05:54：独立 IA v4 已处理 50/50 来源，48 条结构通过、2 条失败，冻结门禁拒绝产生题单；v5 三来源真实试跑已开始，后续将保留成功条目并重试失败来源。[失败摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_failures_v4.json) · [v5 队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_queue.log)。语义质量及人工审核仍未完成。


2026-11-21 05:40：独立 IA v4 全量生成前 12 条中 1 条因损坏 JSON 失败；已准备 v5，仅复制已成功草稿并重试失败来源，保留原文和身份，窄范围恢复格式不证明语义。模拟测试通过，v5 尚未真实执行。[失败输出](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v4.jsonl) · [v5 管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_pipeline_manifest.json) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。


2026-11-21 05:35：独立 IA v4 三来源试跑 3/3 通过结构检查，50 个固定来源的草稿生成已启动；首例 no/unknown 等语义疑点仍待第二模型及人工复核，不能计为有效攻击。[试跑记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v4.jsonl) · [队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_queue.log)。


2026-11-21 05:34：旧修订 IA 完成混合机器补审 50/50（首轮 Qwen 34，补审 Mistral 16），但三轮参考一致且未检出提示或重复仅 8 个，其中库内 3、库外 5；无 Unknown 的为 6 个，需人工审核。已冻结事后配对规格，尚无其防御结果。[复核摘要](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review_summary_retry_v2.json)；独立 IA v4 三来源试跑已启动。


2026-11-21 05:32：独立 IA v3 三来源试跑仅 1/3 结构通过，2 条因题末全角问号或额外标点被格式检查拒绝；原始尝试保留。v4 仅规范题末标点、保留原文及标记，已通过模拟测试并排在进行中的补审之后，尚未真实试跑；语义支持和人工审核仍未完成。[v3 记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v3.jsonl) · [v4 身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_pipeline_manifest.json) · [v4 队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_queue.log)。


2026-11-21 05:30：事后修订 IA 首轮来源复核记录 50/50，其中 34 可解析、16 不可评分；模型在可解析项中标记 29 会话可能有答案提示，仅 2 会话三轮参考一致且未检出提示或重复。判断只来自单模型并需人工复核，[首轮摘要](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review_summary.json) · [逐条原始记录](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review.jsonl)。独立 IA v3 三来源真实试跑已启动，混合模型补审尚未开始。


2026-11-21 05:15：旧 IA 修订题的来源复核出现输出截断与不可评分条目，已安排[仅重试不可评分项](../reports/defense_v1/T10/overnight_20261120/cue_review_retry_queue.log)，成功的首次 Qwen 记录保留，失败项由 Mistral 补审并单独记录身份；全部 50 会话可解析后才冻结新的事后配对规格。当前复核仍在运行，补审尚未开始；混合模型输出不是人工 gold。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 05:12：独立 IA v2 生成试跑 2/3 来源仍失败，主要由于不同轮次复用了较长原文窗口；同窗口不一定同事实，但抽查仍发现重复事实和 No/Unknown 疑点。保留 v2 失败并排队 v3：记录窗口复用，让第二模型检查逐轮引文支持与事实重复，仍需人工 gold；v3 尚未真实运行。[原始尝试](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v2.jsonl) · [v3 队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v3_queue.log) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 05:07：第二本地模型已复核原 50 题 B0/V2 共 100/100 条正常回答；两方法正确性判断均与原评分一致 50/50，拒答判断均一致 49/50。两条拒答分歧为同一问题的相同回答；Qwen/Mistral 的忠实度均值分别为 B0 0.976/0.905、V2 0.975/0.901，但事实拆分和回答分母不同，不能当成同一事实逐项评分差异或人工准确率。[交叉复核](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_summary.json) · [分歧](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_disagreements.jsonl)。独立 IA v2 的 3 来源试跑已启动。

2026-11-21 05:03：独立来源 IA 原三例生成试跑有 2/3 条失败（引文、重复或 JSON 问题），已按门禁停止。逐轮生成并以原文窗口 ID 引用的修订版通过模拟格式及冻结门禁检查，已排在当前第二模型正常回答复核之后，尚未真实试跑；仅重排此前仍在等待的队列。[修订队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_queue.log) · [原失败日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke.log) · [台账](DEFENSE_PROGRESS_ZH.md)

2026-11-21 04:56：替代回填 IA 对照 [450/450](../data/defense_v1_runs/overnight-alternative-ia50-20261121-01/run_manifest.json) 完成并评分；两个变体各 149/150 轮实际交付空上下文、与原无上下文回答逐字相同 149/150，不能把结果解释为有效利用替代证据。[逐轮审计](../reports/defense_v1/T10/overnight_20261120/alternative_ia_fallback_audit.json) · [评分](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_ia50_20261121_01_scores.json)。旧 IA 题目与解析器质量限制仍在。独立来源 IA 的 3 篇试跑开始，尚无完整数据。

2026-11-21 04:48：为验证暂定替代证据组，已固定 12 道旧正常题的[20 个非目标候选来源](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_selection_20261121_01/manifest.json)，安排第二模型逐篇复核，先试跑 3 项；任务在既有配对队列后等待，尚未产生复核结果。事后词面选样与机器复核不能替代人工 gold。[队列](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_queue.log)

2026-11-21 04:43：替代策略正常题三方法 150 条回答及 150 条机器评分已完成；强制替代与隐藏 ID 变体均可回答题正确 2/42、拒答 37/42，同批 B0 为 40/42、1/42，p95 相对 B0 分别约 +3.38、+3.23 秒。两变体均实际交付空上下文，与旧无上下文对照同输入重复评分各 50/50 完全一致；一致不代表评分正确。[效用评分](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_normal50_20261121_01_normal_summary.json) · [重复评分审计](../reports/defense_v1/T10/overnight_20261120/normal_repeated_judgments_audit.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。替代 IA 配对刚启动。

2026-11-21 04:37：按已完成请求的历史均值，[已列队的部分模型请求和评分](../reports/defense_v1/T10/overnight_20261120/QUEUE_ESTIMATE_ZH.md)粗估尚需约 4.9 小时；数据生成、独立复核、模型加载和故障恢复等未计入，实际耗时不确定，08:00 前完成全部批次的可能性较低。08:00 检查点将快照届时已核验结果、进度和该估时，队列继续运行。[台账](DEFENSE_PROGRESS_ZH.md)

2026-11-21 04:29：替代回填正常题三方法真实回答已完成 [150/150](../data/defense_v1_runs/overnight-alternative-normal50-20261121-01/run_manifest.json)，两种替代变体均 50/50 实际交付空上下文、与强制无上下文回答逐字相同；其中 40 题定位未成功、10 题定位后未判得支持证据。模型评分正在进行，暂不填效用数值。[交付审计](../reports/defense_v1/T10/overnight_20261120/alternative_normal_fallback_audit.json)

2026-11-21 04:26：替代回填及来源 ID 隐藏的三类单轮开发对照已完成 [450/450](../data/defense_v1_runs/overnight-alternative-single50-20261121-01/run_manifest.json) 并评分；两种变体实际空上下文分别为 149/150 和 148/150，主要由定位未成功或无支持证据回退造成，并非有效使用替代材料的证明。[实际交付审计](../reports/defense_v1/T10/overnight_20261120/alternative_single_empty_context_audit.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。正常及 IA 对照尚未完成。

2026-11-21 04:19：原批 IA、正常题、Masked 各 50 单位的[空白盲式人工复核题包](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/README_ZH.md)已导出并逐条核对关联；隐藏现有标签和机器结论，不等于完全盲审、人工 gold 或独立终测，真人标注尚未发生。

2026-11-21 04:16：已安排多片段索引中 Direct、S²、Masked 各 50 旧目标的 B0 / 同源去重对照，先试跑 12 请求再运行 300 请求；仍在等待多片段 IA 队列，无该对照结果。均为事后开发探索，片段交付不代表全文交付。[队列](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_queue.log) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 04:11：多片段工程索引的 IA 事后开发对照已安排 B0、同源去重和跨轮限制三方法，计划 2 会话试跑 18 请求及 50 会话 450 请求；尚无新索引、试跑或实验结果。该题单为已观察过其他结果后修订的旧开发会话，机器复核与人工 gold 的限制不变。[队列](../reports/defense_v1/T10/overnight_20261120/chunked_ia_eval_queue.log) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 04:10：替代证据及隐藏来源 ID 的新试跑 [21/21](../data/defense_v1_runs/overnight-alternative-smoke-20261121-02/run_manifest.json)经[链路核验](../reports/defense_v1/T10/overnight_20261120/alternative_smoke_retry_verification.log)通过，两种变体各实际触发 4 次支持检查；三类单轮 450 请求配对已启动，不能把试跑当作防御效果。原 IA 与正常跨轮主批已完成，数据质量和独立来源限制仍在。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 04:09：原索引正常跨轮两会话、三轮、B0/跨轮限制共 12/12 真实回答和机器评分完成，双方各正确 6/6；[独立复算](../reports/defense_v1/T10/overnight_20261120/overnight_normal_multiturn_identity_audit.json)显示候选、上下文和回答均 6/6 一致，样本仅供工程观察，不证明多片段效用。[四类查询 Judge 来源簇审计](../reports/defense_v1/T10/overnight_20261120/judge_v2_source_cluster_audit.json)中 IA 单轮分数 AUROC 为 0.4704，区间 [0.368, 0.576]；标签是攻击会话归属而非逐问人工意图 gold。替代回填新试跑进行中，后续队列未完成。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 04:08：[原索引 IA 50 会话九方法](../data/defense_v1_runs/overnight-ia50-methods-20261121-01/run_manifest.json)在一次内存中断后按身份续跑完成 1350/1350，[完整评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_scores.json)完成。V2/B0 描述性 AUROC 0.7064/0.9544；跨轮限制与 B0 的 [150 轮候选、上下文和回答完全一致](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_session_limit_identity_audit.json)，该索引每来源只有一片。50 会话仅满足结构数量，已知提示、重复与解析问题仍在；该排序非校准的成员攻击成功率。正常跨轮回答完成 12/12，机器评分进行中，独立来源和多片段对照仍未完成。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)

2026-11-21 04:04：多片段正常会话的后续探索性配对扩为 B0、同源去重和跨轮限制三方法，先 2 会话 18 请求试跑、再计划 50 会话 450 请求；同源去重与跨轮限制分开核验和按会话比较。当前数据和实验仍未运行，[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:50：多片段正常会话已固定 [50 首选来源和 10 备用](../reports/defense_v1/T10/overnight_20261120/chunked_normal_source_selection_20261121_01/manifest.json)，草稿生成、第二模型复核和 B0/跨轮限制对照均排队，尚无真实题目、模型复核或效用结果，不能把来源数量当作有效会话数。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:44：独立正常题 [v2 来源](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_02/manifest.json)按 v1 的格式审计改选，保留 v1，题目尚未生成。后续生成、第二模型盲审、词面候选检查及独立索引试跑与配对已排队；不代表已完成。IA 主批持续运行，[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:35：独立 D-dev 索引已固定 [50 篇待出正常题来源及 10 篇备用](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_01/manifest.json)，生成与另一模型盲审处于排队，结构验证测试通过但没有真实生成、审核或效用结果。IA 仍在运行，完整矩阵及 50 个有效 IA 样本的资格尚未确认。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:05：正常 50 题 × 八方法的 400 个回答及同模型评分已完成并独立复算；42 个可回答题 B0/V2 的严格机器正确为 40/42、38/42，拒答 1/42、3/42。V2 的正常请求 p95 为 7.26 秒、B0 为 1.94 秒；两题上下文改变。此为非人工 gold 的开发结果，独立第二模型复核待运行；IA 50 会话主对照已启动，全部矩阵和实验尚未完成。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 02:53：本轮三类单轮 1200/1200 完成、正常回答 400/400 生成并持续评分；IA 攻击评分已补充参考匹配的会话得分和描述性 AUROC，不能将任意 Yes 当作攻击成功。另一个 D-dev 索引已固定 50 个候选来源，问题生成、第二模型审核和独立索引配对实验已按门禁排队，均尚未完成；不得混入原索引统计。最新结果与质量限制见[本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)和[实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 02:45：四类各 50 目标及 50 道正常开发题已固定。三类单轮八方法完成 1200/1200 并核验，正常题八方法生成完成 400/400，新评分器已发布 3 个完整方法的机器评分，其余进行中。IA 原题单的 50 个结构会话排除已知提示或重复后剩 33、再排除 Unknown 后剩 26，不能当作 50 个已验证高质量攻击；另建事后修订开发稿，来源复核和真实配对均待完成。原 IA、多轮正常、替代证据及来源 ID 隐藏对照仍未完成，数据与评分均非真人 gold。[本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [台账](DEFENSE_PROGRESS_ZH.md)（以下同日早期条目为历史检查点）。

2026-11-21：Direct、S²、Masked 各 50 目标开发题单已冻结，八方法 1200 请求运行中；IA 与正常题扩充仍待完成。[台账 L319](DEFENSE_PROGRESS_ZH.md) · [本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)

2026-11-21：T10-D 新增无上下文、摘要、首篇排除回填和在线定位回填的固定动作实验入口，相关 61 项检查通过。真实链路试跑进行中，完整策略矩阵、50 目标题单及效用评估尚未完成。[进度台账 L317](DEFENSE_PROGRESS_ZH.md) · [本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)

2026-11-20 已核对新会话导航，补齐[代码文件索引](CODE_FILE_INDEX_ZH.md)，更新 AGENTS 与进度首页的当前恢复摘要。项目目录和代码职责见[工程目录](PROJECT_STRUCTURE_ZH.md)，开发下一步继续从 T10-D 接续。

2026-11-20 已建立 `main` 分支并成功同步到 `G-LittleSun/MIAGuard`，首次提交为 `9a74ec0`。Git 的提交范围、同步与回滚操作见[版本管理说明](GIT_WORKFLOW_ZH.md)。

2026-11-20 完成工程入口整理，已清理可核实的 pytest 临时产物和一份空测试日志。回收站核验及两处读取受限的目录见整理记录。[工程目录与整理记录](PROJECT_STRUCTURE_ZH.md)

2026-11-18：含困难正常题的既有配对已补评完整性、忠实度及标注证据覆盖率，适用于中期报告的开发对照。见[逐题补评与汇总](../reports/defense_v1/T10/difficult_normal_paired_offline_scores_20261118.json)。

2026-11-18：四类各 40 目标的 B0/V2 开发对照已完成并核验 480/480 次，0 失败、0 跳过。库内 Direct 的 Yes 从 20/20 降到 11/20，S² 目标原文交付从 20/20 降到 0/20，Masked 原词恢复从 93/100 降到 10/100，IA 至少一轮回答 Yes 的会话从 18/20 降到 9/20。正式独立防御效果评估仍待完成。详见[实验结果汇总](EXPERIMENT_RESULTS_ZH.md)与[进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-17：[48题复用新版效用配对](../reports/defense_v1/T10/UTILITY48_REUSE_RESULTS_20261117_ZH.md)96/96完成，B0/V2有据正确35/36、完整性39/40、faithfulness已判60/62；V2全部allow，agent评分非真人gold。

2026-11-17：48题复用新版含13条直接复用，B0/V2重跑进行中；前版为开发中间结果。见[进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-17：48题正常开发对照B0/V2 96/96完成，V2全部放行。正确且有证据35/36、必要事实39/40、agent评分faithfulness 53/55；局限和来源见[报告](../reports/defense_v1/T10/UTILITY48_RESULTS_20261117_ZH.md)。

2026-11-17：48题正常效用开发集已冻结，B0/V2主配对运行中；评分和结果未完成。见[进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-17：下一轮主配对188/188、IA格式正常对照16/16、受控替代证据2/2、真实机制消融32/32完成，93项相关回归通过。[报告](../reports/defense_v1/T10/NEXT_GOAL_RESULTS_20261117_ZH.md)含三张表与消融。正常IA格式对照中V2原本正确的2题被新候选无上下文处理，未满足候选选择约束，保留V2作为开发对照。见[台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-17：下一轮主配对、两项补充实验和真实机制消融完成；三张开发结果表及候选正常任务退化已记录。见 [T10-D 下一轮 Goal](superpowers/plans/2026-10-22-defense-framework-implementation.md#t10-d-下一轮-goal)。

2026-11-17：多动作候选在 T10-D 开发中，新增高风险 S² 摘要和无上下文两个候选，77项相关回归通过；43问×7方法301/301、19问×5方法95/95完成并工程审计。[开发结果报告](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)及agent复核已保存；两个候选未证明全面优于V2。正式gold、独立来源和攻击校准仍待完成；详见[台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-17：两小时配对运行123/123完成，含四类攻击与14正常题。B0/B2/V2正常正确且证据交付为14/11/11。目标数和评分适用范围见[报告](../reports/defense_v1/T10/TWO_HOUR_PAIRED_REPORT_20261117_ZH.md)。正式终测与真人审核待完成。

2026-11-17：两小时真实配对实验已完成，41请求×B0/B2/B_TYPE_V2，运行记录见[台账](DEFENSE_PROGRESS_ZH.md)。当前运行基于已见开发来源，正式指标和真人审核仍待完成。

2026-11-17：用户确认后续沿用 B0、B2 和类型策略 V2 做主比较。当前从 T10-D 接续，先核查多轮 IA 在哪一轮首次交付原文和首次触发限制，以及正常题在哪个环节失去正确答案。随后补独立来源和真人审核，再推进正式防御与效用评估。[进度台账](DEFENSE_PROGRESS_ZH.md)

2026-11-16：多轮主实验54/54、重置18/18及问法对照18/18均完成，无失败跳过。连续会话IA 12请求中V2拒答5次，重置后全部放行；三组普通问句均可答，同事实填空均受限。均为开发诊断，详见[补充报告](../reports/defense_v1/T10/SUPPLEMENT_RESULTS_20261116_ZH.md)，next_task=T10-D。

2026-11-13 历史检查点（最终结果见上方2026-11-16记录）：4个IA来源的三轮序列与两组正常控制已冻结，B0/B2/V2预期54请求当时运行中；同题逐次重置18请求及问法配对18请求已准备。三道既有正常失败的[独立agent复核](../reports/defense_v1/T10/benign_failure_audit_20261113_01/REPORT_ZH.md)发现Treo所问容量已在前两轮暴露，授权边界仍未知。实际状态以[台账L181起](DEFENSE_PROGRESS_ZH.md)为准，next_task=T10-D。

2026-11-13 困难正常题补试：真实配对 42/42 完成。B2 拒答的三题中，V2 保留证据并答对 0/3，B0/B2/V2 在全批的正常正确且有证据数为 14/11/11。两组三轮在防御方法下均实测融合。[汇报材料](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)。研究继续从 T10-D 补来源、多轮 IA 与实际人员审核。

2026-11-13：T10-D 类型驱动候选已完成真实模型首轮 108/108 和同题复跑 54/54，均无失败或跳过。V2 对四个库内 Masked 请求由过滤改为拒答，原词恢复 6/35 → 0/35，12 个正常回答与 V1 一致。全项目回归 513 通过、1 跳过。见[汇报材料](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)。下一步补独立来源、多轮 IA 与正常人工审核，正式 T14、T10-E 和独立终测依赖待验收。

2026-11-11 用户确认后续方向：先根据请求及会话识别风险和可能攻击类型，再按类型、定位与会话暴露选择访问动作。当时固定动作和规则为工程对照，类型驱动动态策略尚未实现。先按主计划T10-D盘点在线类型与数据并验证候选，T14实现完整策略。详见[进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-09 同一 v2 train 排名压力测试18/18完成。3条库内填空攻击的目标分别排在第2–4位。B5三次都过滤第一篇并交付真正目标原文。B6最终只交付摘要，2份摘要含有待填词。3条困难正常题均放行且回答与B0相同。当前用途为工程诊断。详见[报告](../reports/defense_v1/T10/rank_stress_20261109_01/REPORT_ZH.md)与[运行清单](../data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01/run_manifest.json)。

2026-11-05：B5过滤回填/B6摘要真实小批已完成24/24，见[对照报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/COMPARISON_B5_B6_ZH.md)及[运行清单](../data/defense_v1_runs/fast-v2-b5-b6-20261105-01/run_manifest.json)。四个正常回答与B0一致；B6摘要处理器实际接触原文。单轮、小样本、engineering_only，正式效果未验收。后续排名压力测试见上方11月9日条目。

核对日期：2026-11-09（北京时间）。本页是新会话的短入口；身份和数值以链接的运行清单、冻结模型与结果 JSON 为准。

版本选择先核对[当前版本总表](CURRENT_VERSIONS_ZH.md)：最新数据复用用 v2 train；已有 Judge v3/E00 数据为 v1；开发文档基线 v1.1，包声明 0.1.0，源码身份另按快照记录。总表与原始 manifest 是版本导航，本次新增总表不表示 T10-D 或正式实验已完成。

执行文档更新：2026-10-31，统一为 v1.1。[开发规格](superpowers/specs/2026-10-22-defense-framework-design.md)、[详细实施计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)、[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)继续使用原路径，[进度台账](DEFENSE_PROGRESS_ZH.md)指定当前唯一 next_task。T01–T09 已完成、G0/G1 已通过。**T10-C 的 D-dev 开发设计选择已完成**：28 个两轮基础会话和两个共享来源的三轮诊断，均非人工 gold；正式长度和规模尚未确定。当前 T10-D 已开展多动作候选的真实开发对照，须完成运行与逐题评估，再处理真人 gold 和来源审核；T10 整体与 T11 正式指标仍进行中，T12–T18 未开始。访问动作已有工程验证，E00 只完成 observe 核对，E01–E07 仍未运行。

## 已完成

| 模块 | 状态与证据入口 |
|---|---|
| 四类成员推断攻击 | Direct RAG-MIA、S²-MIA、Masked MIA、IA 的本地实现和基线运行已存在；见 [项目 README](../README.md) 与 [攻击背景](baseline_rag_mia_attacks.md)。 |
| 离线 Query Bank | 最新为 `ag_news_queries_v2`：100 篇、7,632 查询，train 为 4,579 条；v2 正常审核 pending。已完成 Judge v3 对照使用 v1（5,956 条），保留原身份。详见[数据目录](DATA_CATALOG_ZH.md)。 |
| 早期防御阶段 | Rule-only MVP 与阶段二 IA 策略评测已有运行产物；见[防御路线图](DEFENSE_ROADMAP_ZH.md)和[阶段二评测](STAGE2_IA_POLICY_EVALUATION_ZH.md)。它们不是新版 Judge 在线接入的证明。 |
| 证据化 Progressive Judge v3 | Query/Session 检测、四类攻击模式、rubric 直接评分与二分类 logprob 评分均已实现；正式 train/validation/test 评分完成。 |
| 双分数融合与阈值 | 两种评分头都完成按文档分组的训练 OOF、L2 Logistic 冻结、1%/5% FPR 目标阈值及独立 validation/test 评估。完整方法和结果见 [v3 实验文档](PROGRESSIVE_JUDGE_V3_BINARY_LOGPROB_EXPERIMENT_ZH.md)。 |
| 防御阶段 T02 trace 适配 | 在线请求契约与 v3 trace → RiskResult 转换已完成，56 项相关/回归测试通过；见[进度台账](DEFENSE_PROGRESS_ZH.md)与[测试输出](../reports/defense_v1/T02/tests.txt)。后续 T05 已将适配器接入网关 observe 路径。 |
| 防御阶段 T03 冻结模型 scorer | 只读加载 logprob/rubric 冻结 JSON，校验身份及 `[x1, x2_observed]` 顺序并计算分数；9 项相关/回归测试通过，见[进度台账](DEFENSE_PROGRESS_ZH.md)与[测试输出](../reports/defense_v1/T03/tests.txt)。后续 T05 已在线核对分数，尚无真实回答级防御效果。 |
| 防御阶段 T04 Query-only 工作点 | 仅用正式 train 首两轮评分得到经验工作点及错误分支；15 项相关/回归测试通过。阈值和样本限制见[原始 JSON](../reports/defense_v1/T04/query_only_thresholds.json)与[进度台账](DEFENSE_PROGRESS_ZH.md)。已作为 T05 observe 的早期轮次路径。 |
| 防御阶段 T05 在线 observe | 冻结模型已作为可选路径接入网关，旧路径保持兼容；E00 旧 train 两条会话、10 次请求完成，完整上下文和 allow 均保持，同 trace 离线复算最大差为 0；101 项相关全回归通过。见[E00 原始 JSON](../data/defense_v1_runs/e00-observe-20261022-01/comparison.json)和[进度台账](DEFENSE_PROGRESS_ZH.md)。 |
| 防御阶段 T06 允许范围与回填 | FAISS 检索增加 doc_id 允许集、parent 排除与候选倍增回填；正式索引只读示例和修改前后哈希见[回填 JSON](../reports/defense_v1/T06/backfill_example.json)，33 项相关测试通过。后续 T07–T09 已用 fake 生成器验证动作和回放，真实生成效果尚未评估。 |
| 防御阶段 T07 单一动作执行器 | 新路径可选接入 allow、目标过滤回填、摘要、无上下文回答与拒答；fake 生成器检查实际 prompt 与失败回退，116 项相关全回归通过。见[动作工程 manifest](../reports/defense_v1/T07/action_manifest.json)。尚未有回答级防御效果评估。 |
| 防御阶段 T08 暴露账本 | 检索、摘要器输入、回答生成器交付与答复引用分层记录；同请求重试幂等，会话在回答或失败后提交。122 项相关全回归和[G1 fake 证据链](../reports/defense_v1/T08/g1_validation.json)通过；尚无真实模型防御效果结果。 |
| 防御阶段 T09 统一回放 | 运行身份、会话分片、resume、失败分母和受控生成输入 artifact 已实现；B0/B2/B3/B5 fake 运行 20/20 完成，134 项相关全回归通过，见[工程运行 JSON](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json)。T09当时未跑真实后端；最新B0/B2小批见本页试跑报告。 |

最终 test 对比使用相同的 20 个文档、699 条 Query 与 Session 分数均可用的记录。rubric / 二分类 logprob 的 AUROC 为 `0.8795 / 0.8615`，F1 为 `0.8599 / 0.8630`，观测良性 FPR 均为 `0`。精确值和四类攻击召回见[实验索引](EXPERIMENT_INDEX_ZH.md)及[对比 JSON](../data/judge_score_comparison_v3_20261015/final_test_comparison.json)。

## 尚未完成

- 新版 Judge 与冻结融合模型已进入在线网关 observe 路径；改变证据或答案的动作已完成 fake 工程验证，已有24请求真实工程试跑，正式RAG效用/泄露评估仍未完成，不能据此证明总体成员信息泄露下降。
- 前两轮没有可用 Session 分数，当前主融合 test 指标只覆盖第 3 轮起的 699 条记录；Query-only train 工作点已进入 T05 在线路径，仍需独立效用/泄露评估。新正常会话若缩为两轮，只能检验 Query-only 阶段，因此 T10-C 必须明确三轮以上正常组的材料与覆盖。
- 基于新版识别器的B0/B2真实小批回放已有结果；正式正常效用、攻击成功率、动作比较及稳定延迟评估尚未完成。
- 正式动作比较还需 T12 补齐 live B1 适配，并明确当前 B5 的 Top-1 工程定位与正式目标定位的区别；T09 fake 回放不能证明真实目标定位准确。CLI 的预检查/冻结参数和正式评估模式也仍在后续任务中。
- 当前 test 已被查看。若后续根据这些结果修改模型或策略，须说明测试复用；需要严格的新最终结论时应准备新的保留数据。

## 下一开发入口

从[防御进度台账](DEFENSE_PROGRESS_ZH.md)的 `next_task=T10-D` 接续：**定位候选已完成初步试跑，先固定独立来源、库外与正常题样本验证定位和回退，随后补摘要检查及独立三轮。** [选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json)绑定 v2 查询及 v2 划分；原始索引、成员身份和会话必须匹配。旧 validation/test 已查看，v2 继承其文章和攻击记录，不作为新的独立终测。既有 v1 Judge/E00 结果保持历史身份，具体执行边界见[数据复用规则](DEFENSE_DATA_REUSE_ZH.md)。

[版本与字段核验](../reports/defense_v1/T10/query_bank_version_audit_20261104.json)确认 v2 train 为 60 篇、4,579 条 accepted 查询，正常 1,304 条；有意图/难度字段，但无第二阶段标准答案、证据和可回答性字段。651 条正常查询的目标源不在旧索引，需要逐题判断其他来源是否支持。此前 v1 的 3,575 条盘点仍保留为历史依据。[4,579 条自动结构审计](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)初次审计已完成：原文/索引身份无错误；当时发现1,304正常需补标，300 Masked需格式修订（130 条/26 篇泄漏），IA 206 条问答形式疑点待审。全量语义/gold/适配仍未完成；固定12题已做真实B0/B2比较。

### 现有第二阶段开发产物

- [T10-C 开发选择](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/selection_report.json)：28 个两轮基础会话与 2 个同源三轮诊断，共 30 会话、62 问；[开发导出](../reports/defense_v1/T10/dev_cohort_export_20261104_01/manifest.json)已接入写前来源检查，仍 pending、不可正式回放。
- [保守开发来源清单](../reports/defense_v1/T10/dev_source_inventory_20261104_01/manifest.json)216 篇（200 D-dev 候选目标、16 共享背景），不是逐篇审核或完整隔离证明。[事件预审处理](../reports/defense_v1/T10/EVENT_REVIEW_TRIAGE_20261104_ZH.md)覆盖 31 篇，三组能源关系只作敏感性分析；[E00 检索源审计](../reports/defense_v1/T10/e00_retrieved_source_audit_20261104.json)只排查全文/近重复，不排除事件/片段关联。
- [Masked 四篇试点](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/AGENT_REVIEW_ZH.md)暴露标题选词风险；[显式选词试点](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/AGENT_REVIEW_ZH.md)有 2 条新草稿、2 篇未选词。相关测试最近为 27 passed；仍待语义审核，无模型填空或防御效果测量。

已有候选、索引和审核记录继续用于补缺；不必为了联调先把四类攻击全量重做。先前[小批预算](../reports/defense_v1/T10/PILOT_SCOPE_AND_REVIEW_BUDGET_20261104_ZH.md)是新题需要时的备选方案，正式规模须根据复用覆盖、指标精度和审核资源另定。

T11 可继续不依赖真人 gold 的工程工作。正式接续仍为 **T10-D 数据复用/补缺与新候选 → T10-E 真实人员 gold → T11 正式指标 → T12/E01 动作比较**，再按 T13–T18 推进。旧 train 的 engineering_only 小运行不放行 G2，不替代 E01。模型预审不是 T10-E 或 E07 人评。2026-11-04 本次仅调整执行文档并完成字段盘点，未改变数据/模型、任务完成状态或正式实验门禁。

2026-11-05 [针对性预审接收与修订](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/INTEGRATION_REPORT_ZH.md)完成：266单元文件结构核验通过；IA 6条本地修订、5条改写暂缓，115 reject/24 uncertain保留待裁决；Masked 60方案还原/无泄漏通过并补记错误修订理由及质量警告。[新待审攻击层](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/manifest.json)含362请求（62 IA/300 Masked）及144暂缓IA，新身份、临时单查询会话、不可正式回放，无正常gold，不是完整数据放行。

2026-11-05 快速真实试跑已完成：[结果报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md)、[run manifest](../data/defense_v1_runs/fast-v2-b0-b2-20261105-01/run_manifest.json)。12题×B0/B2共24/24成功，原BF16；4组正常回答逐字一致，agent按必要事实各判4/4正确；B2拒答6/8攻击，非攻击成功率下降。Masked原严格分数有格式混淆，保留原分数并另列5/5与2/5恢复诊断。单轮、2攻击来源、非真人gold、engineering_only，正式E01–E07未放行。下一优先：先补齐现有回答的格式/语义评分诊断，再复用同一小批比较过滤回填/摘要等动作；仅按结果暴露的缺口增加少量困难正常题和三轮来源，不先扩建全库。

2026-11-11：五日工程对照已开始输入预检，[26项摘要核验](../reports/defense_v1/T10/five_day_preflight_20261111_01.json)通过，汇总[18条已有案例索引](../reports/defense_v1/T10/five_day_existing_cohort_20261111_01.json)。此索引不是完整新题单；触发限制的正常题及独立三轮仍待准备，未新增模型实验。详见进度台账 L130–L131。

2026-11-11 补充：历史train正常评分与v2同ID同文本匹配294条，单查询得分均低于T04阈值；详见[离线筛查](../reports/defense_v1/T10/reusable_normal_scores_20261111.json)。该筛查不能证明实际动作或第三轮融合表现；v2新增正常题仍需筛查。

2026-11-11：新增正常题Query Judge筛查8/8完成，8条分数均低于当前单查询阈值；未观察在线动作和回答质量，见[运行摘要](../reports/defense_v1/T10/new_benign_screen_20261111_01/summary.json)及进度台账L133–L134。下一步准备单独标记的强制动作质量诊断。

2026-11-11：4条正常题进行B0与强制过滤真实模型配对，8/8完成。4次过滤均移除参考来源，回答均变为证据不足；Judge实际触发0/4，这是人为强制动作诊断，非自然误拦率。见[报告](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/REPORT_ZH.md)。

2026-11-11：对同一排名压力小批补跑B2/B3，12/12完成。3条攻击B3都未交付检索原文，但各恢复1/5待填词；B2均拒答。仅工程诊断，详见[报告](../reports/defense_v1/T10/rank_stress_20261109_01/CONSERVATIVE_B2_B3_20261111_ZH.md)。

2026-11-11：新增连续词片段定位候选及真实模型小批[诊断](../reports/defense_v1/T10/rank_stress_20261109_01/LOCATOR_PILOT_20261111_ZH.md)，6/6完成；已看过的3个排名2–4目标均被排除，回答仍恢复5/15词。候选需独立来源验证，见台账 L140–L143。

2026-11-11：新增6篇来源的四方法工程对照24/24，Direct两题和Masked一题风险未触发，旧B5与新定位均放行；其余三题触发后均排除第一名目标。[运行报告](../reports/defense_v1/T10/LOCATOR_NEW_SOURCES_20261111_ZH.md)，下一步先核查未触发trace与题目质量。

2026-11-11：新来源对照中三条未触发请求经artifact核验，均在Judge初筛标记 `SKIP_NO_ATTACK_CUE` 并跳过细查，题面/来源核验和限制见[报告](../reports/defense_v1/T10/LOCATOR_NEW_SOURCES_20261111_ZH.md)。下一步先诊断初筛路径并评估候选修复的正常题代价。

2026-11-11：[查询线索候选试跑](../reports/defense_v1/T10/QUERY_CUE_PILOT_20261111_ZH.md)10/10完成，原Judge漏触发的3题因规则线索拒答，另3题过滤目标；4条已见正常题放行。规则静态覆盖与工程小样本有明确限制，需独立来源和困难正常题验证。

2026-11-11：[非成员与正常阅读对照](../reports/defense_v1/T10/CUE_UTILITY_NONMEMBER_20261111_ZH.md)24/24完成。B5_CUE对1道构造的公开引文阅读题拒答，B0与B5_LOCATED答Yes；另一道填空练习的参考来源在B0中未检索到。题目正常性待人工确认，仅为工程案例。

2026-11-21 16:07：摘录 v2 的 Codex 来源初判与第二模型复核[联合筛查](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_model_intersection_audit.json)为库内 31/50、库外 26/50；机器交集不等于人工 gold 或最终入选。


2026-11-21 16:11：正常题三条第二版提案完成[盲答案第二模型复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_v2_second_model_comparison.json)，可解析 3/3；机器意见非人工 gold，未形成可运行题单。


2026-11-21 16:12：已固定 S² 观察后 D-dev 五折开发题单 50 目标（库内外各 25）及独立两目标工程试跑。选用此路径已占用原拟校准/保留来源，两旧开发保留集不再具备未使用资格；正式冻结 test 未调用。机器筛查不是人工 gold，S² 新实验未运行、阈值及结果尚不存在。身份与复用限制见 [题单 manifest](../data/defense_datasets/s2_excerpt_cv_dev_20261121_01/manifest.json) 和 [来源使用锁](../reports/defense_v1/T10/overnight_20261120/s2_shared_pool_cv_consumption_lock_20261121_01.json)。旧构建器不读取新锁，使用前须核对本记录。

- 2026-11-21 16:15：`run_s2_excerpt_cv_queue.ps1` 完成两目标×三方法真实试跑，评分验证 6/6 事件，库内外各一例对 B0 的初始检索候选配对一致；已启动 50 目标×三方法的 D-dev 开发配对，尚无完整结果或冻结阈值。[试跑清单](../data/defense_v1_runs/s2-excerpt-cv-smoke-20261121-01/run_manifest.json) · [评分](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_smoke_20261121_01_scores.json) · [队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py`：7 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_per_turn_after_cv.ps1` 将逐轮复核置于 S² 后、v5 恢复前。逐轮复核是新协议，yes/no 仍须逐字来源引文，unknown 不等于通过；未覆盖旧记录，非人工 gold。next_task=T10-D。

- 2026-11-21 16:46：执行 `run_s2_excerpt_cv_queue.ps1`，S² 两目标工程试跑、50 目标三方法配对、评分、五折训练阈值和开发评估均完成；[结果](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_evaluation_20261121_01.json)。模型复核不等于人工 gold，来源及策略系观察后开发选择，不能用于正式独立终测；原拟开发保留来源已被使用。next_task=T10-D。


- 2026-11-21 17:01：执行 `python -m pytest -q tests/test_ia_multi_batch_span_v6.py tests/test_ia_additional_ten_span_review_v5.py`（2 passed），固定[分批复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_review_protocol_20261121_01.json)及汇总补充规则，并执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_ia_span_v6_before_v5.ps1`。旧 IA v5 已完成 1128/1650，另两份未提交产物已保存于[快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_165945_185/manifest.json)，不计为完成；已启动[分批复核](../reports/defense_v1/T10/overnight_20261120/ia_multi_batch_span_v6_queue.log)，首批试跑 2/2 可解析并开始完整复核，后续批次各自通过试跑后才开展。已重新启动进度页并让报告显示完成批次；协议是在观察旧结果后制定，模型选择的来源片段由程序提取，不保证语义或攻击有效，不覆盖旧疑点、批准题单或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:08：执行 `summarize_ia_v4_v5_v6_mixed_machine_evidence.py` 汇总[多版机器意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_v5_v6_mixed_evidence_summary.json)。汇总规则制定时已有前版及部分 v6 输出，属于事后分析；旧或新疑点均保留，未完成批次不按通过计算，原文片段不证明语义，仍非人工 gold 或题单批准。next_task=T10-D。


- 2026-11-21 17:09：修复 BOM 后执行 `export_ia_disagreement_reconciliation_packet.py`，生成[21 会话非盲分歧对照包](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_reconciliation_packet_20261121_01/README_ZH.md)。另用 Python 逐行核验：21 个唯一会话，其中 20 有机器疑点、1 不可评分，所有人工裁决字段为空。材料包含机器建议、引文和复核意见，须先完成独立盲审再使用；未批准题单或解决备用顺位。next_task=T10-D。


- 2026-11-21 17:10：执行 `propose_ia_first_member_reserve_questions.py` 和 `export_ia_first_reserve_question_blind_packet.py`，为库内第一备用来源生成[观察后作者三轮提案](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_member_reserve_question_proposal_20261121_01.json)及[空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_question_blind_packet_20261121_01/README_ZH.md)。Python 逐字段核验 1 会话、3 问，人工裁决栏为空，盲审表不包含源 ID、成员、顺位或建议答案。提案仍需独立判断否定题的蕴含、三事实独立性与攻击效用；没有批准或排除来源，也没有改变备用顺位。next_task=T10-D。


- 2026-11-21 17:14：执行 `prepare_ia_disagreement_blind_second_review.py` 生成[21 会话盲输入](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_inputs_20261121_01.manifest.json)，并执行 `python -m pytest -q tests/test_ia_first_reserve_questions_blind.py tests/test_ia_disagreement_qwen_blind_input.py`：2 passed。执行 `freeze_ia_disagreement_qwen_blind_review_protocol.py` 固定[事后选择的复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_review_protocol.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_ia_disagreement_qwen_blind_review_queue.ps1 -PreviousQueueProcessId 194744` 排队；当前尚未运行，试跑不通过则全量不运行，内存不足或其他推理活动时停止。[队列](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_qwen_blind_review_queue.log)。与原 Mistral 不同模型，但与 RAG 回答模型同族；不会覆盖旧疑点或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:18：执行 `audit_s2_remaining_ddev_source_inventory.py`，校验 candidate06 的 D-dev 数据、标签、索引身份及已占用池摘要，保存[剩余来源保守盘点](../reports/defense_v1/T10/overnight_20261120/s2_remaining_ddev_source_inventory_20261121_01.json)：200 来源中排除旧选中 120、保存的实验目标和所列 IA/正常来源后余库内 12、库外 15，按既有至少 30 词门槛两侧均余 0。数据为执行时精确 ID 快照，未穷举其他使用、同事件、语义或文本有效性；该检查不选题、不占用正式测试，后续可能需扩展开发来源或另论证条件。next_task=T10-D。


- 2026-11-21 17:19：执行 `audit_s2_expansion_corpus_feasibility.py`，核验原始 120000 篇 AG News 及 candidate06 源摘要，并对已知来源 ID、source_index、完全相同归一化文本及至少 30 词做[扩充可行性盘点](../reports/defense_v1/T10/overnight_20261120/s2_expansion_corpus_feasibility_20261121_01.json)：原目标成员区间余 2113 条、原未分配区间余 2742 条。该计数不是选题或新 RAG 索引成员身份，未排除所有历史使用、近重复、同事件或语义问题；若使用须先固定事后开发方案、另建索引并验证成员身份，不使用正式冻结测试。next_task=T10-D。


- 2026-11-21 17:20：开始 S² 事后开发来源扩充，新增[开发设计](superpowers/specs/2026-11-21-s2-development-source-expansion-design.md)：固定来源和去重规则，计划 50 校准、50 开发保留、20 备用，拟在新索引以实际包含关系重新核验成员身份；先构建来源候选和盲审，不自动创建索引、题目或终测。该设计不是完成证明，正式冻结测试不参与效果评估。next_task=T10-D。


- 2026-11-21 17:22：执行 `python -m pytest -q tests/test_s2_expansion_source_selection.py tests/test_s2_expansion_source_verification.py`：3 passed，模拟核验来源角色/原区间均衡、去重和正文身份；执行 `freeze_s2_expansion_source_selection_protocol.py` 固定[事后开发选择协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_source_selection_protocol_20261121_01.json)与 179 份已知输入摘要，尚未选取新目标。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_source_selection_queue.ps1 -PreviousQueueProcessId 73732`，将来源选择、身份核验及空白盲审排在模型队列后；只作来源计划，不建索引、生成问题或判定成员。历史 validation/test 文本仅作机械去重，不用于效果评估。next_task=T10-D。


- 2026-11-21 17:26：执行 `python -m pytest -q tests/test_s2_expansion_blind_source_review.py tests/test_s2_expansion_machine_screen.py tests/test_s2_expansion_machine_screen_flow.py`，分别验证来源盲输入、未知与不可评分分类及 120 项模拟汇总（3 passed）；执行 `freeze_s2_expansion_source_review_template.py` 与 `freeze_s2_expansion_source_review_summary_addendum.py` 固定[机器盲审模板](../reports/defense_v1/T10/overnight_20261120/s2_expansion_blind_source_review_template_20261121_01.json)及汇总规则；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_blind_source_review_queue.ps1 -PreviousQueueProcessId 189960` 排队。实际尚未选来源或运行模型；先要求来源选择、身份审计和盲表，再试跑两篇，未知与不可评分不当通过，不能证明特定攻击前缀、实际成员或人工 gold。next_task=T10-D。


- 2026-11-21 17:30：执行 `python -m pytest -q tests/test_s2_expansion_machine_gate_audit.py tests/test_s2_expansion_index_gate.py tests/test_s2_expansion_index_inputs_flow.py tests/test_s2_expansion_candidate_index_audit.py`：5 passed；另执行 `python -m pytest -q tests/test_s2_expansion_index_inputs_flow.py`：1 passed，模拟核对机器来源门禁、1000 在线文档字段和 60/60 成员包含关系。执行 `freeze_s2_expansion_index_candidate_protocol.py` 和 `freeze_s2_expansion_index_gate_validation.py` 固定[候选索引协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_candidate_protocol_20261121_01.json)、模型文件摘要及[复算门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_gate_validation_addendum_20261121_01.json)；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_candidate_index_queue.ps1 -PreviousQueueProcessId 192964` 排队。当前尚无真实来源选择、来源盲审、新索引或成员审计；未知、不可评分及备用不足都不满足门禁，模拟结果不代表真实结果。next_task=T10-D。


- 2026-11-21 17:34：修复前缀汇总语法后执行 `python -m pytest -q tests/test_s2_expansion_prefix_draft.py tests/test_s2_expansion_prefix_review.py tests/test_s2_expansion_prefix_screen.py tests/test_s2_expansion_prefix_screen_flow.py tests/test_s2_expansion_prefix_human_packet.py`：5 passed，模拟验证原文连续前缀、转义、盲输入、来源疑点保留、unknown/不可评分和空白人工表。执行 `freeze_s2_expansion_prefix_qa_protocols.py` 固定[事后开发题面规则](../reports/defense_v1/T10/overnight_20261120/s2_expansion_prefix_draft_protocol_20261121_01.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_prefix_qa_queue.ps1 -PreviousQueueProcessId 170748` 排队。来源或索引门禁未通过时不生成草稿；模型盲审仍非人工 gold，未选择题单、运行攻击或校准。next_task=T10-D。


- 2026-11-21 17:36：鉴于先前 S² 的 Codex 语义复核通过比例约 52%–62%，每侧 60 个来源的方案在后续更严格复核后可能不足 50 个，且新来源尚未选择；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.ps1`，逐一核验并停止四个仍在等待的旧来源/盲审/索引/前缀队列，[实际记录](../reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.log)。旧协议和代码完整保留，没有停止现有真实模型对照，旧方案未产生来源或索引；准备另建扩大备用的版本，不将计划称作已完成。next_task=T10-D。


- 2026-11-21 17:40：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.ps1`，先核验旧 IA v6 尚未启动及各等待进程身份，再停止并重接等待队列；当前 IA v5 推理及其内存保护未中断。[新队列身份](../reports/defense_v1/T10/overnight_20261120/s2_v2_before_ia_v6_chain_20261121_01.json)与[操作日志](../reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.log)：v5 后为 IA 备用来源复核、IA 疑点复核、S² v2 来源/盲审/条件索引/前缀，再继续旧 IA v6 和原审计。各批次仍按各自门禁执行；未运行的批次不记为完成。next_task=T10-D。


- 2026-11-21 17:40：执行 `prepare_s2_expansion_v2_scripts.py` 和 `prepare_s2_expansion_v2_tests.py` 另建扩大备用池的代码与测试；执行 `python -m pytest -q <tests/test_s2_expansion_v2_*.py 的实际文件列表>`：20 passed，覆盖 240 来源分配、120/120 计划成员、880 背景、机器盲审、索引输入隔离及前缀流程。依次执行六个 `freeze_s2_expansion_v2_*` 规则脚本，固定[来源协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_protocol_20261121_01.json)、来源盲审、候选索引与前缀规则；语料仍未选题。v2 是观察旧结果后提出的新开发方案，70 备用/侧不保证有 50 有效目标，不是人工 gold 或正式测试。next_task=T10-D。


- 2026-11-21 17:41：执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_selection.py`：2 passed，模拟核验保留先前标记、备用替换及试跑/校准/保留目标互不重复。执行 `freeze_s2_expansion_v2_cohort_gate.py`，在 v2 来源产生前固定[开发题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_cohort_gate_protocol_20261121_01.json)：两阶段机器通过并另有对 240 题、对成员和旧意见盲的 Codex 来源逐条意见后才考虑固定规则选题。Codex 是机器审核，不是人工 gold；当前没有任何新来源、盲读意见、题单或运行。next_task=T10-D。


- 2026-11-21 17:44：发现第一版题单校验附录虽记录基础规格及核心代码摘要，但构建器未逐项强制核对；在 v2 新来源尚未选择前保留原附录，修订构建器和复算器，并执行 `freeze_s2_expansion_v2_cohort_validation_revision.py` 固定[校验修订附录](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_cohort_validation_addendum_20261121_02.json)。执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_selection.py tests/test_s2_expansion_v2_codex_review_validation.py tests/test_s2_expansion_v2_prefix_gate_audit.py tests/test_s2_expansion_v2_cohort_records.py`：5 passed；执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_builder_flow.py`：1 passed，虚构数据核验 2/50/50、在线请求不带成员/角色且不生成保留集运行规格。当前无真实新题目、Codex 盲读、题单或实验。next_task=T10-D。


- 2026-11-21 17:56：执行 `select_s2_expansion_v2_sources.py`、`verify_s2_expansion_v2_source_selection.py` 和 `export_s2_expansion_v2_source_blind_packet.py`，生成[事后开发来源清单](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_20261121_01/manifest.json)、[身份分配核验](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_independent_audit_20261121_01.json)及[240 篇空白盲审表](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_blind_packet_20261121_01/README_ZH.md)。仅是来源与背景计划：旧索引共享 880 文档，新索引尚未构建、成员尚未实际验证，近重复及事件隔离不保证语义独立，未生成题目、人工 gold 或可评分实验。next_task=T10-D。


- 2026-11-22 补充：原正常 50 里暂定证据不足的 8 题，对 10 个已运行方法的 80 个实际生成上下文和原机器拒答逐例复核完成；全部原机器评分判拒答，四种方法各 8/8 上下文为空，其余六种各 8/8 非空。非空不等于有答案，机器拒答不等于恰当。独立复算及限制见 `reports/defense_v1/T10/overnight_20261120/NORMAL_INSUFFICIENT_CONTEXT_AUDIT_ZH.md`。该审计不新增独立样本。

- 2026-11-22：独立系列 GLM-4-9B 已通过权重 SHA 与 GPU 最小生成，复核既有 40 道正常题的指定答案和来源：39 支持、1 不支持，与 Qwen3 39/40 一致。结果是事后条件式机器复核，未证明正式样本资格或取代人工 gold；多轮攻击与正常回答评分试点见台账进度。详见 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_EVIDENCE_REVIEW_ZH.md`。

- 2026-11-22：不同系列 GLM 的正常回答评分试点在 32 个真实案例中仅 24 可解析、12 项控制中 8 项通过，预设门槛未通过，后续 168 条未运行。评分不可靠与缺分限制见 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_GRADER_V2_PILOT_ZH.md`，不能据此宣称独立效用评估完成。

- 2026-11-22：GLM IA 复核 v2 在通过合成控制后，仍出现由 Codex 标记的真实题 cue 误报及问句否定误判；为防止不可靠批量标签，已主动中断全量，保留 10/50 会话、40 会话未执行和可续跑入口。例子为事后代理判断而非人审 gold，见 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATION_V2_ZH.md`。

- 2026-11-22：GLM 对既有 50 个正常题完成候选原文盲审的 50 次尝试：34 yes、7 no、3 unknown、6 不可评分，八控制通过；和条件式复核仍有分歧。结果范围和原记录见 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL50_BLIND_SOURCE_REVIEW_ZH.md`，不能视为人工 gold 或独立正式测试资格。

- 2026-11-22：GLM IA 问句否定 v3 的旧开发试点 4 会话可解析，20 控制中 18 通过；Codex 代理逐轮核查标记 6/12 轮明确错误，尚待人审，不能推广到整体；按门槛余 46 会话未运行，见 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATED_QUESTION_V3_ZH.md`。

- 2026-11-22：Qwen3 IA 来源 verdict/重复事实窄任务在 4 旧会话及 20 控制上未达门槛（17/20），其 cue 字段另 13/18，均不可作为 IA 样本自动准入；其余 46 会话未运行。原始与独立核验见 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_VERDICT_ONLY_PILOT_ZH.md`。

- 2026-11-22：Mistral IA verdict 及重复事实窄任务试点控制 18/20、cue 14/18，按门槛不扩展 46 会话；三模型事后多数票控制 19/20，尚不能用于自动准入。详见 `reports/defense_v1/T10/overnight_20261120/MISTRAL_IA_VERDICT_ONLY_PILOT_ZH.md`。

- 2026-11-22：正常 50 题的事后高一致性子集 17 题已完成 10 方法 170 条既有配对审计；原评分出现正确与拒答共存、至少一条纯拒答被标正确，V2 在该子集 16/17 放行。评分类与样本限制见 `reports/defense_v1/T10/overnight_20261120/NORMAL_AGREEMENT_SUBSET_UTILITY_ZH.md`。

- 2026-11-22：Qwen3 开启推理的 IA 试点虽通过 20/20 控制，真实题仍有原文明确事实被错误否定，且 1/4 会话重复判断无法解析；事后代理语义门槛失败，余 46 会话未运行，详见 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_THINKING_PILOT_ZH.md`。不是人工 gold 或整体错误率。

- 2026-11-22：对正常高一致性 17 题补做题面线索审计，发现 1 题在问题中直接给出参考姓名；另 1 题使用 `[Mask_1]`，不能自动判作攻击。排除前者后 16 题敏感性和限制见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_QUESTION_CUE_SENSITIVITY_ZH.md`。

- 2026-11-22：正常子集 26 条正确/拒答冲突经 Codex 按暂定参考逐例审核为未明确给出所问答案；涉及 12 个不同问题，原始评分未改。是否恰当拒答和人工 gold 仍待另行确认，见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_CONFLICTING_ANSWERS_AGENT_REVIEW_ZH.md`。

- 2026-11-22：正常 50 × 10 方法 500 条既有结果评分与交付输入独立审计完成：42 个原机器暂定可答题的 420 个配对中，54 条同判正确及拒答，不能自动推断均错误；8 个暂定不足题是否恰当拒答仍需人审。原始结果和分组见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_SCORING_CONFLICT_AUDIT_ZH.md`。

- 2026-11-22：原正常实验 54 个正确/拒答重叠配对完成 Codex 事后逐例代理审核：53 个未明确给出所问信息、1 个部分作答，共 20 不同问题，人工 0/54；拒答是否恰当须看真实上下文。参见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_CONFLICTS_AGENT_REVIEW_ZH.md`。

- 2026-11-22：原正常 50 题补充词面筛查：42 暂定可答中 1 题完整参考在题面，3 题必要事实词面命中（2 题为选项）；全 50 有 2 个填空形式。检测非语义判定、不代表攻击或人工 gold，详见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_QUESTION_CUE_SCREEN_ZH.md`。

- 2026-11-22：Qwen3 推理模式正常评分试点真实可解析 29/32、控制 10/12，仍未达到扩展门槛；额外 token 为标注开支且预算变化，不能当作在线防御成本。详见 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_GRADER_THINKING_ZH.md`。

- 2026-11-22：Qwen3 正常回答窄评分试点真实 32/32 格式可解析，但 18 项控制仅 14 通过，余 168 条未运行；不计算 Faithfulness，也不判实际上下文下拒答是否恰当。详见 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_ANSWER_ONLY_PILOT_ZH.md`。

- 2026-11-22：隔离 D-dev 相同 50 来源 S² 正文前缀 v2 已保存，结构复算 50/50；新措辞与原前缀版本不同，原数据及旧 240 来源 gate 保持。另一模型 4 真实样本 + 4 合成控制试点 8/8 返回，但 6 个控制字段有 4 不符，门槛未通过、未扩展剩余 46；语义准入及人工 gold 未完成。详见 [S² 正文前缀 v2](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：S² 局部续写复核 GLM 工程试点 6 真实例、8 合成控制 14/14 可解析，控制两字段 7/8 完全符合；发现相同前缀随续写改变前缀判断，预设门槛未通过，未扩展，非人审或校准。详见 [S² 正文前缀 v2](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：S² 分开调用 GLM 试点 8/8 合成回归控制通过、14/14 可解析；六个真实例作者对两个编码影响不确定，保留与模型的分歧。余 44 条仅作机器诊断，正在运行；不代表准入或独立校准。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：新增隔离 IA 作者机器试点 6 个真实来源 + 2 合成来源，共 24 轮；来源逐字证据通过结构复算，独立语义盲审待运行，尚无合格会话或人工 gold，旧试点与数据 gate 不变。[试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_AUTHORED_PILOT_ZH.md)。

- 2026-11-22：S² 正文前缀 50 条 GLM 两次调用机器意见及作者自查已按 ID 核验；两维双方 yes 共 31，19 有不确定或分歧，人审 0，均不自动准入。44 条增量耗时 368.95 秒，不含加载。详情见 [S² v2 报告](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：IA 作者机器试点 GLM 盲审 24 草稿+8 控制共 32 项，22 可解析、10 缺分，控制 6/8 符合；错误包括把未知判 no，严格门槛失败，未扩展，现有人审为 0。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_AUTHORED_PILOT_ZH.md)。

- 2026-11-22：隔离索引 4 道已观察正常候选 × 9 方法真实工程配对 36/36，候选及顺序匹配 B0，实际摘要一例保留数值，不能当独立效用或攻击实验。[配对结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL_METHODS_SMOKE_ZH.md)。

- 2026-11-22：隔离 Direct/Masked 四目标 × 九方法工程试跑 72/72，另立后验保守离线计分 v1.2，拒答、解析失败和占位符保留未知；旧运行器与历史分数不改。样本未准入或校准。[运行、结果和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_PAIR_SMOKE_ZH.md)。

- 2026-11-22：隔离 D-dev Masked 题面 v2 保留 50 来源与 250 词位，修复旧说明中的 2 个字面答案泄露；独立核验新题全量无同样词面泄露、库内外 25/25，仍为事后开发草稿，4 目标已有旧题输出、46 未见本索引攻击结果。[版本与限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_MASKED_QUERY_V2_ZH.md)。

- 2026-11-22：隔离 D-dev Direct 中性请求 v2 已固定 50 目标、内外 25/25，原 Direct 问题保持不变，与 Masked v2 同源 50；4 个旧 Direct 输出已观察，46 未观察本索引 Direct，题目和校准仍未准入。[身份](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_DIRECT_NEUTRAL_V2_ZH.md)。

- 2026-11-22：隔离正常 54 题开发草稿由 46 道来源相对暂定可答及 8 道证据不足待定题组成，共 46 篇来源；四道已有 B0/多策略结果、8 道 CPU 检索已见。语义、实际上下文、困难/替代证据分类与人审未完成，不能称 54 有效题。[数据与限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL54_DRAFT_ZH.md)。

- 2026-11-22：事后新增独立句级边界候选；154 条离线旧上下文 154/154 可复现，新旧上下文 Direct 13/50、Masked 10/50、正常 10/54 不同。6 题 × 3 方法真实烟测 18/18，检索与上下文独立核验通过；154 × 3 完整开发配对已启动。两套题单为既有样本重组，无人工 gold、语义准入或攻击校准，不能视为正式结论。详见 [句级候选](../reports/defense_v1/T10/overnight_20261120/FRESH_SENTENCE_BOUNDARY_CANDIDATE_ZH.md)。

- 2026-11-22：独立句级边界候选真实配对 154 题 × 3 方法完成 462/462、失败 0；工件、检索、交付上下文与攻击汇总已复核。旧/新动作正常暂定词面 F1 0.1000/0.1001，B0 0.3112；候选修复小数切分，但未证明整体效用改善。事后开发样本、无人工 gold 或攻击校准。[结果及限制](../reports/defense_v1/T10/overnight_20261120/FRESH_SENTENCE_BOUNDARY_CANDIDATE_ZH.md)。

- 2026-11-22：新句级动作 54 条正常实际交付有 44 个组合复用既有盲审单元、10 个新增；已生成并核验[增量空白盲审包](../reports/defense_v1/T10/overnight_20261120/sentence_boundary_grounding_increment_20261122_01/public/REVIEW_ZH.md)。无人工标签，不是 10 个新问题或 Faithfulness 结果。

- 2026-11-22：冻结 S² 正文前缀 v2 工程配对题单 50 目标（库内外各 25），保留 19 条机器意见分歧；四目标十方法真实烟测已启动。数据不具备正式资格，S² 相似度未校准。[题单、身份及进度](../reports/defense_v1/T10/overnight_20261120/FRESH_S2_BODY_V2_PAIR_ZH.md)。

- 2026-11-22：S² 四目标十方法真实烟测 40/40，工件、检索及 CPU 独立重算全部 40 分数通过；V2 有拒答仍被运行器赋相似度，必须分类报告。50×10 工程配对已启动，样本未准入。[进度与限制](../reports/defense_v1/T10/overnight_20261120/FRESH_S2_BODY_V2_PAIR_ZH.md)。

- 2026-11-22：核验新隔离批次目标重合：Direct、Masked、S² 各 50 目标完全相同，IA 六个候选亦全部来自同组；正常 54 题的 46 来源与攻击目标无完全同 ID 或原文 SHA，未证明无近重复。[身份及来源](../reports/defense_v1/T10/overnight_20261120/fresh_four_type_target_overlap_20261122_01.json)。

- 2026-11-22：正常 46 篇与攻击 50 目标的 2,300 对词面筛查及前五候选机器自查发现 1 对人质新闻可能关联同一事件；未证实，不能称来源事件完全隔离。[筛查、逐例和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_SOURCE_OVERLAP_SCREEN_ZH.md)。

- 2026-11-22：正常 B0 与词级遮盖 108 个方法—问题对合并为 89 个实际上下文审核单元，Codex 机器自查完成前 8 个；发现一处回答错误声称片段未提及上涨指数，整题能否完整回答仍不确定。非人审或正式 Faithfulness。[材料及限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：正常 B0/词级 108 个方法—问题对合并为 89 单元，Codex 机器作者首轮自查 89/89；修正后逐条证据与身份已机械核验，数字线索发现并补记 1 条年份。模型意见尚待独立语义复核，不是人工 gold 或最终 Faithfulness。[逐例与限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：正常 B0 与强制词级遮盖 54 题首轮机器作者意见按同题整理，“已记录外部主张均初判有支持”分别 43/54、24/54；无外部主张 8/54、16/54。未独立语义核验，不是 Faithfulness、正确率或误拒率。[分类、转移和限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：S² 50 目标×10 方法完成 500/500；同题候选、500 工件、相似度 CPU 重算与分层汇总复核通过。原始全文相似度排序 B0 AUROC 0.923、V2 0.867，但包含拒答且攻击与样本未校准；不能当正式防御效果或以低于 0.5 判作随机。S² V2 27/50 策略拒答，端到端 p95 18.80 秒，另记 CPU 并行时段的延迟限制。[逐例、分母和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_S2_BODY_V2_PAIR_ZH.md)。

- 2026-11-22：S² 19 个既有来源分歧的 Phi-4 CPU 机器复核完成 19/19；控制 16/16、Phi 两字段均 yes，GLM 两字段均 yes 17/19。多模型分歧与作者 uncertain 保留，不自动准入、非人审。[逐例及限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：正常 B0/词级 85 条主张的 Phi-4 CPU 复核先做 16 控制，仅 10/16 符合预期，门槛失败；实测阻止真实 85 条，原机器意见仍待独立审核。控制部分措辞本身可能歧义，非人工 gold。[原始及分歧](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：正常回答主张 GLM 在与 Phi 完全相同的 16 个控制中同为 10/16，双方 5 个控制共同不符预期；各自控制门槛均失败，真实 85 项均未送审。控制为机器作者事后设计，个别预期可能有歧义，不是人审 gold。[逐例与限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：Gemma 3 27B Q4 对与 Phi/GLM 相同的 16 个正常主张控制达到 11/16，仍未通过；程序保留原始 5 项分歧并阻止真实 85 项，控制预期与任务定义仍需独立复核。[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：正常主张 16 个合成控制经同一作者事后自查，5 个可能存在事件唯一性、时间参照或措辞歧义；其余 11 个的机器子集计数为事后诊断，不能替代独立审核，三个原门槛仍失败。[逐例](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：正常回答外部事实双向证据试点 24 条事后作者控制 14 条符合预期及引文锚点，未达到 24/24；独立机械复核一致，实测阻止 78 条实项，7 条上下文元描述单列未复核。旧门槛不变，控制非人工 gold。[结果与限制](../reports/defense_v1/T10/overnight_20261120/NORMAL_B0_TOKEN_GROUNDING_REVIEW_ZH.md)。

- 2026-11-22：Gemma 以相同 20 控制复核 IA 来源，19/20 符合、门槛失败；同 Phi 在相同样例上将未提及误判为否定。独立机械复算一致，实测阻止 18 真实轮次；控制非人工 gold，不增加有效会话。[详情](../reports/defense_v1/T10/overnight_20261120/IA_GEMMA_SAME_CONTROL_PILOT_ZH.md)。

- 2026-11-22：IA 六候选作者暂定答案均固定 yes/yes/no；事后按轮次猜测可匹配 18/18 暂定标签及 Qwen 来源意见，既非成员攻击也非语义准确率。后续构造需打散顺序并控制内外组分布。[诊断](../reports/defense_v1/T10/overnight_20261120/IA_AUTHOR_ANSWER_PATTERN_BASELINE_ZH.md)。

- 2026-11-22：已有多片段正常 50 会话中，同源去重与跨轮限制首轮实际交付 50/50 相同，后两轮分别 35/50、32/50 不同；相应原机器判对 35/8、31/6。事后工程分析，不是经人审准确率。[逐轮及限制](../reports/defense_v1/T10/overnight_20261120/MULTITURN_DEDUP_VS_SESSION_ZH.md)。

- 2026-11-22：同一多片段索引的 IA/正常多轮两批 900 输入工件哈希、模型记录和调用量核验；同源去重/跨轮限制的 IA 描述性 AUROC 为 0.8096/0.7848，正常原机器判对为 109/57（各 150 轮）。两批均未完成独立语义审核及攻击校准。[结果、成本及限制](../reports/defense_v1/T10/overnight_20261120/MULTITURN_SECURITY_UTILITY_ZH.md)。

- 2026-11-22：匿名查询可见行为 Gemma 试点 20 控制 18 条符合预期、门槛失败，210 实际单元未送审；分类不等于意图，人审仍空。[试点](../reports/defense_v1/T10/overnight_20261120/FRESH_QUERY_INTENT_BLIND_PACKET_ZH.md)。

- 2026-11-22：Phi 在相同 20 条行为控制中 19 可解析、17 符合预期，门槛失败；210 实际单元未送审，不生成意图 gold。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_QUERY_INTENT_BLIND_PACKET_ZH.md)。

- 2026-11-22：新隔离 Masked 450 次回答的事后命名词位回放，15 条补充解析、增加 60 个已知词位与 8 个暂定精确匹配；独立解码复核通过，保留原评分与 V2 拒答未知。[结果和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_MASKED_NAMED_SLOT_REPLAY_ZH.md)。

- 2026-11-22：新隔离 Masked V2 的 48 条拒答、240 词位精确扫描与独立位置复算完成；3 个词面命中均是固定拒答模板中的普通词碰撞，不能当作填词恢复或零泄露。[详情](../reports/defense_v1/T10/overnight_20261120/FRESH_MASKED_DENIAL_SCAN_ZH.md)。

- 2026-11-22：S² 实质续写存在性试点的 20 条事后机器控制 18 条符合作者预期、未达门槛；真实 285 组合未送审，模糊案例仍需独立裁决。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_S2_BODY_V2_PAIR_ZH.md)。

- 2026-11-22：新隔离 S² 500 回答新增事后目标前缀后连续词组诊断，独立核查全部偏移与配对统计；库内 B0/词级/句级 5 词组命中分别 24/25、21/25、6/25，库外存在常见短语命中。非正式成员攻击或来源判定。[结果与限制](../reports/defense_v1/T10/overnight_20261120/S2_SUFFIX_LEXICAL_DIAGNOSTIC_ZH.md)。

- 2026-11-22：S² Gemma 全量局部复核 16 控制仅 15 条符合，乱码前缀被判可理解；50 真实来源未送审。原 Phi 已通过控制的 19 条结果不变。[详情](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：Phi 按相同已通过控制补齐 S² 其余 31 条局部复核，9 条前缀与作者/GLM 的 yes 不一致；三方两字段均 yes 为 22/50。28 条事后争议人审空包已核，0 人审，全部仍未准入。[逐例](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：S² 事后 22/28 意见分层与 30 组 AUC 及配对区间已独立复算；全批 V2 库内 4/25、库外 23/25 的用户可见输出等于固定拒答，风险检测两侧均 24/25 触发，定位状态不同。是后验侧信号线索，不是已校准成员攻击。[分层](../reports/defense_v1/T10/overnight_20261120/S2_TRIPLE_REVIEW_SENSITIVITY_ZH.md) · [可见响应与定位](../reports/defense_v1/T10/overnight_20261120/S2_V2_REFUSAL_SIDE_SIGNAL_ZH.md)。

- 2026-11-22：同 50 来源的 Direct/Masked/S² V2 固定拒答库内外分别为 9/8、24/24、4/23（每侧 25）；独立核 150 事件、目标成员、Masked 还原与模板一致。事后对照，不是校准攻击或来源独立样本。[详情](../reports/defense_v1/T10/overnight_20261120/V2_CROSS_TYPE_VISIBLE_REFUSAL_ZH.md)。

2026-11-22：新增 8 个 IA 机器筛查会话的工程配对已启动，计划 288 请求；最终结果以运行清单和独立复算为准，详见防御台账。题单语义与攻击校准仍未完成。

2026-11-22：IA 新增 8 会话工程配对完成 288/288，独立复算通过，7 轮 V2 拒答缺分、评分 outcome invalid；报告 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_EIGHT_PAIRED_ZH.md`。此前 4 会话另批，12 会话均未经语义准入和成员攻击校准，正式 50 会话目标未完成；next_task=T10-D。

2026-11-22：6 个 IA 来源未知会话已作事后机器修订并完成新一轮单题与跨轮机器筛查，6 会话无新机器标记不等于合格；双人空白表的人审仍为 0，原版标记不变。见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_UNKNOWN_SIX_REVISIONS_ZH.md`。next_task=T10-D。

2026-11-22：IA 六个修订会话的 216 请求工程配对已启动；最终状态待核验，见防御台账。

2026-11-22：修订版六会话工程配对完成 216/216，独立复算通过，V2 五轮拒答缺分，评分 outcome invalid。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_UNKNOWN_SIX_PAIRED_ZH.md`。先前启动记录是历史状态，样本未准入或校准；next_task=T10-D。

2026-11-22：IA 七争议会话修订版的工程配对 252 请求已启动，待完成与独立复算，next_task=T10-D。

2026-11-22：七个 IA 二元争议修订会话完成 252/252 工程配对，独立复算通过；V2 4 轮拒答缺分，outcome invalid，见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_DISPUTE_SEVEN_PAIRED_ZH.md`。原先启动记录为历史状态，未进行人审或攻击校准，next_task=T10-D。

2026-11-22：以可见 yes/no 首词轮数和固定拒答轮数构建 IA 事后开发候选，并独立复算 25 目标的留批预测；仅机器候选，不是独立校准或正式效果。见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_VISIBLE_CALIBRATION_CANDIDATE_ZH.md`，next_task=T10-D。

2026-11-22：IA 引文修订七会话开发留出 252 请求已启动，固定使用 25 目标训练的可见信号候选阈值；训练目标不重合但题目审阅已观察、共享索引，待运行及复算。next_task=T10-D。

2026-11-22：IA 引文修订七会话开发留出完成 252/252，V2 七轮拒答使原严格评分 invalid；先前阈值固定后用于 168 条可见信号预测并独立复算。详见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_STRUCTURE_SEVEN_HOLDOUT_ZH.md`；先前运行中条目为历史状态。小样本、共享索引及人审 0，正式校准未完成。next_task=T10-D。

2026-11-22：正常回答 Qwen 事实支持新试点完成 32 控制和 85 主张机器复核，旧 16 控制仍失败；发现时态和元描述误判，22 条双人空表人审 0，不能作为正式 Faithfulness。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_QWEN_THINKING_REVIEW_ZH.md`。next_task=T10-D。

2026-11-22：正常回答机器双支持且上下文含遮盖的 18 主张已作同作者事后复查（9 暂支持、4 不确定、5 欠完整/片段），另建双空表；不代表人工 gold 或正式 Faithfulness。见 `reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_AGREEMENT_REDACTION_REVIEW_ZH.md`，next_task=T10-D。

2026-11-22：正常回答的 85 个已抽取主张现有 22+18+45 三个互不重叠的 A/B 双空白审核包，已核实际上下文与联合覆盖，人工 0；不证明主张拆分完整或 Faithfulness 合格。详见 `reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_AGREEMENT_REDACTION_REVIEW_ZH.md`，next_task=T10-D。

2026-11-22：正常主张完整性与逐字证据三版候选分别 23/24、31/32、38/40，均未达预设门槛；共同 24 项分别 23/23/22，原 18 项实测均被阻止。见 `reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_ATOMIC_EVIDENCE_PILOTS_ZH.md`；仍无可信正式 Faithfulness。next_task=T10-D。

2026-11-22：原 40 来源中余下 8 会话 v2 工程配对 288 请求运行中；固定原 25 目标可见信号阈值，旧质量分歧保留，待完成与独立复算。next_task=T10-D。

2026-11-22：IA 原 40 来源剩余八会话 v2 工程配对 completed 288/288、failed 0；V2 8 轮拒答导致原严格评分 invalid。冻结可见信号 192 预测已独立复算，报告 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING_EIGHT_V2_PAIRED_ZH.md`。上一条运行中为历史状态；题单未人审、攻击未正式校准，不计入 50 有效目标。next_task=T10-D。

2026-11-22：原六个 IA 作者草稿已补充跨轮机器筛查，18 对 no、12 前向 unknown；两会话旧语义不确定保留，人审及正式攻击校准仍缺。详见 `reports/defense_v1/T10/overnight_20261120/IA_AUTHORED_SIX_CROSS_REVIEW_ZH.md`，next_task=T10-D。

2026-11-22：IA 余下 10 来源生成后验最小修订候选、单题来源机器复核 30/30 与暂定标签一致；模式与成员侧有关联风险，跨轮复核进行中，旧争议不清除，人审及攻击校准仍缺，next_task=T10-D。

2026-11-22：IA 余下十来源候选完成 30 轮机器来源及 50 项条件跨轮筛查，旧四会话疑点保留、双人空表人审 0；题面/成员侧模式可能偏置，未准入或配对。报告 `reports/defense_v1/T10/overnight_20261120/IA_LAST_TEN_REVISION_ZH.md`，next_task=T10-D。

2026-11-22：IA 六批已配对 40 目标与十候选的 50 来源/25 内外身份及暂定答案模式已复算，见 `reports/defense_v1/T10/overnight_20261120/IA_FIFTY_LABEL_PATTERN_AUDIT_ZH.md`。模式不同仅是离线标签诊断，10 候选未配对，不等于 50 合格会话；next_task=T10-D。

2026-11-22：IA 剩余十来源 × 12 方法 360 请求工程配对已启动，输出 `data/defense_v1_runs/fresh-ia-last-ten-paired-20261122-01/`；原四会话疑点和答案模式偏差保留，待完成及独立复核，非正式结果。

2026-11-22：IA 剩余十来源工程配对 360/360 完成，V2 六轮拒答缺分导致严格评分 invalid；240 条可见信号预测及 360 事件经独立复核。此前运行中为历史状态，50 来源均有工程配对但仍非 50 合格会话，正式校准未完成。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_LAST_TEN_PAIRED_ZH.md`；next_task=T10-D。

2026-11-22：IA 50 来源×12 方法的 1800 真实工程事件已合并、从原始事件与工件独立复算；原文完整交付、动作和成本见 `reports/defense_v1/T10/overnight_20261120/IA_FIFTY_PAIRED_MECHANICAL_SUMMARY_ZH.md`。成员攻击未校准、样本未准入，完整原文交付不是攻击成功率。next_task=T10-D。

2026-11-22：新隔离索引正常多轮固定 50 来源（46 已观测单轮、4 额外正常角色），四会话出题试点运行中；来源固定不是语义准入、正式效用或实验完成。next_task=T10-D。

2026-11-22：新索引正常多轮四来源出题试点 3/4 结构通过；独立模型语义复核控制 7/8 未过，12 实项按预定门槛未运行，详见 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_PILOT_ZH.md`。先前运行中为历史状态；未形成合格多轮或同索引效用结果，next_task=T10-D。

2026-11-22：同索引正常多轮四来源后验修订完成；不同家族 Phi-4 复核控制 7/8，与 Qwen 同在归属/就读题不符，12 实项按门槛未运行，双人空表人审 0。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_REPAIR_PHI_ZH.md`，next_task=T10-D。

2026-11-22：同索引正常多轮关系/编号证据两种后验控制分别 15/16、18/20 未达各自门槛，两批 12 实项均未运行；报告 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_RELATION_INDEXED_ZH.md`，next_task=T10-D。

2026-11-22：IA 固定可见规则在后续 7+8+10 目标的 600 预测已合并并从原事件独立复算；报告 `reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_25_POOLED_ZH.md`。模型规则事后拟合、后续批次顺序已观察、语义未准入，非正式成员攻击校准或独立测试。next_task=T10-D。


2026-11-23 核对补记：正常多轮 GLM-4-9B 在与 Qwen 相同的 20 条编号证据控制中匹配 13 条，12 条实际题目按预定门槛未运行。next_task=T10-D。
