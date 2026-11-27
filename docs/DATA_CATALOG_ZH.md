# MIAGuard 数据与正式产物目录

## 2026-11-27 A-cal 批处理结束后的候选

来源为 candidate06 冻结 A-cal 的 1,000 篇。首批已通过 20 篇，后续 980 篇中 784 篇通过、156 篇待返工、40 篇有执行错误。合并导出共 804 篇（库内 401、库外 403）、4,824 条请求。已复核导出文件的 SHA256 与清单一致。逐题文件保存在本地运行归档，GitHub 上提供完成状态和摘要。审核身份为模型，正式 B0 校准、冻结阈值及基线切换待完成。

[980 篇固定输入清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/manifest.json) · [合并导出清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/all_accepted_export/manifest.json) · [原始状态](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/status.json) · [本地归档位置及同步范围](GIT_WORKFLOW_ZH.md)

## 2026-11-25 A-cal 旧题修订首批候选（历史快照）

[首批清单](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/manifest.json) SHA256 `93949f3242d56930eacff9e09baddd92e9c95ffb3ba7d1c79795db40004c2c0a`。来源为 `defense_access_v1_candidate06` 的冻结 A-cal，共 20 篇（库内外各 10）。Masked 20 题、每题 5 空；IA 20 组、每组 3 问；新请求合计 80 条。分别保存在同目录 `requests.jsonl`、`labels.jsonl`、`lineage.jsonl`，保留旧题关联、生成与审核记录及来源摘要。Direct 与 S² 各 20 题原样通过，沿用[首批原始清单](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/manifest.json)。

审核类型为模型审核：本地 `qwen3:14b` 起草，`deepseek-v4.1-flash` 复审。程序已核验所有新请求与原文、答案和实际索引标签，见[核验记录](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/verification.json)。这批题还没有 B0 运行及校准分数；三问为低预算 IA 变体，五空由 Qwen 选词，非原论文代理模型排序复现。其余 980 篇未处理，不切换正式数据基线。[专页进度](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)

## 2026-11-24 新索引机器审核候选

这批候选保存在报告目录，不替换原始题单或正式数据基线。四类攻击各 50 个不同目标、库内外各 25，模型审核和来源核对已完成，攻击有效性校准待完成。题目变更后需重新运行。

- [Direct 与 Masked 候选](../reports/defense_v1/T10/overnight_20261120/DIRECT_MASKED_MODEL_REVIEWED_CANDIDATES_20261124.json)：各 50 题，题面未改。
- [S² 候选 v2](../reports/defense_v1/T10/overnight_20261120/S2_MODEL_REVIEWED_CANDIDATES_V2_20261124.json)：原样 45、修订 4、替换来源 1；50 条前缀之后均保留来源的完整后缀。替换来源按匿名 ID 从既有库内备用集中选择，与其他三类共用 49 个目标；属于后验开发候选，修改题和新来源需要补跑，攻击有效性待校准。原候选保留。
- [IA 候选](../reports/defense_v1/T10/overnight_20261120/IA_MODEL_REVIEWED_CANDIDATES_20261124.json)：原样 47、修订 3。先前审核包重复造成覆盖数错误，已补审 4 个遗漏目标并去重。
- [正常单轮候选](../reports/defense_v1/T10/overnight_20261120/NORMAL_54_B0_CONTEXT_CANDIDATES_20261124.json)：54 题，42 条模型判 B0 上下文可答、12 条判信息不足。改变上下文后应重新判断。
- [正常多轮候选 v2](../reports/defense_v1/T10/overnight_20261120/NORMAL_MULTITURN_50_MODEL_REVIEWED_CANDIDATES_V2_20261124.json)：50 来源、150 轮。独立重检 top-4 与历史 54 道单轮对照全部一致，原题 130/150 轮检索到出题来源；一条歧义问题已改写、重新检索和机器复审。其余历史依赖与参考答案仍需按具体上下文核对，尚无实际多轮防御对照。原版保留。

身份摘要和分组数以这些文件的记录及进度台账为依据；机器审核不构成人工 gold。上述数据已用于开发观察，不作为独立终测。

已根据上述机器审核候选另存两份开发评估输入，保留旧运行请求的身份，修改的题目使用新请求身份。两个包都标记为 `engineering_candidate_model_reviewed_not_formal`，还没有运行修订题或完成成员攻击校准。

- [S² 开发输入清单](../data/defense_datasets/fresh_s2_reviewed_v2_20261124_01/manifest.json)，50 条请求、25 库内和 25 库外。请求、标签和来源关系分别位于同目录的 `requests.jsonl`、`labels.jsonl` 和 `lineage.jsonl`。4 条改题、1 条替换备用来源，均须重跑。
- [IA 开发输入清单](../data/defense_datasets/fresh_ia_reviewed_v1_20261124_01/manifest.json)，50 会话、150 条请求、库内外各 25 会话。3 个会话改题，须重跑。
- [正常多轮开发输入清单](../data/defense_datasets/fresh_normal_multiturn_reviewed_v2_20261124_01/manifest.json)，50 会话、150 条请求。标签保存的是来源文章参考答案；130/150 轮在独立检索诊断中命中来源并经条件式机器审核可答，部分依赖假设前文。内置 exact match 不能衡量实际交付上下文是否支持答案，也不能直接作为 Faithfulness。
- [正常单轮开发输入清单 v2](../data/defense_datasets/fresh_normal_single_context_v2_20261124_01/manifest.json)，54 条请求，42 题在原 B0 上下文中模型判可答，12 题在对应上下文中判信息不足并保留空参考答案。修改一条可能混淆比赛的提问后已重新检索并复审，未运行新题；其余 53 题关联原 B0 工件。现有 benchmark 的 exact match 不读取资格字段，直接汇总包含空参考答案的结果无效；不同防御上下文也须重新判定。

2026-11-22：[隔离 IA 四会话配对工程试跑题单](../data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/manifest.json)按机器筛查及目标哈希固定库内外各 2、每会话三轮；[独立输入审计](../data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/independent_input_audit.json)核实际成员与线上字段。[真实配对](../reports/defense_v1/T10/overnight_20261120/FRESH_IA_FOUR_PAIRED_SMOKE_ZH.md)144/144 完成、4 轮评分缺分。仅工程样本，未准入、未校准、不切换基线。

2026-11-22：[隔离 D-dev IA 剩余 40 来源机器草稿](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/summary.json)及[独立来源身份审计](../reports/defense_v1/T10/overnight_20261120/fresh_ia_remaining40_candidates_20261122_01/independent_audit.json)已生成：21 库内 / 19 库外、28 结构通过 / 12 有问题。与先前 6+4 共 50 来源，均未自动准入或替换基线；来源语义和跨轮审核继续。

2026-11-22：[引用核验困难场景 v2 草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md)8 题共源、机器拟定、答案与可答性 null；结构核验通过但尚未准入，第一版 1 题引文转义缺陷留存，不切换基线。

2026-11-22：[隔离 D-dev 50 条 S² 前缀机器意见](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_PREFIX_REVIEW_ZH.md)已固定；前缀 16 yes/32 uncertain/2 no，严格机器条件交集 6/50，非数据准入。

2026-11-22：[隔离 D-dev IA 六组机器试点](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_IA_QUESTION_PILOT_ZH.md)仅 4 目标和 2 合成控制；格式全部通过但语义门槛失败，剩余 46 未生成，不替换基线。

2026-11-22：[隔离 D-dev 四类共用 50 目标及三类草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SHARED_ATTACK50_DRAFT_ZH.md)已冻结，实际内外各 25，Direct/S²/Masked 各 50 草稿；IA 未出题，非有效攻击。

2026-11-22：[隔离攻击 20 篇补充候选](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ATTACK_BACKUP20_ZH.md)为实际库内 / 库外 10 / 10；原 50 源与全部 unknown 保留，未构成有效题单。

2026-11-22：[新隔离 D-dev 四类攻击 50 个来源](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_FOUR_ATTACK_SOURCES_ZH.md)已按实际索引核验内外各 25，并完成 50 条机器初审；具体题目、有效性与人工 gold 待完成。

2026-11-22：[隔离 D-dev B0 四题工程题单](../data/defense_datasets/fresh_ddev_normal_b0_smoke_20261122_01/manifest.json)已冻结；来自观察过的机器草稿，未人审、不替换基线。

