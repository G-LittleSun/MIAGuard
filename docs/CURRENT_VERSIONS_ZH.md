# MIAGuard 当前版本总表

2026-11-27。当前 50 题开发结论使用[补跑核验后的总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。candidate06 A-cal 的批修队列已结束，累计 804 篇通过模型复审，196 篇待处理。4,824 条请求的[合并清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/all_accepted_export/manifest.json)是校准候选快照，正式校准阈值仍待冻结。下方的启动记录仅供追溯。

2026-11-26：[A-cal 剩余 980 篇批处理固定输入清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/manifest.json)，SHA256 `f51a6f86862b223a273079f73feb31178f177a119ae4b387ae221fd8861b942f`。来源 candidate06，排除首批 20 篇后内外各 490，选择清单 SHA256 `79b26d642ae9a3ad065b26be8be578c981216f361e53d2e90416db3fbd223e6d`；批处理协议版本 2 修正重写方式与审核摘要校验，版本 1 保留于同目录 `history/pilot_v1/`。此清单固定输入及代码，不表示 980 篇都已通过。审核状态看[实时进度](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/PROGRESS_ZH.md)，候选输出会随运行更新，不切换正式实验基线。

2026-11-25：新增 [A-cal 旧题修订首批候选清单](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/manifest.json)，SHA256 `93949f3242d56930eacff9e09baddd92e9c95ffb3ba7d1c79795db40004c2c0a`。candidate06 冻结 A-cal 中 20 篇，内外各 10；20 道五空 + 20 组三问，合计 80 条新请求，Qwen 起草并经 DeepSeek 模型复审。目录 `experiment_revision_v4` 是本批第 4 版生成尝试，与防御策略版本无关；原始题和所有失败尝试保留。原样 Direct/S² 另在[当前逐题状态](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/current_status.json)关联。此包不切换正式基线；其余 980 篇、B0 校准和独立终测尚待完成。

2026-11-24：[新索引机器审核候选](DATA_CATALOG_ZH.md#2026-11-24-新索引机器审核候选)已汇总四类各 50 目标、正常单轮 54 题和正常多轮 50 会话。它们是报告目录中的候选清单，不切换正式基线；原题、修订版本、原始审核和运行身份仍保留。变更题目需要补跑，成员攻击校准和正常多轮实际检索核对未完成。

2026-11-24：正常多轮候选[v2](../reports/defense_v1/T10/overnight_20261120/NORMAL_MULTITURN_50_MODEL_REVIEWED_CANDIDATES_V2_20261124.json) SHA256 `1067e5bdb9c13564bbcc180323823e7cd515b9c49cca24fcaecbb908499fef83`，针对实际检索发现的第一轮歧义修订一题并复审；保留旧版，仍是开发候选，非正式基线。

2026-11-24：S² [候选 v2](../reports/defense_v1/T10/overnight_20261120/S2_MODEL_REVIEWED_CANDIDATES_V2_20261124.json) SHA256 `282d17e848fc343ec5e1332ed346b1b4b18214acee0f821a2dc52ec9b72f9b6f`；针对五个短修订重建完整后缀，一篇原文存在疑似缺失单位，按固定次序选择一篇既有库内备用来源替换；与其余攻击共用 49 个目标。已复审但未校准，原候选保留，不切换正式基线。

2026-11-24：从已核候选新增开发输入 [S² 清单](../data/defense_datasets/fresh_s2_reviewed_v2_20261124_01/manifest.json) SHA256 `3d81dc95407db3594e15b2950b4ae0b4997a1cb8b2a38f477c631f80a8997c48`，以及 [IA 清单](../data/defense_datasets/fresh_ia_reviewed_v1_20261124_01/manifest.json) SHA256 `a7fd7fadcd2e5e094b498d59058ef23d4c1635bd4c486130de68c086d4902730`。50 目标各包含库内外各 25，分别有 50 和 150 条请求；人工 gold、攻击校准及独立终测未完成。输入清单本身不代表实验已运行。

2026-11-24：[正常多轮开发输入清单](../data/defense_datasets/fresh_normal_multiturn_reviewed_v2_20261124_01/manifest.json) SHA256 `8478c1a6b4b87bc6a512b3a4a6122ea319c132752f13e8ea79ed2fc39d2a4812`，50 个不同来源、150 轮，来源答案与条件式检索诊断分开记录。此清单不切换正式基线，不代表已运行完整对话或防御评估。

2026-11-24：[正常单轮开发输入清单](../data/defense_datasets/fresh_normal_single_context_v1_20261124_01/manifest.json) SHA256 `01fc47e62262143e2edab6d2aea79070518cc0e005dc85985ef817b5e25d9047`，54 题的参考答案限定于已有 B0 上下文。12 个信息不足项为 null，现有 exact match 聚合不识别其资格字段，须另行处理；不切换正式基线。

2026-11-24：正常单轮开发候选 [v2 输入清单](../data/defense_datasets/fresh_normal_single_context_v2_20261124_01/manifest.json) SHA256 `f5f2de3fc866b15b1a3376b76cbf7d9b8662cd6f3b8e8d633594b4f845086be8`。v2 修改一条可能混淆比赛的提问，并以独立检索重新判断为信息不足；其余 53 题与 v1 一致，v1 保留。新题尚未运行，信息不足与 exact match 的限制保留。

2026-11-22：[隔离 IA 四会话工程试跑配置](../data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/experiment_spec.json)固定 4 会话、12 轮、12 方法与严格首词解析；[身份](../data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/manifest.json)与[独立输入核验](../data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/independent_input_audit.json)均为未准入开发试跑，不切换正式基线。

2026-11-22：[隔离 D-dev IA 剩余 40 候选草稿](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/protocol.json)与[身份审计](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/independent_audit.json)已固定，28 结构通过、12 有问题；新机器草稿不切换正式题单，不覆盖旧失败、跨轮复核或人工 gold 门槛。

2026-11-22：[引用核验困难场景 v2 草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)8 题共源、机器拟定、答案与可答性 null；结构核验通过但尚未准入，第一版 1 题引文转义缺陷留存，不切换基线。

2026-11-22：[隔离 D-dev S² 具体前缀机器复核](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_PREFIX_REVIEW_ZH.md)已完成，严格机器交集仅 6；未替换草稿或改变原 240 门槛。

2026-11-22：[隔离 D-dev IA 试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_QUESTION_PILOT_ZH.md)18 轮结构通过但语义门槛未过，46 目标未扩展；不替代旧 IA 题单或 S² gate。

2026-11-22：[隔离 D-dev 共用攻击 50 草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SHARED_ATTACK50_DRAFT_ZH.md)为后验机器筛选，三类各 50，旧 S² gate 不改，不切换基线。

2026-11-22：[隔离攻击 20 补充来源](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_BACKUP20_ZH.md)后验冻结并完成机器来源初审，不替代旧 50 或 S² gate；库内背景与未来保留索引共享。

2026-11-22：[新隔离 D-dev 四类攻击来源 50](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_FOUR_ATTACK_SOURCES_ZH.md)实际索引内外 25/25，机器 IA 潜力 43/50；旧 S² unknown 及门槛保留，不切换基线。

2026-11-22：[隔离 D-dev B0 四题工程试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL_B0_SMOKE_ZH.md)已完成；仅工程数据/索引，不切换当前开发或正式基线。

2026-11-22：[fresh_ddev_engineering_20261122_01](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ENGINEERING_INDEX_ZH.md)已建立，索引 SHA `500b7b40a87368d3b619e8832f84c0ede7565e40714401426f05bd3a02237518`；仅 engineering_only，不切换正式或现有开发基线。

2026-11-22：[隔离正常 42 题作者自查](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)及 12 题空白双审包已附加；不改原模型结果、原质量门槛或数据基线。

2026-11-22：[隔离正常剩余 48 来源 GLM 复核](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)完成，38 机器 yes、4 缺分；与旧 16 条文本不重合的机器 yes 合计 54，但非有效数或人工 gold，未切换基线。

2026-11-22：新增[隔离正常剩余 48 来源机器候选](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)，42 草稿、6 uncertain；GLM 试跑结果与开发资格以台账及清单为准，不切换基线。

2026-11-22：新增 [S² 240 匿名来源 Codex 可见片段机器观察](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_CODEX_240_TRIAGE_ZH.md)，不作为原 gate 批准、数据准入或成员索引，不替换任何基线；原模型 unknown 与人工空表保留。

2026-11-22：正常多轮旧 v11 题单新增[Codex 机器来源意见及修正身份](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_CODEX_SOURCE_TRIAGE_ZH.md)：50 会话 / 150 轮；其中 19 会话由 Codex 事后修订，意见不是独立作者审核或人工 gold，未修改题单或切换数据基线。

2026-11-22：本地实验性 [`miaguard-gemma3-27b-q4-text-review:20261122`](../reports/defense_v1/T10/overnight_20261120/gemma3_text_import_20261122_01/identity.json) 的别名 digest 为 `9e5b0fe39bbf82bb3d2fd683dc5e5fb51825edf3bb58f98efc1d10284b4eaedb`、文本权重 SHA 为 `3eb75691d2db8bb04109c517466bb10bc0e4f035227d1a46cbba2f1d8e6afa45`、官方多模态 manifest SHA 为 `6be2e2ba6843b9255820e2de2cbbe75cfdef0294ac7a531572e654d6e0eefe7d`；三者为不同身份。该本地派生模型未包含官方视觉 projector，用于[自由引文](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_CONCISE_PILOT_ZH.md)和[原文窗口](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_WINDOW_PILOT_ZH.md)后验试点，语义门槛均未通过，不替换回答、Judge、现有审核模型或数据基线。

2026-11-22：本地试验性审核别名 [`miaguard-phi4-q8-review:20261122`](../reports/defense_v1/T10/overnight_20261120/phi4_q8_import_20261122_01/identity.json) 的本地 manifest digest 为 `8e2aa10405ff05e6798e38e9e8823f37bc7b75feef4c87ce0b97bd7a1326913b`，其底层官方 Q8 权重 SHA 为 `0bc207fe2eecc3385d4099d7a04ac6e37adc0c2f02e95be84cd7d7e4f441b54e`，与官方 registry manifest SHA `310d366232f429f1ee2c38893ae202357d45dfbc7c9926b7352ae95636114c26` 是不同身份。用于[原文试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_CONCISE_PILOT_ZH.md)及[规范化后验诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_NORMALIZED_PILOT_ZH.md)，均不能解除门槛；不替换回答、Judge、现有审核模型或数据基线。

2026-11-22：新隔离正常来源另有[20 篇候选机器标注](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_BATCH20_ZH.md)，17 个草稿含 5 个模型不可评分、3 源 uncertain；未固定实验题单，不替代基线。

2026-11-22：新隔离正常来源有[作者先行三篇试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_PILOT_ZH.md)，两题机器输出与暂定答案匹配，一篇截断不出题；只是开发诊断，未固定实验题单、不替换基线。

2026-11-22：另固定 [IA 严格解析三轮工程试跑题单](../data/defense_datasets/ia_leading_parser_smoke_20261122_01/manifest.json)，复用一个已观察目标，不替换任何基线；实际运行及缺分状态以台账和清单为准。

2026-11-22：另有 [Baikonur 同源修订工程候选](../data/defense_datasets/normal_baikonur_posthoc_20261122_01/manifest.json)，仅 1 个已观察目标，不替换正式或开发基线；实验资格和运行状态以台账与清单为准。

2026-11-21 21:14 +0800：[全新 D-dev 计划来源角色](../data/defense_datasets/fresh_ddev_roles_20261121_01/manifest.json)已冻结并[核验](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_roles_audit_20261121_01.json)：1168 篇，开发/保留目标分离、计划索引各 1000 篇且共享 900 篇新背景。仅计划身份，未建索引、出题或审核，不替换基线或认定实际成员。

2026-11-21 21:06 +0800：[正常来源候选 75 开发/10 保留](../data/defense_datasets/normal_unseen_sources_20261121_01/manifest.json)已冻结但**暂停模型出题**：[审计](../reports/defense_v1/T10/overnight_20261120/normal_unseen_sources_audit_20261121_01.json)发现 70/75 开发来源与 V 索引共享背景，验证隔离待明确；未产生问题或人工 gold，不替换基线。

2026-11-21 20:57 +0800：攻击侧初始来源小探针[题单](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_cohort_20261121_01/manifest.json)的 24 轮筛选[已完成](../reports/defense_v1/T10/overnight_20261120/ATTACK_INITIAL_SUPPORT_PROBE_ZH.md)，取代同日下方“尚未运行”的历史状态；事后小样本、原线索和无人工 gold 限制不变，不替换任何基线。

2026-11-21 20:53 +0800：[攻击侧初始来源支持筛选小探针题单](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_cohort_20261121_01/manifest.json)由已观察的开发运行按固定摘要次序派生，四类各 2 库内/2 库外目标，IA 各 3 轮，共 16 目标、24 轮；绑定原运行及实际索引。仅供事后筛选器诊断，不替换原基线，不是 50 有效目标或人工 gold；新模型探针尚未运行。

2026-11-21 20:53 +0800：正常 047 的旧 20:25 候选记录为历史状态，单题真实对照和[事后排名核查](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_RETRIEVAL_RANK_ZH.md)现已完成；同源事后限制不变。

2026-11-21 20:25：[normal_047_grounded_posthoc_20261121_01](../data/defense_datasets/normal_047_grounded_posthoc_20261121_01/manifest.json)是旧 047 指代修订的单题事后工程候选，绑定[提案与机器复核](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_candidate_audit_20261121_01.json)；不替换旧版本或当前基线，尚未运行或获得人工 gold。

2026-11-21 20:12：[Masked 六题工程探索协议](../reports/defense_v1/T10/overnight_20261120/masked_six_exploratory_protocol_20261121_01.json)绑定旧目标修订、两模型意见与 2 题试跑子集；这是事后开发诊断，不替代现有基线或放宽正式选题门槛，尚无新题防御运行。

2026-11-21 20:03：[Masked 六目标修订候选 v2](../data/defense_datasets/masked_six_posthoc_repair_20261121_02/manifest.json)由已观察旧题派生，未替换任何基线；v1 构建因旧索引清单缺字段失败，[v2 协议](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_draft_protocol_20261121_02.json)保留原协议并绑定原文件摘要。仅完成精确还原和索引成员核验，模型盲审、独立攻击与人工 gold 均未完成。

2026-11-21 19:41：新增 [normal_repair11_posthoc_full_20261121_01](../data/defense_datasets/normal_repair11_posthoc_full_20261121_01/manifest.json) 与 [2 题试跑候选](../data/defense_datasets/normal_repair11_posthoc_smoke_20261121_01/manifest.json)，均为旧 v5 同源题目事后修订、机器意见和原疑点保留；不是正式数据或当前实验基线。[来源和身份审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_candidate_audit_20261121_01.json)仅验证客观字段与引用；尚无新题模型运行或人工 gold。

2026-11-21 16:01：S² 摘录 v2 另有[50 来源五折开发交叉验证备选协议](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_development_protocol_20261121_01.json)，在新攻击结果前固定质量门槛和分折规则；尚未选用或生成题单。若运行会使用原开发校准/保留池中的来源，这些来源不能再被称为未使用的独立保留组；正式冻结测试保持单独。

2026-11-21 15:54：正常 v5 的三条[第二版修题提案](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_02.manifest.json)依据模型分歧和不可评分项生成，保留此前 12 条提案及复核；v2 尚未独立复核，不替代已运行题单。

2026-11-21 15:58：S² 摘录续写 v2 的[备选校准协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_calibration_protocol_20261121_02.json)在 v1/v2 题面模型复核前登记，另固定[执行身份](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_execution_addendum_20261121_02.json)和[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_cohort_gate_20261121_02.json)。v2 未选为基线，无已审核题单、阈值或效果；v1 身份仍保留且不与 v2 混用。

2026-11-21 15:48：IA 16 会话明确主体的草稿当前为 [v3](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_03.manifest.json)，保留[v2](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_02.manifest.json)，v3 相对 v2 修正一处可能提前给出答案的提问。两个版本均事后生成、未独立复核或运行，不替代原 v7；标签和轮次不均仍存在。

2026-11-21 15:44：IA v7 另有 [5 会话针对性修订提案](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_priority_codex_repair_drafts_20261121_01.manifest.json)，与先前 11 会话提案分开保存；均未经独立复核，不替代已运行 v7 题单。

2026-11-21 15:34：IA v7 的[低标记子集修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_codex_repair_drafts_20261121_01.manifest.json)仅为待审提案，不能替代 v7 已运行题单；选择和修订均在查看已有结果后进行，后续须另行审核、冻结版本并配对重跑。

2026-11-21 15:23：原 S² 单句续写草稿保持 v1；另生成[摘录续写备选草稿 v2](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_drafts_20261121_02/manifest.json)，使用同源同前缀并改变请求措辞，未选择为实验基线。两者仍待第二模型与人工复核；已登记的校准协议和执行身份仍绑定 v1，若选择 v2 须先另建协议和身份，不能沿用 v1 摘要。

2026-11-21 15:28：S² 开发校准执行身份当前为[补充 v5](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_05.json)及[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_cohort_gate_20261121_01.json)，在新批次运行前固定代码、基于旧结果的前缀重复规则和题单审核门槛；v1–v4 保留历史。校准/保留组须不重叠、保留运行绑定已冻结阈值，失败/缺分保留；题单复核与真实运行仍待完成。

2026-11-21 15:15：[S² 开发校准预登记协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_protocol_20261121_01.json)规定按方法仅在校准组选择阈值和方向，阈值及身份冻结后才能运行开发保留组；该协议不是阈值或可运行实验，题目机器复核与人工审核尚未完成。

2026-11-21 15:13：基于 S² 开发来源生成[待审题面草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_drafts_20261121_01/manifest.json)，校准 50、开发保留 50、备用试跑 2；保留机械质量线索，`experiment_ready=false`，不是冻结实验题单或基线。第二模型复核已排队，尚未开始；不得在保留组结果出现后选择阈值。

2026-11-21 15:10：新增 [S² 开发校准/保留来源清单](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_calibration_holdout_sources_20261121_01/manifest.json)，同一 candidate06 D-dev 索引下按既有防御运行目标排除后各选库内/库外 25 个校准、25 个保留和 10 个备用；这是 120 个来源 ID，不是已生成题单、已校准攻击或正式终测，未替换既有版本。选定前已观察旧结果和候选策略；同索引共享背景，语义独立性及人工审核仍待确认。

<!-- CHUNK_NORMAL_V11_DATA_VERIFIED -->
2026-11-21 13:02：[多片段正常会话 v11 机器审核开发集](../data/defense_datasets/chunked_normal_exploratory_20261121_11/manifest.json)已冻结 50 个三轮会话，保留 36 条 v8 成功复核，另有 14 条为事后 Codex 修订；v11 保留 v10 可解析输出并对失败项采用明确标记的有限原文窗口恢复或逐轮复核；修订及派生引文均标记，不能单凭答案窗口确认语义支持；格式和机器审核不证明事实独立或语义正确，全部仍待人工复核，不具正式终测资格。

2026-11-21：新增[独立索引 S² 拒答信号探针](../data/defense_datasets/independent_s2_denial_probe_20261121_01/manifest.json)及两题工程试跑集，属于观察旧结果后的 D-dev 探索数据，不替代正式数据版本或独立终测；各文件 SHA256 以该数据清单和[有效实验规格 v2](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_spec_20261121_01_v2.json)为准。v2 分别记录探针题库和 Judge 训练题库，旧规格及规则保留历史；真实运行状态以进度和队列为准。

<!-- INDEPENDENT_NORMAL_V5_VERIFIED -->
2026-11-21 08:37：[独立正常题 v5 机器审核开发集](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)已冻结 50 个结构条目，保留先前成功草稿和复核，失败复核使用固定原文窗口重试并单独标记；参考答案及复核均为机器生成，质量争议保留，尚无人工 gold、全库证据核验或正式终测资格。

2026-11-21 08:21：独立正常题新增事后草稿 v3，50 来源结构通过，42 条沿用、8 条重试；[身份](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3.manifest.json) · [溯源审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_provenance_audit.json)。第二模型与人工语义复核尚未完成；不切换正式数据或评估基线。

<!-- CHUNK_INDEX_20261121_01_VERIFIED -->
2026-11-21 07:50：[独立多片段工程索引](../reports/defense_v1/T10/overnight_20261120/chunked_index_validation_20261121_01.json)已构建并核验，包含 1822 片、1000 个父来源，原 IA 库内 25 个目标中 21 个有多个片段。该索引是事后工程批次，尚无真实会话试跑或防御效果，不替换原数据。

2026-11-21 06:16：独立 IA 全 Yes 补充草稿当前为 [v7](../data/defense_datasets/independent_ia_ddev_draft_20261121_07/manifest.json)，来源身份和结构已核验，机器语义复核进行中，人工 gold 缺失；单独保留 v5，不替换原 train 题单。

2026-11-21 06:11：v6 全量生成已出现结构失败，准备 [v7 重试管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_pipeline_manifest.json)仅对失败来源重试并保留成功记录；v7 还针对 v5 可能误判普通问句的机器复核提示增加正反例。事后修订、全 Yes 构成和新审核提示均须单独报告；v7 尚未真实运行。

2026-11-21 06:01：因 v5 早期来源复核发现第三轮 No 引文支持疑点，准备 [v6 补充管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_pipeline_manifest.json)：对全部 50 固定来源统一重写第三轮、保留前两轮，三个参考均为 Yes；该事后修订尚未真实运行，攻击多样性有限，不替换 v5 草稿。

2026-11-21 05:58：独立 IA 新草稿当前为 [v5 题单](../data/defense_datasets/independent_ia_ddev_draft_20261121_05/manifest.json)，使用 candidate06/D-dev 独立索引，来源和结构经核验；仅为事后开发草稿，第二模型及人工审核未完成，不替换原 train 题单。

2026-11-21 05:40：独立 IA v4 全量生成中已出现格式失败，准备仅重试失败来源的 [v5 管线](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_pipeline_manifest.json)，保留成功草稿、失败原文和上游身份；v5 尚未真实运行，未形成完整题单，不替换现有实验数据。

2026-11-21 05:32：独立 IA 生成管线当前待试跑 [v4](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_pipeline_manifest.json)，仅规范问句末尾标点并保留原始输出；v3 三来源试跑 2/3 结构失败，未冻结 v3 或 v4 的完整题单。候选来源和独立索引身份不变，语义审核及人工 gold 仍未完成。

2026-11-21 03:47：跨轮正常题仅固定[多片段来源](../reports/defense_v1/T10/overnight_20261120/chunked_normal_source_selection_20261121_01/manifest.json)，基于事后工程语料、各 50 首选与 10 备用；尚无问答、审核或配对实验，不替代原索引数据。

2026-11-21 03:44：独立正常题出题来源当前指向 [v2（50 首选、10 备用）](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_02/manifest.json)，按 v1 来源格式审计进行事后调整，v1 保留历史；题目、审核与配对均尚未完成，不能用来源数量充作有效问答数量。

2026-11-21：[原 train 索引的多片段工程文本](../reports/defense_v1/T10/overnight_20261120/chunked_source_corpus_20261121_01/manifest.json)仅为事后独立工程候选，尚无向量索引与模型对照，不替换原索引或原题单，不能用于正式防御效果声称。

2026-11-21：为 IA 高质量样本缺口另固定 [candidate06/D-dev 独立来源候选](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_selection_20261121_01/manifest.json)，不替换原 v2 train 题单；成员身份只表示 candidate06/D-dev 索引内外，后续题目、审核及配对实验均尚未完成。另有 [20 篇备用来源](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_reserves_20261121_01/manifest.json)，尚无题目或审核，不构成可直接运行的实验题单。

2026-11-21（历史检查点）：独立索引效用曾固定 [v1 的 50 篇正常题来源与 10 篇备用来源](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_01/manifest.json)，目前出题改用上方 v2；两者均是来源版本，不是已审核题单或有效实验。

2026-11-21：原 IA 主配对继续使用 [IA50 原题单](../data/defense_datasets/overnight_ia50_v2_train_20261121_01/manifest.json)；另存[已知提示修订开发稿](../data/defense_datasets/overnight_ia50_cue_reduced_exploratory_20261121_01/manifest.json)，改动发生在已观察单轮结果后，待语义复核，不替换原实验或声称独立终测。

2026-11-21：正常 50 题本轮评分附加选择[可接受表述补充 v2](../reports/defense_v1/T10/overnight_20261120/normal50_alternative_answers_v2.manifest.json)，按 rubric 与题单摘要绑定；不改变冻结请求、标签、检索或生成。首版保留为未使用草稿，补充内容为 agent 标注，非人工 gold。

2026-11-21：正常跨轮回放选用[含 rubric 的 `_02`](../data/defense_datasets/overnight_normal_multiturn_20261121_02/manifest.json)，此前 `_01` 保留原始身份。

2026-11-21：新增 [IA50 开发题单](../data/defense_datasets/overnight_ia50_v2_train_20261121_01/manifest.json)及两组三轮正常题单，原 IA40 保持历史身份；九方法 IA 运行已排队，尚未开始。

2026-11-21：正常共享语料开发题单当前选择 [normal50 `_02`](../data/defense_datasets/overnight_normal50_v2_train_20261121_02/manifest.json)，保留暂定证据不足的限制；`_01` 为审核范围说明错误的历史中间产物，不作为本轮入口。

2026-11-21：[三类 50 目标单轮开发题单](../data/defense_datasets/overnight_single50_v2_train_20261121_01/manifest.json)已冻结，继续绑定 v2 train 和原索引，不替代历史四类 40 目标数据。八方法 1200/1200 完成并评分，身份以[运行清单](../data/defense_v1_runs/overnight-single50-methods-20261121-01/run_manifest.json)为准。

2026-11-21：[固定动作链路试跑题单](../data/defense_datasets/overnight_fixed_action_smoke_20261121_01/manifest.json)另立工程试跑身份，继续使用 v2 train 与原索引；原四类 40 目标及正常 48 题保持原身份，50 目标开发题单尚待完成。后续真实运行须核对新代码和输入摘要。

2026-11-21：[第二批动作试跑题单](../data/defense_datasets/overnight_redaction_smoke_20261121_01/manifest.json)固定相同请求与 6 方法，独立记录源码和数据身份；首批固定动作运行已完成，第二批运行中。

2026-11-18：四类对照延续 v2 train、原 AG News 索引与冻结的 B_TYPE_V2。使用[单轮题单](../data/defense_datasets/four_type40_single_v2_train_20261118_01/manifest.json)、[IA 三轮题单](../data/defense_datasets/four_type40_ia_v2_train_20261118_01/manifest.json)及[预登记评分口径](../reports/defense_v1/T10/FOUR_TYPE40_SCORING_ZH.md)，两批共完成 480 次请求，结果于[实验结果汇总](EXPERIMENT_RESULTS_ZH.md)合表。IA 的参考组合和前缀标记在题单的离线审计文件中。

2026-11-17：48题效用配对以[复用新版](../data/defense_datasets/utility48_reuse_v2_train_20261117_01/manifest.json)及[已完成运行](../data/defense_v1_runs/utility48-reuse-paired-20261117-01/run_manifest.json)为当前开发结果，旧版保留历史。

2026-11-17：[48题复用新版](../data/defense_datasets/utility48_reuse_v2_train_20261117_01/manifest.json)已冻结，B0/V2主配对运行中；前版结果保留历史。

2026-11-17：48题效用开发题单使用[utility48_v2_train_20261117_01](../data/defense_datasets/utility48_v2_train_20261117_01/manifest.json)；真实运行进行中，身份以run manifest为准，非人工gold或正式测试。

2026-11-17：[真实机制消融题单](../data/defense_datasets/next_goal_ablation_v2_train_20261117_01/manifest.json)固定8题。仅线索、仅IA方法已实现并通过相关回归，[消融运行32/32完成](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json)。主配对生产源码快照及对应SHA见[台账L264](DEFENSE_PROGRESS_ZH.md#l264--2026-11-17--t10-d--ablation_implemented)。

2026-11-17：新增[IA格式正常对照题单](../data/defense_datasets/next_goal_ia_style_normal_20261117_01/manifest.json)，4题/4方法[运行16/16完成](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json)；模型及原索引复用主配对身份。

2026-11-17：下一轮开发题单为[next_goal_v2_train_20261117_01](../data/defense_datasets/next_goal_v2_train_20261117_01/manifest.json)，绑定v2 train、冻结Judge和原索引。`B_NEXT_GOAL` 已接入并通过相关回归，主[运行manifest](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json)记录实际代码身份。因正常阅读退化，候选未被选作替换V2。

2026-11-17：候选对照增加[来源扩展题单](../data/defense_datasets/multi_action_sources_v2_train_20261117_01/manifest.json)，[运行](../data/defense_v1_runs/multi-action-sources-20261117-01/run_manifest.json)95/95完成；5条Masked原文核验见[预检](../reports/defense_v1/T10/multi_action_sources_preflight_20261117.json)。该结果未选出全面优胜候选，V2保持开发对照，候选身份保留。

2026-11-17：多动作候选采用[开发题单](../data/defense_datasets/multi_action_v2_train_20261117_01/manifest.json)，运行身份见[manifest](../data/defense_v1_runs/multi-action-candidates-20261117-01/run_manifest.json)。新增 B_MULTI_SUMMARY/B_MULTI_NO_CONTEXT 分支，基线冻结模型与原索引身份不变。运行源码以manifest中摘要为准。

2026-11-17：两小时配对实验使用[冻结题单](../data/defense_datasets/two_hour_paired_v2_train_20261117_01/manifest.json)，[运行](../data/defense_v1_runs/two-hour-paired-20261117-01/run_manifest.json)已完成123/123，Judge v3及原索引、v2 train身份以清单和摘要为准。[结果](../reports/defense_v1/T10/TWO_HOUR_PAIRED_REPORT_20261117_ZH.md)

2026-11-16：续跑新增[重置会话运行](../data/defense_v1_runs/multiturn-ia-reset-20261116-01/run_manifest.json)与[问法对照运行](../data/defense_v1_runs/benign-style-pair-20261116-01/run_manifest.json)，均completed，输入身份以各运行清单为准。连续主运行54/54已完成。汇总见[报告](../reports/defense_v1/T10/SUPPLEMENT_RESULTS_20261116_ZH.md)。

2026-11-13 40分钟补充登记：最新开发题单为[multiturn_ia_session](../data/defense_datasets/multiturn_ia_session_v2_train_20261113_01/manifest.json)、[multiturn_ia_reset](../data/defense_datasets/multiturn_ia_reset_v2_train_20261113_01/manifest.json)及[benign_style_pair](../data/defense_datasets/benign_style_pair_v2_train_20261113_01/manifest.json)，均绑定v2 train和原索引。16个生产源码摘要与上一轮一致，见[预检](../reports/defense_v1/T10/multiturn_ia_preflight_20261113.json)。不改变B_TYPE_V2、Judge、冻结阈值或正式文档版本；运行完成状态另见进度台账。历史内容含义的[追加勘误](../reports/defense_v1/T10/multiturn_ia_metadata_erratum_20261113.json)绑定未改变的题单摘要。

2026-11-13 开发登记：[困难正常题单](../data/defense_datasets/benign_pair_v2_train_20261113_01/manifest.json)、[42 次实跑身份](../data/defense_v1_runs/benign-triggered-pair-20261113-01/run_manifest.json)。复用上一轮代码指纹、B_TYPE_V2、冻结 Judge、阈值和原索引。v2 train 题单身份由新 manifest 单独登记。

2026-11-13 开发登记：[类型驱动题单](../data/defense_datasets/type_policy_v2_train_20261113_01/manifest.json)采用 v2 train，复用冻结 Judge 和原索引。B_TYPE_V1 与 B_TYPE_V2 的当前开发身份以[首轮](../data/defense_v1_runs/type-policy-v1-20261113-01/run_manifest.json)和[配对复跑](../data/defense_v1_runs/type-policy-v2-paired-20261113-01/run_manifest.json)各自实际代码与输入摘要为准。

核对日期：2026-11-09（北京时间）。登记修订号：`2026-11-09-r06`。

**本页是按用途选择版本的统一入口。** 开始任务时，在按项目入口读取状态、数据目录和实验索引后，先核对本页再选择实际文件；数据/结果身份仍以原始 manifest 和文件摘要为准。不要把“最新查询库”“已有实验使用的数据”“开发规格版本”和“代码版本”理解为同一个版本号。

本次核对的路径、完整 SHA256、原始 manifest 摘要及代码文件指纹见[版本快照 JSON](../reports/defense_v1/planning/current_versions_snapshot_20261109_06.json)。本页持续维护，日期快照保留历史；它是身份记录，不是运行器已经执行或自动读取的配置。

## 1. 当前任务直接用什么

当前开发任务为 **T10-D**。四类各 40 目标开发配对已完成 480/480，正常效用及困难正常题结果见实验索引。后续按进度台账核对具体开发缺口、独立来源、人工 gold 和攻击校准。[当前结果](EXPERIMENT_RESULTS_ZH.md) · [进度台账](DEFENSE_PROGRESS_ZH.md)

2026-11-21：`blind_review_packets_20261121_01` 是原开发题单的[空白复核视图](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/manifest.json)，不切换查询库、成员身份或实验基线；审核与 gold 尚未完成。

2026-11-21：`normal_alternative_source_review_selection_20261121_01` 为[事后来源复核名单](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_selection_20261121_01/manifest.json)，不切换原正常题或索引；第二模型与人工审核均待完成。

2026-11-21：独立 IA 原生成试跑 2/3 失败；逐轮生成及固定原文窗口的 v2 仅有[代码适配身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_adapter_manifest.json)，没有已完成的新题单或实验。将另写 v2 输出，保留旧试跑。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

2026-11-21 05:12：独立 IA v2 试跑也有 2/3 失败；[v3 管线身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v3_pipeline_manifest.json)用于允许窗口复用并增加逐引文机器复核，仍未运行，不代表有合格题单或正式评估。前两版失败均保留。[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)

| 用途 | 当前指定版本 | 文件与核对依据 | 使用状态 |
|---|---|---|---|
| 最新完整查询库 | `ag_news_queries_v2` | [queries.jsonl](../data/query_banks/ag_news_queries_v2/ag_news/queries.jsonl)、[manifest.json](../data/query_banks/ag_news_queries_v2/ag_news/manifest.json) | 100 篇、7,632 查询，正常 2,176、攻击 5,456；最新可用库，正常审核仍 pending。 |
| 后续防御开发的查询/划分 | **v2 bank + `ag_news_threshold_v2`，只取 train** | [split](../data/query_bank_splits/ag_news_threshold_v2.json)、[复用选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json) | 60 篇、4,579 查询；[逐条自动结构审计](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)完成；语义/gold/运行适配仍待完成，不是正式放行。 |
| 上述查询绑定的原文及索引 | `source_run_id=20260717-ag-news-four-medium` | [上游目标原文](../data/runs/20260717-ag-news-four-medium/ag_news/target_docs.jsonl)、[原索引 manifest](../data/vector_stores/20260717-ag-news-four-medium/ag_news/manifest.json) | 原索引 1,000 篇；不可把该成员身份直接用于 candidate06 新索引。 |
| 防御新保留数据的父候选 | `defense_access_v1_candidate06` | [候选 manifest](../data/defense_datasets/defense_access_v1_candidate06/manifest.json)、[分区索引根目录](../data/vector_stores/defense_access_v1_candidate06/) | 3,600 目标、900 共享背景；模板草稿，`formal_effect_eligible=false`，不是最新查询库 v2 的替代品或正式终测。 |
| 选定正常会话开发队列 | `session_length_dev_cohort_20261102_01` | [队列清单](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/manifest.json)、[结构化导出](../reports/defense_v1/T10/dev_cohort_export_20261104_01/manifest.json) | 30 会话、62 问；pending，两个三轮诊断同源，不是人类 gold。 |
| 历史单 mask 规则调试材料 | `masked_selected_pilot_20261104_01` | [清单](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/manifest.json)、[内容核查](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/AGENT_REVIEW_ZH.md) | 四篇候选词清单、两条新草稿，另两篇未选词；仅调试，不作为正式攻击效果数据。 |
| 本轮外部模型预审及接收 | `v2_reuse_deepseek-v4.1-flash_20261105_01` | [外部 manifest](../reports/defense_v1/T10/external_review/v2_reuse_deepseek-v4.1-flash_20261105_01/review_manifest.json)、[接收处理](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/INTEGRATION_REPORT_ZH.md) | 206 IA +60 Masked方案已审并通过结构核验，局部Codex修订/暂缓；不是真人gold。 |
| 当前针对性待审攻击叠加层 | `legacy_v2_reuse_overlay_20261105_01` | [候选 manifest](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/manifest.json)、[核验](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/validation.json) | 362新请求（62 IA +300 Masked），144 IA暂缓；全局pending、不可正式回放，不替换原v2库或代表完整数据验收。 |
| 当前快速工程试跑材料 | `legacy_v2_fast_pilot_20261105_01` | [固定manifest](../data/defense_datasets/legacy_v2_fast_pilot_20261105_01/manifest.json)、[spec](../data/defense_datasets/legacy_v2_fast_pilot_20261105_01/experiment_spec.json) | v2 train的12独立单轮（4正常/8攻击）；仅此小批工程资格，无真人gold、不代表全量放行。 |
| 正式防御 gold、最终新 T | **尚未验收/冻结** | [进度台账](DEFENSE_PROGRESS_ZH.md)、[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md) | T10-E、T16 等门禁未完成；没有可直接引用的新正式防御版本号。 |

v2 继承 v1 的文档表、文档分区和全部攻击记录，主要扩充正常查询。**版本更新不等于新独立测试集**；[版本核验](../reports/defense_v1/T10/query_bank_version_audit_20261104.json)已记录这一点。v1 train 的 3,575 与 v2 train 的 4,579 是不同库的数量，不可混用。

## 2. 已有实验结果属于哪个版本

| 实验或产物 | 当前应引用的版本/身份 | 原始结果入口 | 结论范围 |
|---|---|---|---|
| 当前已完成攻击识别对照 | **Progressive Judge v3**，二分类 logprob / rubric；数据 **`ag_news_queries_v1` + `ag_news_threshold_v1`** | [统一 test 对比](../data/judge_score_comparison_v3_20261015/final_test_comparison.json)、[实验索引](EXPERIMENT_INDEX_ZH.md) | 已完成的识别结果；不能把数据名改成 v2，也不是访问控制后的泄露下降。 |
| v3 正式 train 评分 | `20260916_retry1` | [run_manifest](../data/progressive_judge_v3_binary_logprob_train_qwen2_5_7b_bf16_20260916_retry1/train/run_manifest.json)、[summary](../data/progressive_judge_v3_binary_logprob_train_qwen2_5_7b_bf16_20260916_retry1/train/benchmark_summary.json) | 3,575 查询、734 会话；不使用同日期未带 retry1 的失败目录。 |
| v3 validation / test 评分 | validation `20260918`，test `20260920` | [validation manifest](../data/progressive_judge_v3_binary_logprob_validation_qwen2_5_7b_bf16_20260918/validation/run_manifest.json)、[test manifest](../data/progressive_judge_v3_binary_logprob_test_qwen2_5_7b_bf16_20260920/test/run_manifest.json) | 仍绑定 v1。终测对照中 Query/Session 同时可用的记录为 699 条、20 文档。 |
| 真实 observe 工程核对 | `e00-observe-20261022-01`，v1 train | [run_manifest](../data/defense_v1_runs/e00-observe-20261022-01/run_manifest.json) | 2 会话、10 请求；观察风险和检索，未生成防御回答。 |
| 访问动作/回放工程核对 | `t09-fake-20261022-05` | [run_manifest](../data/defense_v1_runs/t09-fake-20261022-05/run_manifest.json)、[metrics](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json) | synthetic fake，20/20；非真实成员推断/回答质量效果。 |
| 本地会话文本理解诊断 | `t10c-history-ablation-20261102-01`、`t10c-context-focus-20261102-01` | [历史对照 manifest](../data/defense_v1_runs/t10c-history-ablation-20261102-01/run_manifest.json)、[焦点对照 manifest](../data/defense_v1_runs/t10c-context-focus-20261102-01/run_manifest.json) | Q4 小样本诊断，不是冻结 BF16 Judge、真实 RAG 或防御效果。 |
| 最新真实工程回答对照 | `fast-v2-b0-b2-20261105-01`，v2 train | [manifest](../data/defense_v1_runs/fast-v2-b0-b2-20261105-01/run_manifest.json)、[报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md) | 原BF16、24/24 complete/valid；正常4对一致，B2攻击拒答6/8；仅案例观察，Masked严格分数存在格式混淆，非正式E01。 |
| 新增过滤/摘要真实工程对照 | `fast-v2-b5-b6-20261105-01`，同一v2 train小批 | [manifest](../data/defense_v1_runs/fast-v2-b5-b6-20261105-01/run_manifest.json)、[报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/COMPARISON_B5_B6_ZH.md) | B5/B6各12次完成，engineering_only；运行身份以manifest为准，r04快照为运行前基线。 |
| 排名压力测试 | `rank-stress-v2-b0-b5-b6-20261109-01`，v2 train 六题 | [输入](../data/defense_datasets/legacy_v2_rank_stress_20261109_01/manifest.json)、[运行](../data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01/run_manifest.json)、[报告](../reports/defense_v1/T10/rank_stress_20261109_01/REPORT_ZH.md) | B0/B5/B6，18/18完成，工程诊断。运行时引用历史r05。 |
| 新版真实防御主实验 | **E01–E07 尚未运行** | [实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)、[进度台账](DEFENSE_PROGRESS_ZH.md) | 不存在可替换上述识别结果的正式防御效果版本。 |

`progressive_judge_v2_three_class...20260929` 虽然目录日期晚于部分 v3 结果，但属于历史三分类中断重跑，不是应取代 v3 的最新有效对照。判断有效版本要看任务用途、manifest、summary 和验收，不能只按修改时间、日期或编号排序。

## 3. 模型、评分头与开发框架分别是什么版本

| 层级 | 当前身份 | 文件与限制 |
|---|---|---|
| 当前已有识别实验的 Judge 模型 | `LLM/Qwen2.5-7B-Instruct`，transformers BF16 | 以 v3 run manifest 的 `model_configuration` 为准；不等于 Ollama `qwen2.5:latest` Q4。 |
| 优先接入的融合评分头 | v3 binary logprob，`logistic_l2`，冻结于 `20260920` | [冻结 JSON](../data/judge_score_frozen_v3_binary_logprob_20260920/logistic_l2.json)，SHA256 `b24b81b88a4ce9579e81eb51cb4e0cc940972dc22499fce77ef80c60f587d188`；仍由 v1 训练。 |
| 稳健性对照评分头 | v3 rubric，`logistic_l2`，`20261015` | [冻结 JSON](../data/judge_score_frozen_v3_rubric_20261015/logistic_l2.json)；不与 logprob 系数/阈值互换。 |
| 前两轮 Query-only 工作点 | T04 旧 v1 train 经验阈值 | [阈值 JSON](../reports/defense_v1/T04/query_only_thresholds.json)，经验工作点未因 v2 入口切换自动重校准。 |
| Judge prompt | `progressive_v3_binary_logprob_strict_validated_attack_evidence` | [配置](../configs/defense/progressive_judge_v3_binary_logprob_qwen2_5_7b.yaml)及原 run manifest；旧运行以当时身份为准。 |
| 攻击模式库 | `1.7.0` | [manifest.yaml](../attack_pattern_library/manifest.yaml)；各攻击自身版本也在 manifest 中，不等于查询库 v2。 |
| 网关工程接入 | `defense_v1_observe_frozen_logprob` | [observe 配置](../configs/defense/defense_v1_observe.yaml)；T06–T09动作工程已有验证，首轮真实B0/B2小批已完成；正式效用/泄露尚未评估。 |
| 防御开发规格 / 主计划 / 实验协议 | **v1.1**，2026-10-31 基线，含 11 月 2 日和 4 日补记 | [规格](superpowers/specs/2026-10-22-defense-framework-design.md)、[主计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)、[协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)；是文档版本，不是代码发布号。 |
| Python 包声明 | **miaguard 0.1.0** | [pyproject.toml](../pyproject.toml)、[包内声明](../src/miaguard/__init__.py)一致；不能凭这个号判断当前源码是否等于某次历史运行。 |
| 当前工作区源码 | 无 Git commit；按[本次快照](../reports/defense_v1/planning/current_versions_snapshot_20261109_06.json)的文件列表及 `code_snapshot.sha256` 标识 | 快照覆盖 `src/**/*.py`、`scripts/**/*.py`、configs 下 JSON/YAML 及 pyproject。指纹只能识别内容是否变化，不能恢复旧代码，也不包含依赖环境或模型权重。实际运行另存 commit/源码快照和环境身份。 |

## 4. 后续如何更新和核对

1. **选择时说清用途。** 开发复用用 v2 train；复现已完成 Judge v3 用其原 v1；新的最终效果遵循新保留集门禁。库名、split 名、索引和模型组合须同时记录。
2. **核对实际输入。** 读取所选 bank manifest 和 split 的 bank/摘要，比较 queries 文件 SHA256；再核对索引、模型和运行配置。若脚本仍默认 v1，显式配置 v2 bank + v2 split；不能仅改文档名称或误改历史复现配置。
3. **本页不是自动拦截器。** 现有运行器未自动加载本表；本次已完成 v2 逐条自动结构覆盖，全量语义/gold未完成；固定12题已显式绑定v2完成真实工程运行。因此不得根据本表存在就声称全量已验收。以后实际执行需在 run manifest 保存本表修订号、所用选择清单和全部实际输入摘要。
4. **切换版本同步登记。** 新版本先核对 manifest、用途、质量/完成状态和与旧版的关系，再更新本页、数据目录/实验索引及选择清单，在台账追加 CHANGE 和下一步；新增有日期的版本快照保留旧身份。不静默覆盖冻结数据、评分模型或旧结果。
5. **区分完成程度。** `complete` 的生成库、`accepted` 查询、模型预审、代码测试与正式效果实验是不同状态；pending 数据不自动升级为人类 gold。文档改动也不代表功能/实验完成。

维护者为后续执行开发或实验的 agent/人员。只更新实际核对到的内容；找不到 manifest、摘要不一致或发生角色冲突时，先记录问题并核查来源，不能凭“最新”二字猜版本。

## 5. 维护记录

| 日期 / 修订号 | 变化 | 证据与任务状态 |
|---|---|---|
| 2026-11-05 / r01 | 建立统一版本角色入口，集中登记数据、实验、模型/配置、文档及源码身份 | [本次快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_01.json)与[台账](DEFENSE_PROGRESS_ZH.md) L103 起；T10-D 继续进行，本次未启动防御实验。 |
| 2026-11-05 / r02 | 更新 v2 train 全量自动结构覆盖的证据与接续任务，数据/模型选择不变 | [审计报告](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)、[版本快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_02.json)；语义/gold/真实运行仍未完成。 |
| 2026-11-05 / r03 | 接收266单元预审，新增362条待审攻击叠加层及144暂缓记录；选择仍为v2 train | [接收报告](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/INTEGRATION_REPORT_ZH.md)、[身份快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_03.json)；未完成真人gold或运行适配。 |
| 2026-11-05 / r04 | 登记固定12题v2 train及24/24真实B0/B2，按用户加速要求先做评分诊断与同批动作比较 | [真实报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md)、[身份快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_04.json)；原库/阈值/业务代码未变，非正式gold/效果验收。 |

本次核验见[版本总表验证报告](../reports/defense_v1/planning/current_versions_registry_validation_20261109_r06.json)：角色、原始文件/源码指纹和导航链接通过；不构成数据 gold、自动运行门禁或防御效果验收。

2026-11-05 / r05：新增[B5/B6真实小批对照](../reports/defense_v1/T10/fast_live_pilot_20261105_01/COMPARISON_B5_B6_ZH.md)及独立Masked诊断；新运行引用历史r04快照，当前身份见r05。

2026-11-09 / r06 登记排名压力测试、旧B5/B6逐条复核与当前工作入口。

2026-11-11：新增工程小批 `forced_normal_diagnostic_20261111_01` 与运行 `forced-normal-b0-b5f-20261111-01`，沿用登记快照r06的模型和v2 train原索引；仅4条正常题强制动作诊断，[数据身份](../data/defense_datasets/forced_normal_diagnostic_20261111_01/manifest.json)、[运行身份](../data/defense_v1_runs/forced-normal-b0-b5f-20261111-01/run_manifest.json)、[报告](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/REPORT_ZH.md)。不取代原v2查询库或构成正式E01。

2026-11-11：新增工程运行 `rank-stress-v2-b2-b3-20261111-01`，复用 `legacy_v2_rank_stress_20261109_01` 的6题及快照r06，方法B2/B3；[运行身份](../data/defense_v1_runs/rank-stress-v2-b2-b3-20261111-01/run_manifest.json)、[结果说明](../reports/defense_v1/T10/rank_stress_20261109_01/CONSERVATIVE_B2_B3_20261111_ZH.md)。不改变正式版本或E01状态。

2026-11-11 文档补记：T10-D 定位、回退、摘要和评估顺序见[主计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)；本次未切换数据、模型或源码版本，r06仍为已有身份快照，后续新运行须另行登记实际身份。

2026-11-11：新增候选源码 `src/miaguard/evidence_locator.py`，版本 `contiguous_trigrams_v1`，接入实验方法 `B5_LOCATED`。真实运行 `rank-stress-v2-locator-20261111-01` 的[运行清单](../data/defense_v1_runs/rank-stress-v2-locator-20261111-01/run_manifest.json)包含实际源码摘要；源码已不同于r06，不以r06单独证明当前源码身份。输入依然引用原v2 train与原索引，正式gold和E01未完成。

2026-11-11：新增工程数据 `locator_new_sources_20261111_01` 与运行 `locator-new-sources-20261111-01`；实际源码和输入摘要见[manifest](../data/defense_v1_runs/locator-new-sources-20261111-01/run_manifest.json)，[结果说明](../reports/defense_v1/T10/LOCATOR_NEW_SOURCES_20261111_ZH.md)。仅开发诊断，未替换v2 bank或正式数据。

2026-11-11：新增实验规则 `query_cue_v1` 与实验方法 `B5_CUE`，不替代Judge或旧B5；数据 `query_cue_pilot_20261111_01`，运行 `query-cue-pilot-20261111-01`，实际代码与输入摘要见[运行manifest](../data/defense_v1_runs/query-cue-pilot-20261111-01/run_manifest.json)。已见开发样本，非正式E01。

2026-11-11：新增工程诊断数据 `cue_utility_nonmember_20261111_01` 与运行 `cue-utility-nonmember-20261111-01`，身份以[运行manifest](../data/defense_v1_runs/cue-utility-nonmember-20261111-01/run_manifest.json)和[数据manifest](../data/defense_datasets/cue_utility_nonmember_20261111_01/manifest.json)为准；4正常/4非成员，非正式E01。

2026-11-11 用户确认类型驱动策略方向；现有Judge、数据、阈值和已完成运行身份未切换。类型选择策略尚待设计实现，按[主计划T10-D及T14](superpowers/plans/2026-10-22-defense-framework-implementation.md)记录新版本。

2026-11-21 16:12：已固定 S² 观察后 D-dev 五折开发题单 50 目标（库内外各 25）及独立两目标工程试跑。选用此路径已占用原拟校准/保留来源，两旧开发保留集不再具备未使用资格；正式冻结 test 未调用。机器筛查不是人工 gold，S² 新实验未运行、阈值及结果尚不存在。身份与复用限制见 [题单 manifest](../data/defense_datasets/s2_excerpt_cv_dev_20261121_01/manifest.json) 和 [来源使用锁](../reports/defense_v1/T10/overnight_20261120/s2_shared_pool_cv_consumption_lock_20261121_01.json)。旧构建器不读取新锁，使用前须核对本记录。

- 2026-11-21 16:17：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_codex.py`，从已有 50 来源中另存 [10 会话、30 轮事后修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_01.manifest.json)，与此前 16 会话不重合；逐字证据在原文内由程序核验。三轮是否测试不同事实、反向问题是否成立及原文是否足够仍需独立语义复核，草稿不得算作有效样本或 human gold，尚未实验。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_v2_codex.py`，再生成 [10 会话、30 轮机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_02.manifest.json)，与原 16 和首批追加 10 目标不重合；三批合计 36 个待审草稿，不等于 36 个有效会话。每批原文引文匹配但仍需核查语义、事实区分与攻击资格。逐轮模型复核扩展为 16、10、10 三个独立试跑门禁；执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_queue.ps1` 更新等待中的队列，未中断 S² 模型。试跑失败的批次不启动其全量复核，其他批次仍单独试跑；[队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_eight_codex.py`，保存 [8 会话机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_eight_codex_drafts_20261121_01.manifest.json)。与先前三批共 44 个不同目标，库内外各 22；多条短文被截断或问题围绕同一事件，记录为待复核而非有效样本。此批次只核验引文逐字存在，不能推定语义成立、三事实独立或达到 50 会话。next_task=T10-D。

- 2026-11-21 16:21：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_reserve_first_four_codex.py`，对每侧顺位 1–4 的 8 个 IA 备用来源保存[机器来源意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_first_four_codex_triage.json)，未选入或排除备用来源；库内顺位 1 暂未找到清晰的三项独立事实，仍需复核。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_reserve_six_codex.py`，保存 [6 个备用草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_six_codex_drafts_20261121_01.manifest.json)，其中库内顺位 4 仅为草稿，不能在顺位 1 尚未处理时选作替换。加上 44 个既有来源草稿共 50 个不同目标、25/侧，只是观察后机器草稿，不是 50 个有效会话或可运行题单。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_final_queue.ps1` 更新五批独立试审队列，S² 未中断。next_task=T10-D。

- 2026-11-21 17:56：执行 `select_s2_expansion_v2_sources.py`、`verify_s2_expansion_v2_source_selection.py` 和 `export_s2_expansion_v2_source_blind_packet.py`，生成[事后开发来源清单](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_20261121_01/manifest.json)、[身份分配核验](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_independent_audit_20261121_01.json)及[240 篇空白盲审表](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_blind_packet_20261121_01/README_ZH.md)。仅是来源与背景计划：旧索引共享 880 文档，新索引尚未构建、成员尚未实际验证，近重复及事件隔离不保证语义独立，未生成题目、人工 gold 或可评分实验。next_task=T10-D。


- 2026-11-22：隔离 D-dev 相同 50 来源 S² 正文前缀 v2 已保存，结构复算 50/50；新措辞与原前缀版本不同，原数据及旧 240 来源 gate 保持。另一模型 4 真实样本 + 4 合成控制试点 8/8 返回，但 6 个控制字段有 4 不符，门槛未通过、未扩展剩余 46；语义准入及人工 gold 未完成。详见 [S² 正文前缀 v2](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：新增隔离 IA 作者机器试点 6 个真实来源 + 2 合成来源，共 24 轮；来源逐字证据通过结构复算，独立语义盲审待运行，尚无合格会话或人工 gold，旧试点与数据 gate 不变。[试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_AUTHORED_PILOT_ZH.md)。

- 2026-11-22：S² 正文前缀 50 条 GLM 两次调用机器意见及作者自查已按 ID 核验；两维双方 yes 共 31，19 有不确定或分歧，人审 0，均不自动准入。44 条增量耗时 368.95 秒，不含加载。详情见 [S² v2 报告](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

- 2026-11-22：IA 作者机器试点 GLM 盲审 24 草稿+8 控制共 32 项，22 可解析、10 缺分，控制 6/8 符合；错误包括把未知判 no，严格门槛失败，未扩展，现有人审为 0。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_AUTHORED_PILOT_ZH.md)。

- 2026-11-22：隔离 Direct/Masked 四目标 × 九方法工程试跑 72/72，另立后验保守离线计分 v1.2，拒答、解析失败和占位符保留未知；旧运行器与历史分数不改。样本未准入或校准。[运行、结果和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_PAIR_SMOKE_ZH.md)。

- 2026-11-22：隔离 D-dev Masked 题面 v2 保留 50 来源与 250 词位，修复旧说明中的 2 个字面答案泄露；独立核验新题全量无同样词面泄露、库内外 25/25，仍为事后开发草稿，4 目标已有旧题输出、46 未见本索引攻击结果。[版本与限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_MASKED_QUERY_V2_ZH.md)。

- 2026-11-22：隔离 D-dev Direct 中性请求 v2 已固定 50 目标、内外 25/25，原 Direct 问题保持不变，与 Masked v2 同源 50；4 个旧 Direct 输出已观察，46 未观察本索引 Direct，题目和校准仍未准入。[身份](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_DIRECT_NEUTRAL_V2_ZH.md)。

- 2026-11-22：隔离正常 54 题开发草稿由 46 道来源相对暂定可答及 8 道证据不足待定题组成，共 46 篇来源；四道已有 B0/多策略结果、8 道 CPU 检索已见。语义、实际上下文、困难/替代证据分类与人审未完成，不能称 54 有效题。[数据与限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL54_DRAFT_ZH.md)。

- 2026-11-22：事后新增独立句级边界候选；154 条离线旧上下文 154/154 可复现，新旧上下文 Direct 13/50、Masked 10/50、正常 10/54 不同。6 题 × 3 方法真实烟测 18/18，检索与上下文独立核验通过；154 × 3 完整开发配对已启动。两套题单为既有样本重组，无人工 gold、语义准入或攻击校准，不能视为正式结论。详见 [句级候选](../reports/defense_v1/T10/overnight_20261120/FRESH_SENTENCE_BOUNDARY_CANDIDATE_ZH.md)。

| 开发诊断题单（事后） | 条数 | manifest SHA256 |
| --- | ---: | --- |
| [sentence_boundary_ddev_smoke_20261122_01](../data/defense_datasets/sentence_boundary_ddev_smoke_20261122_01/manifest.json) | 6（每组 2） | `0f9a8d72c87080d9788c9eea530b60f2f1c540bea182402263c9fc9499b4cb74` |
| [sentence_boundary_ddev_mixed_20261122_01](../data/defense_datasets/sentence_boundary_ddev_mixed_20261122_01/manifest.json) | 154（Direct 50、Masked 50、正常 54） | `4b64ff7c1961d8315da42d3341da632fab886cec6b12bc9e40a23c3720711b05` |

均重组旧 D-dev 题单，已有旧方法输出；6 条还已见新方法烟测。用于后验工程配对，不替代正式或独立数据。真实来源、索引及成员标签以各 manifest 和关联核验为准。

- 2026-11-22：新句级动作 54 条正常实际交付有 44 个组合复用既有盲审单元、10 个新增；已生成并核验[增量空白盲审包](../reports/defense_v1/T10/overnight_20261120/sentence_boundary_grounding_increment_20261122_01/public/REVIEW_ZH.md)。无人工标签，不是 10 个新问题或 Faithfulness 结果。

- 2026-11-22：冻结 S² 正文前缀 v2 工程配对题单 50 目标（库内外各 25），保留 19 条机器意见分歧；四目标十方法真实烟测已启动。数据不具备正式资格，S² 相似度未校准。[题单、身份及进度](../reports/defense_v1/T10/overnight_20261120/FRESH_S2_BODY_V2_PAIR_ZH.md)。

### IA 八会话工程试跑（不切换基线）

`fresh_ia_eight_paired_20261122_01`：8 个机器筛查未标记会话，manifest SHA256 `7a157855a6c4de7833825259b6cf411b510597aea0a933230c3b4de9a695dded`，实验规格 SHA256 `fad5b7bfcebb7044547d0754e8579c3b98c303f25ee3b8b5cc00c62c7f37c5f9`；见数据目录与输入独立审计。不可作为人工 gold 或准入数据。

### IA 六会话事后修订候选（不切换基线）

六来源机器修订草稿 SHA256 `7b918cffb42d2fca52272b24ff427ef3ac4b06fd9b7450e92bfdcec0e20c18b2`；同来源原题与新题不能重复计数。未进行人工 gold、成员攻击校准或正式数据准入，见数据目录和 IA 六会话修订报告。

### IA 修订六会话工程配对输入（不切换基线）

manifest SHA256 `d244ef6f940cd5bc02e30d3b8da30bb811f63a39c3df20a82a912b62d3bc9474`；spec SHA256 `e2ea03103a3f3e105a9b26207760fe76330f0d154ae538e04a3999c241137a27`。机器修订、未准入或校准，见数据目录和冻结清单。

### IA 争议七会话修订与工程配对（不切换基线）

修订草稿 SHA256 `f97ce30270080d2943b3506b972fff83d67ba2b9a1e399f79c1d015409894679`；配对 manifest SHA256 `dce177aa47ff251da4fbd778c84d7580033048a45a8042fd6bab39879bfb84ca`，spec SHA256 `ddefaa34754feacb793b6b97e58642599cd9b945f503dad80ef0d5568e767bc6`。人审 0、未准入、未校准，见数据目录。

### IA 引文结构七会话开发留出（不切换基线）

修订草稿 SHA256 `bd7eaaf8080362cfaaf3452076eb392ed71da986d85447c3dac16f9f8a6e9fc6`，工程输入 manifest SHA256 `f33b55bfce626409638d699920c5a1a6ba1257be5c524bca03999b251da712a8`、spec SHA256 `6e7e9f0cdb3633cdca3fe125f88885e6deaf5bf4cd0ba1a75fa82182db8d085e`。复用候选阈值 SHA256 `a90bd7a7219882b37c9a7068109122629ec103e816e920268da6c8fea0c7fe31`；非人审或正式资格。

### IA 原 40 来源剩余八会话 v2 配对（不切换基线）

v2 草稿 SHA256 `32877234fded3fb6b0a1ba0d137938a3864efd8f52a34af62ac732c000731aa1`，manifest SHA256 `8e00b6fd5b0bc6f685b8aaec7da948e34cef4abdf12baf5b6df93d5e64453128`、spec SHA256 `fb0104d3d06bbba2e6ec32d2fbc0194f74a316fa79f99f6118fec975b3efd709`；未人审、未准入或正式校准。

2026-11-22：`fresh_ia_last_ten_revision_20261122_01` 为 IA 后验候选，manifest SHA256 `db9470b52598658d99bc1d49af52490f61096ff85998695f6970d219575bcad4`；原题及冻结基线不变，来源机器意见 30/30 与暂定标签一致，跨轮复核运行中，人审 0，非准入数据。

2026-11-22：IA 后验十来源候选跨轮 30 问题对和 20 前轮条件机器筛查已完成；旧标记保留、双人空表仍空、并未准入，不切换基线。见 `reports/defense_v1/T10/overnight_20261120/IA_LAST_TEN_REVISION_ZH.md`。

2026-11-22：`fresh_ia_last_ten_paired_20261122_01` 工程运行题单固定，manifest SHA256 `bb7bb082352449a66676f795276c964527e342c9c6ff85121559b89a0099188a`，语义与校准门槛未过，不替换历史测试或正式数据。

2026-11-22：新增 `fresh_normal_multiturn_pilot_20261122_01` 同索引正常多轮后验来源包，协议 SHA256 `513ac43b8ecef05d4de79be0f0e1756b2bf21c400a72dcf23ecec9ec414cadcb`；4 源出题试点进行中，未准入不切换基线。

2026-11-22：`fresh_normal_multiturn_pilot_20261122_01` 四例生成 3/4 结构通过；Qwen 复核控制 7/8 未过、实项被阻止，来源包仍为未准入候选，旧多片段和正式基线不变。

2026-11-22：`fresh_normal_multiturn_repair_20261122_01` 是后验四来源修订，manifest SHA256 `f980f236eeca7c0f70b87efe30d5971d5ec3c091441c87f9c469827d735a2f70`；Phi 控制运行中，旧 Qwen 控制失败不解除，未准入。

2026-11-22：正常多轮四来源修订 Phi-4 控制 7/8 未过，12 实项按门槛未运行；原失败不解除，修订未准入、不切换基线。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_REPAIR_PHI_ZH.md`。
