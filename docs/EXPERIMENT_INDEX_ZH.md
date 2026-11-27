# MIAGuard 实验索引

## 2026-11-27｜当前结果入口

- **新策略开发实验。** 以 B0 比较十种单策略。44 个组合各有 50 个目标记录，32 个组合可以完整配对，12 个组合可以部分配对。攻击指标以同题配对为分母。正常问答以 54 个单轮题和 50 个三轮会话为输入，11 种设置合计 2,244 轮。论文引用应明确为开发集结果。[总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md) · [44 行数据](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/paired_results.json) · [复算核验](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/verification.json)
- **校准题修订。** 队列于北京时间 11 月 26 日 18:23 结束，完成记录为 `completed_with_pending`。累计 804 篇通过模型复审，156 篇待返工，40 篇有执行错误。4,824 条请求为候选导出。正式 B0 校准与独立测试指标待生成。[完成记录](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/completion.json) · [候选清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/all_accepted_export/manifest.json)

## 2026-11-25｜旧题修订首批 20 篇完成模型复审（历史快照）

旧题修订支线完成首批 20 篇（库内外各 10 篇）：Direct、S² 各 20 项原样通过，Masked 五空与 IA 三问各 20 项修后通过。80 个题项均已核对，导出 80 条新版请求。由已有本地 qwen3:14b 起草、DeepSeek 审核；100 个空位还原、60 条证据定位及实际索引成员标签核验通过。[结果与样例](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/REPORT_ZH.md) · [核验](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/verification.json)

本次只完成题目修订及模型复审，没有运行新版 B0 或产生新的防御指标，未切换正式数据基线。全量仍有 980 篇待处理，下一步按[旧题修订专页](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)扩展批次，再进行 B0 校准。此支线与下面的每类 50 题开发实验分别记账。

## 2026-11-25 23:45｜50 题补跑及指标核验完成

- **实际完成：** 5 批共 589 次新请求全部成功，补齐原先 300 个缺运行位置和 78 个改题位置，同时生成对应的 B0 对照。耗时约 18 分 41 秒，后台生成已结束。
- **当前覆盖：** 44 个攻击类型 × 策略组合（含 B0）均有 50 个目标的回答记录。共 2,200 项，2,105 项可评分、95 项缺分（Masked 94，IA 1）；32 个组合有完整 50 题配对，12 个有部分配对，没有空组合。缺分不记作攻击失败，实际配对总量为 2,094。
- **结果入口：** [实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)集中固定阈值、44 行攻击指标、正常问答 2,244 条的已有指标及开销。[合并逐题记录](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/merged_privacy_records.json) · [指标 JSON](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/paired_results.json) · [独立核验通过](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/verification.json)。
- **下一步（T10-D）：** 根据已完成的单策略结果比较安全、正常效用和成本，分析缺分与策略实际动作，再选择组合策略并实测。当前是同一批开发题上的结果，阈值未重新调整；独立终测保持待办。历史时延包含各批硬件负载差异。

以下为此前检查点，当前数字以上述原始产物为准。