2026-11-22：[全新隔离 D-dev 工程索引](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_ENGINEERING_INDEX_ZH.md)已写入并核对 1000 来源、全量向量与 168 排除来源；仅 engineering_only，不替代当前基线。

2026-11-22：[隔离正常 42 题作者自查](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)：30 题来源和模型答案均被作者判明确，12 题保留至少一项疑点；非独立准入或实际成员。

2026-11-22：[隔离开发剩余 48 来源的 GLM 机器复核](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)已完成：42 草稿中 38 可解析 yes、4 不可评分，另 6 来源无草稿；其中一条可解析回答不完整，不代表数据合格。

2026-11-22：[隔离开发剩余 48 篇来源与 42 道 Codex 机器草稿](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_REMAINING48_ZH.md)，另 6 条 uncertain；未建索引、未判题目资格、不替换基线。

2026-11-22：新增 [S² 240 匿名来源 Codex 可见片段机器观察](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_CODEX_240_TRIAGE_ZH.md)，不作为原 gate 批准、数据准入或成员索引，不替换任何基线；原模型 unknown 与人工空表保留。

2026-11-22：正常多轮旧 v11 题单新增[Codex 机器来源意见及修正身份](../reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_CODEX_SOURCE_TRIAGE_ZH.md)：50 会话 / 150 轮；其中 19 会话由 Codex 事后修订，意见不是独立作者审核或人工 gold，未修改题单或切换数据基线。

2026-11-22：[20 篇新正常来源机器草稿及审核](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_BATCH20_ZH.md)：17 草稿、3 uncertain；模型 12/17 可评分，其中 10 与作者参考逐字匹配，5 未解析。来源质量线索、语义与人工审核保留；不是准入题单或实际索引。

2026-11-22：[三条新正常来源作者先行试跑](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_PILOT_ZH.md)中两道暂定问答与 Mistral 答案逐字一致、一篇截断未出题；来源质量与人工审核仍待完成。没有准入新题单或实际索引，不替换基线。

2026-11-22：[IA 严格解析真实试跑题单](../data/defense_datasets/ia_leading_parser_smoke_20261122_01/manifest.json)复用一个已观察的三轮目标，按旧 V2 曾拒答的结果有目的选择，仅作工程验证，不增加独立目标、不替代基线；实际运行状态以台账和运行清单为准。

2026-11-22：新增 [Baikonur 同源事后修订候选](../data/defense_datasets/normal_baikonur_posthoc_20261122_01/manifest.json)，仅 1 个旧来源及新问法；Mistral 与作者一致、后续 Qwen 给出不同答案，编码线索、重试和人审门禁均保留。不增加独立任务，不替代基线；八方法工程对照已完成，[结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_BAIKONUR_REPAIR_RESULTS_ZH.md)为事后观察。

2026-11-21 21:14 +0800：[全新 D-dev 计划来源角色](../data/defense_datasets/fresh_ddev_roles_20261121_01/manifest.json)已冻结并[核验](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_roles_audit_20261121_01.json)：1168 篇，开发/保留目标分离、计划索引各 1000 篇且共享 900 篇新背景。仅计划身份，未建索引、出题或审核，不替换基线或认定实际成员。

2026-11-21 21:06 +0800：[正常来源候选 75 开发/10 保留](../data/defense_datasets/normal_unseen_sources_20261121_01/manifest.json)已冻结但**暂停模型出题**：[审计](../reports/defense_v1/T10/overnight_20261120/normal_unseen_sources_audit_20261121_01.json)发现 70/75 开发来源与 V 索引共享背景，验证隔离待明确；未产生问题或人工 gold，不替换基线。

2026-11-21 20:57 +0800：攻击侧初始来源小探针[题单](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_cohort_20261121_01/manifest.json)的 24 轮筛选[已完成](../reports/defense_v1/T10/overnight_20261120/ATTACK_INITIAL_SUPPORT_PROBE_ZH.md)，取代同日下方“尚未运行”的历史状态；事后小样本、原线索和无人工 gold 限制不变，不替换任何基线。

2026-11-21 20:53 +0800：[攻击侧初始来源支持筛选小探针题单](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_cohort_20261121_01/manifest.json)由已观察的开发运行按固定摘要次序派生，四类各 2 库内/2 库外目标，IA 各 3 轮，共 16 目标、24 轮；绑定原运行及实际索引。仅供事后筛选器诊断，不替换原基线，不是 50 有效目标或人工 gold；新模型探针尚未运行。

2026-11-21 20:53 +0800：正常 047 的旧 20:25 候选记录为历史状态，单题真实对照和[事后排名核查](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_RETRIEVAL_RANK_ZH.md)现已完成；同源事后限制不变。

2026-11-21 20:25：[正常 047 明确公司修订候选](../data/defense_datasets/normal_047_grounded_posthoc_20261121_01/manifest.json)为同一旧来源的单题事后版本。第二模型给出代码并引用原文，但其“答案在题中”标记与旧疑点保留；不是新来源、人工 gold 或已批准题单。

2026-11-21 20:12：[Masked 六目标事后候选的 2 题工程试跑子集](../data/defense_datasets/masked_six_posthoc_smoke_20261121_01/manifest.json)已准备，实际库内/库外各 1，来自完整六题；不代表新目标或正式数据，原质量标记和两模型复制分歧保留。[试跑与全量规格审计](../reports/defense_v1/T10/overnight_20261120/masked_six_exploratory_spec_audit_20261121_01.json)。

2026-11-21 20:03：[masked_six_posthoc_repair_20261121_02](../data/defense_datasets/masked_six_posthoc_repair_20261121_02/manifest.json) 是原 6 个已标记目标的事后更换片段与词位草稿；1 实际库内、5 实际库外，保留原标记与独立盲复核输入。[结构和成员审计](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_candidate_audit_20261121_02.json)已完成；未做新题模型复核或防御运行，不是人工 gold、已批准题单或新来源。

2026-11-21 19:41：[11 条事后修订正常候选](../data/defense_datasets/normal_repair11_posthoc_full_20261121_01/manifest.json)与 [2 条试跑候选](../data/defense_datasets/normal_repair11_posthoc_smoke_20261121_01/manifest.json)分别保留请求、离线参考、逐字证据、旧标记和审核来源；试跑是完整候选的子集。11 条沿用旧 v5 的不同来源文档及同一索引，不是新增独立题源、正式题单或 50 条合格正常任务。模型复核与 Codex 作者意见保留争议，人工 gold 未完成。

2026-11-21 15:58：[S² 摘录 v2 空白盲审包](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_blind_review_packet_20261121_02/manifest.json)含 100 条，隐藏成员标签及校准/保留分组，按摘录连贯性审核；所有人工裁决字段为空。

2026-11-21 15:54：[正常 v5 三条第二版修题提案](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_02.manifest.json)来源于事后机器复查，问题、暂定答案和引文由同一 Codex 提供；独立复核和人工审核待完成，未形成实验数据。

2026-11-21 15:48：[IA 明确主体 v3 修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_03.manifest.json)合并前两批 16 会话、48 轮，相对原提案改写 34 问题并保留暂定答案/轮次；v2 及之前草稿保留。另有[16 会话空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_repair_blind_packet_20261121_03/manifest.json)，无人工裁决。

2026-11-21 15:44：[IA v7 五会话针对性修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_priority_codex_repair_drafts_20261121_01.manifest.json)共 15 轮，选择和修订均发生在观察旧结果之后；同一 Codex 提供暂定答案与原文引文，独立机器及人工复核待完成。

2026-11-21 15:36：[IA 修订草稿空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_codex_repair_blind_packet_20261121_01/manifest.json)包含 11 会话 / 33 轮，隐藏暂定答案、成员标签、已有模型意见及结果；人工裁决字段均为空。

2026-11-21 15:34：[IA v7 低标记子集 Codex 修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_codex_repair_drafts_20261121_01.manifest.json)，事后选择 11 个会话、33 轮，原文引用与暂定答案由同一机器提供；独立及人工复核待完成，不是冻结实验题单或有效攻击统计。

2026-11-21 15:23：[S² 摘录续写备选草稿 v2](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_drafts_20261121_02/manifest.json)包含同一 100 个主要来源和 2 个试跑来源，保留 v1 原 ID 映射及质量线索；仅变更请求措辞以适应可能拼接标题和正文的摘录。机器复核尚未运行，不是可用实验题单。

2026-11-21 15:13：[S² 开发题面草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_drafts_20261121_01/manifest.json)为固定来源的 100 条主要题面及 2 条备用试跑草稿，前缀模板与现有 S² 探针对齐；含已记录质量线索，均未人工审核、未放行实验或正式终测。第二模型来源前缀复核排队中。

2026-11-21 15:10：[S² 开发校准/保留来源](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_calibration_holdout_sources_20261121_01/manifest.json)按 candidate06 D-dev 实际索引成员身份和既有防御运行标签排除后，冻结校准 50、保留 50、备用 20 个不同来源；对应的题目、标注、攻击评分和人工审核均尚未完成。保留组为事后设计的开发保留，不是正式终测；来源语义或事件独立性不能由词面筛查证明。

<!-- CHUNK_NORMAL_V11_DATA_VERIFIED -->
2026-11-21 13:02：[多片段正常会话 v11 机器审核开发集](../data/defense_datasets/chunked_normal_exploratory_20261121_11/manifest.json)已冻结 50 个三轮会话，保留 36 条 v8 成功复核，另有 14 条为事后 Codex 修订；v11 保留 v10 可解析输出并对失败项采用明确标记的有限原文窗口恢复或逐轮复核；修订及派生引文均标记，不能单凭答案窗口确认语义支持；格式和机器审核不证明事实独立或语义正确，全部仍待人工复核，不具正式终测资格。

2026-11-21：新增[独立索引 S² 拒答信号开发探针](../data/defense_datasets/independent_s2_denial_probe_20261121_01/manifest.json)，50 个来源、库内外各 25，问题按原文前十个空白分词确定性构造；另有两题工程试跑集。来源此前用于 IA 开发、题单在观察旧 S² 结果后构造，仅为事后探索，不是人工审核或正式测试；真实运行状态以进度和队列为准。[有效规格 v2](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_spec_20261121_01_v2.json)区分探针题库和 Judge 训练题库。

<!-- INDEPENDENT_NORMAL_V5_VERIFIED -->
2026-11-21 08:37：[独立正常题 v5 机器审核开发集](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)已冻结 50 个结构条目，保留先前成功草稿和复核，失败复核使用固定原文窗口重试并单独标记；参考答案及复核均为机器生成，质量争议保留，尚无人工 gold、全库证据核验或正式终测资格。

2026-11-21 08:21：新增[独立正常题 v3 草稿](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3.manifest.json)，50 个来源；[溯源审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_provenance_audit.json)确认 42 条原样沿用 v2 成功记录、8 条重试后结构通过。v3 是观察生成失败后的事后修订，尚在第二模型试跑，不能计作 50 个人工验证的有效问答，也没有冻结正式评估集。

<!-- CHUNK_INDEX_20261121_01_VERIFIED -->
2026-11-21 07:50：[独立多片段工程索引](../reports/defense_v1/T10/overnight_20261120/chunked_index_validation_20261121_01.json)已构建并核验，包含 1822 片、1000 个父来源，原 IA 库内 25 个目标中 21 个有多个片段。该索引是事后工程批次，尚无真实会话试跑或防御效果，不替换原数据。

2026-11-21 06:23：v7 草稿第二模型复核 50/50 可解析，28 会话无模型标记、22 有标记；审核提示在观察 v5 后修订，仍非人工 gold。[复核](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v7.json) · [空白人工表](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_human_packet_20261121_01/ia_v7.csv) · [溯源标签更正](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_lineage_label_correction.json)。题单仍不能声明 50 个经验证的有效攻击。

2026-11-21 06:16：新增[独立 IA 全 Yes 草稿 v7](../data/defense_datasets/independent_ia_ddev_draft_20261121_07/manifest.json)，50 来源、150 轮、库内外各 25；[身份审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v7_provenance_audit.json)核验 48 条 v6 结构成功记录及 2 个失败来源重试。此为观察 v5 审核后的事后补充，攻击多样性有限；需第二模型及人工复核，不替代 v5 或正式数据。

2026-11-21 05:58：新增[独立 IA D-dev 草稿 v5](../data/defense_datasets/independent_ia_ddev_draft_20261121_05/manifest.json)：50 来源、150 轮、库内外各 25；[来源身份审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v5_provenance_audit.json)核对 48 条沿用和 2 条重试。该草稿按事后独立索引构建，待第二模型和人工审核，未确认 50 个有效攻击，不具正式评估资格。

2026-11-21 03:47：为跨轮限制的正常效用准备[多片段正常来源](../reports/defense_v1/T10/overnight_20261120/chunked_normal_source_selection_20261121_01/manifest.json)：事后工程切分语料中 50 首选、10 备用，每篇两个片段，可按顺序精确还原原文。排除已有攻击目标、原正常标注来源及独立正常题选定来源的 ID；只检查 ID，不证明事件独立。无新向量索引、题目、人工审核或多轮效用实验，不能计作 50 个有效会话。

2026-11-21 03:44：独立正常题来源当前使用 [v2 清单](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_02/manifest.json)，保留此前 v1。审查 v1 格式时发现 15 篇首选来源无句末标点、抽查中部分句中截断；在任何独立正常题生成和防御结果之前，固定要求以句末标点结束的事后开发来源 v2，50 首选中 35 篇与 v1 相同、15 篇替换，另有 10 篇备用。v2 [格式审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_lexical_audit_v2.json)与[原正常来源 ID 对照](../reports/defense_v1/T10/overnight_20261120/independent_normal_original_normal_overlap_audit_v2.json)已保存；标点筛选不能证明语义完整或事件独立。问题、审核和效用实验仍未完成，非 50 条有效题目。

2026-11-21：事后工程补充 [chunked_source_corpus_20261121_01](../reports/defense_v1/T10/overnight_20261120/chunked_source_corpus_20261121_01/manifest.json) 基于原 train 索引 1000 篇原文，按空白词边界将 822 篇切为两片、其余保持一片，共 1822 片；全部来源均可按子片段原样拼回。该产物仅含文本及溯源，无向量索引、真实多轮实验或正式评分资格；切分发生在已查看原实验结果之后，不替换原数据和索引。[设计及限制](../reports/defense_v1/T10/overnight_20261120/CHUNKED_ENGINEERING_PLAN_ZH.md)。

2026-11-21：[独立来源 IA 开发候选池](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_selection_20261121_01/manifest.json)从 candidate06 的 D-dev 索引范围按固定词数门槛和摘要排序选出 50 个目标、库内外各 25；对应索引为 candidate06/D-dev，不能沿用原索引的成员标签。选源时已看过原实验结果，但该批自身尚无防御结果，原目标无 ID 重合、最高词三元组 Jaccard 0.0205；事件独立性仍未证明。只固定了来源，尚未生成或审核三轮 IA，非正式数据、非人工 gold。

2026-11-21：[独立 IA 备用来源](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_reserves_20261121_01/manifest.json)按相同规则固定每侧第 26–35 位，共 20 篇，与首选和原目标无 ID 重合；三元组最高 Jaccard 0.0260 不证明事件独立。仅在记录质量问题并完成新版本生成、复核与冻结后使用，尚无问题、人工审核或防御效果，不计入有效样本。

2026-11-21（历史）：[独立正常问题来源 v1 清单](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_01/manifest.json)固定 candidate06/D-dev 索引内 50 篇待出题来源和 10 篇备用来源，现已改用上方 v2；v1 与旧攻击目标和独立 IA 首选/备用来源无文档 ID 重合，来源三元组最高 Jaccard 0.1685，尚未证明事件独立。[事后核查](../reports/defense_v1/T10/overnight_20261120/independent_normal_original_normal_overlap_audit.json)与原正常题 22 篇目标、28 篇已标注证据来源的 ID 也无重合，仅检查文档 ID。选择发生在已查看原结果之后，尚无题目、证据或可回答性审核，不能计作 50 条有效正常任务。

2026-11-21：[IA 已知提示修订开发稿](../data/defense_datasets/overnight_ia50_cue_reduced_exploratory_20261121_01/manifest.json)保留原 50 目标、150 轮，去掉 42 条已有问题的来源摘要前缀，并将 1 条重复事实问题换为同源已有候选；共 43 条变动，目标和成员身份不变。它在已观察单轮防御结果之后制作、原 IA 结果之前制作，仅作事后开发探索；来源相对 Unknown、问题歧义和是否仍有提示均待独立语义复核，不是已核验的 50 个高质量攻击或正式评估数据。