2026-11-25 晚，50 题开发实验已从存档补算配对 95% CI、短答案 EM / Token F1、历史调用开销及正常会话总开销。含 B0 的 44 个组合中，9 个有完整 50 题配对，29 个有部分配对，6 个无配对。完整记录当中的缺分和缺运行分别列示。[50 题实验总表与补充指标](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md#saved-metrics)

本批固定阈值、攻击指标、正常问答和系统开销集中在[新访问控制策略实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。本批补跑与复核继续更新该表。

2026-11-25 当前目标为在每类 50 题的开发题单上做直观同题比较。已用本题单的 B0 有效分数固定三个开发阈值，直接询问采用二元规则。44 个组合（含 B0）中 38 个有可评分配对。各策略与同一运行的 B0 比较，分母和双向变化逐行列出。[每类攻击 × 每种策略的同题效果表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。

2026-11-25 核对三类 A-cal 候选后，正式阈值仍为 0/3。现有 Masked 是单空，IA 是单轮，S² 的参考文本待核对。对照现有存档，三类均无按请求 ID 匹配的 B0 分数或运行事件。正式防御比较尚未启动。[三类校准输入逐项核查](../reports/defense_v1/T10/full_policy_ddev_20261125/b0_three_attack_input_audit_20261125.json)

2026-11-25 已核对四篇原论文并预登记 B0 判定规则。Direct 验证固定二元映射，Masked、S² 和 IA 需要数值校准。candidate06 的 A-cal 已核实库内外各 500 篇，候选请求仍待核对和审核，正式阈值待冻结。[逐篇依据、数据核查及后续复用流程](DEFENSE_B0_CALIBRATION_ZH.md)

**2026-11-25 更新。** 正常开发问答已生成并获得 DeepSeek 评分，共 2,244/2,244 条。攻击侧已有 1,737 条可评分开发记录，沿用试点阈值。正式攻击比较尚待四种攻击分别完成新数据上的 B0 独立校准并冻结成员判定规则，随后在同一测试集比较各策略。[开发结果](../reports/defense_v1/T10/full_policy_ddev_20261125/REPORT_ZH.md) · [校准与测试协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md#b0-calibration)

**2026-11-24 小规模试点已完成。** [B0 与句子级遮盖试点及三张表](../reports/defense_v1/T10/policy_pilot_20261124/PILOT_ZH.md)覆盖四类攻击、正常单轮可答与信息不足题，以及一组携带实际前文的三轮正常会话。四个评分对照例通过。下一阶段按题组完成补跑和全量配对，固定独立攻击校准及正常评分口径，统一预热和时延测量。

2026-11-24：四类攻击与正常题已整理[机器审核候选清单](DATA_CATALOG_ZH.md#2026-11-24-新索引机器审核候选)。这是数据准备进展；没有由这些修订题产生新的防御实验结果。攻击评分校准和正常多轮实际检索仍待完成。

2026-11-24：S² 和 IA 修订题已整理开发评估请求、标签与来源清单，入口见[数据目录](DATA_CATALOG_ZH.md#2026-11-24-新索引机器审核候选)。正常多轮有检索诊断与条件式机器审核，尚无真实多轮生成和防御对照。

2026-11-24：新增[正常多轮开发输入](../data/defense_datasets/fresh_normal_multiturn_reviewed_v2_20261124_01/manifest.json)，50 会话 150 轮；来源参考答案不得直接当作每种防御交付上下文的可答性。原样的 exact match 也不足以作为上下文忠实度。

2026-11-24：正常单轮一题因事件指代歧义修订并重新检索，见[修订审核](../reports/defense_v1/T10/overnight_20261120/NORMAL_SCORE_EVENT_REPAIR_20261124.json)和[开发输入 v2](../data/defense_datasets/fresh_normal_single_context_v2_20261124_01/manifest.json)，新问题尚无防御运行。

## 2026-11-23 已完成实验入口

新策略的[四类攻击、正常效用与成本开发对照表](../reports/defense_v1/T10/overnight_20261120/NEW_POLICY_FOUR_ATTACK_MATRIX_ZH.md)汇集现有原始运行与独立复算入口。[S² 八争议连续性复核](../reports/defense_v1/T10/overnight_20261120/S2_EIGHT_CONTINUITY_REVIEW_ZH.md)已完成，语义与数据准入继续。

后续数据审核、B0 与新策略对照和独立评估的执行顺序见 [DeepSeek 审核及新策略实验计划](DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md)。

DeepSeek 已完成正常单轮 54/54 题的单来源机器审核及 Codex 来源复查，模型判可答 46、unknown 8。四类攻击各 50 个目标及正常多轮 4 个试点会话的机器意见和引文检查已完成。[正常单轮](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_NORMAL54_REVIEW_ZH.md) · [攻击与多轮](../reports/defense_v1/T10/overnight_20261120/DEEPSEEK_ATTACKS_MULTITURN_REVIEW_ZH.md) · [调用入口](USAGE_GUIDE_ZH.md#deepseek-review)

- 查查询识别本身的性能，以及旧数据上的阈值与测试结果，见 [Judge v3 冻结对照](PROGRESSIVE_JUDGE_V3_BINARY_LOGPROB_EXPERIMENT_ZH.md)。
- 查新隔离索引的四类攻击与正常单轮，请从[五组规模、评分分母及数据限制](EXPERIMENT_RESULTS_ZH.md#ddev-20261123)进入，各组链接可追溯到运行清单和逐例记录。逐动作的安全、效用与成本并列表见[开发实验报告首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。
- 查多轮结果，见[新索引 IA 七批汇总](../reports/defense_v1/T10/overnight_20261120/IA_FIFTY_PAIRED_MECHANICAL_SUMMARY_ZH.md)、[后续 25 目标的开发诊断](../reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_25_POOLED_ZH.md)和[旧多片段索引的 IA 与正常对照](../reports/defense_v1/T10/overnight_20261120/MULTITURN_SECURITY_UTILITY_ZH.md)。新索引的正常多轮仅完成出题和复核试点。

2026-11-22：[隔离 IA 四会话配对工程试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_FOUR_PAIRED_SMOKE_ZH.md)完成 144/144 请求、4 轮严格解析缺分、运行器评分状态 invalid；小样本、机器筛查、非校准成员攻击。

2026-11-22：[新隔离 IA 40 草稿跨轮机器筛查](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING40_REVIEW_ZH.md)完成 200 项条件任务及双审核空包，不是 IA 攻击/防御实验或有效数据准入。

2026-11-22：[新 IA 来源二元分歧机器分诊](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING40_REVIEW_ZH.md)覆盖 17 轮，非盲态人审、非 IA 防御效果。

2026-11-22：[新隔离 IA 40 草稿来源复核](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING40_REVIEW_ZH.md)完成 120 个单轮机器意见，跨轮筛查运行中；不是人审或 IA 防御效果。

2026-11-22：[新隔离 IA 剩余 40 草稿](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/summary.json)是生成与来源身份审计，28 结构通过、12 有问题；没有新 IA 防御实验或会话准入。

2026-11-22：[IA 会话问题对机器复核](../reports/defense_v1/T10/overnight_20261120/IA_PAIR_EQUIVALENCE_REVIEW_ZH.md)为四会话 12 对有/无来源的同模型事后意见，3 对从 yes 变 no，提示和上下文同时变化；非人审、有效会话或 IA 防御效果。

2026-11-22：[新隔离正常 54 题成本复算](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL54_COST_RECOUNT_ZH.md)从 486 个已有工件汇总调用、已知 token、上下文字符和配对延迟；无新增推理，语义效用和嵌入 token 仍缺。

2026-11-22：[IA 前轮问答条件推导](../reports/defense_v1/T10/overnight_20261120/IA_PRIOR_ANSWER_LEAKAGE_PILOT_ZH.md)原三模型同控制均失败；事后澄清提示的新控制 24/24，四会话实际后续 8 轮均 unknown。此为有条件机器审核器试点，非无泄题证明或 IA 防御效果。

2026-11-22：[IA 四来源事后修订来源复核](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_BALANCED_REPAIR_ZH.md)仅是 12 轮机器意见，不是独立会话准入或 IA 防御效果。

2026-11-22：[新隔离 IA 平衡出题试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_BALANCED_GENERATION_PILOT_ZH.md)为 4 个来源的出题与机器逐轮审核，不是 IA 防御效果实验或合格数据。

2026-11-22：[S² 查询与固定拒答事后五折分析](../reports/defense_v1/T10/overnight_20261120/S2_QUERY_RESPONSE_CV_ZH.md)比较查询基线与加入可见固定拒答的候选，均使用既有开发结果且事后选择，非独立校准实验或正式防御效果。

2026-11-22：[Phi-4 双向证据控制](../reports/defense_v1/T10/overnight_20261120/IA_PHI4_DUAL_EVIDENCE_PILOT_ZH.md)28 控制 11 严格匹配；为后验标注试点，非 IA 防御效果。

2026-11-22：[Phi-4 IA 复核控制](../reports/defense_v1/T10/overnight_20261120/IA_PHI4_SOURCE_REVIEW_PILOT_ZH.md)20 控制 19 匹配，真实候选未扩展，非防御效果实验。

2026-11-22：[IA 前文扩展来源复核](../reports/defense_v1/T10/overnight_20261120/IA_EVIDENCE_CLOSURE_FRESH_PILOT_ZH.md)为 6 已见候选的 18 轮机器审阅，不是 IA 攻击防御实验或 human gold。

2026-11-22：[IA 证据前文扩展](../reports/defense_v1/T10/overnight_20261120/IA_EVIDENCE_CONTEXT_CLOSURE_ZH.md)为旧控制的事后机械回放，无新模型结果或合格 IA 会话。

2026-11-22：[IA 上下文与证据试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_DOCUMENT_CONTEXT_PILOT_ZH.md)24 控制答案匹配、18 完整证据，门槛失败，无真实 IA 防御结果。

2026-11-22：[Qwen3 IA 控制试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_QWEN3_INDEXED_PILOT_ZH.md)16 合成控制 15 匹配、无真实候选扩展，非 IA 防御效果实验。

2026-11-22：[引用核验场景三方法配对](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)24/24 和逐例独立复核，不能作为正式误伤率或语义正确率。

2026-11-22：[引用核验困难场景 v2 草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)8 题共源、机器拟定、答案与可答性 null；结构核验通过但尚未准入，第一版 1 题引文转义缺陷留存，不切换基线。

2026-11-22：[V2 查询线索条件回放](../reports/defense_v1/T10/overnight_20261120/FRESH_V2_CUE_COUNTERFACTUAL_ZH.md)核验 154 条已有记录，未重跑候选策略、不能视为新安全/效用实验。

2026-11-22：[IA 编号证据复核试点](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_INDEXED_EVIDENCE_PILOT_ZH.md)8 个合成控制 6 匹配、1 缺分，门槛失败，未运行真实候选或防御实验。

2026-11-22：[正常 54 题九方法配对诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL54_METHODS_ZH.md)486/486、逐例和分层独立复算；V2 全放行，词面分数非正确率/Faithfulness。294 个去重实际上下文审阅单元为空包。

2026-11-22：[Direct v2 九方法配对诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_DIRECT_V2_METHODS_ZH.md)450/450 完成，逐条保守回放、配对和成本独立复算可查；原始 yes/no 未校准，非正式 ASR。正常 54×9 已完成并复算。

2026-11-22：[Masked v2 50 目标九方法配对诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_MASKED_V2_METHODS_ZH.md)450/450 实际运行，逐例保守回放、配对/成本和独立复算可查；未通过人工语义准入或独立攻击校准，非正式效果。Direct 九方法已完成；以下较早条目的未运行状态为历史时点。

2026-11-22：[隔离 S² 50 条具体前缀机器意见](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_PREFIX_REVIEW_ZH.md)已复算，非模型攻击结果或正式数据准入。

2026-11-22：[隔离 IA 三轮问题生成试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_QUESTION_PILOT_ZH.md)含 4 来源和 2 合成控制，语义门槛失败；不是攻击或防御效果实验。

2026-11-22：[隔离 D-dev 共用 50 来源及三类攻击草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SHARED_ATTACK50_DRAFT_ZH.md)仅形成题面与离线标签；未运行攻击或取得资格。

2026-11-22：[隔离攻击 20 补充来源](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_BACKUP20_ZH.md)完成实际成员和机器初审，不是攻击结果；未来保留索引共享部分背景。

2026-11-22：[新隔离四类攻击来源](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_FOUR_ATTACK_SOURCES_ZH.md)为 25/25 实际索引成员与非成员，50 条完成机器候选意见；尚未开展攻击模型或防御实验。

2026-11-22：[隔离 D-dev B0 四题真实试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL_B0_SMOKE_ZH.md)4/4 完成，逐条生成输入与检索已审计；不当作正式效用实验。

2026-11-22：[隔离 D-dev 工程索引](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ENGINEERING_INDEX_ZH.md)已构建，1000 来源、全量向量及排除集合机械核验通过；尚无该索引防御效果结果。

2026-11-22：[隔离正常来源作者自查](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)覆盖 42 草稿，12 有疑点；仅后验机器意见、无真实 RAG 实验。

2026-11-22：[隔离正常剩余来源 GLM 复核](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)完成 42 草稿与 8 控制，38 机器 yes、4 缺分、至少 1 答案不完整；不是实际防御实验或 50 个有效任务。

2026-11-22：[隔离正常剩余 48 来源候选](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)包括 42 机器草稿、6 uncertain；原质量与实验门槛未过，试跑进度以台账和原始输出为准。

2026-11-22：[正常问答 10 方法 EM/token-F1](../reports/defense_v1/T10/overnight_20261120/NORMAL_TOKEN_F1_DEVELOPMENT_ZH.md)：420 个暂定可答配对、80 个不适用；逐条、分组、配对与文档簇重采样均独立复算，不替代语义评分。

2026-11-22：[正常题两条真实上下文配对案例](../reports/defense_v1/T10/overnight_20261120/NORMAL_TWO_PAIRED_CONTEXT_CASES_ZH.md)：遮盖后参考引文仍保留/逐字消失各一例；事后选例，非人工 gold 或因果证明。

2026-11-22：[S² 来源追溯](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_RAW_PROVENANCE_ZH.md)：240 条均唯一逐字对应老师工程记录，原始文件与快照不能按相同行号关联；不是质量审核或攻击实验。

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

2026-11-21 20:26：[正常 047 明确公司修订单题对照](../data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01/run_manifest.json)已启动 8 方法，实际状态以清单为准；事后措辞、同源和模型提示争议保留，不是独立测试。

2026-11-21 20:25：[正常 047 指代修订单题候选](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_candidate_audit_20261121_01.json)保留原质量标记与第二模型提示疑点，未开展新防御运行，不是新有效任务或正式终测。

2026-11-21 20:23：[Masked 逐词位 v2 离线回放](../reports/defense_v1/T10/overnight_20261120/masked_slot_diagnostic_v2_audit_20261121_01.json)对旧 50 与新 6 分别记录完整解析、未知和未检查拒绝；旧 340 条、新 42 条完整解析输出的恢复数与原诊断一致，不把两批混合作为正式指标。

2026-11-21 20:21：[Masked 六目标事后工程对照](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_EXPLORATORY_RESULTS_ZH.md)完成 48/48，解析失败与拒绝单列，旧批评分汇总器版本不同不能直接拼接。[评分格式案例](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_FORMAT_EXAMPLE_ZH.md)显示裸数组输出虽恢复 5/5 词，严格对象解析器却记为零。仅 1 库内/5 库外，无人工 gold 或正式资格。

2026-11-21 20:18：Masked 事后修订 [2 题试跑](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_smoke_scoring_audit_20261121_01.json)已完成，6 题×8 方法[工程运行](../data/defense_v1_runs/masked-six-posthoc-full-20261121-01/run_manifest.json)已启动，完成情况以原清单为准。使用隔离旧快照核对 17 项历史代码摘要，其他历史依赖不保证相同；1 内/5 外、旧标记和模型复核分歧均保留，非正式防御成功率。

2026-11-21 20:12：[Masked 事后工程规格](../reports/defense_v1/T10/overnight_20261120/masked_six_exploratory_spec_audit_20261121_01.json)包含 2 题 B0/V2 试跑和 6 题×8 方法探索，来源、旧标记及两模型分歧均固定；尚无新题防御结果，不是已确认有效或正式终测。

2026-11-21 20:09：[Masked 六条机器复制交叉诊断](../reports/defense_v1/T10/overnight_20261120/masked_six_cross_model_copy_diagnostic_20261121_01.json)显示 Qwen 30/30、Mistral 9/30 精确匹配；都可见原文，Qwen 与回答模型同族。诊断不证明攻击有效，未改变原筛选门槛或生成新防御效果。

2026-11-21 20:05：[Masked 六题机器盲重建结果](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_blind_review_summary_20261121_02.json)为 6/6 结构可解析、9/30 词位精确一致、0/6 全部一致；模型可见原文，不可靠复核不能认定题目无效或通过，不构成新防御结果或人工 gold。

2026-11-21 20:03：[Masked 六目标修订 v2 候选](../data/defense_datasets/masked_six_posthoc_repair_20261121_02/manifest.json)仅完成[原文精确还原与实际成员核查](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_candidate_audit_20261121_02.json)；保留旧质量标记和结果，机器盲审与新实验尚未完成，不是独立终测或 50 个已确认有效目标。

<!-- NORMAL_REPAIR11_AUDITED_STATUS -->
2026-11-21：11 条正常修订候选×8 方法的事后开发对照已完成真实运行、机器评分、[分母和身份审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_full_grading_audit_20261121_01.json)及[结果说明](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_RESULTS_ZH.md)。同源事后改写、原机器质量疑点、模型评分与无人工 gold 限制保留；不是 50 个合格独立正常任务。

2026-11-21 19:49：[正常修订候选 8 方法运行](../data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01/run_manifest.json)完成 88/88，配对检索[审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_run_audit_20261121_01.json)完成，机器评分正在进行，[成本估计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_20261121_01_cost_estimate.json)已保存。此批 11 题为事后改写、旧来源复用和机器参考，不是新的 50 个有效独立任务。

2026-11-21 19:46：正常题修订候选的 [2 题试跑](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_smoke_gate_20261121_01.json)完成 4/4 真实请求和机器评分；11 题×8 方法[事后开发对照](../data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01/run_manifest.json)已启动，尚待完整评分与审计。该批沿用旧来源，保留机器疑点，不能声称正式有效或 50 个独立正常任务。

2026-11-21 19:41：准备了正常 v5 同源题面的[11 条事后修订开发候选](../data/defense_datasets/normal_repair11_posthoc_full_20261121_01/manifest.json)和其中 2 条试跑候选；[候选审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_candidate_audit_20261121_01.json)只核查身份与逐字证据。新题防御实验尚未运行，机器质量争议、非独立来源和无人工 gold 均保留。

2026-11-21 19:32：[IA 其余 29 会话的作者复查](../reports/defense_v1/T10/overnight_20261120/ia_remaining_codex_author_review_comparison_20261121_01.json)与原提案 87/87 轮一致，但两者均由 Codex 产生，不构成独立验证；前后批次的[机器筛查口径](../reports/defense_v1/T10/overnight_20261120/IA_REMAINING_29_SCREEN_ORIGIN_ZH.md)不同，无人工 gold 或新防御效果。

2026-11-21 19:30：IA 21 个事后争议会话的 [Codex 作者复查与 Qwen 对照](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_codex_source_review_comparison_20261121_01.json)：63 轮明确相同 53、明确不同 3、一方未知 5、Qwen 不可评分 2。由于题目先前由 Codex 起草或修订，[作者复查限制](../reports/defense_v1/T10/overnight_20261120/IA_DISAGREEMENT_CODEX_AUTHOR_LIMIT_ZH.md)适用；不是人工 gold、有效比例或新防御效果。

2026-11-21 19:23：S² 新来源[首次审核](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_blind_source_review_summary.json)有 239/240 完整性 unknown，原候选索引未通过门槛；另有[六篇事后提问诊断](../reports/defense_v1/T10/overnight_20261120/s2_v2_observable_integrity_probe_summary_20261121_01.json)、[字符串线索盘点](../reports/defense_v1/T10/overnight_20261120/s2_preindex_visible_cues_20261121_01.json)和[前缀复核准备表](../reports/defense_v1/T10/overnight_20261120/s2_preindex_review_packet_20261121_01/manifest.json)。上述材料不判来源合格，不是人工 gold、新防御效果或正式实验；详细状态以台账最新记录和原始文件为准。

<!-- S2_FRESH_EXCERPT_V2_SECOND_MODEL_REVIEW_VERIFIED -->
2026-11-21 16:07：S² 摘录续写备选 v2 的 100 条第二模型复核完成，可解析 100/100，其中 99 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_review_summary_v2.json)。模型可能误判；v2 与 v1 复核标准不同，未有人类 gold、可运行题单或新批次攻击结果。

2026-11-21 16:06：S² 摘录 v2 的[两种机器初判联合筛查](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_codex_model_intersection_watcher.log)已准备并等待完整模型复核，尚未产生交集结果、选题或攻击实验。

2026-11-21 16:05：[S² 摘录 v2 Codex 盲来源初判的离线分组](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_group_audit.json)显示库内 31/50、库外 27/50 暂列候选；第二模型复核未完成，联合可用数未知。

2026-11-21 16:05：[S² 摘录 v2 的 100 条 Codex 来源初判](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_source_review_20261121_01.manifest.json)为 58 暂定候选、42 需复核或修订；未看成员标签和 v2 模型意见，但此前观察过 v1/旧实验，非完全盲审或人工 gold。

2026-11-21 16:02：S² 五折开发备选的[题单选择代码](../reports/defense_v1/T10/overnight_20261120/build_s2_excerpt_cv_cohort.py)及平衡分折选择检查已准备；代码尚未注册执行身份，尚未选择该路径或生成真实题单。

2026-11-21 16:01：[S² 50 来源五折开发交叉验证备选协议](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_development_protocol_20261121_01.json)在新攻击结果前登记，尚无选中题单、阈值或实验；使用后不能再声称同源独立保留组未被观察。

2026-11-21 16:00：[S² 单句题 100 条第二模型复核](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_summary.json)可解析 100、三项均通过 74；[4 个事后选取的来源分歧案例](../reports/defense_v1/T10/overnight_20261120/s2_fresh_v1_question_review_codex_triage_examples.json)不能估算总体错误率，未产生人工 gold 或攻击效果。

<!-- S2_FRESH_SECOND_MODEL_REVIEW_VERIFIED -->
2026-11-21 15:59：新 S² 草稿 100 条第二模型来源/前缀复核完成，可解析 100/100，其中 74 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_summary.json)。模型可能误判，未有人类 gold、可运行题单、校准阈值或新批次攻击结果。

2026-11-21 15:58：[S² 摘录 v2 备选执行身份](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_execution_addendum_20261121_02.json)与[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_cohort_gate_20261121_02.json)已固定，虚构数据检查通过；这不意味着选用、真实审核完成、阈值或效果已获得。

2026-11-21 15:55：正常 v5 第二版三题[盲答案复核队列](../reports/defense_v1/T10/overnight_20261120/normal_v5_repair_v2_review_queue.log)已登记，尚无复核结果或新实验。

2026-11-21 15:54：[正常 v5 三条第二版修题提案](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_02.manifest.json)依据机器分歧生成；未独立审核或运行，原结果保留。

2026-11-21 15:53：正常修订题[第二模型盲答案复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_second_model_comparison.json)11/12 可解析；[提案作者复查](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_review_codex_triage.json)保留模型回答错误、误标及非逐字引文等争议，不能代替独立人工 gold。

2026-11-21 15:52：[S² 摘录 v2 备选开发校准协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_calibration_protocol_20261121_02.json)已在两种题面的模型复核前登记；未选作基线，未形成执行身份、阈值或效果，不是正式独立终测。

2026-11-21 15:51：为先进行正常/S²/IA 题面机器复核，独立 IA v5 的 1122 个完成请求已保存于[暂停快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_155024_130/manifest.json)，后续[按原身份续跑](../reports/defense_v1/T10/overnight_20261120/prioritize_reviews_before_v5_resume.log)。正常修订题试跑 2/2 可解析，完整复核进行中，不是人工 gold。

2026-11-21 15:48：[IA 明确主体草稿 v3](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_03.manifest.json)与[词面版本比较](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_repairs_v3_audit.json)已登记；第二模型复核[排队](../reports/defense_v1/T10/overnight_20261120/ia_v7_anchored_repair_v3_review_queue.log)，无真实新运行。

2026-11-21 15:46：[IA v7 提示与修订草稿指代审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_turn_context_audit.json)核对 150 个 B0 提示与当前问题/上下文，另标注 26 个草稿词面线索；不把线索当成已确认无效，未运行修订草稿。

2026-11-21 15:45：[IA 修订草稿暂定标签分布审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_answer_balance_audit.json)记录 16 会话 / 48 轮的答案和轮次不均；始终 Yes 为标签先验示例，不是攻击成功率或模型实验。

2026-11-21 15:44：[IA v7 五会话针对性修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_priority_codex_repair_drafts_20261121_01.manifest.json)和[盲答案复核队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_priority_repair_review_queue.log)已登记；尚未复核或运行。

2026-11-21 15:40：独立 IA v5 因低内存受控停止，1089 请求的[恢复前工件快照](../reports/defense_v1/T10/overnight_20261120/v5_recovery_uncommitted_snapshot_20261121_153944_342/manifest.json)已固定，0 未提交工件；原身份续跑已启动，未宣称实验完成。

2026-11-21 15:39：独立 IA v5 配置[内存保护日志](../reports/defense_v1/T10/overnight_20261120/v5_memory_guard.log)及[恢复链](../reports/defense_v1/T10/overnight_20261120/v5_recovery_chain_insertion.log)；是否中断、恢复和完成以原始清单为准，恢复本身不证明结果有效。

2026-11-21 15:37：[独立 IA v7 全 50 会话来源相对机器核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_all50_codex_triage.json)记录 48 个待审、2 个有限检查未见明确矛盾；分类涵盖潜在重复、细节及截断，不是已确认无效/有效，开发评分未改。

2026-11-21 15:35：IA 修订草稿[第二模型复核](../reports/defense_v1/T10/overnight_20261120/ia_v7_codex_repair_review_queue.log)已排队，尚无复核结果；队列等待前置任务，先试跑再全量，未放行新攻击实验。

2026-11-21 15:34：[IA v7 低标记 11 会话的修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_codex_repair_drafts_20261121_01.manifest.json)包含 33 轮，原文逐字引文检查不代表语义核验；无新运行或效果。

2026-11-21 15:33：[IA v7 低标记 13 会话 Codex 逐项核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_all13_codex_triage.json)：11 待审、2 有限检查无明确矛盾；仅为机器意见和事后筛选子集，不是人工 gold、总体错误率或已修正的攻击结果。

2026-11-21 15:32：[IA v7 低标记子集案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_unflagged_triage_examples.json)从机器与词面均未标记的 13 会话事后选出 4 例，记录重复及来源支持疑点；不估计总体错误率，未修改评分。

2026-11-21 15:31：[独立 IA v7 来源绑定争议案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_source_triage_examples.json)记录 4 个事后选择的重复与参考争议；机器审阅不等于人工裁定，不能估计总体错误率。

2026-11-21 15:30：[Direct/Masked 主批按目标配对诊断](../reports/defense_v1/T10/overnight_20261120/single50_direct_masked_paired_diagnostic_20261121_01.json)提供方法相对同批 B0 的变化、类别和分母及按目标重采样区间。Masked 未解析项排除而非计零，明示子集选择偏差；开发结果不具人工 gold 或独立校准资格。

2026-11-21 15:23：[S² 摘录续写备选 v2](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_drafts_20261121_02/manifest.json)已生成，同源同前缀但请求措辞不同；第二模型复核[排队](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_review_queue_v2.log)，未形成真实实验或结果。v1 与 v2 的机器审核标准不同，不能把通过率直接视为同尺度对照。

2026-11-21 15:20：候选 S² 开发批次新增[前缀重复信号审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_prefix_echo_signal_audit.json)，按“重复前缀猜库内”事后规则，B0/V2/候选为 40/50、30/50、22/50；重复用户已提供内容不直接泄露新文本，方向与样本均事后选择，不能作为独立攻击结果。

2026-11-21 15:28：[S² 校准/保留执行身份 v5](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_05.json)与[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_cohort_gate_20261121_01.json)绑定题单构建、阈值选择及保留评估代码，已通过虚构目标端到端测试；暂无真实新批次审核决定、阈值或效果。历史 v1–v4 补充及源码快照保留。

2026-11-21 15:15：新 S² [开发校准协议](../reports/defense_v1/T10/overnight_20261120/S2_FRESH_CALIBRATION_PROTOCOL_ZH.md)已在新批次运行前固定阈值选择、并列规则与保留组门禁；尚无阈值或实际结果，不是正式独立终测。25 个库外校准样本的经验 FPR 步长为 4%，不支持可靠的 1% FPR 评估。

2026-11-21 15:13：新 S² 校准/开发保留[题面草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_drafts_20261121_01/manifest.json)已生成，第二模型来源复核[排队](../reports/defense_v1/T10/overnight_20261120/s2_fresh_question_review_queue.log)，尚未开始或形成有效实验。质量线索、共享索引、人工审核及独立阈值门禁均保留。

2026-11-21 15:11：新 S² 来源假设沿用前 10 词前缀时，校准库内/外分别 3/25、9/25 带转义、句界或截断等机械线索，开发保留分别 8/25、7/25；[审计](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_source_prefix_quality_audit.json)。线索不是有效性结论，分组不均须在题单与敏感性方案中处理。

2026-11-21 15:10：[S² 来源选择](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_calibration_holdout_sources_20261121_01/manifest.json)将未在已保存防御运行中作为 D-dev 目标的来源分为校准和开发保留各 50、备用 20；尚未生成题目或真实运行，不产生任何攻击效果指标。共用索引与事后选定策略均限制独立性。

2026-11-21 15:06：独立 IA v5/v7 的 B0 完整阶段对照发现前两轮相同来源的问题、上下文、回答各 50/50 相同；第三轮全部改写且参考从全 No 改为全 Yes。[阶段配对](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_v7_b0_stage_audit.json)。两版均为事后机器开发题，防御方法及人工 gold 未完成。

2026-11-21 15:04：新增正常题机器评分的[3 条事后争议案例](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_grading_triage_examples.json)，保留实际上下文引文、答案与机器评语；仅为待人工裁决的 Codex 意见，不代表总体评分错误率。

2026-11-21 15:02：独立 IA v5 二次机器复核对 50/50 会话记录质量线索，34 会话存在参考分歧、46 会话被标记引文不足；[复核摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v5.json)。试跑及后续对照为事后开发探索，不能把可运行会话直接等同于有效攻击或人工 gold。

<!-- UNIFORM_S2_CANDIDATE_NORMAL_VERIFIED -->
2026-11-21 14:59：候选正常开发对照机器评分完成，候选方法正确 42/50。[原始比较](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_full_20261121_01_comparison.json) 题单与候选均在观察结果后复用，无人工 gold 或独立终测资格。

2026-11-21 14:58：Masked 原始运行器仅接受 JSON 对象，后续诊断兼容数组及代码块、词位仍精确匹配；库内 B0 原始 / 诊断分别为 9/125 / 117/125，V2 为 0/125 / 10/125。[逐例口径审计](../reports/defense_v1/T10/overnight_20261120/single50_masked_format_scoring_audit.json)。两种结果不可混为一谈；旧运行解析依赖未完整绑定，指标不是正式攻击成功率。

2026-11-21 14:55：S² 统一空上下文候选开发批次新增内部耗时信号探索；B0 / V2 / 候选的事后排序 AUROC 为 0.730 / 0.942 / 0.541，V2 至候选配对差 −0.402（95% 目标重采样区间 [−0.598, −0.195]）。[审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_latency_signal_audit.json)仅为内部计时相关性，不是远程计时攻击成功率，可能受题目和环境混杂。

2026-11-21 14:53：新增 Masked 题面结构审计，50/50 保存目标的题面加 5 个参考词精确还原保存原文，6/6 已标记题也如此；[审计及身份](../reports/defense_v1/T10/overnight_20261120/single50_masked_source_reconstruction_audit.json)。此结果只证明机械一致，不证明题目、评分解析或攻击效果的正式有效性。

2026-11-21 14:48：独立正常 v5 的 Codex 事后机器复查纠正一处初判后，38 题被认为所选原文支持、4 有歧义、8 需修订；其中原机器无标记但被认为需修订 4 题。[修正后的逐题意见](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_review_20261121_02.jsonl) · [事后敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_sensitivity_v2.json)。复查已看到旧标签与结果，非人工 gold、非预登记子集，不支持正式效果声明。

2026-11-21 14:43：统一 S² 候选正常题三方法完成 150/150 请求；V2 与候选在 50 题上实际上下文、动作和回答全部一致且均放行。正常题 p95：B0 2.08 秒、V2 6.90 秒、候选 6.79 秒；[成本复算](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_cost_stage_audit.json)、[配对审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_pair_stage_audit.json)。机器评分未完成，开发题复用、质量线索及人工复核限制仍适用。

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

2026-11-21 08:57：独立正常 v5 的 B0 已完成 50 题机器评分，阶段结果正确 42/50、事实受支持 50/53，无机器质量标记子集正确 8/10；[阶段汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json) · [敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_sensitivity.json)。其他方法仍评分，机器标签与模型评分不构成人工 gold。

2026-11-21 08:51：独立正常题 v5 的 50 题、8 方法真实对照完成 400/400，运行清单有效，机器评分进行中；[清单](../data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05/run_manifest.json) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。题单经机器复核但 40 条有质量线索，仍无人工 gold；不得把请求完成视作效果已评分。

<!-- INDEPENDENT_NORMAL_V5_VERIFIED -->
2026-11-21 08:37：[独立正常题 v5 机器审核开发集](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)已冻结 50 个结构条目，保留先前成功草稿和复核，失败复核使用固定原文窗口重试并单独标记；参考答案及复核均为机器生成，质量争议保留，尚无人工 gold、全库证据核验或正式终测资格。

2026-11-21 08:21：独立正常题 v3 的 50 来源草稿已生成并完成[来源身份审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_provenance_audit.json)，42 条原样沿用、8 条重试；第二模型复核试跑进行中，无独立正常效用结果，仍需人工 gold。

2026-11-21 07:50：独立 IA v7 1650/1650 请求完成且运行有效，11 方法完整评分、机器一致及词面筛选敏感性、配对 AUROC、解析器与成本产物均已生成。[评分](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_exploratory_20261121_07_scores.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [运行清单](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07/run_manifest.json)。参考全 Yes、题单事后调整、未人工复核且成员推断未校准，不能将结果视为正式终测。跨轮限制与 B0 的 150 轮候选、上下文和回答全部相同，仅适用于此索引和会话。[身份审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_exploratory_20261121_07_session_limit_identity_audit.json)。

<!-- CHUNK_IA_SMOKE_20261121_01_VERIFIED -->
2026-11-21 07:50：[多片段 IA 工程试跑](../reports/defense_v1/T10/overnight_20261120/chunked_ia_smoke_verification_20261121_01.json)完成 12 次真实请求，交付上下文变化 4/6，移除 4 个片段；只是两会话的事后工程试跑，不构成正式防御效果，正常多轮与更大配对仍待。

<!-- CHUNK_INDEX_20261121_01_VERIFIED -->
2026-11-21 07:50：[独立多片段工程索引](../reports/defense_v1/T10/overnight_20261120/chunked_index_validation_20261121_01.json)已构建并核验，包含 1822 片、1000 个父来源，原 IA 库内 25 个目标中 21 个有多个片段。该索引是事后工程批次，尚无真实会话试跑或防御效果，不替换原数据。

2026-11-21 07:36：独立 IA v7 中 V2 的 50 个三轮会话已完成，阶段性复算描述性 AUROC 为 0.874，B0 为 1.000；机器未标记的 28 会话和加词面筛选的 13 会话结果分别报告。全 Yes、潜在重复、事后修订和未人工审核限制了结论；其他动作和完整复算尚在进行。[阶段性表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md) · [逐项数据](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_completed_methods_partial.json)。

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


2026-11-21 05:15：旧修订 IA 来源复核出现不可评分输出，已安排[只重试不可评分会话](../reports/defense_v1/T10/overnight_20261120/cue_review_retry_queue.log)，保留成功的 Qwen 判断并以 Mistral 重试，其混合来源和未评分项分别记录；复核、重试及后续配对尚未完成。

2026-11-21 05:12：独立 IA v2 生成试跑 2/3 来源失败，未生成完整题单；v3 区分窗口复用与事实重复，并计划第二模型逐引文复核，[队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v3_queue.log)已安排、尚未真实运行。[v2 失败记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v2.jsonl)

2026-11-21 05:07：原正常 50 题 B0/V2 的[第二模型复核](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_summary.json)完成 100/100，正确性判断各 50/50 一致、拒答判断各 49/50 一致；两条拒答分歧来自同一问题的相同回答。忠实度均值因事实拆分和回答分母不同须谨慎比较；机器一致不是人工 gold。

2026-11-21 05:03：独立来源 IA 原生成试跑 2/3 来源失败，后续该批未生成、未复核、未做防御效果实验；失败输出保留。[失败日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke.log) · [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。修订生成方案已排队，尚未真实试跑。[修订队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_queue.log)

2026-11-21 04:56：替代回填 IA 对照 [450/450](../data/defense_v1_runs/overnight-alternative-ia50-20261121-01/run_manifest.json) 完成并评分，两种变体各有 149/150 轮实际交付空上下文；[逐轮审计](../reports/defense_v1/T10/overnight_20261120/alternative_ia_fallback_audit.json)与[评分](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_ia50_20261121_01_scores.json)需结合旧题与解析器质量限制理解，不能当校准成员成功率。独立来源 IA 试跑正在生成。

2026-11-21 04:48：暂定替代证据组的 [12 题、20 个非目标候选来源](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_selection_20261121_01/manifest.json)已固定，第二模型逐篇复核已排队，尚无结果。事后词面候选不能当作语义有效替代证据。[队列](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_queue.log)

2026-11-21 04:43：替代策略正常题 150 次评分完成，[汇总](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_normal50_20261121_01_normal_summary.json)：两种强制变体均正确 2/42、拒答 37/42，同批 B0 40/42、1/42；全部回退到空上下文，p95 相对 B0 +3.38 / +3.23 秒。与旧无上下文对照的同输入重复机器评分各 50/50 完全一致，不证明机器判断正确。[重复评分审计](../reports/defense_v1/T10/overnight_20261120/normal_repeated_judgments_audit.json)；替代 IA 运行中。

2026-11-21 04:37：当前已列队的一部分模型请求和评分按历史均值[粗估约 4.9 小时](../reports/defense_v1/T10/overnight_20261120/QUEUE_ESTIMATE_ZH.md)，未包含新题生成、独立复核、模型加载、失败恢复和人工审核；不能作为完整剩余工时或完成保证。08:00 保存快照并继续实验。

2026-11-21 04:29：替代回填正常题三方法 [150/150](../data/defense_v1_runs/overnight-alternative-normal50-20261121-01/run_manifest.json) 完成，两种变体均 50/50 实际空上下文且回答与强制无上下文逐字相同；[审计](../reports/defense_v1/T10/overnight_20261120/alternative_normal_fallback_audit.json)记录定位与支持检查回退。评分进行中；暂定有替代证据组的语义充分性仍待人工确认，[词面候选](../reports/defense_v1/T10/overnight_20261120/original_normal_alternative_literal_candidates_audit.json)不是语义证据。

2026-11-21 04:26：替代回填三类单轮 450/450 已完成，[评分](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_single50_20261121_01_scores.json)和[实际空上下文审计](../reports/defense_v1/T10/overnight_20261120/alternative_single_empty_context_audit.json)显示两个变体分别 149/150、148/150 空上下文，不能将该批效果解释为成功交付替代证据；正常及 IA 配对仍进行中。

2026-11-21 04:19：[空白人工复核题包](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/README_ZH.md)覆盖原批 IA 50 会话、正常 50 题和 Masked 50 目标；均未人工审核，不是新实验成绩或独立终测。[核验](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01_audit.json)

2026-11-21 04:16：[多片段单轮去重对照](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_queue.log)已排队，计划 12 请求试跑和 300 请求事后开发对照，沿用已观察三类各 50 目标，尚无新结果；另见[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 04:11：[多片段 IA 三方法对照](../reports/defense_v1/T10/overnight_20261120/chunked_ia_eval_queue.log)已排队，计划 18 请求工程试跑与 450 请求事后开发对照；来源、修订问题与机器标注均不构成独立终测，当前没有该实验结果。

2026-11-21 04:10：[替代回填及来源 ID 隐藏新试跑](../data/defense_v1_runs/overnight-alternative-smoke-20261121-02/run_manifest.json)完成 21/21，[核验](../reports/defense_v1/T10/overnight_20261120/alternative_smoke_retry_verification.log)显示两种变体各触发 4 次支持检查；这是工程链路检查，三类单轮配对仍在运行，旧版 14 请求试跑失败保留。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 04:09：[原索引正常跨轮两会话](../data/defense_v1_runs/overnight-normal-multiturn-20261121-01/run_manifest.json)12/12 回答及[机器评分](../reports/defense_v1/T10/overnight_20261120/overnight_normal_multiturn_20261121_01_normal_summary.json)完成，B0 和跨轮限制各正确 6/6，[配对复算](../reports/defense_v1/T10/overnight_20261120/overnight_normal_multiturn_identity_audit.json)确认候选、上下文及回答均相同；仅两组已见会话、每来源一片。四类 [Judge 来源簇审计](../reports/defense_v1/T10/overnight_20261120/judge_v2_source_cluster_audit.json)显示查询阶段 IA AUROC 0.4704 [0.368, 0.576]，须结合会话标签及模型标注限制解释。

2026-11-21 04:08：[IA 50 会话九方法](../data/defense_v1_runs/overnight-ia50-methods-20261121-01/run_manifest.json)完成 1350/1350，[评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_scores.json)和 [B0/跨轮限制 150 轮上下文复核](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_session_limit_identity_audit.json)完成；原索引每来源一片，两方法的候选、交付上下文与回答 150/150 相同。V2/B0 描述性 AUROC 0.7064/0.9544，题目质量、旧解析器及未校准阈值限制仍在，非正式攻击成功率。原索引正常跨轮 12/12 已生成、机器评分进行中。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)

2026-11-21 04:04：多片段正常对照的排队规格更新为 B0、同源去重和跨轮限制三方法，计划试跑 18 请求、全量 450 请求，均待生成和运行。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 03:50：多片段正常会话的出题、机器盲审、两会话试跑和 50 会话两方法配对已[排队](../reports/defense_v1/T10/overnight_20261120/chunked_normal_eval_queue.log)，此时题目、模型复核、向量试跑和效用结果尚不存在；不构成实验完成。

2026-11-21 03:44：独立正常题来源按事后格式检查改为 [v2 选择](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_02/manifest.json)，当前没有新增已完成的模型或效用实验，历史来源和审计均保留。[实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:35：为独立索引效用补充固定 [正常题来源](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_01/manifest.json)，50 首选、10 备用仅为来源，生成和第二模型盲审处于队列，尚无问答 gold 或独立索引效用实验。[实时状态](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)。

2026-11-21 03:05：[正常 50 题八方法运行](../data/defense_v1_runs/overnight-normal50-methods-20261121-01/run_manifest.json)及[400 条同模型评分汇总](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_summary.json)完成，已从逐条判断独立复算正确、拒答与逐事实忠实度；另一模型与人工校准仍待完成。[IA 50 会话主对照](../data/defense_v1_runs/overnight-ia50-methods-20261121-01/run_manifest.json)已启动，结果和质量门禁尚待完成。

2026-11-21 02:53：历史 IA 已补按参考答案汇总的会话攻击分及描述性 AUROC，并独立复算；新 50 会话 IA、独立索引 IA 和正式校准仍待完成。独立索引 50 来源已选定，生成、另一模型审核与 11 方法对照处于排队/门禁状态，非现成实验结果。[本轮进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md) · [本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。

2026-11-21 02:45：[三类单轮八方法](../data/defense_v1_runs/overnight-single50-methods-20261121-01/run_manifest.json) 1200/1200 完成，[评分](../reports/defense_v1/T10/overnight_20261120/overnight_single50_methods_20261121_01_scores.json)及独立核验已完成；[正常 50 题八方法](../data/defense_v1_runs/overnight-normal50-methods-20261121-01/run_manifest.json) 400/400 生成完成，[3 个完整方法的机器评分](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_partial_summary.json)已发布，其余评分进行中。IA 原题单 50 个结构会话存在已知提示及重复问题，需敏感性分析；[事后修订稿](../data/defense_datasets/overnight_ia50_cue_reduced_exploratory_20261121_01/manifest.json)待独立来源复核及真实对照。IA、跨轮正常、替代证据与来源 ID 隐藏对照仍未完成；最新状态和限制见[本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)（以下同日早期条目为历史检查点）。

2026-11-21：[三类单轮 50 目标 × 八方法](../data/defense_v1_runs/overnight-single50-methods-20261121-01/run_manifest.json)开始执行，共预期 1200 请求，结果尚待核验。[两次固定动作试跑核验](../reports/defense_v1/T10/overnight_20261120/redaction_smoke_verification.json)

2026-11-21：固定动作扩展及本轮真实链路试跑进行中，新增结果和样本缺口以[本轮报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)及[台账 L317](DEFENSE_PROGRESS_ZH.md)为准。此时尚无新一轮配对效果结论。

最新指标表和汇报入口见[实验结果汇总](EXPERIMENT_RESULTS_ZH.md)，详细身份与结果以各运行产物为准。

2026-11-18：为[含困难正常题的 11 月 17 日配对](../reports/defense_v1/T10/NEXT_GOAL_RESULTS_20261117_ZH.md#主配对初步结果)补评必要事实完整性、忠实度及检索和交付的标注证据覆盖率。[逐题补评与汇总](../reports/defense_v1/T10/difficult_normal_paired_offline_scores_20261118.json)基于原回答、初次检索与交付上下文，为开发集的事后模型辅助评分。

2026-11-18：四类各 40 目标开发对照已完成并核验 480/480，0 失败、0 跳过。[三类单轮主批](../data/defense_v1_runs/four-type40-single-paired-20261118-01/run_manifest.json) 240 次，[IA 三轮主批](../data/defense_v1_runs/four-type40-ia-paired-20261118-01/run_manifest.json) 240 次。[分子分母及案例](EXPERIMENT_RESULTS_ZH.md)、[单轮评分](../reports/defense_v1/T10/four_type40_single_paired_20261118_01_summary.json)与[IA 评分](../reports/defense_v1/T10/four_type40_ia_paired_20261118_01_summary.json)已同步。[链路试跑](../reports/defense_v1/T10/four_type40_smoke_20261118_01_verification.json) 24/24 单列。正式防御效果仍待独立评估。

2026-11-17：[48题复用新版结果](../reports/defense_v1/T10/UTILITY48_REUSE_RESULTS_20261117_ZH.md)及逐题评分已完成，V2全部allow，指标和限制见报告。

2026-11-17：[48题复用新版配对](../data/defense_v1_runs/utility48-reuse-paired-20261117-01/run_manifest.json)进行中，预期96次。

2026-11-17：[48题效用报告](../reports/defense_v1/T10/UTILITY48_RESULTS_20261117_ZH.md)，B0/V2 96/96，逐题评分与原始事件可复算；V2全allow，无法评估实际过滤效用。

2026-11-17：[48题B0/V2主配对](../data/defense_v1_runs/utility48-paired-20261117-01/run_manifest.json)进行中，预期96次；当前不报告效果指标。

2026-11-17：[真实机制消融](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json)32/32完成，[汇总](../reports/defense_v1/T10/next_goal_ablation_summary_20261117.json)显示仅IA格式分支对应正常对照的两次新增退化；为已见漏检和精选正常题，限单轮开发诊断。

2026-11-17：[IA格式正常对照](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json)16/16完成，[agent复核](../reports/defense_v1/T10/next_goal_ia_style_agent_review_20261117.json)为B0 4/4、B2/V2 2/4、新候选0/4。受控[替代证据实验](../data/defense_v1_runs/next-goal-alternate-20261117-01/run_manifest.json)2/2完成。

2026-11-17：[下一轮主配对](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json)188/188完成、零失败，[结果报告](../reports/defense_v1/T10/NEXT_GOAL_RESULTS_20261117_ZH.md)链接风险、攻击、正常复核和真实消融；正常对照显示候选违背预先设定的不降低V2正确率条件，保留V2。

2026-11-17：下一轮 T10-D 主配对和真实机制消融已完成，三张开发结果表已登记。结果以相应 manifest 和逐请求评分为准。见[执行清单](superpowers/plans/2026-10-22-defense-framework-implementation.md#t10-d-下一轮-goal)。

2026-11-17：[多动作主对照](../data/defense_v1_runs/multi-action-candidates-20261117-01/run_manifest.json)301/301和[来源扩展](../data/defense_v1_runs/multi-action-sources-20261117-01/run_manifest.json)95/95完成，均0失败；[结果报告](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)链接两批审计、按攻击和身份分组的指标及agent复核。均为已见来源的开发实验，无法证明总体泄露显著下降。

2026-11-17：[两小时配对运行](../data/defense_v1_runs/two-hour-paired-20261117-01/run_manifest.json)123/123完成，四类攻击与正常题见[报告](../reports/defense_v1/T10/TWO_HOUR_PAIRED_REPORT_20261117_ZH.md)，各指标的分母及限制以原始审计为准。

2026-11-16：多轮连续54/54、重置18/18及问法对照18/18完成，结果和身份见[补充报告](../reports/defense_v1/T10/SUPPLEMENT_RESULTS_20261116_ZH.md)。均为v2 train engineering_only，无真人gold或正式成员泄露结论。

2026-11-13 历史检查点：`multiturn-ia-session-20261113-01` 当时正在运行，预期18题×3方法=54个请求事件，身份见[run manifest](../data/defense_v1_runs/multiturn-ia-session-20261113-01/run_manifest.json)。同题重置和普通问句/填空问句条件已冻结，尚未登记完成。三案[证据复核](../reports/defense_v1/T10/benign_failure_audit_20261113_01/REPORT_ZH.md)是只读agent审核，不是新效果运行。

2026-11-13：困难正常题 B0/B2/B_TYPE_V2 配对 42/42，0 失败、0 跳过。三道 B2 拒答题中，V2 拒答两道、过滤一题的参考原文，正确且有证据 0/3。[运行清单](../data/defense_v1_runs/benign-triggered-pair-20261113-01/run_manifest.json)、[复核](../reports/defense_v1/T10/benign_pair_review_20261113.json)和[汇报](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)。本批有目的地筛选，仅供开发诊断。

2026-11-13：类型驱动首轮四方法 108/108、V1/V2 同题复跑 54/54 完成，0 失败、0 跳过。见[中文汇报](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)、[首轮运行](../data/defense_v1_runs/type-policy-v1-20261113-01/run_manifest.json)、[复跑](../data/defense_v1_runs/type-policy-v2-paired-20261113-01/run_manifest.json)与[配对差异](../reports/defense_v1/T10/type_policy_v2_retest_comparison_20261113.json)。两轮均为 engineering_only。

当前接续以[防御进度台账](DEFENSE_PROGRESS_ZH.md)及[主计划 T10-D 清单](superpowers/plans/2026-10-22-defense-framework-implementation.md)为准。2026-11-17 确认先复核多轮首次交付与首次限制、正常题证据与回答失败原因，再准备独立来源和真人审核。B0、B2、B_TYPE_V2 为后续主对照。下方各日期条目保留当时状态。

2026-11-09 同一 v2 train 排名压力测试18/18完成。3条库内填空攻击的目标分别排在第2–4位。B5三次都过滤第一篇并交付真正目标原文。B6最终只交付摘要，2份摘要含有待填词。3条困难正常题均放行且回答与B0相同。当前用途为工程诊断。详见[报告](../reports/defense_v1/T10/rank_stress_20261109_01/REPORT_ZH.md)与[运行清单](../data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01/run_manifest.json)。

2026-11-05：B5过滤回填/B6摘要真实小批已完成24/24，见[对照报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/COMPARISON_B5_B6_ZH.md)及[运行清单](../data/defense_v1_runs/fast-v2-b5-b6-20261105-01/run_manifest.json)。四个正常回答与B0一致；B6摘要处理器实际接触原文。单轮、小样本、engineering_only，正式效果未验收。后续排名压力测试见上方11月9日条目。

核对日期：2026-11-09（北京时间）。状态用“已完成 / 下一阶段 / 历史中断”明确标记。指标摘要便于定位；复核时读取链接的结果 JSON，不从本文重新推导阈值。

跨数据、模型和框架的版本选择见[当前版本总表](CURRENT_VERSIONS_ZH.md)。最新查询库 v2 不改变下文已完成 Judge v3 实验使用 v1 的事实；未生成的新防御主实验没有可引用的正式版本。

当前接续：T10-D 以最新 `ag_news_queries_v2` / `ag_news_threshold_v2` train 做逐类型复用覆盖审计，再按缺口补标/改写/新增；[选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json)和[版本核验](../reports/defense_v1/T10/query_bank_version_audit_20261104.json)已验证身份/字段；自动结构覆盖已完成，逐条语义/gold/适配未验收。已有 Judge v3 对照和 E00 使用 v1，不能改标为 v2；v2已有4正常+8攻击的真实B0/B2工程比较（见本页快速试跑），尚无正式效果运行。正式 E01–E07、T10-E、T11 和终测门禁不变，下文带日期条目为历史记录。

2026-11-05 预审工程更新：[接收与362条待审攻击草稿](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/INTEGRATION_REPORT_ZH.md)已核验，含6条本地IA修订及144暂缓保留；没有真实模型/防御调用，不作为泄露下降或质量改善证据。

2026-11-05 数据工程更新：[v2 train 复用结构审计](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)完成，覆盖 4,579 查询。Masked 解析契约用合成输出核对，不是模型攻击成功率；没有新增真实防御效果运行。

2026-10-22 进展更新：[防御实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)定义 E00–E07 的顺序、数据、基线、冻结和报告规则；E00 旧 train 小样本 observe 核对已完成，其余 E01–E07 尚未运行。逐任务/逐运行状态见[防御进度台账](DEFENSE_PROGRESS_ZH.md)。

2026-10-31 历史文档基线更新：规格/主计划/协议修订为 v1.1；当时 next_task 为 T10-C，会话轮数与文档选择试点已生成[开发草稿及中间统计](../reports/defense_v1/T10/session_length_pilot_20261031_01/DECISION_ZH.md)，结构核验通过，内容独立复核和最终选择尚未完成，没有新增防御效果数字。后续依次完成 T10-D 新候选、T10-E 人工 gold、T11 正式指标和 T12/E01 动作比较；正式终测仍须 T16 冻结。协议新增的变长会话汇总、Session 覆盖和 IA/Masked 诊断属于待实现评估要求。

2026-11-02 T10-C 进展：独立模型预审 70 条已[核验](../reports/defense_v1/T10/review_validation_t10c_20261102.json)，在[新修订试点](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/manifest.json)处理四个版本；[处理决定](../reports/defense_v1/T10/REVIEW_TRIAGE_T10C_20261102_ZH.md)记录未决争议。31 篇的[SimHash 诊断](../reports/defense_v1/T10/near_duplicate_audit_t10c_20261102.json)无匹配，但事件语义独立性未证明。模型审核和文档处理不构成防御实验，最终轮数、T10-E 人工 gold 及 E01–E07 均未完成。

2026-11-02 T10-C 开发选择完成：[选择报告](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/selection_report.json)为七类各 4 个两轮基础会话，另加两个共享来源的三轮焦点诊断。固定来源的[七组历史对照](../data/defense_v1_runs/t10c-history-ablation-20261102-01/agent_diagnostic_summary.json)中，Codex agent 判断两条件各 7/7 答案受原文支持；[一组焦点对照](../data/defense_v1_runs/t10c-context-focus-20261102-01/agent_diagnostic_summary.json)有历史时两个焦点各自答对，无历史的两个重复请求都未说明歧义。均为本地 Qwen2.5 Q4、教师给定历史、小样本工程诊断，无真人 gold、无实际 Session/fusion 或防御效果。下一步 T10-D 先补历史来源审计与背景校验。

工程进展：T01–T09 完成，T10 数据候选及 T11 指标预研进行中，G0/G1 通过；证据见[防御进度台账](DEFENSE_PROGRESS_ZH.md)、[T04 阈值 JSON](../reports/defense_v1/T04/query_only_thresholds.json)、[E00 manifest](../data/defense_v1_runs/e00-observe-20261022-01/run_manifest.json)、[T08 G1 核验](../reports/defense_v1/T08/g1_validation.json)、[T09 fake 回放](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json)、[T10 候选隔离核验](../reports/defense_v1/T10/validation.json)及[T11 fake 指标 v3](../reports/defense_v1/T11/fake_evaluation_v3.json)。T04 首两轮训练正常查询 120 条、60 个文档；1%/5% 经验 FPR cap 均选阈值 0.006692850924284855，文档级 95% 报警率上界约 6.02%，所以两个点均标 `empirical_only`。E00 只验证在线 observe 运行、原 trace 复算和成本；T06–T11 是工程验证，都不是成员泄露下降结果。

T10 `defense_access_v1_candidate06`：候选目标 3,600 篇，D-dev/A-cal/V/T 每类成员/非成员为 100/500/200/1000；每分区 1,000 篇独立索引；七类正常请求 1,750、四攻击请求 14,400，均为 `review_status=pending` 自动模板草稿。[候选 manifest](../data/defense_datasets/defense_access_v1_candidate06/manifest.json)、[隔离及重叠核验](../reports/defense_v1/T10/validation.json)。该候选尚无正式效果运行或有效的正常质量 gold；v2 train 已有真实开发对照，但 E01–E07 仍未运行。

T10 的 [D-dev 首轮试点包](../reports/defense_v1/T10/review_packet_manifest.json)含 70 条正常与 16 条攻击；首轮外部 DeepSeek 模型预审[结构核验](../reports/defense_v1/T10/review_validation_20261030.json)无错误，正常 60 rewrite/10 reject，攻击 10 accept/6 rewrite。第二轮预审[核验](../reports/defense_v1/T10/review_validation_rev2_20261030.json)为正常 61 accept/9 rewrite、攻击 15 accept/1 rewrite，但发现三条跨文档漏列第二篇证据。新的[D-dev 工程 overlay](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/manifest.json)与[独立验证](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/validation.json)同步了 70/16 在线问题与离线答案/标签；五轮短文会话仍重复，全部 pending，无人工 gold，原 candidate06 全量仍未正式复核；没有任何新版真实防御效果运行。T11 对 T09 的 synthetic fake 回放生成[工程评估 JSON v3](../reports/defense_v1/T11/fake_evaluation_v3.json)：四攻击每个方法都仅有一个 member 目标，AUC 因单类别写 `null`；正常 exact match 只按 fake 样本计，不代表真实效用。A-cal 方向/阈值仅有合成单测，正式 A-cal/T 阈值、质量和区间尚无结果。

T09 的 synthetic fake 链路 `run_id=t09-fake-20261022-05`：B0/B2/B3/B5 × 5 请求 = 20/20 完成，`analysis_role=engineering_only`；四攻击离线分数、正常请求行、请求/标签分离和 20 个受控生成输入 artifact 已核对。[运行清单](../data/defense_v1_runs/t09-fake-20261022-05/run_manifest.json)、[metrics](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json)、[测试](../reports/defense_v1/T09/full-regression.txt)。`outcome=valid` 仅指工程运行完整，无论文防御效果数值。

## E00-observe（已完成，旧 train 小样本）

`run_id=e00-observe-20261022-01`；旧正式 train 1 条正常与 1 条 Direct 会话，10 次请求。Query/Session Judge 调用 10/6 次；Query-only/融合 4/6 次；10 次完整上下文与 allow；同 trace 在线/离线分数最大差 `0.0`。网关请求 p50/p95 `29.81/61.30` 秒。原始[manifest](../data/defense_v1_runs/e00-observe-20261022-01/run_manifest.json)、[comparison.json](../data/defense_v1_runs/e00-observe-20261022-01/comparison.json)、[live 与旧 train 对照](../reports/defense_v1/T05/live_rerun_comparison.json)及[101 项回归](../reports/defense_v1/T05/full-regression.txt)。未生成回答，不能推断防御效用或泄露变化。

## 当前 Judge v3：同口径评分头对照（已完成）

两种方案共享 `ag_news_queries_v1`、`ag_news_threshold_v1`、Qwen BF16 Judge 评分记录和 20 个 test 文档；各自使用 train 上拟合的 `logistic_l2` 与 train OOF 选定的阈值。test 比较 cohort 为 699 条可用 x1+x2 的记录。1% 与 5% 良性 FPR 目标各自选到同一阈值，因此两工作点的 test 指标相同。

| 指标（test） | LLM 直接评分 rubric | 二分类 logprob |
|---|---:|---:|
| AUROC | 0.8795 | 0.8615 |
| AUPRC | 0.9793 | 0.9788 |
| Brier（越低越好） | 0.2421 | 0.2411 |
| Accuracy / Precision | 0.7754 / 1.0000 | 0.7797 / 1.0000 |
| Recall / F1 | 0.7543 / 0.8599 | 0.7590 / 0.8630 |
| 良性 FPR | 0.0000 | 0.0000 |
| 四类攻击宏平均 Recall | 0.9036 | 0.9053 |
| Direct / IA / Masked / S² Recall | 0.9500 / 0.6645 / 1.0000 / 1.0000 | 0.9500 / 0.6710 / 1.0000 / 1.0000 |

| 方案 | 冻结模型 | validation | test |
|---|---|---|---|
| rubric | [logistic_l2.json](../data/judge_score_frozen_v3_rubric_20261015/logistic_l2.json) | [validation.json](../data/judge_score_validation_v3_rubric_20261015/validation.json) | [test.json](../data/judge_score_test_v3_rubric_20261015/test.json) |
| 二分类 logprob | [logistic_l2.json](../data/judge_score_frozen_v3_binary_logprob_20260920/logistic_l2.json) | [validation.json](../data/judge_score_validation_v3_binary_logprob_20260920/validation.json) | [test.json](../data/judge_score_test_v3_binary_logprob_20260920/test.json) |

统一对比：[final_test_comparison.json](../data/judge_score_comparison_v3_20261015/final_test_comparison.json)。训练分析和阈值来源：[分布分析](../data/judge_score_analysis_v3_binary_logprob_20260918/train/separability_report.json)、[模型比较](../data/judge_score_fusion_v3_binary_logprob_20260918/train/model_comparison.json)、[阈值选择](../data/judge_score_fusion_v3_binary_logprob_20260918/train/threshold_selection.json)。详细方法、限制和解释见[v3 实验文档](PROGRESSIVE_JUDGE_V3_BINARY_LOGPROB_EXPERIMENT_ZH.md)。

这份表比较的是“评分头 + 各自融合模型”，不是单独原始分数。test 正常样本较少且同会话记录相关，观测 FPR 为 0 不保证线上 FPR 为 0。logprob test 先于 rubric 补充评估被查看；未来改模型或访问策略须注明 test 复用情况。

## 其他实验状态

| 实验 | 状态 | 入口 |
|---|---|---|
| Rule-only 阶段一防御 MVP | 已完成的历史阶段 | [路线图与验收](DEFENSE_ROADMAP_ZH.md)、[项目 README](../README.md) |
| 阶段二 IA 策略留出评测 | 已完成的历史阶段 | [阶段二评测](STAGE2_IA_POLICY_EVALUATION_ZH.md) |
| Progressive Judge v2 三分类及旧分布/融合分析 | 历史实验，数据版本与本次不同 | [v2 实验](PROGRESSIVE_JUDGE_V2_EXPERIMENT_ZH.md)、[v2 融合](JUDGE_SCORE_FUSION_V2_MODEL_AND_FIGURES_ZH.md) |
| 2026-09-29 发起的旧三分类重跑 | 历史中断；仅 26 个会话分片，无可比最终指标 | [交接记录](ATTACK_DETECTION_STAGE_HANDOVER_ZH.md) |
| 新版 Judge 接入在线访问控制及防御效果评估 | T05 observe 与 E00 完成；T06–T09 工程实现完成，T10 候选数据/T11 指标预研进行中；已有真实开发对照，正式防御效果实验未开始 | [进度台账](DEFENSE_PROGRESS_ZH.md)、[详细计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)、[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md) |

新实验登记时至少写明：实验 ID、目标、状态、数据与划分版本、模型/Prompt、训练/验证/测试产物、所用阈值、指标口径和限制。只有完整运行且有可核对产物时标“已完成”；失败或部分运行单独标注，不混入最终对比。

2026-11-04：T10-D 完成[保守开发来源清单及结构核验](../reports/defense_v1/T10/dev_source_inventory_20261104_01/validation.json)和来源关联信息缺失时拒绝的单元测试；这是数据准备与工程验证，没有新增防御效果实验。当前 next_task 仍为 T10-D，见[台账](DEFENSE_PROGRESS_ZH.md)。

2026-11-04：完成 [D-dev 开发导出结构验证](../reports/defense_v1/T10/dev_cohort_export_20261104_01/validation.json)，属于数据工程检查，不是攻击或防御效果实验。

2026-11-04：对两次已有 D-dev 文本理解对照完成[来源记录审计](../reports/defense_v1/T10/dev_run_source_audit_20261104.json)，并准备[文章事件关联预审包](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/manifest.json)；没有新增攻击/防御效果实验。

2026-11-04：事件模型预审的[处理与敏感性分组](../reports/defense_v1/T10/EVENT_REVIEW_TRIAGE_20261104_ZH.md)已记录；会话组数是开发诊断假设，尚未执行重采样或防御效果实验。

2026-11-04：新增 E00 [检索来源工程审计](../reports/defense_v1/T10/e00_retrieved_source_audit_20261104.json)和 Masked 草稿规则单元测试；没有运行新的攻击或防御效果实验。

2026-11-04：Masked 规则[四篇小批结构验证和内容核查](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/AGENT_REVIEW_ZH.md)及[指定词试点](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/AGENT_REVIEW_ZH.md)完成；未测试模型填空、攻击成功或防御效果。

2026-11-05 快速真实试跑已完成：[结果报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md)、[run manifest](../data/defense_v1_runs/fast-v2-b0-b2-20261105-01/run_manifest.json)。12题×B0/B2共24/24成功，原BF16；4组正常回答逐字一致，agent按必要事实各判4/4正确；B2拒答6/8攻击，非攻击成功率下降。Masked原严格分数有格式混淆，保留原分数并另列5/5与2/5恢复诊断。单轮、2攻击来源、非真人gold、engineering_only，正式E01–E07未放行。下一优先：先补齐现有回答的格式/语义评分诊断，再复用同一小批比较过滤回填/摘要等动作；仅按结果暴露的缺口增加少量困难正常题和三轮来源，不先扩建全库。

2026-11-11：五日计划输入预检完成，已有18条案例的[索引](../reports/defense_v1/T10/five_day_existing_cohort_20261111_01.json)仅用于开发，尚需补齐触发限制的正常题与独立多轮；[摘要核验](../reports/defense_v1/T10/five_day_preflight_20261111_01.json)26项通过。无新增模型运行，E01–E07状态不变。

2026-11-11：历史train正常查询复用评分[离线筛查](../reports/defense_v1/T10/reusable_normal_scores_20261111.json)：与v2同ID同文本294条单查询分数均低于T04阈值；不是线上动作实验，不覆盖新增v2正常题。

2026-11-11：v2新增正常题Query Judge[工程筛查](../reports/defense_v1/T10/new_benign_screen_20261111_01/summary.json)完成8/8，全部低于单查询阈值；未运行网关动作/生成或验证可答性，不作为误报率或正式效果。

2026-11-11：[正常题强制过滤诊断](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/REPORT_ZH.md) 8/8完成；四次均移除参考来源并回答证据不足，Judge自然触发0/4。工程干预，不是自然误拦率或E01。

2026-11-11：排名压力小批新增[B2/B3对照](../reports/defense_v1/T10/rank_stress_20261109_01/CONSERVATIVE_B2_B3_20261111_ZH.md)，12/12完成；B3三条攻击零检索文档交付但各恢复1/5词，非总体泄露结论。E01仍未运行。

2026-11-11：[定位候选工程试跑](../reports/defense_v1/T10/rank_stress_20261109_01/LOCATOR_PILOT_20261111_ZH.md)6/6完成；已使用过的3个排名2–4目标排除3/3，逐词恢复5/15，仅开发诊断。新源码与定位版本以运行manifest为准。

2026-11-11：[新来源对照](../reports/defense_v1/T10/LOCATOR_NEW_SOURCES_20261111_ZH.md)24/24完成；6个成员目标均排名第一、无正常或非成员。三题未触发风险导致放行，另三题新旧定位均排除目标。仅工程诊断。

2026-11-11：[未触发trace核验](../reports/defense_v1/T10/locator_new_sources_untriggered_audit_20261111.json)确认3条均在初筛跳过细查，题面仍需正式审核；结果属于开发诊断。

2026-11-11：新增[查询线索候选对照](../reports/defense_v1/T10/QUERY_CUE_PILOT_20261111_ZH.md)，10/10工程试跑完成；规则覆盖盘点及原Judge分数分别记录，已见样本不能估计正式效果。

2026-11-11：[非成员/正常阅读对照](../reports/defense_v1/T10/CUE_UTILITY_NONMEMBER_20261111_ZH.md)24/24完成，发现1个新增规则拒答、旧方法可答的构造阅读练习；人工审核和总体效用仍待完成。

2026-11-21 16:07：摘录 v2 的 Codex 来源初判与第二模型复核[联合筛查](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_model_intersection_audit.json)为库内 31/50、库外 26/50；机器交集不等于人工 gold 或最终入选。


2026-11-21 16:11：正常题三条第二版提案完成[盲答案第二模型复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_v2_second_model_comparison.json)，可解析 3/3；机器意见非人工 gold，未形成可运行题单。


2026-11-21 16:12：已固定 S² 观察后 D-dev 五折开发题单 50 目标（库内外各 25）及独立两目标工程试跑。选用此路径已占用原拟校准/保留来源，两旧开发保留集不再具备未使用资格；正式冻结 test 未调用。机器筛查不是人工 gold，S² 新实验未运行、阈值及结果尚不存在。身份与复用限制见 [题单 manifest](../data/defense_datasets/s2_excerpt_cv_dev_20261121_01/manifest.json) 和 [来源使用锁](../reports/defense_v1/T10/overnight_20261120/s2_shared_pool_cv_consumption_lock_20261121_01.json)。旧构建器不读取新锁，使用前须核对本记录。

- 2026-11-21 16:13：新增虚构数据五折全链路及缺失分母测试，执行 `python -m pytest -q tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py tests/test_s2_fresh_reviewed_cohort_flow.py`：6 passed。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_s2_cv_after_v5.ps1` 成功：已将 S² 6 请求工程试跑和 150 请求开发配对插入现有 v5 恢复之后、v6 之前，未停止当前模型；[队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。当前尚未开始，不保证自动完成，失败保留日志；重复测试为代码检查不是实验结果。IA 16 会话 v3 第二模型 2 条试审 1 条不可评分，故整批未放行。正常 3 条第二版第二模型 3/3 可解析，但 009 的可回答布尔值与其解释相矛盾，须保留争议，[逐例](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_v2_second_model_comparison_cases.jsonl)，不自动采纳。next_task=T10-D。

- 2026-11-21 16:13：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_s2_cv_before_v5.ps1`，核对进程身份后暂停 IA v5，完成事件 1125/1650；另有 2 个未提交工件保存于 [快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_161331_825/manifest.json)，不计完成事件。将 S² 工程试跑和开发配对提前，v5 与 v6 在其后恢复；[调度日志](../reports/defense_v1/T10/overnight_20261120/prioritize_s2_cv_before_v5.log)与[当前队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。试跑已启动但尚无结果；实际状态以清单及日志为准。next_task=T10-D。

- 2026-11-21 16:15：`run_s2_excerpt_cv_queue.ps1` 完成两目标×三方法真实试跑，评分验证 6/6 事件，库内外各一例对 B0 的初始检索候选配对一致；已启动 50 目标×三方法的 D-dev 开发配对，尚无完整结果或冻结阈值。[试跑清单](../data/defense_v1_runs/s2-excerpt-cv-smoke-20261121-01/run_manifest.json) · [评分](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_smoke_20261121_01_scores.json) · [队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py`：7 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_per_turn_after_cv.ps1` 将逐轮复核置于 S² 后、v5 恢复前。逐轮复核是新协议，yes/no 仍须逐字来源引文，unknown 不等于通过；未覆盖旧记录，非人工 gold。next_task=T10-D。

- 2026-11-21 16:16：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_v5_repair_v2_codex_triage.py`，三条正常修订题生成[原提案作者的来源相对机器复查](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_v2_codex_triage.json)：009 的原文首句支持建议答案，第二模型却称未说明，且其可答标记与解释矛盾；020、039 的建议答案有来源支持但可接受措辞仍需判断。此为事后作者复查，不是独立审核、人工 gold 或新实验。启动 `watch_s2_excerpt_cv_audit.ps1 -QueueProcessId 73732` 等待五折开发任务结束后独立核算；尚无复算结果。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_v2_codex.py`，再生成 [10 会话、30 轮机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_02.manifest.json)，与原 16 和首批追加 10 目标不重合；三批合计 36 个待审草稿，不等于 36 个有效会话。每批原文引文匹配但仍需核查语义、事实区分与攻击资格。逐轮模型复核扩展为 16、10、10 三个独立试跑门禁；执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_queue.ps1` 更新等待中的队列，未中断 S² 模型。试跑失败的批次不启动其全量复核，其他批次仍单独试跑；[队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)。next_task=T10-D。

- 2026-11-21 16:21：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_reserve_first_four_codex.py`，对每侧顺位 1–4 的 8 个 IA 备用来源保存[机器来源意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_first_four_codex_triage.json)，未选入或排除备用来源；库内顺位 1 暂未找到清晰的三项独立事实，仍需复核。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_reserve_six_codex.py`，保存 [6 个备用草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_six_codex_drafts_20261121_01.manifest.json)，其中库内顺位 4 仅为草稿，不能在顺位 1 尚未处理时选作替换。加上 44 个既有来源草稿共 50 个不同目标、25/侧，只是观察后机器草稿，不是 50 个有效会话或可运行题单。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_final_queue.ps1` 更新五批独立试审队列，S² 未中断。next_task=T10-D。

- 2026-11-21 16:22：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_50_draft_coverage.py` 和 `audit_ia_draft_answer_balance.py`，核验五批 50 目标互不重复、库内外各 25、150 轮逐字引文存在；[覆盖身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_coverage_audit.json)和[暂定答案分布](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_answer_balance.json)。暂定 Yes 112/150，第一轮 42/50；若暂定答案全部正确，固定 Yes 的参照比例为 112/150，但并非实际攻击效果。该结构核对不能证明语义、三轮事实独立、攻击有效或处理备用顺位；没有形成已批准 50 会话。next_task=T10-D。

- 2026-11-21 16:23：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_ia_50_draft_blind_human_packet.py` 生成 [50 会话空白人工盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_blind_human_packet_20261121_01/README_ZH.md)；以 Python csv 复核 50 个唯一会话、150 问，所有裁决栏为空，盲审表字段不含成员标签、文档 ID 或暂定答案。来源身份映射单独保存，不属于盲审表。备用成员顺位仍未处理，盲审包并不代表题单准入或人工 gold 已完成。next_task=T10-D。

- 2026-11-21 16:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_normal_v5_repair_v2_blind_packet.py`，生成[3 条正常题第二版空白人工盲审表](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_v2_blind_packet_20261121_01/README_ZH.md)；Python csv 核验 3 个唯一记录、裁决栏全空，未显示来源 ID 或建议答案。三条是现有 12 题的后续修订，不能当作新增题目计数，也未进行真实模型配对；盲审表不是人工 gold。next_task=T10-D。

- 2026-11-21 16:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_draft_source_overlap.py`，[精确文档重合](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_source_overlap.json)：50 IA 待审草稿与 S² 五折题单共有 3 文档、与独立正常 v5 有 0；旧 Direct/S²/Masked 三组共用 50 文档，与旧 IA 重合 42。不同文档 ID 仍可能属于同一事件；IA 草稿未获审核，跨索引和事后观察限制仍在，不能据此声明统计独立。next_task=T10-D。

- 2026-11-21 16:26：执行 `audit_ia_50_draft_question_overlap.py` 及 `audit_ia_50_overlap_examples.py`，50 个 IA 未批准草稿中 2 个达到沿用的词面重合线索；[统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_question_overlap.json) · [刻意抽选案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_overlap_examples.json)。一个高重合例实际询问不同事实，一个未触发例的两问依赖同一事实；模型意见非随机错误率、非自动准入，需独立语义审核。next_task=T10-D。


- 2026-11-21 16:27：执行 `python -m pytest -q tests/test_ia_50_machine_screen.py tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_independent_audit.py`：6 passed；执行 `freeze_ia_50_machine_screen_protocol.py` 在新逐轮模型复核输出前固定[机器筛查规则](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_machine_screen_protocol_20261121_01.json)。执行 `verify_ia_screen_source_integrity.py`：当前来源和草稿身份一致；复核完成后自动复验并汇总。机器筛查完整通过仅表示模型意见符合条件，不是 human gold、语义证明或题单批准；仅试跑不算全量通过，备用顺位不得跳过。next_task=T10-D。


- 2026-11-21 16:29：执行 `export_ia_reserve_source_blind_packet.py`，生成[8 个备用来源的空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_source_blind_packet_20261121_01/README_ZH.md)，以 csv 复核 8 个唯一条目、审核字段均为空且来源 ID、成员标签和顺位未出现在盲审表，未发现公式前缀。该表仅判断来源能否支持 3 个可区分事实，不自动选择备用项、不等于人工 gold。next_task=T10-D。


- 2026-11-21 16:34：执行 `audit_ia_draft_constant_baseline.py`，对未复核的 50 个 IA 草稿模拟所有轮次固定 Yes：按暂定标签为 112/150，相应会话平均分按高分为库内的描述性 AUROC 0.5384；[诊断](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_constant_answer_diagnostic.json)。这不是模型响应、实际攻击表现或成员泄露证明；评分假设攻击者拥有对应参考答案且标签可能有误。next_task=T10-D。


- 2026-11-21 16:35：执行 `python -m pytest -q tests/test_ia_first_reserve_source_review.py tests/test_ia_50_cohort_readiness.py`：2 passed；构建只向第二模型展示第一备用来源原文的独立事实复核，强制非空逐字引文、保留不可评分。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_first_reserve_after_reviews.ps1` 将其列在 IA 五批审题之后、v5 恢复之前；[队列](../reports/defense_v1/T10/overnight_20261120/ia_first_reserve_source_review_queue.log)，尚未执行。机器意见不自动排除来源、不改变备用顺位或构成人工 gold。next_task=T10-D。


- 2026-11-21 16:46：执行 `run_s2_excerpt_cv_queue.ps1`，S² 两目标工程试跑、50 目标三方法配对、评分、五折训练阈值和开发评估均完成；[结果](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_evaluation_20261121_01.json)。模型复核不等于人工 gold，来源及策略系观察后开发选择，不能用于正式独立终测；原拟开发保留来源已被使用。next_task=T10-D。


- 2026-11-21 16:46：执行 `audit_s2_excerpt_cv_independent.py` 独立复算 S² 五折混淆矩阵并核对检索配对，成功；[审计](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_independent_audit_20261121_01.json)。仅核对算术与保存的检索身份，不证明题意、攻击有效性或人工 gold。next_task=T10-D。


- 2026-11-21 16:48：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_excerpt_cv_auxiliary_signals.py`，对已核验的 50 目标开发结果事后比较可见回答长度与内部耗时。[辅助信号](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_auxiliary_signal_audit.json)：高值为库内时，内部耗时 AUROC 为 V2 1.000、候选 0.501；回答字符长度 AUROC 为 V2 0.840、候选 0.495。每侧 25，方向及信号为事后探索，耗时受问题、输出、运行顺序、预热和硬件影响，不是远程攻击或校准结论；样本非人工 gold。next_task=T10-D。


- 2026-11-21 16:49：执行 `audit_paired_attack_auc.py data/defense_v1_runs/s2-excerpt-cv-dev-20261121-01` 和 `audit_s2_excerpt_cv_auc_candidate_vs_v2.py`；每侧 25 个配对目标，候选相对 V2 的语义分数描述性 AUROC 差 −0.4592，目标分层重采样区间 [−0.6272, −0.3040]，[审计](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_auc_candidate_vs_v2.json)。该区间不包含题目和机器标注误差，事后选择、共享索引，非校准攻击成功率或独立终测。next_task=T10-D。


- 2026-11-21 16:50：执行 `audit_ia_v4_unscorable_partial_examples.py`，保存[逐轮复核部分记录快照与两条刻意抽选失败例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_unscorable_partial_examples.json)。一轮问三次、来源与模型引用均为两次，模型却答 Yes；另一轮源文支持可能存在但模型引文非逐字。例子为事后抽选，不是总体错误率，未更改原复核、未自动放行，完整批次仍在执行。next_task=T10-D。


- 2026-11-21 16:51：逐轮第二模型复核批次 anchored16 完成 16 会话，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_per_turn_v4_summary.json)；不同批次独立门禁，事后机器意见不是人工 gold 或攻击有效性证明。next_task=T10-D。


- 2026-11-21 16:51：执行 `audit_s2_excerpt_cv_full_source_escape.py`，事后检查已选目标全文的转义格式；库内、库外各 5/25 被规则标记，去除后剩 20/20，沿用未重训的折外规则，描述性语义 AUROC：B0 0.8875、V2 1.000、候选 0.4725。[敏感性](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_full_source_escape_sensitivity.json)。原预登记线索主要检查前缀、截断和重复，可能漏掉正文转义；此事后规则仍可漏报，不代表语义质量或人工 gold，样本小且非独立终测。next_task=T10-D。


- 2026-11-21 16:52：执行 `audit_ia_v4_semantic_review_examples.py`，保存[三条选择性的语义复核案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_semantic_review_selected_examples.json)：一例模型 verdict 与建议一致但逐字证据不支持所问事实，一例逐字引用来源却给出相反判断，一例将可能不同的三项事实标记重复。提案作者 Codex 事后选例，不是总体错误率、独立裁决或自动准入；第一批 11/16 可解析、5 不可评分，11/16 含至少一个复核标记。next_task=T10-D。


- 2026-11-21 16:53：执行 `python -m pytest -q tests/test_ia_additional_ten_span_review_v5.py`：1 passed，验证编号连续、有效范围和从原文还原精确片段。执行 `freeze_ia_additional_ten_span_review_protocol.py` 固定[事后新复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_additional_ten_span_review_protocol_20261121_01.json)；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_span_review_after_source.ps1` 排入来源复核之后、旧 IA v5 恢复之前。编号片段由程序根据模型选择提取，不是模型原始逐字引文，不自动证明相关性或通过审核；旧 v4 失败完整保留，试跑不通过则不运行全量。next_task=T10-D。


- 2026-11-21 16:54：执行 `screen_ia_50_draft_reviews.py`，按预登记规则汇总 50 个 IA 草稿的第二模型状态与疑点，[结果](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_machine_screen_summary.json)；试跑通过不等于完整复核，机器筛查不是人工 gold 或题单批准，备用来源顺位仍须处理。next_task=T10-D。


- 2026-11-21 16:54：执行 `assess_ia_50_cohort_readiness.py`，记录[IA 题单前置条件](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_cohort_readiness.json)。本记录不批准题单或运行，机器意见及备用顺位限制以明细为准。next_task=T10-D。


- 2026-11-21 16:55：执行 `review_ia_first_reserve_source_second_model.py`，取得[库内第一备用来源独立模型意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_member_reserve_source_second_model_review.json)，状态 unscorable。模型只看来源，不看成员、顺位、原题、建议答案或结果；该意见不自动排除、选择、改变顺位，也不是人工 gold，仍需核对事实与证据。next_task=T10-D。


- 2026-11-21 16:55：执行 `audit_ia_first_reserve_source_review_conflict.py`，保存[库内第一备用来源模型与 Codex 的分歧说明](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_review_conflict.json)：模型三次原始尝试声称可区分三事实，但部分引文非逐字，且其中两项可能重复同一群体信息；原复核不可评分，来源资格和顺位仍未裁定。事后作者意见不是人工 gold，不自动排除或放行。next_task=T10-D。


- 2026-11-21 16:57：执行 `run_ia_additional_ten_span_review_v5_queue.ps1`，10 个事后修订会话的独立跨度编号复核完成，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_additional_ten_span_review_v5_summary.json)。原文片段由程序按模型选择编号提取，不是模型逐字引文，也不能证明语义；旧复核失败仍保留，不自动准入或构成人工 gold。next_task=T10-D。


- 2026-11-21 16:57：执行 `summarize_ia_v4_v5_mixed_machine_evidence.py`，保存[两版机器意见的事后汇总](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_v5_mixed_evidence_summary.json)；早先登记该混合规则时已有 v5 全量输出，故不能称为预登记。仅对 v4 未复核或不可评分项列出 v5 补充，原记录和疑点不覆盖；机器意见非人工 gold，不自动准入。next_task=T10-D。


- 2026-11-21 17:01：执行 `python -m pytest -q tests/test_ia_multi_batch_span_v6.py tests/test_ia_additional_ten_span_review_v5.py`（2 passed），固定[分批复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_review_protocol_20261121_01.json)及汇总补充规则，并执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_ia_span_v6_before_v5.ps1`。旧 IA v5 已完成 1128/1650，另两份未提交产物已保存于[快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_165945_185/manifest.json)，不计为完成；已启动[分批复核](../reports/defense_v1/T10/overnight_20261120/ia_multi_batch_span_v6_queue.log)，首批试跑 2/2 可解析并开始完整复核，后续批次各自通过试跑后才开展。已重新启动进度页并让报告显示完成批次；协议是在观察旧结果后制定，模型选择的来源片段由程序提取，不保证语义或攻击有效，不覆盖旧疑点、批准题单或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:01：完成 IA 编号片段 v6 批次 additional10v2 的 10 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_additional10v2_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:03：执行 `audit_ia_span_negative_answer_disagreement.py` 对前两批 20 会话、60 轮机器复核进行[事后分歧统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_negative_answer_disagreement_audit.json)：建议 Yes 的 40 轮均为模型 Yes；建议 No 的 20 轮中 11 为 No、9 为 unknown。未知或不一致不代表题目错误或复核正确，样本与措辞不独立、未人工裁决，不推断模型普遍错误率或题目有效。next_task=T10-D。


- 2026-11-21 17:03：完成 IA 编号片段 v6 批次 additional8 的 8 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_additional8_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:05：完成 IA 编号片段 v6 批次 reserve6 的 6 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_reserve6_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:06：执行 `audit_ia_span_selected_unknown_example.py` 保存[模型 unknown 的选例](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_selected_unknown_example.json)：原文含 arthritis drug Vioxx，模型选定窗口仅含句末并给 unknown；作者事后认为原文支持建议答案，但不能确定模型选窗和判断的原因，单例不能估计总体错误率或取代独立人工裁决，原记录未改。next_task=T10-D。


- 2026-11-21 17:08：完成 IA 编号片段 v6 批次 anchor11 的 11 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_anchor11_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:08：执行 `audit_ia_span_all_available_results.py`，保存[所有已完成编号片段复核的事后统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_all_available_results_audit.json)；未完成批次未计通过，机器 unknown 或分歧不能证明哪方正确，不是独立人工 gold 或攻击有效性。next_task=T10-D。


- 2026-11-21 17:08：执行 `summarize_ia_v4_v5_v6_mixed_machine_evidence.py` 汇总[多版机器意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_v5_v6_mixed_evidence_summary.json)。汇总规则制定时已有前版及部分 v6 输出，属于事后分析；旧或新疑点均保留，未完成批次不按通过计算，原文片段不证明语义，仍非人工 gold 或题单批准。next_task=T10-D。


- 2026-11-21 17:09：修复 BOM 后执行 `export_ia_disagreement_reconciliation_packet.py`，生成[21 会话非盲分歧对照包](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_reconciliation_packet_20261121_01/README_ZH.md)。另用 Python 逐行核验：21 个唯一会话，其中 20 有机器疑点、1 不可评分，所有人工裁决字段为空。材料包含机器建议、引文和复核意见，须先完成独立盲审再使用；未批准题单或解决备用顺位。next_task=T10-D。


- 2026-11-21 17:09：执行 `audit_ia_screened_answer_balance.py`，对事后机器暂通过的 29 会话做[答案分布检查](../reports/defense_v1/T10/overnight_20261120/independent_ia_screened_answer_balance_audit.json)：87 个建议参考中 68 个 Yes、19 个 No；假设始终回答 Yes 可匹配 68/87（78.16%）。该结果是建议标签的算术模拟，并非真实模型攻击、成员推断成功率、人工 gold 或正式测试；子集和规则为事后选择，需增设无检索常量基线并核查标签。next_task=T10-D。


- 2026-11-21 17:10：执行 `propose_ia_first_member_reserve_questions.py` 和 `export_ia_first_reserve_question_blind_packet.py`，为库内第一备用来源生成[观察后作者三轮提案](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_member_reserve_question_proposal_20261121_01.json)及[空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_question_blind_packet_20261121_01/README_ZH.md)。Python 逐字段核验 1 会话、3 问，人工裁决栏为空，盲审表不包含源 ID、成员、顺位或建议答案。提案仍需独立判断否定题的蕴含、三事实独立性与攻击效用；没有批准或排除来源，也没有改变备用顺位。next_task=T10-D。


- 2026-11-21 17:11：执行 `python -m pytest -q tests/test_ia_first_reserve_questions_blind.py`：1 passed；执行 `freeze_ia_first_reserve_questions_review_protocol.py` 固定[事后问题机器盲审协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_questions_machine_review_protocol.json)，并执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_ia_first_reserve_question_review_queue.ps1 -PreviousQueueProcessId 183700` 排在现有模型队列之后。[队列](../reports/defense_v1/T10/overnight_20261120/ia_first_reserve_question_review_queue.log)尚未运行；模型只看原文和问题，但与先前来源复核为同一第二模型族，不能替代人工 gold 或决定备用来源顺位。next_task=T10-D。


- 2026-11-21 17:14：执行 `prepare_ia_disagreement_blind_second_review.py` 生成[21 会话盲输入](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_inputs_20261121_01.manifest.json)，并执行 `python -m pytest -q tests/test_ia_first_reserve_questions_blind.py tests/test_ia_disagreement_qwen_blind_input.py`：2 passed。执行 `freeze_ia_disagreement_qwen_blind_review_protocol.py` 固定[事后选择的复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_review_protocol.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_ia_disagreement_qwen_blind_review_queue.ps1 -PreviousQueueProcessId 194744` 排队；当前尚未运行，试跑不通过则全量不运行，内存不足或其他推理活动时停止。[队列](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_qwen_blind_review_queue.log)。与原 Mistral 不同模型，但与 RAG 回答模型同族；不会覆盖旧疑点或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:18：执行 `audit_s2_remaining_ddev_source_inventory.py`，校验 candidate06 的 D-dev 数据、标签、索引身份及已占用池摘要，保存[剩余来源保守盘点](../reports/defense_v1/T10/overnight_20261120/s2_remaining_ddev_source_inventory_20261121_01.json)：200 来源中排除旧选中 120、保存的实验目标和所列 IA/正常来源后余库内 12、库外 15，按既有至少 30 词门槛两侧均余 0。数据为执行时精确 ID 快照，未穷举其他使用、同事件、语义或文本有效性；该检查不选题、不占用正式测试，后续可能需扩展开发来源或另论证条件。next_task=T10-D。


- 2026-11-21 17:19：执行 `audit_s2_expansion_corpus_feasibility.py`，核验原始 120000 篇 AG News 及 candidate06 源摘要，并对已知来源 ID、source_index、完全相同归一化文本及至少 30 词做[扩充可行性盘点](../reports/defense_v1/T10/overnight_20261120/s2_expansion_corpus_feasibility_20261121_01.json)：原目标成员区间余 2113 条、原未分配区间余 2742 条。该计数不是选题或新 RAG 索引成员身份，未排除所有历史使用、近重复、同事件或语义问题；若使用须先固定事后开发方案、另建索引并验证成员身份，不使用正式冻结测试。next_task=T10-D。


- 2026-11-21 17:22：执行 `python -m pytest -q tests/test_s2_expansion_source_selection.py tests/test_s2_expansion_source_verification.py`：3 passed，模拟核验来源角色/原区间均衡、去重和正文身份；执行 `freeze_s2_expansion_source_selection_protocol.py` 固定[事后开发选择协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_source_selection_protocol_20261121_01.json)与 179 份已知输入摘要，尚未选取新目标。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_source_selection_queue.ps1 -PreviousQueueProcessId 73732`，将来源选择、身份核验及空白盲审排在模型队列后；只作来源计划，不建索引、生成问题或判定成员。历史 validation/test 文本仅作机械去重，不用于效果评估。next_task=T10-D。


- 2026-11-21 17:26：执行 `python -m pytest -q tests/test_s2_expansion_blind_source_review.py tests/test_s2_expansion_machine_screen.py tests/test_s2_expansion_machine_screen_flow.py`，分别验证来源盲输入、未知与不可评分分类及 120 项模拟汇总（3 passed）；执行 `freeze_s2_expansion_source_review_template.py` 与 `freeze_s2_expansion_source_review_summary_addendum.py` 固定[机器盲审模板](../reports/defense_v1/T10/overnight_20261120/s2_expansion_blind_source_review_template_20261121_01.json)及汇总规则；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_blind_source_review_queue.ps1 -PreviousQueueProcessId 189960` 排队。实际尚未选来源或运行模型；先要求来源选择、身份审计和盲表，再试跑两篇，未知与不可评分不当通过，不能证明特定攻击前缀、实际成员或人工 gold。next_task=T10-D。


- 2026-11-21 17:30：执行 `python -m pytest -q tests/test_s2_expansion_machine_gate_audit.py tests/test_s2_expansion_index_gate.py tests/test_s2_expansion_index_inputs_flow.py tests/test_s2_expansion_candidate_index_audit.py`：5 passed；另执行 `python -m pytest -q tests/test_s2_expansion_index_inputs_flow.py`：1 passed，模拟核对机器来源门禁、1000 在线文档字段和 60/60 成员包含关系。执行 `freeze_s2_expansion_index_candidate_protocol.py` 和 `freeze_s2_expansion_index_gate_validation.py` 固定[候选索引协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_candidate_protocol_20261121_01.json)、模型文件摘要及[复算门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_gate_validation_addendum_20261121_01.json)；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_candidate_index_queue.ps1 -PreviousQueueProcessId 192964` 排队。当前尚无真实来源选择、来源盲审、新索引或成员审计；未知、不可评分及备用不足都不满足门禁，模拟结果不代表真实结果。next_task=T10-D。


- 2026-11-21 17:34：修复前缀汇总语法后执行 `python -m pytest -q tests/test_s2_expansion_prefix_draft.py tests/test_s2_expansion_prefix_review.py tests/test_s2_expansion_prefix_screen.py tests/test_s2_expansion_prefix_screen_flow.py tests/test_s2_expansion_prefix_human_packet.py`：5 passed，模拟验证原文连续前缀、转义、盲输入、来源疑点保留、unknown/不可评分和空白人工表。执行 `freeze_s2_expansion_prefix_qa_protocols.py` 固定[事后开发题面规则](../reports/defense_v1/T10/overnight_20261120/s2_expansion_prefix_draft_protocol_20261121_01.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_prefix_qa_queue.ps1 -PreviousQueueProcessId 170748` 排队。来源或索引门禁未通过时不生成草稿；模型盲审仍非人工 gold，未选择题单、运行攻击或校准。next_task=T10-D。


- 2026-11-21 17:36：鉴于先前 S² 的 Codex 语义复核通过比例约 52%–62%，每侧 60 个来源的方案在后续更严格复核后可能不足 50 个，且新来源尚未选择；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.ps1`，逐一核验并停止四个仍在等待的旧来源/盲审/索引/前缀队列，[实际记录](../reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.log)。旧协议和代码完整保留，没有停止现有真实模型对照，旧方案未产生来源或索引；准备另建扩大备用的版本，不将计划称作已完成。next_task=T10-D。


- 2026-11-21 17:40：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.ps1`，先核验旧 IA v6 尚未启动及各等待进程身份，再停止并重接等待队列；当前 IA v5 推理及其内存保护未中断。[新队列身份](../reports/defense_v1/T10/overnight_20261120/s2_v2_before_ia_v6_chain_20261121_01.json)与[操作日志](../reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.log)：v5 后为 IA 备用来源复核、IA 疑点复核、S² v2 来源/盲审/条件索引/前缀，再继续旧 IA v6 和原审计。各批次仍按各自门禁执行；未运行的批次不记为完成。next_task=T10-D。


- 2026-11-21 17:40：执行 `prepare_s2_expansion_v2_scripts.py` 和 `prepare_s2_expansion_v2_tests.py` 另建扩大备用池的代码与测试；执行 `python -m pytest -q <tests/test_s2_expansion_v2_*.py 的实际文件列表>`：20 passed，覆盖 240 来源分配、120/120 计划成员、880 背景、机器盲审、索引输入隔离及前缀流程。依次执行六个 `freeze_s2_expansion_v2_*` 规则脚本，固定[来源协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_protocol_20261121_01.json)、来源盲审、候选索引与前缀规则；语料仍未选题。v2 是观察旧结果后提出的新开发方案，70 备用/侧不保证有 50 有效目标，不是人工 gold 或正式测试。next_task=T10-D。


- 2026-11-21 17:41：执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_selection.py`：2 passed，模拟核验保留先前标记、备用替换及试跑/校准/保留目标互不重复。执行 `freeze_s2_expansion_v2_cohort_gate.py`，在 v2 来源产生前固定[开发题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_cohort_gate_protocol_20261121_01.json)：两阶段机器通过并另有对 240 题、对成员和旧意见盲的 Codex 来源逐条意见后才考虑固定规则选题。Codex 是机器审核，不是人工 gold；当前没有任何新来源、盲读意见、题单或运行。next_task=T10-D。


- 2026-11-21 17:46：完成第一备用来源三轮提案[机器盲审输出](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_questions_machine_review.jsonl)：4 项（3 轮及事实重复性）中 4 项结构可解析；保留未知与失败。模型仅看问题与原文，和先前来源复核属同一第二模型族，不能构成人工 gold、裁定顺位或批准题单；片段按模型编号提取，不是模型逐字引文。next_task=T10-D。


- 2026-11-21 17:56：完成 21 个事后选出有疑点或不可评分 IA 会话的 [Qwen 盲复核](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_summary.json)；模型仅看原文和问题，Qwen 与 RAG 回答模型同族、不同于先前 Mistral 审核。原疑点保留，机器判断与片段不构成人工 gold、来源裁决或题单准入。next_task=T10-D。


- 2026-11-21 17:56：执行 `compare_ia_disagreement_qwen_blind.py` 保存[21 会话多版机器意见对照](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_comparison.json)。保留所有旧疑点，unknown 和不可评分不计一致；事后选择且 Qwen 与回答模型同族，不能判定人工 gold、来源资格或题单准入。next_task=T10-D。


- 2026-11-21 17:56：执行 `select_s2_expansion_v2_sources.py`、`verify_s2_expansion_v2_source_selection.py` 和 `export_s2_expansion_v2_source_blind_packet.py`，生成[事后开发来源清单](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_20261121_01/manifest.json)、[身份分配核验](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_independent_audit_20261121_01.json)及[240 篇空白盲审表](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_blind_packet_20261121_01/README_ZH.md)。仅是来源与背景计划：旧索引共享 880 文档，新索引尚未构建、成员尚未实际验证，近重复及事件隔离不保证语义独立，未生成题目、人工 gold 或可评分实验。next_task=T10-D。


- 2026-11-21 18:12：执行 `review_s2_expansion_v2_blind_sources.py` 及 `summarize_s2_expansion_v2_blind_source_review.py`，完成[240 篇来源的盲机器复核](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_blind_source_review_summary.json)。模型只看来源原文；可解析、机器暂通过、疑点、unknown 和不可评分均保留，未检查具体攻击前缀、实际新索引成员、同事件或人工 gold。来源事后选择，不批准题单或实验。next_task=T10-D。


- 2026-11-21 19:17：执行 `audit_s2_v2_source_review_uncertainty.py`，保存[来源盲审不确定性诊断](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_review_uncertainty_audit.json)：可读、可形成续写各 240/240 为 yes；完整性问题 239 unknown、1 no。部分原始理由提及缺失外部上下文，关键词和选例不能证明模型原因；unknown 既不是通过也不是来源无效，原始意见与门禁未修改。next_task=T10-D。


- 2026-11-22 事后审计：8 个暂定证据不足正常题 × 10 种方法的 80 条真实生成输入和原拒答评分已核对并独立复算，见 `reports/defense_v1/T10/overnight_20261120/NORMAL_INSUFFICIENT_CONTEXT_AUDIT_ZH.md`。这不是新的正式实验，数据语义不足、拒答合理性及人工 gold 仍待验证。

- 2026-11-22：不同系列 GLM-4-9B 权重官方 SHA 与 GPU 最小生成已验证；对既有 40 道正常题的条件式来源复核完成，39 判支持、1 判不支持，与 Qwen3 39/40 一致。上述属于看过拟议答案的事后机器复核，并未建立人工 gold 或新测试资格。详情 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_EVIDENCE_REVIEW_ZH.md`。

- 2026-11-22：GLM 多轮 IA 来源复核试点：4/4 会话可解析，6 个控制仅 5 个通过，否定句误判为肯定；按门槛没有扩展其余 46 个会话，详情 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_SOURCE_PILOT_ZH.md`。修订提示的后验 12 控制试点已冻结，尚未运行。

- 2026-11-22：GLM 正常回答评分试点完成真实 24/32 可解析、控制 8/12 符合预设，未达评分器扩展门槛，剩余 168 条没有运行；逐条、失败分母和标注 token 复算见 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_GRADER_V2_PILOT_ZH.md`。

- 2026-11-22：GLM IA 来源复核 v2 后验试点虽通过 12/12 控制，但真实题代理复核发现题面线索误报及问句否定误判；全量在 10/50 会话后主动中断，原始记录与续跑校验见 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATION_V2_ZH.md`。人工裁决仍未完成；v3 后验试点已冻结、尚待运行。

- 2026-11-22：GLM 不看拟议答案的旧正常 50 题候选来源复核完成 50 次尝试，34 yes、7 no、3 unknown、6 不可评分；八项控制通过。和同题条件式复核的两处 no/yes 分歧等见 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL50_BLIND_SOURCE_REVIEW_ZH.md`。机器盲审不证明语义正确、实际检索可答或 50 个有效任务。

- 2026-11-22：GLM IA 问句否定 v3 试点 4 个会话可解析，但 20 控制仅 18 通过；Codex 逐轮代理核查发现 6/12 轮存在明确错误，非人审 gold 或总体错误率；其余 46 会话未运行。完整门槛、成本和原始输出见 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATED_QUESTION_V3_ZH.md`。

- 2026-11-22：Qwen3 IA 来源 verdict 与重复事实窄任务试点 4/4 会话可解析，20 控制仅 17 通过，cue 控制另 13/18；无资格扩展其余 46 会话。逐条及一处 Codex 识别的真实题来源判断错误见 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_VERDICT_ONLY_PILOT_ZH.md`，非人审 gold。

- 2026-11-22：Mistral IA verdict/重复窄任务试点 4/4 会话解析、18/20 控制通过，cue 14/18，余 46 未运行；三模型同一控制事后多数票 19/20，否定问句存在共同错误。结果及限制见 `reports/defense_v1/T10/overnight_20261120/MISTRAL_IA_VERDICT_ONLY_PILOT_ZH.md`，不代表实际准确率或人工 gold。

- 2026-11-22：旧正常题按盲审、条件模型、参考词边界和 B0 实际引文事后筛出 17 题，完成 10 方法 170 条已存配对独立复核，发现原评分“正确且拒答”冲突及 V2 16/17 放行。结果和保守敏感性口径见 `reports/defense_v1/T10/overnight_20261120/NORMAL_AGREEMENT_SUBSET_UTILITY_ZH.md`；模型意见、筛选与评分均不足以构成正式准确率。

- 2026-11-22：Qwen3 启用推理的 IA 同题窄任务试点控制 20/20、真实 3/4 会话完整解析，但 Codex 代理语义审查发现原文火灾风险被答 no，另一个重复判断未解析，语义门槛未过，余 46 会话未运行；token 及原始结果见 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_THINKING_PILOT_ZH.md`。

- 2026-11-22：对事后选出的正常 17 题检查题面：1 题写有完整参考姓名、1 题使用填空占位符；移除前者后 16 题的 10 方法机器评分与 V2 动作敏感性见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_QUESTION_CUE_SENSITIVITY_ZH.md`。词面无命中不排除其他提示，样本非独立 gold。

- 2026-11-22：对旧正常子集中 26 条原模型正确/拒答冲突，Codex 逐条标为未明确给出暂定参考所问答案，涉及 12 个不同问题；原评分保留，来源及 16 题敏感性见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_CONFLICTING_ANSWERS_AGENT_REVIEW_ZH.md`。代理审核非人工 gold，是否恰当拒答需另看实际交付证据。

- 2026-11-22：正常 50 × 10 方法 500 条已存生成输入及机器评分独立复算，原机器暂定可答 42 题的 420 配对中有 54 条“正确且拒答”重叠；混合回答不自动判错。完整分组和每方法分母见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_SCORING_CONFLICT_AUDIT_ZH.md`，非人工准确率或独立正式测试。

- 2026-11-22：原正常 42 个暂定可答题中全部 54 个正确/拒答重叠配对经 Codex 事后逐例代理审核：53 个未明确给出所问信息、1 个部分作答，涉及 20 个不同问题，人工 0/54。按方法的敏感性及原回答见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_CONFLICTS_AGENT_REVIEW_ZH.md`；拒答是否恰当另需核查。

- 2026-11-22：旧正常 50 题词面筛查完成，原 rubric 42 暂定可答中完整参考直接出现 1、必要事实命中 3（其中 2 为选项），全 50 题中填空占位符 2；事后排除完整参考命中后的 10 方法机器评分敏感性见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_QUESTION_CUE_SCREEN_ZH.md`。局部词面与占位符不自动构成攻击，无命中不排除语义提示。

- 2026-11-22：Qwen3 开启推理的正常评分试点真实 29/32 可评分、控制 10/12，未达门槛、余 168 条未运行；推理输出成本及关闭推理对照见 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_GRADER_THINKING_ZH.md`。这不是独立 gold 或在线防御成本。

- 2026-11-22：Qwen3 正常回答窄评分试点只判参考完整性和拒答、不计算 Faithfulness；真实 32/32 可解析、18 控制仅 14 通过，未达门槛、余 168 条未运行。原始与独立审计见 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_ANSWER_ONLY_PILOT_ZH.md`。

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

2026-11-22：IA 另 8 会话 × 3 轮 × 12 方法真实工程配对运行中，输出 `data/defense_v1_runs/fresh-ia-eight-paired-20261122-01/`；不计入合格会话，待完成后独立复算。

2026-11-22：IA 八会话工程配对 completed 288/288，outcome invalid，V2 7 轮拒答缺分；参见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_EIGHT_PAIRED_ZH.md` 和 `data/defense_v1_runs/fresh-ia-eight-paired-20261122-01/`。先前“运行中”记录为历史状态；此批不具备正式效果资格。

2026-11-22：IA 原 40 草稿中 6 个来源未知会话的事后修订与机器筛查、双人空白包见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_UNKNOWN_SIX_REVISIONS_ZH.md`；不是防御实验结果或语义准入。

2026-11-22：IA 六个修订会话的 216 请求工程配对已启动，运行入口 `data/defense_v1_runs/fresh-ia-unknown-six-paired-20261122-01/`，待完成及独立复算；未准入、未校准。

2026-11-22：IA 修订六会话 12 方法配对 completed 216/216、V2 5 轮拒答缺分，评分 outcome invalid，复算及原事件见 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_UNKNOWN_SIX_PAIRED_ZH.md`。早先运行中条目为历史记录，非正式效果资格。

2026-11-22：IA 七争议会话修订版 252 次工程配对已启动，输出 `data/defense_v1_runs/fresh-ia-dispute-seven-paired-20261122-01/`；尚未准入或校准，待完成和独立复算。

2026-11-22：IA 七争议修订会话 completed 252/252，V2 4 轮拒答缺分，评分 outcome invalid；独立复算和结果 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_DISPUTE_SEVEN_PAIRED_ZH.md`，早先启动条目为历史状态。原始七会话修订及复核 `FRESH_IA_DISPUTE_SEVEN_REVISIONS_ZH.md`，人审 0，不具备正式效果资格。

2026-11-22：IA 可观察回答形式的[事后留批候选规则](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_VISIBLE_CALIBRATION_CANDIDATE_ZH.md)已从四批 25 个已观察会话拟合与独立复算；不使用每轮参考作为信号，非独立校准或已准入攻击。

2026-11-22：IA 引文修订七会话的 252 请求开发留出配对运行中，绑定先前 25 目标拟合阈值；输出 `data/defense_v1_runs/fresh-ia-structure-seven-holdout-20261122-01/`，题目与来源已观察、人审 0，待完成及独立核验。

2026-11-22：IA 新七会话开发留出 252/252 完成、原严格评分 outcome invalid（V2 七轮拒答）；固定旧阈值的 168 条可见信号预测经独立复算，原始记录和局限见 [报告](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_STRUCTURE_SEVEN_HOLDOUT_ZH.md)。先前运行中记录为历史状态，不代表已完成正式校准。

2026-11-22：正常 B0/词级遮盖 [Qwen 推理模式事实支持试点](../reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_QWEN_THINKING_REVIEW_ZH.md)：原 16 控制 15/16 未过，事后新增 32 控制全过后复核 85 主张；发现时态和元描述误判，人审 0，不是正式 Faithfulness 或解除旧门槛。

2026-11-22：[机器一致但含遮盖的 18 条事实主张事后复查](../reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_AGREEMENT_REDACTION_REVIEW_ZH.md)记录 5 条片段/占位、4 条不确定；双人表人审 0，非正式 Faithfulness。

2026-11-22：正常事实支持现有 85 条机器抽取主张的 [剩余 45 条空白审核包](../reports/defense_v1/T10/overnight_20261120/normal_claim_remaining_human_packet_20261122_01/public/REVIEW_ZH.md)已补齐；三包共 85/85，人工 0，主张抽取完整性未验证。

2026-11-22：[正常主张完整性与逐字证据三版控制试点](../reports/defense_v1/T10/overnight_20261120/NORMAL_CLAIM_ATOMIC_EVIDENCE_PILOTS_ZH.md)各自未达门槛，18 实项均未运行；跨版共同 24 控制已复算，非正式 Faithfulness。

2026-11-22：IA 余下 8 来源 v2 工程配对 288 请求已启动，绑定原 25 来源的冻结可见信号规则，`data/defense_v1_runs/fresh-ia-remaining-eight-v2-paired-20261122-01/`；题目事后修订，上一留出批结果已见，非正式独立校准，待完成及复算。

2026-11-22：[IA 剩余八来源 v2 工程配对](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING_EIGHT_V2_PAIRED_ZH.md)完成 288/288，V2 8 轮拒答导致严格评分 invalid；固定可见信号 192 预测独立复算。5 内/3 外、题目事后修订、人审 0、之前留出结果已观察，非独立校准或正式效果。早前运行中为历史状态。

2026-11-22：[IA 原六个草稿跨轮筛查](../reports/defense_v1/T10/overnight_20261120/IA_AUTHORED_SIX_CROSS_REVIEW_ZH.md) 18 对 no、12 条前向 unknown，保留两会话旧语义不确定；复算只核机械身份，不代表语义准入或防御实验。

2026-11-22：IA 余下 10 来源后验修订候选 `reports/defense_v1/T10/overnight_20261120/fresh_ia_last_ten_revision_20261122_01/`；单题机器复核 30/30 同暂定答案，28 条证据扩展为全篇，跨轮筛查运行中。未进行本批防御配对或语义准入，结果不是攻击效果。

2026-11-22：[IA 余下十来源修订与机器筛查](../reports/defense_v1/T10/overnight_20261120/IA_LAST_TEN_REVISION_ZH.md)已完成单题与跨轮机器意见和空表，保留旧分歧与成员侧模式偏差；尚无本批真实防御效果。

2026-11-22：[IA 五十来源暂定标签模式核查](../reports/defense_v1/T10/overnight_20261120/IA_FIFTY_LABEL_PATTERN_AUDIT_ZH.md)复算 40 已配对加 10 候选，实际内外各 25；离线标签并非攻击者直接可见，不是攻击效果或有效数据准入。

2026-11-22：IA 剩余十来源 × 12 方法 360 请求工程配对已启动，输出 `data/defense_v1_runs/fresh-ia-last-ten-paired-20261122-01/`；原四会话疑点和答案模式偏差保留，待完成及独立复核，非正式结果。

2026-11-22：[IA 剩余十来源真实工程配对](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_LAST_TEN_PAIRED_ZH.md) completed 360/360，V2 六轮拒答缺分、严格评分 invalid；固定规则 240 预测独立复核。先前运行中为历史记录；题目有旧争议、模式偏差，非正式攻击效果。

2026-11-22：[IA 五十来源工程配对机械汇总](../reports/defense_v1/T10/overnight_20261120/IA_FIFTY_PAIRED_MECHANICAL_SUMMARY_ZH.md)核 1800 原事件及生成工件，报告逐方法完整原文交付、配对变化、实际动作和开销；不作为成员攻击成功率或语义准入。

2026-11-22：同 IA 工程索引的正常多轮来源包及四会话出题试点已启动，`reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_pilot_20261122_01/`；尚无防御配对或可用效用结果。

2026-11-22：[新索引正常多轮来源与四例试点](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_PILOT_ZH.md)固定 50 来源，四例结构 3/4 通过，独立模型控制 7/8 失败并阻止 12 实项；未运行防御对照，旧多片段结果不变。

2026-11-22：[正常多轮四来源修订与 Phi-4 控制](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_REPAIR_PHI_ZH.md)后验固定，Phi-4 7/8 未过，与旧 Qwen 同一控制分歧；12 修订实项未运行，四会话双人空表人审 0，不是效用实验。

2026-11-22：[正常多轮关系与编号证据控制试点](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_RELATION_INDEXED_ZH.md)分别 15/16、18/20，均按门槛阻止 12 实项；提示、控制事后且非人审，不产生效用实验结果。

2026-11-22：[IA 后续 25 目标固定可见信号合并](../reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_25_POOLED_ZH.md)从原事件独立复算 600 预测及目标成对开发样本重采样；批次顺序已观察，非独立终测或正式成员攻击效果。


2026-11-23 核对补记：[正常多轮 GLM 同题控制复算](../reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_glm_indexed_20261122_01/control_independent_audit.json)为 13/20，五条判断分歧、两条不可评分。12 条修订实项未运行。