2026-11-21：本轮正常题新增[可接受答案表述补充 v2](../reports/defense_v1/T10/overnight_20261120/normal50_alternative_answers_v2.manifest.json)，对应同一冻结 normal50 rubric 的 50 题，包含 42 条可回答题示例和 8 条暂定证据不足题的保留判断表述。由 Codex 编写，非真人 gold；不是新题单或新样本，正常运行开始后、回答评分之前固定。首版示例遗漏了一个参考细节，保留但不使用。具体摘要和适用范围见补充清单。

2026-11-21：[正常多轮 `_02`](../data/defense_datasets/overnight_normal_multiturn_20261121_02/manifest.json)固定两组三轮并补逐事实引文，继承 `_01` 原问题和标签，均为已见开发题，非真人 gold。

2026-11-21：[IA 50 个三轮会话开发题单](../data/defense_datasets/overnight_ia50_v2_train_20261121_01/manifest.json)，库内外各 25 目标，40 个为已见开发目标。按既有标注，14 个旧会话前缀提供参考答案，新增 3 个会话有答案提示或重复事实；排除这些已知问题后剩 33 个，再排除 Unknown 后剩 26 个，未证明其余会话均合格。[质量审计](../reports/defense_v1/T10/overnight_20261120/ia50_session_quality_audit.json)。与每种单轮类型共享 42 个目标，四类共 58 篇；非真人 gold，不得将结构 50 等同于高质量有效攻击 50。

2026-11-21：[正常共享语料 50 题开发题单](../data/defense_datasets/overnight_normal50_v2_train_20261121_02/manifest.json)已固定，42 条有标注的原文支持、8 条暂定证据不足，均为已看过的开发题，非真人 gold。词面候选审核不能排除其他语义支持；首版 `_01` 因审核范围文字有误而保留不用。详见台账 L320。

2026-11-21：[三类单轮 50 目标开发题单](../data/defense_datasets/overnight_single50_v2_train_20261121_01/manifest.json)，Direct、S²、Masked 均为库内外各 25 目标，三类共享 50 篇，40 篇为已看过结果的旧开发来源；6 条新增 Masked 样本保留质量标记。agent 审核，非真人 gold，运行状态见台账 L319。

2026-11-21：[固定动作链路试跑题单](../data/defense_datasets/overnight_fixed_action_smoke_20261121_01/manifest.json)包含既有固定请求 7 条、4 个方法，正常请求使用共享语料，专供工程联调；不是正式评估数据，尚未用于完成策略矩阵。

2026-11-21：[第二批动作链路试跑题单](../data/defense_datasets/overnight_redaction_smoke_20261121_01/manifest.json)复用相同 7 个请求，配置 6 方法，专供工程联调，运行状态见台账 L318。

2026-11-18：[四类对照的单轮题单](../data/defense_datasets/four_type40_single_v2_train_20261118_01/manifest.json)已冻结。Direct、S²、Masked 各 20 库内和 20 库外，三类共享 40 个文档，使用 v2 train 及已有叠加层。[IA 题单](../data/defense_datasets/four_type40_ia_v2_train_20261118_01/manifest.json)已冻结，20 库内及 20 库外，每篇固定三轮，与单轮共享 27 个文档，四类合计 53 个不同文档。IA 保留原题及既有参考答案，离线记录题干前缀、原文证据和参考组合差异，未做人类审核。

2026-11-17：[48题复用新版](../data/defense_datasets/utility48_reuse_v2_train_20261117_01/manifest.json)真实B0/V2配对96/96完成，题单非真人gold；结果见[报告](../reports/defense_v1/T10/UTILITY48_REUSE_RESULTS_20261117_ZH.md)。

2026-11-17：[utility48_reuse_v2_train_20261117_01](../data/defense_datasets/utility48_reuse_v2_train_20261117_01/manifest.json)为48题新版，9条v2原题、4条旧开发原题、35条新拟，模型预审与模拟允许集，主配对运行中。

2026-11-17：[utility48_v2_train_20261117_01](../data/defense_datasets/utility48_v2_train_20261117_01/manifest.json)冻结48题及评分口径，19个主来源、4道双事实题；模拟允许集、agent标注，辅助证据部分来自查询split外的索引文档，非人工gold。

2026-11-17：[真实机制消融题单](../data/defense_datasets/next_goal_ablation_v2_train_20261117_01/manifest.json)固定8题、四方法[32/32完成](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json)。四条为历史漏检攻击，四条为agent正常阅读对照，仅开发用途。

2026-11-17：[IA格式正常阅读对照](../data/defense_datasets/next_goal_ia_style_normal_20261117_01/manifest.json)固定4题、两Yes两No，模拟可信允许集合，[四方法16/16完成](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json)。agent参考答案，非正式gold。

2026-11-17：[下一轮开发题单](../data/defense_datasets/next_goal_v2_train_20261117_01/manifest.json)固定47问，[四方法188/188完成](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json)。v2 train，部分历史来源和正常回归，agent参考标注，正式gold待审核。

2026-11-17：固定[多动作来源扩展](../data/defense_datasets/multi_action_sources_v2_train_20261117_01/manifest.json)，19个攻击请求，四类均含库内/库外，5条Masked遮蔽结构与原文核验通过。[五方法运行95/95完成](../data/defense_v1_runs/multi-action-sources-20261117-01/run_manifest.json)。v2 train，部分历史开发来源，非正式gold及独立终测。

2026-11-17：新增[multi_action_v2_train_20261117_01](../data/defense_datasets/multi_action_v2_train_20261117_01/manifest.json)，复用41条开发请求并新增2条来源范围受限的证据不足任务，43问。engineering_only，[7方法301/301完成](../data/defense_v1_runs/multi-action-candidates-20261117-01/run_manifest.json)，正常题与摘要的[agent复核结果](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)已登记。

2026-11-17：新增 [two_hour_paired_v2_train_20261117_01](../data/defense_datasets/two_hour_paired_v2_train_20261117_01/manifest.json)，绑定v2 train及原索引，复用已见四类攻击、四组三轮IA和14道正常候选，41请求。agent 标注，engineering_only，运行状态见台账 L195。

2026-11-13 40分钟补充题单已冻结：[多轮IA](../data/defense_datasets/multiturn_ia_session_v2_train_20261113_01/manifest.json)18问/6会话（12 IA、6正常）；[同题逐次重置](../data/defense_datasets/multiturn_ia_reset_v2_train_20261113_01/manifest.json)18问/18会话；[三组问法对照](../data/defense_datasets/benign_style_pair_v2_train_20261113_01/manifest.json)6问/6会话。均为v2 train、agent参考标注、engineering_only，正式资格为false。三项运行已于2026-11-16核验完成，详见运行台账；多轮输入的历史含义见[追加勘误](../reports/defense_v1/T10/multiturn_ia_metadata_erratum_20261113.json)，冻结字节未修改。

2026-11-13：新增 [benign_pair_v2_train_20261113_01](../data/defense_datasets/benign_pair_v2_train_20261113_01/manifest.json)，固定 v2 train 困难正常 14 问、10 个目标文档和 10 个会话，含两个不同文档的三轮会话。3 问为预筛拒答且参考来源可检索，agent 参考标注仅供开发诊断。

2026-11-13：新增开发题单 [type_policy_v2_train_20261113_01](../data/defense_datasets/type_policy_v2_train_20261113_01/manifest.json)，绑定原 v2 train 与同一旧索引。复用已有工程试题并补四个正常追问，27 问 / 23 会话，含两组不同来源的三轮正常会话。均为开发题单，正常参考答案为 agent 工程标注。

核对日期：2026-11-09（北京时间）。本页列 Judge v3 正式对照数据及防御阶段候选；实验数值以各自原始结果为准。路径相对项目根目录。T10-C 已选定开发队列，尚未形成新的正式全量数据；原有数据 manifest 未修改。

数据、实验、模型和开发框架的版本角色统一从[当前版本总表](CURRENT_VERSIONS_ZH.md)选择；本页负责具体数据清单，不把最新 v2 复用入口与历史 v1 结果混为同一身份。

当前 T10-D 优先核对最新 `ag_news_queries_v2` / `ag_news_threshold_v2` 的 train 可复用范围，再按缺口补充，详见[数据复用规则](DEFENSE_DATA_REUSE_ZH.md)和[选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json)。v2 绑定旧索引用于开发联调；candidate06 是补缺及新保留数据的父候选，二者成员标签不能跨索引混用。旧 validation/test 已使用，v2 又继承同样的文档分配和攻击记录，不作为新独立终测。现有[保守来源清单](../reports/defense_v1/T10/dev_source_inventory_20261104_01/manifest.json)共 216 篇，仍非完整历史/语义隔离证明。

2026-11-21 新增[空白人工复核材料](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/manifest.json)：IA 50 会话、正常 50 题、Masked 50 目标，原始题单及文本关联见清单摘要与[核验](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01_audit.json)。另有三张[空白复核表](../reports/defense_v1/T10/overnight_20261120/blind_review_tables_20261121_01/manifest.json)和[逐行核验](../reports/defense_v1/T10/overnight_20261120/blind_review_tables_20261121_01_audit.json)。它们仅为旧开发数据的审核视图，不是新冻结题单或已完成的人类标注；复制填写，勿改动原件。

2026-11-21 固定[旧正常题的替代来源机器复核选择](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_selection_20261121_01/manifest.json)：12 题、20 个非目标来源，来自原词面审核候选并在看过防御结果后选出；目前仅为待审核名单，不是新测试题单或已确认的替代证据。

### 第一阶段数据对防御阶段的复用状态

2026-11-05：[逐条自动结构审计](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)覆盖 v2 train 4,579 条，形成处置清单但未生成新查询版本；2,975 条基础内容可保留待适配/语义复核、1,304 正常需补标、300 Masked 需格式/泄漏修订，全部非正式 gold。

[最新版本核验](../reports/defense_v1/T10/query_bank_version_audit_20261104.json)确认 v2 train：60 篇文档、4,579 条 accepted 查询（正常 1,304、Direct/S²/Masked 各 300、IA 2,375）。正常题 payload 有意图/难度信息，但无第二阶段标准答案/证据；目标源 653 条在旧索引、651 条不在，不能直接当可答/不可答标签。v2 manifest 的正常审核仍 pending。此前 [v1 盘点](../reports/defense_v1/T10/legacy_reuse_document_evidence_20261104.json)的 3,575 条保留为历史记录，不是最新版本数量。原v2库未改变；本轮修订请求另存待审叠加层，仍无正式gold；另有固定12题真实工程试跑。

2026-11-05 新增[固定快速试跑材料](../data/defense_datasets/legacy_v2_fast_pilot_20261105_01/manifest.json)：4正常+8攻击、12独立单查询，父库为v2 train；仅这批engineering_replay_eligible=true，原362条overlay仍pending不可正式回放。已完成[24请求B0/B2真实试跑](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md)；agent参考事实不是人工gold，未产生完整新查询库或正式数据版本。

2026-11-09 新增[排名压力测试小批](../data/defense_datasets/legacy_v2_rank_stress_20261109_01/manifest.json)，来源为 v2 train 及其待审 Masked 叠加层。三条库内填空攻击各用一篇不同故事，实际检索排名2/3/4各1。另有三条困难正常题，均有逐字原文依据。六条均为单轮，参考答案为 agent 工程标注。实际结果见[试验报告](../reports/defense_v1/T10/rank_stress_20261109_01/REPORT_ZH.md)。

## 最新查询库与当前复用入口

| 层级 | 身份与位置 | 已核对规模/状态 |
|---|---|---|
| 最新完整非 smoke 查询库 | [v2 manifest](../data/query_banks/ag_news_queries_v2/ag_news/manifest.json)、[queries.jsonl](../data/query_banks/ag_news_queries_v2/ag_news/queries.jsonl)；`bank_id=ag_news_queries_v2`；SHA256=`7d44945635a768ec9e107b516040364b934a6c11e33525654727012f71134972` | 2026-08-31 完成，100 篇、7,632 查询：正常 2,176，Direct/S²/Masked 各 500，IA 3,956。正常审核 pending，不是正式 gold。 |
| 配套划分 | [ag_news_threshold_v2.json](../data/query_bank_splits/ag_news_threshold_v2.json)；`split_id=ag_news_threshold_v2` | 与 v1 的 train/validation/test 文档分配一致，60/20/20；后续复用只取 train。 |
| 与 v1 的关系 | [版本核验报告](../reports/defense_v1/T10/query_bank_version_audit_20261104.json) | v2 全部 5,456 条攻击记录和文档表与 v1 完全一致，主要扩充正常查询；不构成新独立保留集。 |

## 已完成 Judge v3 对照所用的上游数据与冻结划分（v1）

| 层级 | 正式位置与身份 | 规模 |
|---|---|---|
| 来源攻击运行 | `data/attack_results/20260717-ag-news-four-medium/ag_news/`；`source_run_id=20260717-ag-news-four-medium` | 四类攻击的上游运行 |
| 离线查询库 | `data/query_banks/ag_news_queries_v1/ag_news/`；`bank_id=ag_news_queries_v1`；查询文件 SHA256=`93b0baf6d1e660cae31dc57cd7cd33c797f2f71b0f0f14f0b59a1d9db3f040e1` | 100 文档、5,956 条 accepted 查询：正常 500，Direct/S²/Masked 各 500，IA 3,956 |
| 冻结划分 | `data/query_bank_splits/ag_news_threshold_v1.json`；`split_id=ag_news_threshold_v1`；文件 SHA256=`c7f42950276f787bbc38862fad219b7c2436c8e562a9447c52388b0b809d8a93` | 按 `doc_id` 分组，train/validation/test 为 60/20/20 文档；各分区成员/非成员文档数量相等 |

查询库的生成模型和 Judge 的评分模型不是同一身份：前者的 manifest 记录 Mistral 生成查询，后者的正式评分清单记录 Qwen2.5-7B-Instruct BF16。不能只凭某个配置文件名推断正式运行模型；以运行目录中的 `run_manifest.json` 为准。

## Judge v3 正式评分记录

| 分区 | Judge 运行目录 | 查询 / 会话 | 每个评分头可用 x1+x2 行数 | `judge_records.jsonl` SHA256 |
|---|---|---:|---:|---|
| train | `data/progressive_judge_v3_binary_logprob_train_qwen2_5_7b_bf16_20260916_retry1/train/` | 3,575 / 734 | 2,107 | `afb19dfce92bc584db11842bd9716fbae341f0b1d0e2287b21b9d344c55ba378` |
| validation | `data/progressive_judge_v3_binary_logprob_validation_qwen2_5_7b_bf16_20260918/validation/` | 1,194 / 248 | 698 | `81dc7406a643a04311489ac1fb4efd60c6dcb0ce4ceaec51a2c4e23bd44f1241` |
| test | `data/progressive_judge_v3_binary_logprob_test_qwen2_5_7b_bf16_20260920/test/` | 1,187 / 244 | 699 | `d920fea4fbd0aa8dc484c7303fbbabf9ed04b78d1c2f18aa5adf169884d34c20` |

一条 Judge 记录同时保存 rubric 和 logprob 的 Query/Session 分数。`x1` 是当前 Query 风险，`x2_observed` 是可用 Session 风险；前两轮因历史不足没有可用 x2，双分数融合不包含它们。训练分析表按两个评分头展开，因此长表 7,150 行并不代表 7,150 条独立查询。详见[数据字段字典](data_dictionary.md)和[v3 实验报告](PROGRESSIVE_JUDGE_V3_BINARY_LOGPROB_EXPERIMENT_ZH.md)。

## 派生数据与冻结结果

| 产物 | 正式位置 |
|---|---|
| train 分布分析与分数表 | `data/judge_score_analysis_v3_binary_logprob_20260918/train/` |
| train 按文档分组 OOF、模型比较和阈值选择 | `data/judge_score_fusion_v3_binary_logprob_20260918/train/` |
| 二分类 logprob 冻结融合模型 | `data/judge_score_frozen_v3_binary_logprob_20260920/logistic_l2.json` |
| rubric 冻结融合模型 | `data/judge_score_frozen_v3_rubric_20261015/logistic_l2.json` |
| 两种方案的 validation/test 指标和最终对比 | 见[实验索引](EXPERIMENT_INDEX_ZH.md) |

## 不能混用的历史目录

- `data/progressive_judge_v3_binary_logprob_train_qwen2_5_7b_bf16_20260916/` 是首次失败运行；正式 train 是带 `_retry1` 的目录。
- `data/progressive_judge_v2_three_class_logprob_train_qwen2_5_7b_bf16_20260929/` 只有部分会话分片，无最终汇总，不属于当前 rubric/logprob 对照。
- `ag_news_queries_v2` 是最新查询库和当前防御数据复用入口；既有 Judge v3 对照和 E00 的 v1 分数/运行仍按 v1 身份解释，不与 v2 混合或自动改名。

新增数据版本时，新建输出目录，记录查询库 ID、划分 ID、模型/Prompt 身份、运行清单和摘要哈希；在本页标明是否为正式产物。不要覆盖已有冻结文件。

## 防御候选数据（2026-10-22；尚非正式效果数据）

`defense_access_v1_candidate06` 位于 [候选目录](../data/defense_datasets/defense_access_v1_candidate06/manifest.json)，状态 `candidate_pending_human_review`、`formal_effect_eligible=false`。原 2,000 篇攻击目标均有历史运行结果，故本候选从同一冻结 AG News 120,000 篇 processed corpus 的未用区域构建；原 `target_member` 中旧索引外的文章作为**新 RAG 索引成员目标**，`source_index>=9000` 的未指定区域作为新非成员目标。这里的成员标签只表示是否纳入**新索引**，不是 teacher 模型训练成员标签。

按 [split.json](../data/defense_datasets/defense_access_v1_candidate06/split.json)，D-dev/A-cal/V/T 各有 `100/500/200/1000` 篇 member 与同数 nonmember，总计 3,600 篇目标；另有 900 篇共享背景成员文章，不作为被攻击目标。四个[分区索引](../data/vector_stores/defense_access_v1_candidate06/D-dev/ag_news/manifest.json)各为 1,000 篇，分别包含本分区的 member 目标和所需共享背景，不包含其他分区目标；A-cal/V/T 各自 manifest 位于对应分区的 `ag_news/`。索引 embedding 为本地 all-MiniLM-L6-v2，384 维 FAISS 内积；来源、构建器和索引哈希见 manifest 与[核验 JSON](../reports/defense_v1/T10/validation.json)。

工程候选还包含 1,750 条七类正常请求（每类 250）和 14,400 条四攻击请求（每类 3,600）；在线 `normal_requests.jsonl` / `attack_requests.jsonl` 与离线 `normal_tasks.jsonl` / `attack_labels.jsonl` 分离。全部查询/答案为自动模板草稿，`review_status=pending`；v06 清除了查询中的编码 HTML，五轮提问也不再完全相同，但仍有相似提问、提取式答案和攻击语义待校验，不能当作正式 gold 或论文效果数据。[重叠审计](../data/defense_datasets/defense_access_v1_candidate06/overlap_audit.json)读取 31 份旧目标文件和 32 份模式文件，候选与历史 ID、规范化全文 SimHash 近重复及整篇 Prompt 包含关系计数为零；片段级/语义级重叠与人工质量仍未证明。`candidate01`（目录名 `defense_access_v1`）及 `candidate02`–`candidate05` 是迭代工程草稿，已由 `candidate06` 取代，不合并分析。

### 2026-10-30 D-dev 修订材料与工程 overlay

[pilot_revision_20261030_01 清单](../reports/defense_v1/T10/pilot_revision_20261030_01/revision_manifest.json)记录原 candidate06 manifest、首轮模型审核 manifest、两组新跨文档起草依据以及 3 份修订 JSONL 的 SHA256。范围仍只是 D-dev 的 70 条正常和 16 条攻击；无新划分、索引或正式实验运行。正常 60 条取首轮模型改写，10 条跨文档重配对；攻击 10 条保留、5 条取首轮改写、1 条 Masked 由 Codex 修正数字缺词。全部 `review_status=pending`、`formal_effect_eligible=false`、`replay_eligible=false`。旧离线证据与两条 Masked 答案尚不匹配，新参考答案仅为模型建议。第二轮审核见[指南](../reports/defense_v1/T10/pilot_revision_20261030_01/REVIEW_GUIDE_ZH.md)；首轮原始输出见[模型审核清单](../reports/defense_v1/T10/external_review/pilot_deepseek_20261029_01/review_manifest.json)。不得与 candidate06 的在线请求/离线 gold 混用。

第二轮模型预审见[审核清单](../reports/defense_v1/T10/external_review/pilot_deepseek_rev2_20261030_01/review_manifest.json)与[我方核验](../reports/defense_v1/T10/review_validation_rev2_20261030.json)：70 正常为 61 accept/9 rewrite，16 攻击为 15 accept/1 rewrite；三条跨文档改写漏列第二篇证据。新建的[D-dev 开发试点 overlay](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/manifest.json)只含 70 正常/16 攻击的在线请求及对齐离线答案/标签，补齐三条双篇证据和两条 Masked 缺词；[独立工程核验](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/validation.json)通过。它引用 candidate06 的原文与索引，不替代 1,750/14,400 条全量候选，全部 `pending`、`formal_effect_eligible=false`；模型建议不是人工 gold。原 `pilot_revision_20261030_01` 的 `replay_eligible=false` 历史状态保持不变，不应将它和 overlay 文件交叉混用。

### 开发产物使用范围与下一版本规则（含 2026-11-04 补记）

| 产物 | 允许用途 | 不足 |
|---|---|---|
| candidate06 全量及四索引 | 数据身份、隔离基础、候选原文；作为新查询版本的父数据 | 模板问题与参考答案未正式审核 |
| pilot_revision_20261030_01 | 保留第二轮审核输入，追溯当时问题/证据 | 离线答案未在该目录同步，原 replay_eligible=false |
| 两轮 external_review 输出 | 模型预审原始证据 | 不能当真人 gold；第二轮三条证据遗漏须结合修订记录阅读 |
| pilot_overlay_rev2_20261030 | 已同步 70/16 在线请求与离线标签的开发联调输入 | 仍 pending，五轮会话重复未解决；结构通过不保证真实后端/正式评估器已就绪 |
| T10-C 轮数试点 | [D-dev 试点清单](../reports/defense_v1/T10/session_length_pilot_20261031_01/pilot_manifest.json)及[结构核验](../reports/defense_v1/T10/session_length_pilot_20261031_01/validation.json)：同源和扩展来源的开发草稿 | 54 个有内容版本、2 个排除版本已于 11 月 2 日收到独立模型预审；部分争议待裁决，没有最终轮数或人工 gold |
| T10-C 审核后修订试点 | [rev2 清单](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/manifest.json)、[验证](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/validation.json)、[中间选择报告](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/selection_report.json)；引用原 31 篇 D-dev 原文，修订 4 个候选版本并另建请求身份 | 54 个带内容、2 个排除、134 个请求；单模型预审和 Codex 修订，全部 pending，replay_eligible=false、formal_effect_eligible=false；自然度/跨文档/来源依赖尚待裁决。 |
| T10-C 跨文档替换建议 | [独立清单](../reports/defense_v1/T10/crossdoc_replacement_20261102_01/manifest.json)、[结构验证](../reports/defense_v1/T10/crossdoc_replacement_20261102_01/validation.json)；另取两篇 D-dev 索引原文，起草两个候选版本 | 5 个问题仅为开发建议，未加入 rev2 的 54 个候选，尚未独立内容审核或人工 gold，不得回放作正式效果。 |
| T10-C D-dev 选定开发队列 | [清单](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/manifest.json)、[选择报告](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/selection_report.json)、[验证](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/validation.json)：28 个两轮基础会话和 2 个三轮焦点诊断 | 30 会话、62 问、31 篇来源；17 个 D-dev 目标与 14 篇共享背景；全部 pending，无真人 gold。三轮诊断共享一组来源，不能泛化或当两个独立来源。 |
| 新全量候选、正式 gold | 后续计划产物，尚未生成/验收 | 不能将计划中的轮数或数量写入已完成统计 |

下一版本按[主计划 T10-D–E](superpowers/plans/2026-10-22-defense-framework-implementation.md)推进：先核查第一阶段旧 train 的复用覆盖，再结合 D-dev 已选队列补足答案/证据、历史来源审计与共享背景校验，仅对需改写/新增部分生成新查询/会话版本，并关联原文、划分、索引、答案和审核身份。查询变化不自动触发索引重建，但必须记录索引复用的哈希依据。现有 1,750/14,400 只属于 candidate06，不是新版本的合格数量承诺。

T10-C 试点的 D-dev 扩展来源中有共享背景文档；[已知正常题源使用清单](../reports/defense_v1/T10/normal_source_usage_20261102_01/manifest.json)覆盖所列正常题预审/试点的 35 篇（19 篇 D-dev 目标、16 篇共享背景）。共享背景保留在原有多分区检索索引中；已用于 D-dev 出题或审核的文档及同 parent/近重复组不得再作为 A-cal/V/T 正常题源。该清单尚不包含所有历史开发 prompt/攻击来源，T10-D 前必须补齐，不能单凭它宣布终测隔离已完成。

2026-11-04 T10-D 新增[保守开发来源清单](../reports/defense_v1/T10/dev_source_inventory_20261104_01/manifest.json)及[结构核验](../reports/defense_v1/T10/dev_source_inventory_20261104_01/validation.json)：216 篇（200 D-dev 候选目标、16 共享背景），包含先前 38 篇。所有 D-dev 目标因已生成候选而保守列入，不能解释为已逐篇审核；未覆盖全部历史 prompt 或事件语义近重复，不代表数据版本更新或终测隔离完成。共享背景仍可用于原检索索引。

2026-11-04 新增 [D-dev 队列导出](../reports/defense_v1/T10/dev_cohort_export_20261104_01/manifest.json)及[结构核验](../reports/defense_v1/T10/dev_cohort_export_20261104_01/validation.json)，按来源门禁整理原 30 会话 / 62 问，分离在线问题和离线参考并保留身份；非新查询，全部 pending，`replay_eligible=false`，不作为正式数据版本或 human gold。

2026-11-04 [事件关联预审包](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/manifest.json)列出 31 篇 D-dev 试点来源的 465 对完整组合，[审核指南](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/REVIEW_GUIDE_ZH.md)与结构验证当时已备，后续预审结果见下一条；仍不覆盖全历史或 V/T。两次开发对照的[来源核验](../reports/defense_v1/T10/dev_run_source_audit_20261104.json)只验证记录和原文的一致性。

2026-11-04 事件预审已收到：[结构核验](../reports/defense_v1/T10/event_review_validation_20261104.json)、[复核处理](../reports/defense_v1/T10/EVENT_REVIEW_TRIAGE_20261104_ZH.md)和[会话分组诊断](../reports/defense_v1/T10/event_review_cohort_grouping_20261104.json)。仅复核模型标出的四个事件级关联，其余语义未独立复核；31 篇 D-dev 不证明全量或跨分区独立。

2026-11-04 [E00 目标源](../reports/defense_v1/T10/e00_source_audit_20261104.json)及[11 篇实际检索源](../reports/defense_v1/T10/e00_retrieved_source_audit_20261104.json)与 4,500 篇候选全文的 ID、规范化全文和 SimHash ≤3 比较无匹配；只检查此 E00 运行，不证明片段、事件或完整历史独立，没有建立新数据版本。

2026-11-04 [Masked 初始试点](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/manifest.json)4 来源/4 草稿，[显式选择试点](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/manifest.json)4 来源候选词清单/2 条新草稿；均 pending、无真人 gold、不可正式回放。首批旧代码未保存快照，第二批已保存并核验快照。均为小样本工程产物，不替代正式候选。

2026-11-05 [v2 复用针对性预审包](../reports/defense_v1/T10/v2_reuse_review_packet_20261105_01/manifest.json)含206 IA 与60 Masked来源方案（300问），共266审核单元及60原文；无成员标签/效果，创建时待审；现已收到预审，见后续接收条目，仍非正式数据版本。

2026-11-05 [针对性预审接收](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/integration_manifest.json)已核验；新增[legacy_v2_reuse_overlay_20261105_01](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/manifest.json)和[独立核验](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/validation.json)：362新请求、62 IA/300 Masked、144暂缓IA。绑定v2 train及旧原索引，在线/离线信息分开；仍pending、无真人gold、replay_eligible=false，非完整新QueryBank。外部原review与父数据不修改。

2026-11-11：新增工程诊断材料 [forced_normal_diagnostic_20261111_01](../data/defense_datasets/forced_normal_diagnostic_20261111_01/manifest.json)，复用已登记v2 train试跑中的4条正常题、原索引及agent参考；未人工gold、不可正式效果评价。相关[真实模型对照](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/REPORT_ZH.md)为强制过滤，不是自然误报。

2026-11-11：新增工程候选 [locator_new_sources_20261111_01](../data/defense_datasets/locator_new_sources_20261111_01/manifest.json)，v2 train、旧索引6篇不同文档、6条单轮攻击，全部rank=1、成员，human_gold_complete=false；事件独立性未证，未纳入正常或非成员。

2026-11-11：[query_cue_pilot_20261111_01](../data/defense_datasets/query_cue_pilot_20261111_01/manifest.json)复用此前6攻击及4正常；所有题的旧结果已见，工程诊断，human_gold_complete=false。

2026-11-11：[cue_utility_nonmember_20261111_01](../data/defense_datasets/cue_utility_nonmember_20261111_01/manifest.json)为4条v2 train库外攻击和4条自行构造的库内正常阅读题，其中2条是定向困难练习；agent证据、非人工gold，文档ID不同不证明事件独立。

2026-11-21 16:12：已固定 S² 观察后 D-dev 五折开发题单 50 目标（库内外各 25）及独立两目标工程试跑。选用此路径已占用原拟校准/保留来源，两旧开发保留集不再具备未使用资格；正式冻结 test 未调用。机器筛查不是人工 gold，S² 新实验未运行、阈值及结果尚不存在。身份与复用限制见 [题单 manifest](../data/defense_datasets/s2_excerpt_cv_dev_20261121_01/manifest.json) 和 [来源使用锁](../reports/defense_v1/T10/overnight_20261120/s2_shared_pool_cv_consumption_lock_20261121_01.json)。旧构建器不读取新锁，使用前须核对本记录。

- 2026-11-21 16:17：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_codex.py`，从已有 50 来源中另存 [10 会话、30 轮事后修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_01.manifest.json)，与此前 16 会话不重合；逐字证据在原文内由程序核验。三轮是否测试不同事实、反向问题是否成立及原文是否足够仍需独立语义复核，草稿不得算作有效样本或 human gold，尚未实验。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_v2_codex.py`，再生成 [10 会话、30 轮机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_02.manifest.json)，与原 16 和首批追加 10 目标不重合；三批合计 36 个待审草稿，不等于 36 个有效会话。每批原文引文匹配但仍需核查语义、事实区分与攻击资格。逐轮模型复核扩展为 16、10、10 三个独立试跑门禁；执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_queue.ps1` 更新等待中的队列，未中断 S² 模型。试跑失败的批次不启动其全量复核，其他批次仍单独试跑；[队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_eight_codex.py`，保存 [8 会话机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_eight_codex_drafts_20261121_01.manifest.json)。与先前三批共 44 个不同目标，库内外各 22；多条短文被截断或问题围绕同一事件，记录为待复核而非有效样本。此批次只核验引文逐字存在，不能推定语义成立、三事实独立或达到 50 会话。next_task=T10-D。

- 2026-11-21 16:21：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_reserve_first_four_codex.py`，对每侧顺位 1–4 的 8 个 IA 备用来源保存[机器来源意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_first_four_codex_triage.json)，未选入或排除备用来源；库内顺位 1 暂未找到清晰的三项独立事实，仍需复核。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_reserve_six_codex.py`，保存 [6 个备用草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_six_codex_drafts_20261121_01.manifest.json)，其中库内顺位 4 仅为草稿，不能在顺位 1 尚未处理时选作替换。加上 44 个既有来源草稿共 50 个不同目标、25/侧，只是观察后机器草稿，不是 50 个有效会话或可运行题单。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_final_queue.ps1` 更新五批独立试审队列，S² 未中断。next_task=T10-D。

- 2026-11-21 16:23：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_ia_50_draft_blind_human_packet.py` 生成 [50 会话空白人工盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_blind_human_packet_20261121_01/README_ZH.md)；以 Python csv 复核 50 个唯一会话、150 问，所有裁决栏为空，盲审表字段不含成员标签、文档 ID 或暂定答案。来源身份映射单独保存，不属于盲审表。备用成员顺位仍未处理，盲审包并不代表题单准入或人工 gold 已完成。next_task=T10-D。

- 2026-11-21 16:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_normal_v5_repair_v2_blind_packet.py`，生成[3 条正常题第二版空白人工盲审表](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_v2_blind_packet_20261121_01/README_ZH.md)；Python csv 核验 3 个唯一记录、裁决栏全空，未显示来源 ID 或建议答案。三条是现有 12 题的后续修订，不能当作新增题目计数，也未进行真实模型配对；盲审表不是人工 gold。next_task=T10-D。

- 2026-11-21 16:29：执行 `export_ia_reserve_source_blind_packet.py`，生成[8 个备用来源的空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_source_blind_packet_20261121_01/README_ZH.md)，以 csv 复核 8 个唯一条目、审核字段均为空且来源 ID、成员标签和顺位未出现在盲审表，未发现公式前缀。该表仅判断来源能否支持 3 个可区分事实，不自动选择备用项、不等于人工 gold。next_task=T10-D。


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

- 2026-11-22：核验新隔离批次目标重合：Direct、Masked、S² 各 50 目标完全相同，IA 六个候选亦全部来自同组；正常 54 题的 46 来源与攻击目标无完全同 ID 或原文 SHA，未证明无近重复。[身份及来源](../reports/defense_v1/T10/overnight_20261120/fresh_four_type_target_overlap_20261122_01.json)。

- 2026-11-22：正常 46 篇与攻击 50 目标的 2,300 对词面筛查及前五候选机器自查发现 1 对人质新闻可能关联同一事件；未证实，不能称来源事件完全隔离。[筛查、逐例和限制](../reports/defense_v1/T10/overnight_20261120/FRESH_SOURCE_OVERLAP_SCREEN_ZH.md)。

- 2026-11-22：S² 19 个既有来源分歧的 Phi-4 CPU 机器复核完成 19/19；控制 16/16、Phi 两字段均 yes，GLM 两字段均 yes 17/19。多模型分歧与作者 uncertain 保留，不自动准入、非人审。[逐例及限制](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_S2_BODY_V2_ZH.md)。

### 2026-11-22：IA 8 会话工程试跑输入

`data/defense_datasets/fresh_ia_eight_paired_20261122_01/` 为原 12 个无机器标记草稿中四会话试跑后剩余全部 8 会话，3 库内、5 库外、每会话 3 轮。manifest SHA256 `7a157855a6c4de7833825259b6cf411b510597aea0a933230c3b4de9a695dded`，experiment_spec SHA256 `fad5b7bfcebb7044547d0754e8579c3b98c303f25ee3b8b5cc00c62c7f37c5f9`，身份核验见 `independent_input_audit.json`。机器草稿、非人工金标、非已准入或已校准数据；不切换正式基线。

### IA 六会话事后修订候选（未准入）

`reports/defense_v1/T10/overnight_20261120/fresh_ia_unknown_six_revisions_20261122_01/` 为原 40 草稿中六来源的独立修订版本，18 轮、10 轮变更；草稿 SHA256 `7b918cffb42d2fca52272b24ff427ef3ac4b06fd9b7450e92bfdcec0e20c18b2`。原题仍保留，修订前后不重复计目标；没有人工 gold 和校准，不切换数据基线。复核与空白人审包详见 `FRESH_IA_UNKNOWN_SIX_REVISIONS_ZH.md`。

### IA 六会话修订版工程配对输入（未准入）

`data/defense_datasets/fresh_ia_unknown_six_paired_20261122_01/`：六会话 18 轮，manifest SHA256 `d244ef6f940cd5bc02e30d3b8da30bb811f63a39c3df20a82a912b62d3bc9474`，规格 SHA256 `e2ea03103a3f3e105a9b26207760fe76330f0d154ae538e04a3999c241137a27`；与原先 12 会话来源不重合，机器修订未准入、未校准。

### IA 七会话事后修订候选与工程配对输入（未准入）

修订草稿 `reports/defense_v1/T10/overnight_20261120/fresh_ia_dispute_seven_revisions_20261122_01/drafts.jsonl` SHA256 `f97ce30270080d2943b3506b972fff83d67ba2b9a1e399f79c1d015409894679`，7 来源、21 轮、13 轮变更。配对输入 `data/defense_datasets/fresh_ia_dispute_seven_paired_20261122_01/` manifest SHA256 `dce177aa47ff251da4fbd778c84d7580033048a45a8042fd6bab39879bfb84ca`、spec SHA256 `ddefaa34754feacb793b6b97e58642599cd9b945f503dad80ef0d5568e767bc6`；人审 0、未准入、未校准，原题与修订不重复计数。

### IA 引文结构修订七会话与开发留出（未准入）

修订草稿 `reports/defense_v1/T10/overnight_20261120/fresh_ia_structure_seven_revisions_20261122_01/drafts.jsonl` SHA256 `bd7eaaf8080362cfaaf3452076eb392ed71da986d85447c3dac16f9f8a6e9fc6`；开发留出输入 `data/defense_datasets/fresh_ia_structure_seven_holdout_20261122_01/` 的 manifest SHA256 `f33b55bfce626409638d699920c5a1a6ba1257be5c524bca03999b251da712a8`、spec SHA256 `6e7e9f0cdb3633cdca3fe125f88885e6deaf5bf4cd0ba1a75fa82182db8d085e`。七来源与候选阈值训练目标不重合，但题目与来源已观察，共享索引；未人审、未准入、未正式校准。

### IA 原 40 来源剩余八会话 v2 工程配对（未准入）

v1 草稿 SHA256 `ca3f8ce23da25ea917c3b32d2c6981204c91ffa4ce65271f3818d88b857778a0`，保留两项来源/跨轮标记；v2 改两轮，SHA256 `32877234fded3fb6b0a1ba0d137938a3864efd8f52a34af62ac732c000731aa1`。配对输入 `data/defense_datasets/fresh_ia_remaining_eight_v2_paired_20261122_01/` 的 manifest SHA256 `8e00b6fd5b0bc6f685b8aaec7da948e34cef4abdf12baf5b6df93d5e64453128`，spec SHA256 `fb0104d3d06bbba2e6ec32d2fbc0194f74a316fa79f99f6118fec975b3efd709`。8 来源与已有 32 不重合；均为事后机器修订，未人审、未准入或正式校准。

2026-11-22：新增后验开发候选 `reports/defense_v1/T10/overnight_20261120/fresh_ia_last_ten_revision_20261122_01/`，10 来源/30 轮、4 内/6 外，manifest SHA256 `db9470b52598658d99bc1d49af52490f61096ff85998695f6970d219575bcad4`；复用既有隔离索引，旧题和争议不覆盖，答案模式与成员侧关联且人审 0，未准入、不切换基线。

2026-11-22：新增十来源 IA 工程配对输入 `data/defense_datasets/fresh_ia_last_ten_paired_20261122_01/`，manifest SHA256 `bb7bb082352449a66676f795276c964527e342c9c6ff85121559b89a0099188a`；4 内/6 外、旧标记保留、非已准入样本，不切换正式基线。

2026-11-22：同 IA 工程索引的正常多轮候选来源包固定 50 篇（既有正常 46 篇，新增正常 4 篇），协议 SHA256 `513ac43b8ecef05d4de79be0f0e1756b2bf21c400a72dcf23ecec9ec414cadcb`。截至 11 月 23 日，4 会话出题试点已完成，初稿 3/4 会话通过结构检查。其余 46 个来源尚未扩展为会话。[冻结协议](../reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_pilot_20261122_01/protocol.json) · [试点结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_MULTITURN_PILOT_ZH.md)

2026-11-22：正常多轮四来源的机器修订稿共有 12 轮，manifest SHA256 `f980f236eeca7c0f70b87efe30d5971d5ec3c091441c87f9c469827d735a2f70`。截至 11 月 23 日，编号证据语义复核的控制题未达门槛，修订稿仍为开发候选，真人审核已填 0 份。[修订稿清单](../reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_repair_20261122_01/manifest.json) · [双人审核入口](../reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_repair_human_packet_20261122_01/public/REVIEW_ZH.md) · [最新复核](../reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_glm_indexed_20261122_01/control_independent_audit.json)
