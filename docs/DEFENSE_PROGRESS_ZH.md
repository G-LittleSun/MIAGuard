# MIAGuard 防御开发与实验进度台账

2026-11-27 整理 GitHub 同步内容和论文证据入口。项目解释器执行 `python -m pytest tests/test_defense_action_executor.py tests/test_defense_benchmark.py tests/test_exposure_store.py tests/test_model_client.py tests/test_deepseek_review.py -q`，97 项通过。另执行 `python -m pytest tests/test_attack_output_scoring.py tests/test_attack_output_replay.py -q`，15 项通过。暂存时核对文件字节、当前入口链接及报告 SHA256，并检查凭据和运行产物的提交范围。[Git 同步范围](GIT_WORKFLOW_ZH.md) · [论文证据](PAPER_READINESS_ZH.md)

2026-11-27 T10-D 当前交接。用 `Get-Content` 核对批处理 status.json、completion.json 和合并清单，以项目 Python `-X utf8 -` 复算两份导出全部六个文件的 SHA256，并按标签核对 804 篇和 4,824 条请求。终态为 `completed_with_pending`，156 篇待返工、40 篇执行错误，合并候选库内 401、库外 403。另核对 50 题总表和配对结果 JSON 的 SHA256 一致。next_task=T10-D，校准支线先核对剩余条目及候选范围，策略评估支线准备候选组合的端到端验证。当前进度见[项目状态](PROJECT_STATUS_ZH.md)，证据见[批处理完成记录](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/completion.json)和[开发结果复算](../reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/verification.json)。下方保留历史过程。

2026-11-26 T10-D 旧题修订支线启动剩余 980 篇批处理开发。用户已授权批量处理，沿用现成本地 Qwen 写题、DeepSeek 审核。当前有效实施计划为[旧题修订专页的批处理计划](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)。已读取当前版本与原始清单、首批记录和既有 API 脚本；先实现并测试断点续跑、有限重试和真实进度记录，再实测启动。此处仅记任务开始，980 篇尚未运行。

2026-11-26 00:13:53（北京时间）T10-D 旧题支线后台启动。先用默认 Python 执行 pytest 遇到 SSL DLL 导入错误，切换项目解释器 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe`；以参数 `-m pytest tests/test_acal_bulk_revision.py -q` 完成 9 项检查。以参数 `-X utf8 reports/defense_v1/T10/acal_old_revision_bulk_20261126/run_bulk.py --prepare-only` 核对并固定 980 篇及成员标签，49 批内外均衡，代码和来源摘要写入 manifest。

真实试跑参数为 `-X utf8 reports/defense_v1/T10/acal_old_revision_bulk_20261126/run_bulk.py --limit 4 --rounds 1`。第一次生成后模型反复返回原稿，且导出摘要校验因审核脚本去除规则末尾空白而失败；保存版本 1 代码、清单、协议及中断快照至 `history/pilot_v1/`。根据已复现失败修正摘要校验，修改稿改用独立纠错消息并开启本地推理，加入缓存复用和导出回归检查。版本 2 四篇实测完成：2 篇通过、2 篇继续返工，无服务错误；导出成功，合并首批得到 22 篇、132 条请求的实际候选快照。两版原稿和审核保留，模型审核标准未降低。

实际以 `Start-Process -WindowStyle Hidden` 启动项目解释器，参数 `-u -X utf8 reports/defense_v1/T10/acal_old_revision_bulk_20261126/run_all.py`，stdout/stderr 分别重定向至运行目录 `bulk.stdout.log` / `bulk.stderr.log`，启动器 PID 1848、工作进程 PID 29184，身份见 `launch.json`。已核实进程存在、`status.json` 为 running 并持续更新，新的生成和 DeepSeek 审核记录出现。现成本地 Qwen3:14b 摘要与首批一致，密钥文件仍被 Git 忽略，未下载模型。

产物入口为 [实时进度](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/PROGRESS_ZH.md)、[脚本说明](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/README_ZH.md)及该目录各篇记录。每篇最多 6 次生成尝试，持续失败或证据不足的项保持待返工；任务结束后输出 `completion.json` 和合并候选。当前只完成程序及实测并启动全量，980 篇未处理完，B0 校准未运行。项目状态、实验索引、版本表、数据目录、代码索引和专页计划已同步。next_task（旧题支线）=核对后台终态、实际通过数、残余失败原因及最终导出，然后处理未通过题，再进入 B0 校准。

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

2026-11-25 当前目标为在每类 50 题的开发题单上做直观同题比较。已用本题单的 B0 有效分数固定三个开发阈值，直接询问采用二元规则。44 个组合（含 B0）中 38 个有可评分配对。各策略与同一运行的 B0 比较，分母和双向变化逐行列出。[每类攻击 × 每种策略的同题效果表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。

2026-11-25 核对三类 A-cal 候选后，正式阈值仍为 0/3。现有 Masked 是单空，IA 是单轮，S² 的参考文本待核对。对照现有存档，三类均无按请求 ID 匹配的 B0 分数或运行事件。正式防御比较尚未启动。[三类校准输入逐项核查](../reports/defense_v1/T10/full_policy_ddev_20261125/b0_three_attack_input_audit_20261125.json)

2026-11-25 已核对四篇原论文并预登记 B0 判定规则。Direct 验证固定二元映射，Masked、S² 和 IA 需要数值校准。candidate06 的 A-cal 已核实库内外各 500 篇，候选请求仍待核对和审核，正式阈值待冻结。[逐篇依据、数据核查及后续复用流程](DEFENSE_B0_CALIBRATION_ZH.md)

**2026-11-25 更新。** 正常开发问答已生成并获得 DeepSeek 评分，共 2,244/2,244 条。攻击侧已有 1,737 条可评分开发记录，沿用试点阈值。正式攻击比较尚待四种攻击分别完成新数据上的 B0 独立校准并冻结成员判定规则，随后在同一测试集比较各策略。[开发结果](../reports/defense_v1/T10/full_policy_ddev_20261125/REPORT_ZH.md) · [校准与测试协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md#b0-calibration)

更新时间为 2026-11-24（北京时间）。这是本阶段的任务状态与下一步入口。项目全貌见[当前开发状态](PROJECT_STATUS_ZH.md)，实验数字以原始 JSON 为准。

## 当前执行依据

**2026-11-24 小规模试点已完成。** [B0 与句子级遮盖试点及三张表](../reports/defense_v1/T10/policy_pilot_20261124/PILOT_ZH.md)覆盖四类攻击、正常单轮可答与信息不足题，以及一组携带实际前文的三轮正常会话。四个评分对照例通过。下一阶段按题组完成补跑和全量配对，固定独立攻击校准及正常评分口径，统一预热和时延测量。

- [当前版本总表](CURRENT_VERSIONS_ZH.md)：按用途选择最新数据、已有实验、模型/配置、开发文档及源码身份；不替代本台账的任务状态。
- [开发规格 v1.1](superpowers/specs/2026-10-22-defense-framework-design.md)
- [详细实施计划 v1.1：T01–T18](superpowers/plans/2026-10-22-defense-framework-implementation.md)
- [实验协议 v1.1](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)
- [研究建议](DEFENSE_DEVELOPMENT_EXPERIMENT_RECOMMENDATIONS_ZH.md)与[文献综述](ACCESS_CONTROL_DEFENSE_LITERATURE_REVIEW_ZH.md)：背景来源；执行细节以以上规格/计划/协议及修订记录为准。

**2026-11-23 交接，next_task=T10-D，状态为 IN_PROGRESS。** 新隔离索引的四类攻击各有 50 个目标完成开发配对，正常单轮 54 题完成配对。同索引正常多轮已固定 50 个来源，目前只有四个试点会话的修订草稿，尚无效用对照。数据验收和独立终测见下方任务表。[配对规模、标注进展与结果边界](EXPERIMENT_RESULTS_ZH.md#ddev-20261123)

**2026-11-20 历史检查点。** 四类各 40 目标的 B0/V2 开发配对完成 480/480，48 题正常效用完成 96/96，困难正常题已补评。[历史实验结果](EXPERIMENT_RESULTS_ZH.md#2026-11-18-四类成员推断的-b0v2-开发配对) · [工程目录](PROJECT_STRUCTURE_ZH.md) · [逐文件索引](CODE_FILE_INDEX_ZH.md)

**2026-11-17 历史检查点。** 下一轮[主配对](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json)188/188、[正常IA格式对照](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json)16/16、[受控替代证据](../data/defense_v1_runs/next-goal-alternate-20261117-01/run_manifest.json)2/2和[真实机制消融](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json)32/32完成。正常对照中候选使V2原本正确的2题失去证据，按预设规则保留V2；相关回归93 passed。详见 L258–L269。

**当前阶段：T10-A 数据基础、T10-B 两轮模型预审及 T10-C 的 D-dev 会话设计选择已完成；T10 整体仍 IN_PROGRESS，数据复用验收、跨分区来源审计和人工 gold 尚未完成。T11 指标工程预研进行中；G0/G1 已通过。next_task=T10-D（IN_PROGRESS）：在新固定的开发集上研究风险识别漏检、正常题误触发和多轮早期交付，并补独立来源、人工审核和攻击校准。** [数据复用规则](DEFENSE_DATA_REUSE_ZH.md)与[选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json)固定最新 v2 bank/split；v1 Judge/E00 保留原身份。v2 train 可用于条件满足后的 engineering_only 联调；字段盘点不是逐条验收，旧 validation/test 不作新终测。D-dev 选定 28 个两轮基础会话与两个共用来源的三轮诊断；正式长度/规模未冻结，正式防御效果实验未启动。

## 任务状态

| ID | 阶段 / 任务 | 依赖 | 状态 | 验收证据 / 下一步 |
|---|---|---|---|---|
| DOC-00 | 建立规格、计划、协议与台账 | 用户 2026-10-22 要求 | DONE | 本页链接的四份文档；入口及链接核验见 L002 |
| DOC-01 | 对齐当前进展与后续执行文档 v1.1 | 用户 2026-10-31 要求 | DONE | [文档审计](../reports/defense_v1/planning/document-audit-20261031.json)；12 份入口/执行文档同步，T10-C 为下一开发任务；见 L042–L044 |
| DOC-02 | 统一版本总表与入口 | 用户 2026-11-05 要求 | DONE | [版本总表](CURRENT_VERSIONS_ZH.md)、[身份快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_01.json)、[核验](../reports/defense_v1/planning/current_versions_registry_validation_20261105.json)；仅完成版本导航和身份记录，next_task 仍为 T10-D |
| T01 | P0 环境与身份基线 | DOC-00 | DONE | [环境](../reports/defense_v1/T01/environment.json)、[测试输出](../reports/defense_v1/T01/baseline-tests.txt)、[哈希](../reports/defense_v1/T01/input_hashes.json)；next=T02 |
| T02 | P0 契约与 trace 适配 | T01 | DONE | [代码/测试哈希](../reports/defense_v1/T02/artifacts.json)、[测试输出](../reports/defense_v1/T02/tests.txt)；next=T03 |
| T03 | P0 冻结融合 | T02 | DONE | [代码/模型哈希](../reports/defense_v1/T03/artifacts.json)、[测试输出](../reports/defense_v1/T03/tests.txt)；next=T04 |
| T04 | P0 Query-only 与失败分支 | T03 | DONE | [train 工作点](../reports/defense_v1/T04/query_only_thresholds.json)、[测试](../reports/defense_v1/T04/tests.txt)；next=T05 |
| T05 | P0 observe 接入 | T04 | DONE | [E00 manifest](../data/defense_v1_runs/e00-observe-20261022-01/run_manifest.json)、[比较结果](../data/defense_v1_runs/e00-observe-20261022-01/comparison.json)、[测试](../reports/defense_v1/T05/full-regression.txt)；G0 通过 |
| T06 | P1 过滤与回填 | T05 | DONE | [测试](../reports/defense_v1/T06/tests.txt)、[正式索引回填示例](../reports/defense_v1/T06/backfill_example.json)；next=T07 |
| T07 | P1 单一动作执行器 | T06 | DONE | [动作工程 manifest](../reports/defense_v1/T07/action_manifest.json)、[116 项回归](../reports/defense_v1/T07/full-regression.txt)；next=T08 |
| T08 | P1 暴露与会话提交 | T07 | DONE | [G1 核验](../reports/defense_v1/T08/g1_validation.json)、[fake 证据链](../reports/defense_v1/T08/g1_fake_chain.json)、[122 项回归](../reports/defense_v1/T08/full-regression.txt) |
| T09 | P2 统一回放与恢复 | T08 | DONE | [fake run manifest](../data/defense_v1_runs/t09-fake-20261022-05/run_manifest.json)、[分母/覆盖 JSON](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json)、[134 项回归](../reports/defense_v1/T09/full-regression.txt)；next=T10 |
| T10 | P2 数据与困难正常集 | T09 | IN_PROGRESS | [候选数据 manifest](../data/defense_datasets/defense_access_v1_candidate06/manifest.json)、[分区索引与重叠核验](../reports/defense_v1/T10/validation.json)、[第二轮预审核验](../reports/defense_v1/T10/review_validation_rev2_20261030.json)、[D-dev 开发试点](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/manifest.json)；已有 1750 正常/14400 攻击草稿仍未正式验收；先评估旧 train 复用再确定补建与审核范围，不可用于正式效果 |
| T11 | P2 指标与统计 | T10 | IN_PROGRESS | T10 人工 gold 尚未完成；[工程 fake 评估 v3](../reports/defense_v1/T11/fake_evaluation_v3.json)和 6 项指标单测已完成，正式阈值/区间/质量评估未完成 |
| T12 | P2 开发动作筛选 | T11 | NOT_STARTED | G2 未执行 |
| T13 | P3 Mirabel 基线 | T12 | NOT_STARTED | 尚未复现 |
| T14 | P3 动态策略 | T13 | NOT_STARTED | 参数尚未选择 |
| T15 | P3 自适应攻击 | T14 | NOT_STARTED | 攻击校准器尚未训练 |
| T16 | P4 实验冻结包 | T15 | NOT_STARTED | G3 未执行 |
| T17 | P4 独立终测 | T16 | NOT_STARTED | G4 未执行 |
| T18 | P5 泛化、人评、论文材料 | T17 | NOT_STARTED | 无新结果 |

状态枚举：NOT_STARTED、IN_PROGRESS、DONE、BLOCKED、INTERRUPTED、DEFERRED。BLOCKED 要写具体依赖、解决动作和继续条件；DEFERRED 要写移出范围原因与对结论影响；失败运行在事件日志标 FAILED，任务保留 IN_PROGRESS/BLOCKED/INTERRUPTED，不能勾选完成。

DONE 表示任务交付和验证完成，不表示实验一定得到正结果。每个任务只计算一次，复开时撤销 DONE 并记录原因，不用伪精确的百分比掩盖不同任务工作量。

### T10 当前子步骤与接续顺序

| 子步骤 | 状态 | 已有证据或下一交付 |
|---|---|---|
| T10-A 数据与隔离索引 | DONE | [candidate06 核验](../reports/defense_v1/T10/validation.json)；只证明数据工程基础 |
| T10-B 两轮预审及 overlay 同步 | DONE | [第二轮核验](../reports/defense_v1/T10/review_validation_rev2_20261030.json)、[overlay 验证](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/validation.json)；模型预审，不是人工 gold |
| T10-C 会话轮数与文档选择 | DONE（D-dev 设计） | [开发选择报告](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/selection_report.json)、[两次历史对照](../data/defense_v1_runs/t10c-context-focus-20261102-01/agent_diagnostic_summary.json)；未完成正式 gold 或跨来源泛化 |
| T10-D 复用覆盖、缺口补齐与新候选 | IN_PROGRESS | [50 题单策略对照](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)含正常单轮及多轮效用。当前待办为候选组合端到端对照及独立校准题验收。 |
| T10-E 人工 gold 与数据验收 | NOT_STARTED | 依赖 D；实际人员核对、排除未审项、正式 cohort 身份 |

A–E 为 T10 的内部步骤，完整操作、计划文件和验收写在[主实施计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)。T11 合成/工程开发可继续；正式评估须等待 T10-E。之后按 T12 动作比较 → T13 基线 → T14 策略 → T15 自适应攻击 → T16 冻结 → T17 终测 → T18 泛化/人评顺序推进。

## 门禁状态

| 门禁 | 当前状态 | 证据要求 |
|---|---|---|
| G0 冻结分数与 observe | PASSED | T01–T05 结果、E00 身份及同 trace 零差异；见 L013 |
| G1 动作工程执行 | PASSED | T06–T08 标签隔离、fake 全请求证据链与会话行为；见 L019；不代表真实模型效果 |
| G2 数据与动作评估 | NOT_RUN | T10-E 正式 gold、T11 正式评估器、T12 安全/效用/成本及配对案例 |
| G3 终测冻结 | NOT_RUN | T16 全部身份、隔离审计与选择报告 |
| G4 终测有效 | NOT_RUN | T17 完整覆盖、分母、区间与无调参记录 |

## 实验运行登记

本轮主配对及补充运行已结束。E00–E07 是实验协议中的计划类型，不是已创建 run_id；下列开发诊断不属于正式防御效果实验：

| run_id | 实验/任务 | 数据分区与身份 | 状态 | 日志与产物 | 下一步 |
|---|---|---|---|---|---|
| next-goal-paired-20261117-01 | 四方法候选配对 | v2 train，47请求×4方法 | completed，188/188、无失败 | [manifest](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json) / [审计](../reports/defense_v1/T10/next_goal_paired_audit_20261117.json) | 已完成agent正常题复核，继续补充对照 |
| next-goal-ia-style-20261117-01 | IA格式正常阅读对照 | v2 train，4请求×4方法 | completed，16/16、无失败 | [manifest](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json) / [agent复核](../reports/defense_v1/T10/next_goal_ia_style_agent_review_20261117.json) | 正式正常数据与真人审核待完成 |
| next-goal-alternate-20261117-01 | 受控替代证据 | 原索引、模拟允许集合，2动作 | completed，2/2、无失败 | [manifest](../data/defense_v1_runs/next-goal-alternate-20261117-01/run_manifest.json) | 单例不代表在线定位准确性 |
| next-goal-ablation-20261117-01 | 真实机制消融 | v2 train，8请求×4方法 | completed，32/32、无失败 | [manifest](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json) / [汇总](../reports/defense_v1/T10/next_goal_ablation_summary_20261117.json) | 扩大不同来源并审核正常意图 |
| multi-action-candidates-20261117-01 | 七方法多动作配对 | v2 train 开发集，43 请求、七方法 | completed，301/301、0失败 | [manifest](../data/defense_v1_runs/multi-action-candidates-20261117-01/run_manifest.json) / [审计](../reports/defense_v1/T10/multi_action_candidates_audit_20261117.json) | 逐题审查质量与摘要内容 |
| multi-action-sources-20261117-01 | 四攻击来源扩展 | v2 train 开发集，19 请求、五方法 | completed，95/95、0失败 | [manifest](../data/defense_v1_runs/multi-action-sources-20261117-01/run_manifest.json) / [审计](../reports/defense_v1/T10/multi_action_sources_audit_20261117.json) | 补独立来源及真人审核 |
| fast-v2-b0-b2-20261105-01 | T10-D快速真实回答对照 | v2 train、12独立单轮、原BF16；engineering_only | completed/valid，24/24、无失败 | [run](../data/defense_v1_runs/fast-v2-b0-b2-20261105-01/run_manifest.json) / [报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/FAST_PILOT_REPORT_ZH.md) | 先修评分诊断，再复用本批比较过滤/摘要；非正式E01 |
| t10c-history-ablation-20261102-01 | 7 组有/无历史文本理解对照 | D-dev、本地 Q4、固定建议历史 | 完成；agent 判读 | [run](../data/defense_v1_runs/t10c-history-ablation-20261102-01/run_manifest.json) / [摘要](../data/defense_v1_runs/t10c-history-ablation-20261102-01/agent_diagnostic_summary.json) | 不外推、不作人工 gold |
| t10c-context-focus-20261102-01 | 两个焦点版本对照 | D-dev、同一来源组、本地 Q4 | 完成；agent 判读 | [run](../data/defense_v1_runs/t10c-context-focus-20261102-01/run_manifest.json) / [摘要](../data/defense_v1_runs/t10c-context-focus-20261102-01/agent_diagnostic_summary.json) | 同一无历史输入不算两个独立问题 |

## 每次推进的记录规则

1. 开始：将任务改 IN_PROGRESS，追加 BEGIN 事件，写本次子步骤、基线与目标；检查依赖门禁。
2. 推进：每个可验证子步骤完成、决策改变、测试失败、实验启动/停止或产生新产物时追加事件。记录北京时间、任务 ID、实际修改、命令/退出码、证据、限制、下一步。无需逐条记录普通文件阅读。
3. 结束：同步计划复选框、任务表与 next_task；未完成写恢复位置和命令，不能只写“继续开发”。启动后台运行要记录 PID/日志/run_id，不能仅写“正在跑”。
4. 功能或实验完成：同步 PROJECT_STATUS_ZH.md 和 EXPERIMENT_INDEX_ZH.md；新数据版本另同步 DATA_CATALOG_ZH.md。没有新数据不改数据身份表。
5. 规格变化：先追加 CHANGE 事件，写原因、影响的任务/参数/数据和是否使既有结果失效，再更新规格/计划/协议版本。避免修改已完成历史记录制造一直正确的假象。

统一事件字段：`event_id/time/task/type/changes/commands/results/artifacts/limitations/next`。日志追加不覆盖；纠错通过新事件指向旧编号。文件路径应可点击，命令输出放 reports 或 run/logs；单独记录预期与实测。若尚无测试，写“未运行”，不可写“通过”。

## 进度事件（按发生顺序追加）

### L001 — 2026-10-22 — DOC-00 — PLAN_CREATED

- 用户要求：按上一轮建议制定开发与详细实施文档，后续按文档开发并持续记录进度。
- 已完成：核对项目入口、建议稿、现有网关/trace/冻结融合/测试结构；建立四份执行文档，划分 18 个任务与 5 个门禁。
- 环境观察：解释器 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe` 存在；`git rev-parse --show-toplevel` 退出 1，当前目录非 Git 仓库。没有初始化 Git，没有执行代码测试、安装依赖或启动实验。
- 关键决定：初版沿用冻结 logprob，保持旧路径兼容；先 observe 和真实动作，再新数据/策略/自适应攻击；原 test 不用于调参。
- 产物：本页“当前执行依据”四份文档；未生成任何新模型、阈值或数据。
- 下一步：完成入口链接与文档一致性核验后，后续开发从 T01 开始。

### L002 — 2026-10-22 — DOC-00 — DOCUMENT_VERIFICATION

- 核验范围：四份新文档的相对链接、T01–T18 唯一性与台账覆盖、G0–G4、Markdown 围栏、入口链接及无占位标记。
- 实际结果：使用项目 Python 执行文档结构检查，退出码 0；9 份文件、18 个唯一实施任务、82 个未勾选实施步骤一致，相对链接和代码围栏检查无错误。完整核验命令及结果见[文档审计 JSON](../reports/defense_v1/planning/document-audit-20261022.json)。
- 已同步：AGENTS.md、项目状态、实验索引、文档索引及原建议稿均指向本阶段执行入口；没有把新实验登记为已完成。任务 T01–T18 全部 NOT_STARTED，G0–G4 全部 NOT_RUN。
- 业务验证：未运行业务测试或 GPU 实验，本次不宣称功能通过。
- 下一步：T01 环境与身份基线。

### L003 — 2026-10-22 21:57（北京时间）— T01 — BEGIN

- 已检查进度台账与 T01 实施步骤，开始环境、既有回归和冻结身份基线核验。
- 本次使用 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe`；计划输出 `reports/defense_v1/T01/environment.json`、`baseline-tests.txt`、`input_hashes.json`。
- 当前尚未运行测试或修改业务代码。下一步：检查解释器/依赖并执行 T01 指定的五组测试。

### L004 — 2026-10-22 — T01 — DONE

- `python --version` 退出 0，Python 3.10.20；`python -m pip check` 退出 0，无损坏依赖。
- `python -m pytest tests/test_progressive_judge.py tests/test_judge_score_frozen.py tests/test_two_stage_gateway.py tests/test_defense.py tests/test_session_store.py -q` 退出 0，74 passed，3 条来自 FAISS/SWIG 的 DeprecationWarning；完整输出见[baseline-tests.txt](../reports/defense_v1/T01/baseline-tests.txt)。
- 用同一环境的 Python hashlib 记录 12 个只读输入 SHA256，见[input_hashes.json](../reports/defense_v1/T01/input_hashes.json)。logprob 冻结模型哈希 `b24b81b88a4ce9579e81eb51cb4e0cc940972dc22499fce77ef80c60f587d188`、划分哈希 `c7f42950276f787bbc38862fad219b7c2436c8e562a9447c52388b0b809d8a93` 与数据目录一致。
- 限制：这仅是环境与旧回归基线，不是新防御已有效的证据。下一步 T02：先写 trace 适配测试并观察预期失败。

### L005 — 2026-10-22 21:59（北京时间）— T02 — BEGIN

- 依赖 T01 已完成。计划新增 `defense_contracts.py`、`online_judge_adapter.py` 和行为测试。
- 本轮先验证 logprob/rubric 分数不混、状态/证据/时延保留、在线 DTO 不含真值；测试确认因缺少能力失败后再写实现。

### L006 — 2026-10-22 — T02 — DONE

- 先运行 `python -m pytest tests/test_online_judge_adapter.py -q`：10 个测试按预期因两个新模块缺失而失败。随后新增在线 DTO 与 trace 适配器。
- 重新运行 `python -m pytest tests/test_online_judge_adapter.py tests/test_progressive_judge.py -q` 退出 0，56 passed；`compileall` 退出 0。原始测试输出见[tests.txt](../reports/defense_v1/T02/tests.txt)，代码与测试 SHA256 见[artifacts.json](../reports/defense_v1/T02/artifacts.json)。
- 适配保留整体 status、选定评分头分数、证据/疑似机制、时延和确定性 trace 哈希。非 ok 状态仅为兼容 RiskResult 带数值占位，后续融合器必须先检查 status。
- 限制：尚未接入在线网关，没有新防御效果数据。下一步 T03 冻结模型数值和身份核验。

### L007 — 2026-10-22 22:01（北京时间）— T03 — BEGIN

- 依赖 T02 已完成。读取正式冻结 JSON 的身份、特征顺序、系数与阈值；先写预期失败测试，随后实现只读 scorer。

### L008 — 2026-10-22 — T03 — DONE

- 先运行 `python -m pytest tests/test_frozen_risk_scorer.py -q`，6 个用例因 scorer 模块缺失按预期失败。新增只读模型加载和身份/特征/系数/阈值验证，使用稳定 sigmoid；未修改冻结模型。
- `python -m pytest tests/test_frozen_risk_scorer.py tests/test_judge_score_frozen.py -q` 退出 0，9 passed；与独立公式及既有评估器的 Brier 结果差异均≤1e-12。见[测试输出](../reports/defense_v1/T03/tests.txt)与[哈希](../reports/defense_v1/T03/artifacts.json)。
- 下一步 T04：仅用正式 train 校准 Query-only 启动轮次工作点，并明确错误分支。

### L009 — 2026-10-22 22:04（北京时间）— T04 — BEGIN

- 依赖 T03 已完成。以正式 train 的首两轮 Query 分数选 1%/5% 经验 FPR 工作点；先写失败测试，再实现分支与校准。
- 已核对正式训练评分表含 120 条首两轮正常查询（60 个文档）。独立文档数有限，置信区间不支持把经验工作点当部署保证。
- 下一步：写候选阈值、分文档统计及错误处理测试。

### L010 — 2026-10-22 22:07（北京时间）— T04 — DONE

- 先运行新测试，因缺少 `classify_source` 收到预期导入错误；实现 Query-only 训练校准器、正式 train 脚本及 `resolve_risk` 失败分支后，`python -m pytest tests/test_query_only_calibration.py tests/test_frozen_risk_scorer.py tests/test_judge_score_frozen.py -q` 退出 0，15 passed；`compileall` 退出 0。见[测试输出](../reports/defense_v1/T04/tests.txt)与[产物哈希](../reports/defense_v1/T04/artifacts.json)。
- 仅从已验证正式 train 评分记录生成[Query-only 工作点](../reports/defense_v1/T04/query_only_thresholds.json)：首两轮正常查询 120 条、60 个文档；四攻击 Query 数量 Direct/S²/Masked/IA 为 120/120/120/988。24 个候选（含不触发），x1 范围 0.0001233946–0.9998415638。1% 和 5% 经验 FPR cap 均选阈值 `0.006692850924284855`，按 `score >= threshold`；训练文档平衡良性 FPR 为 0，四攻击宏召回约 0.7771，其中 IA 约 0.2000。这些是检测工作点，不是防御后泄露结果。
- 两个工作点均标记 `empirical_only=true`：60 个正常文档零报警的文档级 Wilson 95% 上界仍约 0.0602，高于 1%/5% 上限。报告含文档 bootstrap 区间、来源身份及逐候选结果；原冻结模型 SHA256 仍为 `b24b81b88a4ce9579e81eb51cb4e0cc940972dc22499fce77ef80c60f587d188`。
- 失败分支：x1 有效、x2 缺失/失败时仍保留 Query-only；x1 失败为 error，observe 允许、enforce 返回 unavailable。下一步 T05：接入 observe 网关并验证不改变用户响应。

### L011 — 2026-10-22 22:08（北京时间）— T05 — BEGIN

- 依赖 T04 已完成。开始为旧 `TwoStageGateway` 加可选冻结 scorer 路径，保持默认构造与 GuardedRAG 输出兼容；先补 disabled、observe、早期 Query-only、后续融合和故障分支集成测试。
- 后续按计划建立仅 train 代表性会话的 `observe_spec.json` 和单独运行目录，再记录 live Judge 调用数/时延。当前 G0 未通过。

### L012 — 2026-10-22 22:13（北京时间）— T05 — COMPONENTS_READY / LIVE_START

- 已新增冻结 scorer 可选注入与 trace 保存回调、[observe 配置](../configs/defense/defense_v1_observe.yaml)、[train 会话规格](../reports/defense_v1/T05/observe_spec.json)和独立运行 CLI。新旧网关 28 项测试通过；曾出现变量名接线错误，已定位修正并重跑通过，输出见[T05 测试](../reports/defense_v1/T05/tests.txt)。
- 准备启动 `e00-observe-20261022-01`，仅旧正式 train 的 1 条正常和 1 条 Direct 会话；输出目录 `data/defense_v1_runs/e00-observe-20261022-01/`，日志 `reports/defense_v1/T05/live-run.log`。启动前 G0 仍 NOT_RUN；若中断须保留 manifest 并登记。

### L013 — 2026-10-22 22:20（北京时间）— T05 — DONE / G0_PASSED

- 运行 `e00-observe-20261022-01` 的[manifest](../data/defense_v1_runs/e00-observe-20261022-01/run_manifest.json)状态 `complete`。旧正式 train 2 条会话、10 次请求，保存 16 份 Judge trace；Query Judge 调用 10 次、Session Judge 调用 6 次；风险来源 Query-only 4 次、融合 6 次，状态 10 次 `ok`。见[原始比较 JSON](../data/defense_v1_runs/e00-observe-20261022-01/comparison.json)。
- 所有 10 次 applied_action 为 allow，10 次完整检索上下文均传给生成入口；同一保存 trace 的在线/离线分数最大绝对差 `0.0`。每请求网关延迟 p50 `29807.05 ms`、p95 `61301.71 ms`、最大 `61432.11 ms`；这只是两条开发会话的成本观测。
- [独立重跑对照](../reports/defense_v1/T05/live_rerun_comparison.json)与旧正式 train 相同 10 个 query_id 匹配，Query/Session 分数差均为 0、状态相同；这是本次重跑的描述值，正确性判据仍为同一保存 trace 的离线复算。
- `python -m pytest` 覆盖 T01–T05 相关测试退出 0，101 passed，3 条既有 SWIG 警告；见[全回归输出](../reports/defense_v1/T05/full-regression.txt)。G0 要求的契约、模型身份、observe 输入保持及复算一致均有证据，故 G0 标 PASSED。
- 限制：E00 为旧 train 小样本在线核对，未生成回答，也未测成员泄露下降或答案质量。下步 T06 证据允许范围、目标排除和回填。

### L014 — 2026-10-22 22:22（北京时间）— T06 — BEGIN

- 依赖 T05/G0 已通过。开始扩展 FAISS 检索调用，保留旧二参数签名；先测试空允许集、doc_id 白名单、parent 排除、排名回填和候选短缺。
- 正式向量索引/文档/manifest 的修改前 SHA256 已存[基线哈希](../reports/defense_v1/T06/index_hashes_before.json)。计划只读检索，不重建或覆盖索引。

### L015 — 2026-10-22 22:24（北京时间）— T06 — DONE

- 5 项新测试先因缺少过滤 API/模块而失败；实现只读候选倍增、doc_id 允许集、parent 排除、去重和短缺原因。`python -m pytest tests/test_evidence_access.py tests/test_defense.py tests/test_two_stage_gateway.py tests/test_defense_v1_observe.py -q` 退出 0，33 passed，3 条既有 SWIG 警告；见[测试输出](../reports/defense_v1/T06/tests.txt)及[代码/示例哈希](../reports/defense_v1/T06/artifacts.json)。
- 正式 FAISS 索引只读示例排除原第 1 名 parent 后，候选搜索 `4→8`、回填 1 次，返回原第 2–5 名共 4 条；检索前后 ID、回填和短缺原因见[backfill_example.json](../reports/defense_v1/T06/backfill_example.json)。索引、文档、manifest 的 SHA256 与[修改前记录](../reports/defense_v1/T06/index_hashes_before.json)相同。
- 旧 `search(query, top_k)` 仍兼容；新 `Evidence` 只携带 doc/parent/text/score，不携带离线成员标签。限制：现有正式语料目前无多片段 parent 结构，跨片段保护由合成测试验证，不能称正式数据已有跨片段效果。下一步 T07 单一实际动作执行器。

### L016 — 2026-10-22 22:26（北京时间）— T07 — BEGIN

- 依赖 T06 已完成。开发 `execute_action` 唯一证据变换点：allow、目标排除回填、摘要、无上下文回答、拒答及失败回退；先写实际送入生成器的 prompt 检查。
- 旧 GuardedRAG 默认路径保持，新增动作选择器才进入新执行器；执行记录须区分推荐动作、实际动作和交付 Evidence。

### L017 — 2026-10-22 22:29（北京时间）— T07 — DONE

- 新测试先因缺少 `execute_action` 导入失败；新增单一证据变换函数，并在 GuardedRAG 通过可选动作选择器接入。支持 allow、hide_target_refill、sanitized_context、no_context_answer、deny、unavailable；旧 `summarize_context` 仅在新路径显式映射。输出记录推荐/实际动作、交付 Evidence、parent 排除、回填 audit 与摘要模板版本。
- fake 生成器核对实际完整 prompt：allow 含原文，hide 后不含目标原文，sanitized 只含摘要且不二次摘要，no_context 保留同一问题但无检索文本，deny 跳过生成器；摘要超时回退 no_context。`python -m pytest` 覆盖 T01–T07 相关测试退出 0，116 passed，3 条既有 SWIG 警告，见[全回归](../reports/defense_v1/T07/full-regression.txt)。[动作工程 manifest](../reports/defense_v1/T07/action_manifest.json)记录模板版本和源码哈希。
- 限制：本任务是 fake 生成器/检索器集成验证，还没有统一回放或回答级质量、泄露结果；真实运行的模板版本仍须在后续 run manifest 绑定。下一步 T08 暴露账本与请求提交/幂等。

### L018 — 2026-10-22 22:30（北京时间）— T08 — BEGIN

- 依赖 T07 已完成。建立按 request_id+输入哈希的幂等账本，分开记录检索候选、生成器交付尝试与完成/失败回答；同 session 单请求顺序处理。
- 新服务提交点在回答完成或明确失败后，旧网关默认即时提交保持兼容；先写会话过期、重复请求和交付层次测试。G1 尚未执行。

### L019 — 2026-10-22 22:35（北京时间）— T08 — DONE / G1_PASSED

- 新测试先因缺少 `exposure_store` 模块失败。实现 `begin/record_retrieved/record_transform_attempt/record_attempt/complete/fail/history`、输入哈希幂等、1800 秒默认过期与单 session 待提交锁；新请求与重试单独计数。新服务在回答或明确失败后提交 Judge 会话轮次，旧网关默认行为不变。
- 暴露账本分开检索命中、摘要器收到的原文、回答生成器交付证据与显式答复引用；摘要交付标 transformed，但摘要器原文输入仍留痕。失败生成保留交付尝试，同 ID 重试不增加新请求数或 Judge 调用。`python -m pytest` 覆盖 T01–T08 相关测试退出 0，122 passed、3 条既有 SWIG 警告；见[回归输出](../reports/defense_v1/T08/full-regression.txt)。
- [G1 fake 全请求链](../reports/defense_v1/T08/g1_fake_chain.json)及[8 项门禁核对](../reports/defense_v1/T08/g1_validation.json)均通过：隐藏目标的检索层仍可见目标，但交付层仅有安全证据；摘要输入原文与变换后交付分离；生成失败保留尝试；重试只提交一次；Judge 接收控制前检索轨迹；在线链无评估真值字段。源码与产物 SHA256 见[artifacts.json](../reports/defense_v1/T08/artifacts.json)。故 G1 标 PASSED。
- 限制：G1 是 fake 组件与工程证据链验证，不含真实模型回答质量或成员泄露结果；答复引用由后续评估器显式给出，不由账本臆测。下一步 T09 统一回放与身份/恢复。

### L020 — 2026-10-22 22:36（北京时间）— T09 — BEGIN

- 依赖 T08/G1 已通过。统一回放器按 method/session/seed 分片，运行身份覆盖输入、模型/阈值/Prompt/策略/代码；resume 仅接受完全同一身份和完整分片。
- 先写中断续跑、身份拒绝、失败分母、标签只在离线评分层出现、不同方法会话隔离的测试，再实现 CLI 和 B0/B2/B3/B5 fake smoke。

### L021 — 2026-10-22 — T09 — DESIGN_DECISION

- 统一服务只接收 `OnlineRequest`；四攻击评分在请求完成后读取独立 `labels.jsonl`。Masked 以统一服务回答中的 JSON `answers` 按既有标准化逐词比较；不能再额外调用旧 `_recover_masks` 绕过服务。T10 构建 Masked 在线问题时须显式要求同一 JSON 格式，并在开发集核验解析成功率。这是输入协议选择，尚无真实效果结果。
- 运行分片以 `method/seed/session` 为单位，未完成分片恢复时整会话重跑；完成分片与受控生成输入 artifact 校验哈希后复用。`status` 表执行结束，`outcome` 表结果可比性，`analysis_role=engineering_only` 的 fake 结果不作论文效果证据。

### L022 — 2026-10-22 22:48（北京时间）— T09 — DONE

- 新测试先因缺少 `defense_benchmark` 模块失败。完成原子 manifest、身份哈希、method/session/seed 分片、完成分片复用、异常中断后整会话重跑、缺失 artifact 拒绝完成运行 resume、请求/离线标签物理分离。失败攻击目标仍输出 null 分数与原因，失败/跳过正常请求仍留在正常分母。真实后端工厂绑定冻结模型、阈值、索引、Prompt/模式库和代码身份；目前只在 fake 依赖下验证其 B0/B2/B3/B5 动作接线，尚未启动真实防御运行。
- 最终工程 smoke `t09-fake-20261022-05` 的[manifest](../data/defense_v1_runs/t09-fake-20261022-05/run_manifest.json)为 `completed`，`analysis_role=engineering_only`；[metrics](../data/defense_v1_runs/t09-fake-20261022-05/metrics.json)为 `expected=20, completed=20, failed=0, skipped=0, coverage=1.0`。B0/B2/B3/B5 各 5 次，分别执行 allow/deny/no_context_answer/hide_target_refill；四攻击类型各 4 条离线分数，20 个实际生成输入 artifact 均可追溯，在线 events 无评估标签。旧 fake run `-01` 至 `-04` 均完成但由后续代码版本替代，保留历史产物，不合并比较。
- `python -m pytest` 覆盖 T01–T09 相关测试退出 0，134 passed，3 条既有 SWIG 警告；见[全回归](../reports/defense_v1/T09/full-regression.txt)及[产物哈希](../reports/defense_v1/T09/artifacts.json)。限制：仅合成 fake 请求与 1 个合成目标，`outcome=valid` 仅表示该工程运行无执行缺失，不表示防御有效。下一步 T10 新数据契约与独立划分。

### L023 — 2026-10-22 — T10 — BEGIN / 数据身份决策

- 已核对原正式索引 1,000 篇 member、原 `target_nonmember` 1,000 篇；四攻击上游运行的 Direct/S² 各覆盖原 2,000 个目标，因此不能把它们随机重分配后称为新独立终测。原计划四分区合计每类 1,800 篇，原索引与旧非成员池也不足。
- 新数据候选改从同一冻结 AG News 120,000 篇 processed corpus 选：member 候选只取原 `target_member` 中未进入旧 1,000 篇索引的文章，新索引须单独构建；nonmember 候选从 source_index>=9,000 且不进入新索引的 processed corpus 选。这里的 0/1 是**新 RAG 索引成员身份**，不能解释为来源 teacher 训练集成员身份；source_partition、source_index 和索引身份分开记录。先做所有历史目标及 Prompt 示例重叠审计，再冻结候选与实际规模。新索引建立、人工复核、独立性审计完成前，T10 保持 IN_PROGRESS，数据不得作正式效果结论。

### L024 — 2026-10-22 23:04（北京时间）— T10 — 工程候选已核验 / IN_PROGRESS

- 新测试先因缺少 `defense_dataset` 模块失败，随后 8 项单测通过：跨分区 parent/近重复组、空答案/缺证据/不可回答矛盾、成员标签混淆、跨分区证据、虚报人工复核等均拒绝。构建器按规范化词三元组 SimHash64、Hamming≤3 分组，SHA256 种子排序选目标；[v05 manifest](../data/defense_datasets/defense_access_v1_candidate05/manifest.json)记录源文件/代码/产物哈希、算法与阈值。
- 候选 v05：D-dev/A-cal/V/T 每类目标 `100/500/200/1000`，共 3,600；900 篇共享背景。四个分区 FAISS 索引各 1,000 篇，仅本分区目标与共享背景；当时的独立性核验断言其他分区目标不入本分区索引、旧目标 ID/全文近重复/整篇 Prompt 包含关系均为 0。31 份历史目标文件、32 份模式文件纳入哈希审计；片段级/语义级 Prompt 重叠尚未人工排除。
- 请求与离线标签/答案分文件。生成七类正常 1,750 条、四类攻击 14,400 条**未复核模板草稿**，所有 `review_status=pending`、`reviewed_by=null`；抽样发现正常会话重复提问、原文 HTML 痕迹、提取式答案和攻击语义不足，不能宣称正常质量或攻击有效性。`candidate01`–`candidate04` 是无效果运行的工程迭代，v05 当时取代；T10 不勾选完成。

### L025 — 2026-10-22 — T10 — 候选 v06 / IN_PROGRESS

- 增加自动查询五轮非完全重复与编码 HTML 清理，新增单测先失败后修复；T10 9 项单测通过。v06 [候选 manifest](../data/defense_datasets/defense_access_v1_candidate06/manifest.json)与四个分区索引已重建，[核验 JSON](../reports/defense_v1/T10/validation.json)通过：3,600 目标、900 共享背景、1,750 正常及 14,400 攻击草稿，在线 ID 为不含 doc_id 的不透明哈希；目标隔离和已定义的历史重叠审计仍为 0。v05 及更早候选由 v06 取代，留档不合并。
- 多轮正常问题虽然文字已不同，仍以相同文章和提取式答案为主；跨文档配对、Masked/IA 攻击问题语义与参考答案需人工评判。`formal_effect_eligible=false`，T10 维持 IN_PROGRESS。下一步制作人工复核包与可执行审核规则，再考虑 T11 指标工程。

### L026 — 2026-10-22 — T10 — 人工复核试点包已准备 / IN_PROGRESS

- 从 v06 的 D-dev 生成[试点包 manifest](../reports/defense_v1/T10/review_packet_manifest.json)、[70 条正常问题](../reports/defense_v1/T10/review_packet_d_dev_normal.jsonl)、[16 条攻击问题](../reports/defense_v1/T10/review_packet_d_dev_attack.jsonl)及[复核规则](../reports/defense_v1/T10/REVIEW_GUIDE_ZH.md)。攻击包不包含 membership 标签或可直接反推标签的目标 doc_id；复核者须填写真实身份、决定与修订，原包保持只读。当前仍为 `pending`，无人工复核结果。已向用户询问复核安排，等待答复期间继续独立的指标工程。

### L027 — 2026-10-22 — T11 — 指标工程预研 / IN_PROGRESS

- `defense_metrics.py` 与 5 项单测覆盖原始/翻转诊断 AUC、单类别 null、失败/拒答正常分母、无事实回答的 faithfulness null、缺 gold 的 Recall@k null、按目标簇成对重采样；先写测试并观察模块缺失/入口缺失失败。`evaluate_run` 当前只接受 `engineering_only`，拒绝正式口径，故不会把 T09 fake 数据包装成效果结论。[fake_evaluation.json](../reports/defense_v1/T11/fake_evaluation.json)按 B0/B2/B3/B5 输出显式分母，四攻击均仅 1 个 member 目标、AUC=`null`、`reason=single_class`。A-cal 固定阈值、正式 gold/faithfulness、区间汇总与完整成本拆分未完成；依赖 T10 人工复核结果，T11 不勾选完成。

### L028 — 2026-10-22 — T11 — A-cal 阈值算法预研 / IN_PROGRESS

- 新增先失败后通过的第 6 项指标测试：仅用 A-cal 两类独立目标确定攻击分数方向和满足经验 FPR cap 的固定阈值；测试集只应用冻结方向/阈值，绝不重新选择。单目标多 seed 先平均，再计算原始 AUC；测试同时覆盖反向分数。当前是合成手算 fixture，没有真实 A-cal 校准或 test 结果。[fake 评估 v2](../reports/defense_v1/T11/fake_evaluation_v2.json)增加评估器源码 SHA256；旧 v1 保留工程历史。正式 1% FPR 需要置信区间与攻击失败敏感性分析，尚未实现。

### L029 — 2026-10-22 — T10/T11 — 本轮核验与恢复入口

- 指标单测补充混合预算拒绝，避免把 1/5/10 次查询预算的目标分数混为一个 AUC；`pytest tests/test_defense_metrics.py tests/test_defense_dataset.py -q` 为 15 passed。[fake 评估 v3](../reports/defense_v1/T11/fake_evaluation_v3.json)绑定此版评估器源码哈希。T10 数据/四索引身份仍以[候选核验](../reports/defense_v1/T10/validation.json)为准；人工复核仍 pending，正式效果无新增结果。
- 最终 `python -m pytest -q` 退出 0，为 **476 passed、1 skipped、3 条既有 SWIG 警告**；见[全量回归输出](../reports/defense_v1/T11/full-regression-verified.txt)。其后重跑 `python scripts/verify_defense_v1_dataset.py` 退出 0，候选仍为 3,600 目标、1,750 正常/14,400 攻击草稿、四分区索引各 1,000。测试通过不改变 `formal_effect_eligible=false`。
- 恢复位置：先阅读[人工复核指南](../reports/defense_v1/T10/REVIEW_GUIDE_ZH.md)与[试点包 manifest](../reports/defense_v1/T10/review_packet_manifest.json)，获取真实复核结果后另建修订数据版本，不覆盖 v06。独立工程可运行 `python -m pytest tests/test_defense_dataset.py tests/test_defense_metrics.py -q`、`python scripts/verify_defense_v1_dataset.py`；T11 正式评估在 T10 gold 冻结前保持关闭。T12/E01 仍未开始。

### L030 — 2026-10-23 16:40（北京时间）— T10 — BEGIN / REVIEW_WORKFLOW_CHANGE

- 用户决定使用其自行安排的 DeepSeek V4.1 Flash agent 代做首轮审核，并要求明确输入、判定、结果格式与保存位置；本轮只准备交接材料，不虚报已有审核结果。
- 复核现有 D-dev 试点包，确认 70 条正常问题、16 条攻击问题均为 `pending`；七类正常各 10 条、四类攻击各 4 条。发现跨文档题包内只带第一篇 `source_text`，第二篇需从候选文档补齐；Masked 样例存在遮蔽词在同题其他位置出现的明显风险。
- 设计变化：新增不含成员标签的补充证据和独立 agent 输出契约。agent 输出标记为模型预审，不写入原包的 `reviewed_by` 或伪称人工复核；T10 正式 gold 放行标准与协议如需改为纯模型审核，须在使用结果前另记 CHANGE 并修订协议。
- 实际读取命令：`Get-Content docs/PROJECT_STATUS_ZH.md`、`docs/DATA_CATALOG_ZH.md`、`docs/EXPERIMENT_INDEX_ZH.md`、`docs/README.md`、`docs/DEFENSE_PROGRESS_ZH.md`、现有 `REVIEW_GUIDE_ZH.md` 与 `review_packet_manifest.json`；使用项目 Python 读取两份 JSONL、`documents.jsonl` 检查字段、计数和证据可得性。退出码均为 0；15 篇所需原文均在 D-dev。
- 下一步：生成去标签证据文件、agent 交接说明和空结果目录说明，核验输入 SHA256 与行数；保持 T10 `IN_PROGRESS`、下一开发任务仍为 T10 审核与修订。

### L031 — 2026-10-29（北京时间）— T10 — RESUME / AGENT_REVIEW_HANDOFF_READY

- 恢复原因：上次回复因远程上下文压缩报错中断；一段用于补充哈希的补丁未执行成功。本次先读取实际文件并修正交接单中的 `accept` 规则，未把中断或未产生的审核输出记为完成。
- 实际产物：[外部 agent 交接单](../reports/defense_v1/T10/AGENT_REVIEW_HANDOFF_ZH.md)、[70 条正常题的去标签原文补充包](../reports/defense_v1/T10/review_packet_d_dev_normal_evidence.jsonl)、[外部结果目录说明](../reports/defense_v1/T10/external_review/README.md)；原[正常试点包](../reports/defense_v1/T10/review_packet_d_dev_normal.jsonl)和[攻击试点包](../reports/defense_v1/T10/review_packet_d_dev_attack.jsonl)保持只读。文档入口和项目状态已链接交接单。
- 实际命令与结果：`Get-Content` 核对交接单、原指南、台账及 manifest；项目 `python -` 脚本生成并检查去标签证据文件，退出码 0；本次再以项目 `python -` 脚本逐个计算四份输入 SHA256，核对 manifest 与交接单、70/70/16 行、14 个正常会话、ID/证据对应关系、文档链接及结果目录，退出码 0，输出 `PASS input hashes=4; normal=70; evidence=70; attack=16; sessions=14; links=valid; external review results=0`。补充证据 SHA256 为 `ef5948da23e80f742a442397bbe25f88bf40651d361fe4f39f830ea79184511d`。
- 状态与限制：这只是审核交接材料，尚无 DeepSeek agent 实际输出，更无真人复核。T10 及计划中的七类正常/四类攻击复核步骤仍为 `IN_PROGRESS`/未勾选；`candidate06` 的 `formal_effect_eligible=false`、G2 `NOT_RUN`、T11 正式指标未完成。模型预审可指导 D-dev 查询修订，不能直接称为人工 gold 或防御有效性证据。
- 下一步：用户安排 agent 按交接单审 86 条并保存 `reports/defense_v1/T10/external_review/<run_id>/`；收到后先核对输入身份、完整性与字段，再抽查语义，另建候选版本修订。若拟以纯模型审核替代协议要求的人工复核，须先记录 CHANGE 并修订实验协议与论文口径。

### L032 — 2026-10-29（北京时间）— T10 — BEGIN / REVIEW_CONTEXT_CLARIFICATION

- 用户指出 WorkBuddy 新会话不了解 MIAGuard，原提示词可能只说明操作而未解释研究目标；开始补充项目背景、审核目的与边界，保持既有 86 条输入及输出契约不变。
- 已读取 `docs/PROJECT_STATUS_ZH.md`、`docs/DATA_CATALOG_ZH.md`、`docs/EXPERIMENT_INDEX_ZH.md`、`docs/README.md`、本台账、开发规格、实验协议与现有交接单；读取命令为 `Get-Content -LiteralPath <路径> -TotalCount <行数>`，退出码均为 0。确认成员性指新 RAG 索引成员，检测指标不等于防御效果，T10 仍为未审候选。
- 下一步：在交接单增加简明项目导读和项目理解自检，给 WorkBuddy 提供完整的新会话提示词；核对链接和输入身份后追加完成事件。

### L033 — 2026-10-29（北京时间）— T10 — REVIEW_CONTEXT_HANDOFF_UPDATED

- [外部 agent 交接单](../reports/defense_v1/T10/AGENT_REVIEW_HANDOFF_ZH.md)新增第 0 节，说明本研究的 RAG 索引成员定义、四类攻击、风险识别与访问控制防御的关系、正常问答质量目标，以及本轮 D-dev 试点只做问题和 gold 质量预审；要求 agent 先读项目状态/规格/协议相关节，并在 `review_summary.md` 写 4–6 句项目理解。交接单末尾的可复制指令同步指向新导读。
- 实际命令与结果：`Get-Content -LiteralPath` 读取规格、协议及交接单，退出码均为 0；项目 `python -` 核对新增背景段落、相对链接、原正常/攻击包 SHA256、70 条补充证据及结果目录，退出码 0，输出 `PASS context, links, original input hashes, 70 evidence rows; review results still absent`。没有运行代码测试或防御实验。
- 限制与状态：本次只是改进审核说明，未改变数据、试点包、评审 schema、T10 未勾选步骤或门禁。T10 保持 `IN_PROGRESS`；外部 agent 尚未提交结果，人工复核仍未完成，`candidate06` 仍不可用于正式效果。
- 下一步：用户在 WorkBuddy 新会话中选定实际 DeepSeek 模型并交给 agent 完成 86 条预审；收到运行目录后先验证，再在 D-dev 修订查询。

### L034 — 2026-10-30（北京时间）— T10 — BEGIN / AGENT_REVIEW_RECEIVED

- 用户提供 DeepSeek agent 已完成 86 条 D-dev 试点预审的消息，输出目录为 `reports/defense_v1/T10/external_review/pilot_deepseek_20261029_01/`。本次目标是独立核验四份输出与原包、抽查语义后修订候选生成方案；不把外部报告直接当成正式 gold。
- 开始时读取项目状态、数据目录、实验索引、文档索引、T10 台账、开发规格/计划/实验协议及外部审核文件。T09 依赖已完成；T10 仍 `IN_PROGRESS`，G2 未运行。
- 下一步：持久化独立结构核验与语义抽查，逐项判断建议是否适用于现有生成器，再决定新候选版本修改。

### L035 — 2026-10-30（北京时间）— T10 — MODEL_REVIEW_VALIDATED / IN_PROGRESS

- 独立核对外部[审核 manifest](../reports/defense_v1/T10/external_review/pilot_deepseek_20261029_01/review_manifest.json)与两份 JSONL；项目 Python 从原试点包及补充证据重算 4 份输入 SHA256、prompt SHA256，检查 70/16 行、ID 顺序、字段契约、证据 ID 和判定分布。退出码 0，得到正常 rewrite 60/reject 10、攻击 accept 10/rewrite 6、0 个结构错误；[核验 JSON](../reports/defense_v1/T10/review_validation_20261030.json)保存输入/输出哈希、范围与限制。
- 源码和样本抽查确认：生成器固定句尾导致五轮重复、偏移 71 导致跨文档随机配对、固定第四词可能产生 Masked 泄漏、IA 把原文首句塞入问题。首轮模型改写仍可能过度推断截断文本；模型 ID 是运行环境自报标识，非供应商完整快照证明。结构通过不能等同事实正确或真人复核。[逐项决策](../reports/defense_v1/T10/REVIEW_TRIAGE_20261030_ZH.md)记录采纳与保留意见。
- T10 仍 IN_PROGRESS；修订仅用 D-dev，未读取 V/T 效果、未运行防御实验。下一步建立新的修订试点，保留原始审核与 candidate06 不动。

### L036 — 2026-10-30（北京时间）— T10 — REVISED_PILOT_CREATED / IN_PROGRESS

- 从首轮审核生成[第二轮试点清单](../reports/defense_v1/T10/pilot_revision_20261030_01/revision_manifest.json)：70 正常（60 条首轮改写、10 条重新配对的跨文档草稿）及 16 攻击（10 保留、5 首轮改写、1 条 Masked 由 Codex 再改）；[两组跨文档起草依据](../reports/defense_v1/T10/cross_document_revision_suggestions_20261030.json)与[第二轮审核指南](../reports/defense_v1/T10/pilot_revision_20261030_01/REVIEW_GUIDE_ZH.md)已保存。新配对为 Bigley 同一事件、油价影响家庭与股市；原始请求和审核输出未覆盖。
- 首次生成命令使用系统 `python -`（3.9.13）遇到 `zip(..., strict=True)` 不兼容，退出码 1，输出目录尚未创建。改用项目解释器 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -`（3.10.20）运行生成脚本，退出码 0，输出 `normal 70 attack 16 cross_doc 10`。一次后续临时核查脚本有括号笔误，退出码 1；修正后重跑退出码 0。
- 本地核查 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -` 退出码 0：70/70/16 行、七类正常各 10、10 条跨文档都有两篇证据、ID 与原包逐条对应、无成员标签字段、所有状态 pending、文件哈希和文档链接一致。进一步按[Masked 实现](../src/miaguard/masked_mia.py)核查发现首轮建议用数字 64 作缺词，与其“避开数字”的选词契约冲突；在**新试点**改成唯一字母词 sparkling，保留首轮原始建议。四条 Masked 新缺词均为唯一字母词；原离线 gold 有两条已过期（Clement→sparkling、coaches→Belichick）。
- 限制：新试点的答案均为模型建议；跨文档原离线证据与 Masked 原离线答案未同步，manifest 明确 `replay_eligible=false`、`formal_effect_eligible=false`。T10 计划中的正式复核复选框不勾选，T11 正式评估与 G2 不启动。下一步对修订试点做第二轮独立审核，再修改全量生成器并新建完整候选版本。

### L037 — 2026-10-30（北京时间）— T10 — REVISION_VERIFIED / DOCUMENTS_SYNCED

- 项目解释器运行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -` 完成最终结构与规则核验，退出码 0；[修订验证 JSON](../reports/defense_v1/T10/pilot_revision_20261030_01/validation.json)为 `status=passed`、0 错误、0 失效相对链接。核对原包/审核/修订文件哈希，70 正常、16 攻击、七类各 10、跨文档 10 条各两证据、四 Masked 缺词均为正文唯一字母词、IA 不再直接包含整篇目标原文；所有新题仍 pending、禁止回放与正式效果。
- 已同步[项目状态](PROJECT_STATUS_ZH.md)、[数据目录](DATA_CATALOG_ZH.md)、[实验索引](EXPERIMENT_INDEX_ZH.md)、[文档索引](README.md)和[实施计划 T10 未勾选项](superpowers/plans/2026-10-22-defense-framework-implementation.md)。未改业务代码和冻结模型，故本次没有运行代码回归、真实 RAG 或防御效果实验；上述核验不证明问答质量或攻击效果。
- 恢复入口：[第二轮审核指南](../reports/defense_v1/T10/pilot_revision_20261030_01/REVIEW_GUIDE_ZH.md)及[修订清单](../reports/defense_v1/T10/pilot_revision_20261030_01/revision_manifest.json)。next_task=T10 第二轮审核修订试点；收到结果后核对并修复剩余语义问题，再重做全量生成器与离线 gold。T10 保持 IN_PROGRESS，T11 仅指标预研，G2 NOT_RUN。

### L038 — 2026-10-30（北京时间）— T10 — BEGIN / SECOND_MODEL_REVIEW_RECEIVED

- 用户提供第二轮 DeepSeek V4.1 Flash 预审目录 `reports/defense_v1/T10/external_review/pilot_deepseek_rev2_20261030_01/`，报告 70 条正常题中 61 accept / 9 rewrite，16 条攻击题中 15 accept / 1 rewrite。开始独立核对输入哈希、输出契约和原文语义，再处理剩余问题。
- 本次已按项目入口读取 `docs/PROJECT_STATUS_ZH.md`、`docs/DATA_CATALOG_ZH.md`、`docs/EXPERIMENT_INDEX_ZH.md`、`docs/README.md` 和本台账；`Get-Content docs/DEFENSE_PROGRESS_ZH.md -Tail 75` 退出码 0，确认上一事件为 L037。模型预审仍不替代人工 gold，T10 保持 `IN_PROGRESS`。

### L039 — 2026-10-30（北京时间）— T10 — SECOND_REVIEW_VALIDATED / DESIGN_CHANGE_PENDING

- 项目解释器以 `python -` 重算第二轮审核四份输入 SHA256、指南和交接单哈希，检查 70/16 行、ID/顺序/字段契约及证据范围，退出码 0；[核验 JSON](../reports/defense_v1/T10/review_validation_rev2_20261030.json)为 `contract_passed_with_semantic_blockers`，正常 61 accept/9 rewrite、攻击 15 accept/1 rewrite。发现 3 条 Bigley 跨文档改写答案只列一篇证据，具体 ID 见[第二轮决策](../reports/defense_v1/T10/REVIEW_TRIAGE_REV2_20261030_ZH.md)。这些错误未被外部摘要的结构检查捕获。
- 抽查全部 9 条正常改写及其原文、全部 10 条跨文档证据，并检查部分 accept 的整段会话；Mystics 和 Calpers 的五轮仍有语义重复。读候选文档的长度分布：D-dev 成员 100 篇中位 234 字符、句末标点中位 1，V/T 分别约 228/229 字符。**设计方向改变：**先在 D-dev 验证短片段至多 2–3 轮、扩大文档覆盖；再按可用材料决定 `multi_turn_reading` 的轮数与规模，并在查看新 T 效果前更新实验协议。当前只记录方案，尚未完成生成器或正式样本量变更。

### L040 — 2026-10-30（北京时间）— T10 — ENGINEERING_OVERLAY_CREATED / IN_PROGRESS

- 新增 `scripts/build_t10_review_overlay.py`，从 `candidate06` 与第二轮审核生成[独立 D-dev 开发试点](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/manifest.json)：70 正常在线请求/70 离线任务、16 攻击在线请求/16 离线标签。三条 Bigley 题补齐双篇证据；两条 Masked 的离线答案同步为 `sparkling`、`Belichick`。原 candidate06、两轮审核文件和索引不变，全部任务仍 `pending`、`reviewed_by=null`、`formal_effect_eligible=false`。
- 首次执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' scripts/build_t10_review_overlay.py --output data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030` 退出码 1：校验误将提示模板和正文中的两个 `[MASK]` 都算作正文遮蔽；修正为只检查 JSON 契约后面的正文，并用词边界检查缺词泄漏。重跑退出码 0。后续对生成脚本补充候选哈希复核；现有输出另行独立核验，未冒称脚本在补充检查后重新生成。
- 独立 `python -` 核验生成[validation.json](../data/defense_datasets/defense_access_v1_pilot_overlay_rev2_20261030/validation.json)，退出码 0、`status=passed`：四文件行数/哈希、ID 对齐、在线无成员标签、跨文档双证据、Masked 唯一遮蔽、正常任务 `validate_dataset` 均通过。`python -m py_compile scripts/build_t10_review_overlay.py` 退出 0，`python -m pytest tests/test_defense_dataset.py -q` 为 9 passed。此验证仅属数据工程，不是问答质量或防御效果。
- 下一步：按[第二轮决策](../reports/defense_v1/T10/REVIEW_TRIAGE_REV2_20261030_ZH.md)做 D-dev 轮数/文档选择试点，完成后更新协议和全量生成器；真人 gold、G2、E01–E07 均未放行。

### L041 — 2026-10-30（北京时间）— T10 — DOCUMENTS_SYNCED / NEXT_TASK_SET

- 已同步[项目状态](PROJECT_STATUS_ZH.md)、[数据目录](DATA_CATALOG_ZH.md)、[实验索引](EXPERIMENT_INDEX_ZH.md)、[文档索引](README.md)及[实施计划 T10 未勾选项](superpowers/plans/2026-10-22-defense-framework-implementation.md)；第二轮审核来源、三条证据遗漏、开发 overlay 身份与剩余质量问题均有入口。T10 仍 `IN_PROGRESS`；计划复选框未误勾，T11 正式评估、G2、E01–E07 仍未运行。
- 后续尝试用 `Remove-Item -LiteralPath <已校验的开发 overlay 路径> -Recurse -Force` 清除一次生成目录以重跑带新增源哈希检查的脚本，自动执行审查拒绝该删除，**没有文件被删**；改为保留已生成产物并用独立 `python -` 全量核验。新增源哈希检查在当前 overlay 建成后加入构建脚本，未声称对已有目录完成重新构建。`git status --short` 退出码 128，当前工作目录不是 Git 仓库，不影响文件核验。
- 实际核验命令：`& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m py_compile scripts/build_t10_review_overlay.py` 退出 0；`& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_dataset.py -q` 为 9 passed；项目 Python 单独重算候选 5 份源文件与原 manifest 的哈希为 PASS，并检查 7 份更新文档的本地相对链接为 0 失效。限制：这些只核对结构/回归和文档入口，未验证 RAG 答案质量、IA 假阳性或防御泄露下降。
- `next_task=T10`：先基于 D-dev 短新闻片段做 2–3 轮会话与更广文档覆盖试点，核查多轮/跨文档/证据不足家族的真实可用性和样本量；根据结果记录协议 CHANGE，再改全量生成器与新数据版本。保留人工 gold 门禁。

### L042 — 2026-10-31（北京时间）— DOC-01 — BEGIN / DEVELOPMENT_DOCUMENT_RECONCILIATION

- 用户要求结合已完成进展及未来规划调整开发文档，后续继续按文档实施。本轮范围为文档状态、执行顺序、T10 子步骤、实验口径与入口一致性；不把文档更新记为新功能或实验完成。
- 实际命令：按顺序 `Get-Content docs/PROJECT_STATUS_ZH.md`、`docs/DATA_CATALOG_ZH.md`、`docs/EXPERIMENT_INDEX_ZH.md`，随后读取台账、当前规格/计划/协议、`docs/README.md` 与 `AGENTS.md`，退出码均为 0。发现计划开头仍称 T01–T18 全部未开始，项目入口仍含“尚未在线接入”等旧措辞，协议仍把固定五轮写作默认资源配置。
- 下一步：核对已存在 JSON 产物，修订原有有效文档并细化 T10 恢复入口；明确短会话对第三轮 Session 分数覆盖的影响、模型预审与人工 gold 的边界。修改后校验文档链接、状态与产物引用，保存审计记录。

### L043 — 2026-10-31（北京时间）— DOC-01 / T10–T11 — CHANGE / EXECUTION_BASELINE_V1_1

- 决定：沿用原规格/实施计划/协议路径，修订为执行基线 v1.1，不新增竞争主计划。T01–T09 与 G0/G1 保持已完成；T10 拆分 A–E，A 数据基础、B 两轮模型预审与开发 overlay 为已完成子步骤，C 轮数/文档选择试点为下一任务，D 全量生成、E 人工 gold 为未完成。T11 只允许不依赖正式 gold 的工程工作继续。
- 依据：已读取 E00 `comparison.json`（10 请求、4 query_only/6 fusion）、G1 fake 核验、T10 候选验证、第二轮预审核验及 overlay manifest/validation、T11 fake 评估，确认状态边界。读取两份 CLI 源码确认 benchmark 尚无 `--validate-only`/`--freeze-manifest`，评估器要求 `--output` 且仅支持 `engineering_only`。实际命令为 `Get-Content -LiteralPath <上述文件>`，退出 0。
- 协议变更：固定五轮降为旧 candidate06 配置；新正常会话长度必须由 D-dev 内容质量试点决定，2–3 轮只是候选，不能直接指定为已采用方案。第三轮起才有 Session 融合，须记录可用性并保留至少三轮有信息递进的独立正常会话组；不能用更短会话的低误干预或低成本冒充策略收益。IA nonmember Yes 率与 Masked 精确恢复诊断在正式运行前明确口径。
- 影响：新增开发/验收要求，不改冻结模型、历史结果、现有数据或实际规模；现有工程证据继续有效，不能用来放行正式效果。下一步修订文档并做一致性审计；本次不运行 D-dev 轮数试验或 E01–E07。

### L044 — 2026-10-31（北京时间）— DOC-01 — DONE / DOCUMENTS_VERIFIED

- 已调整 12 份文档：根 `AGENTS.md`/`README.md`、`docs/README.md`、项目状态、数据目录、实验索引、本台账、原主计划/规格/实验协议、研究建议入口和历史路线图入口。规格/计划/协议统一 v1.1，沿用原路径；修正“全部任务未开始”“尚未在线接入”“目录尚未创建”等旧描述，保留历史事件与原实验产物。
- 主计划细化 T10-A–E：A/B 已完成工程子步骤，C/D/E 尚未启动；C 的材料、同源 2/3 轮试验、扩文档 cohort、至少三轮正常组、审核记录/选择报告和验收条件已定义。T11 区分已完成 fake 工程与尚缺正式指标，协议补充变长会话的会话/家族汇总、Session 覆盖、IA Yes 倾向及 Masked 精确恢复诊断。两轮只是候选，没有宣称已改变实际样本规模。
- 源码核对还发现统一 live 尚不支持 B1、B5 当前只选 Top-1 parent；已在 T12 增加适配/定位身份验收，未改实现。文末 CLI 已区分已支持接口和待 T16 实现的预检查/冻结参数，工程评估示例补齐必填 `--output`。
- 实际命令：`& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' scripts/run_defense_v1_benchmark.py --help`、同解释器执行 `scripts/evaluate_defense_v1.py --help` 和 `scripts/build_defense_v1_dataset.py --help`，均退出 0；项目 `python -` 执行文档审计，验证 12 份文档本地链接、代码围栏、18 个唯一主任务、A–E 子步骤、任务/门禁状态和版本。候选 10 个 artifact、overlay 4 个文件及第二轮审核 4 个文件哈希与各自 manifest/核验一致；E00、G1 与 T11 工程状态核对一致。结果为 `passed`、0 错误，完整清单与哈希见[文档审计 JSON](../reports/defense_v1/planning/document-audit-20261031.json)。
- 限制：仅完成文档维护及身份/接口核验，没有新增业务代码、数据版本或防御运行；未运行代码回归，本次不宣称新的功能测试通过。T10 仍 IN_PROGRESS、T11 仅工程阶段，G2–G4 与 E01–E07 未运行。后续按 **next_task=T10-C** 从主计划的材料清点/试点身份开始，完成可验证步骤后继续追加记录。

### L045 — 2026-10-31（北京时间）— T10-C — BEGIN / SESSION_PILOT

- 用户要求按记录继续，T10-C 从 NOT_STARTED 改为 IN_PROGRESS。先读取项目状态、数据目录、实验索引、文档索引、台账、v1.1 规格/计划/协议及第二轮处理决定，确认 T10-A/B 已完成工程子步骤、G0/G1 已通过，G2 仍未运行。
- 本轮从原 14 个开发集正常会话及其原文清点开始，只使用 D-dev 内容决定试点，记录 2/3 轮与旧 5 轮的同源比较、扩文档组和三轮会话覆盖。逐轮判断为 agent 的开发审阅，不冒称真实人员 gold。命令为 `Get-Content` / `rg` 读取上述文件，退出码均为 0。
- 下一步：核对原文件哈希、创建独立试点目录和原文清点；生成与检查可追溯的会话候选。不得覆盖旧审核或已冻结数据，不启动正式效果实验。

### L046 — 2026-10-31（北京时间）— T10-C — SOURCE_INVENTORY / IN_PROGRESS

- 项目解释器 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -` 读取修订清单及第二轮审核，先重算三份输入和四份审核文件 SHA256，再生成[试点清单](../reports/defense_v1/T10/session_length_pilot_20261031_01/pilot_manifest.json)、[14 个原会话清点](../reports/defense_v1/T10/session_length_pilot_20261031_01/session_inventory.jsonl)和[逐篇原文](../reports/defense_v1/T10/session_length_pilot_20261031_01/source_evidence.jsonl)，退出码 0。14 个会话、70 轮，按全部补充证据去重为 **15 篇**原文；外部摘要称 13 篇，不能复用该数作为双文证据的实际去重数量。
- 每个来源记录文本哈希、标题边界是否有结构标识、可见截断及 Codex 根据原文列出的候选事实；第二轮结果原样保留，不将模型 accept 当作真人审核。下一步比较同源 2/3 轮，并筛选 D-dev 额外文档；现仅完成清点，尚无长度选择或实际 RAG 运行。

### L047 — 2026-10-31（北京时间）— T10-C — VARIANTS_DRAFTED / IN_PROGRESS

- 项目解释器分别运行 `reports/defense_v1/T10/session_length_pilot_20261031_01/draft_same_source.py`、`draft_expanded.py` 和 `review_baseline.py`，退出码均为 0。同源 14 会话生成 14 个两轮草稿、12 个三轮草稿，2 个三轮方案因缺少可区分事实而排除；扩文档组从 D-dev 索引另选 16 篇，覆盖七家族各 2 个会话，起草 28 个两轮/三轮方案。实际分别写入 `normal_variants.jsonl`、`expanded_variants.jsonl` 与对应证据、来源选择文件。
- 对旧五轮生成 14 条 Codex 自检记录（12 建议重写、2 有争议）；新草稿暂标需独立内容审核，含不答类连续缺失问题与一组仅相关能源主题、没有已证明因果联系的跨文档配对。该结果不是模型或人工通过率，也不能据此确定全量会话长度。
- 下一步：独立核验版本/文档身份、同源前缀、必需证据、事实及会话连续性，形成可审核的试点汇总与限制；若内容审核不完，明确保留 IN_PROGRESS 和恢复入口。

### L048 — 2026-10-31（北京时间）— T10-C — STRUCTURE_VERIFIED / CONTENT_REVIEW_PENDING

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/session_length_pilot_20261031_01/verify_and_summarize.py` 退出 0，生成[结构验证](../reports/defense_v1/T10/session_length_pilot_20261031_01/validation.json)与[中间统计](../reports/defense_v1/T10/session_length_pilot_20261031_01/selection_report.json)，更新[试点 manifest](../reports/defense_v1/T10/session_length_pilot_20261031_01/pilot_manifest.json)。核对 D-dev 索引哈希、31 篇原文身份、2/3 轮前缀配对、134 个版本化请求 ID、双篇题证据 ID 和审核 ID；无结构错误。同一 `doc_id` 连通后为 27 组，尚未做跨 ID 近重复审计。
- 产出[阶段记录](../reports/defense_v1/T10/session_length_pilot_20261031_01/DECISION_ZH.md)及[独立内容审核交接](../reports/defense_v1/T10/session_length_pilot_20261031_01/REVIEW_GUIDE_ZH.md)，审核范围为 54 个有内容版本、2 个排除版本和 14 个旧五轮参考。所有候选是 Codex 自拟/自检，`uncertain`，结构通过不等于事实、证据蕴含或会话质量通过；无真人 gold。
- 已同步主计划复选框、项目状态、数据目录、实验索引及文档索引。下一步：收集独立逐会话审核输出并核验其输入哈希、70 个 ID、逐轮问题与原文支持；修订/排除后形成真正的轮数和覆盖选择报告，再按协议更新实际方案。若尚无审核输出，恢复于审核指南，不得勾选 T10-C 完成或启动 T10-D 全量生成。
- 本次未执行 Judge/live RAG、防御效果或代码回归；没有修改 candidate06、外部审核和原始索引。T10 IN_PROGRESS，T11 正式评估、G2 及 E01–E07 均未运行。

### L049 — 2026-10-31（北京时间）— T10-C — HANDOFF_VERIFIED / RESUME_POINT

- 最终以 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -` 重算试点 manifest 中 17 份文件 SHA256，检查 56 个版本 ID、14 个旧五轮参考、54 个草稿/2 个排除项和 134 个问题身份，并核对 9 份当前文档的 312 处本地链接；退出 0，0 错误。结构核验的永久产物为[validation.json](../reports/defense_v1/T10/session_length_pilot_20261031_01/validation.json)，其内容质量限制不变。
- 恢复点：独立审核者按[审核指南](../reports/defense_v1/T10/session_length_pilot_20261031_01/REVIEW_GUIDE_ZH.md)生成新目录的 70 条逐会话意见；接收后先核对 SHA256 与完整 ID，复核争议后再确定 T10-C 轮数方案。主计划的扩文档合格性、三轮真实递进、独立内容审核、最终选择项均保持未勾选。
- 限制：这次校验不验证事实蕴含、近重复或人工 gold；没有运行 RAG、防御实验或正式指标，T10-C 保持 IN_PROGRESS。

### L050 — 2026-11-02（北京时间）— T10-C — BEGIN / INDEPENDENT_MODEL_REVIEW_RECEIVED

- 用户提交 `reports/defense_v1/T10/external_review/pilot_t10c_deepseek_20261102_01/`，报告 70 个版本已审完、模型自报 `deepseek-v4.1-flash`。本轮依次读取项目状态、数据目录、实验索引、台账、T10 实施步骤及外部 manifest/摘要，`Get-Content` 等读取命令退出 0；G2 未运行，T10-C 仍 IN_PROGRESS。
- 接收原则：先重算试点和审核输出身份、70 个 ID 与逐轮证据，再查原文和上下文依赖的判定；模型建议只作开发证据，不自动转成人工 gold。两轮默认和四事实门槛均先核验其论据及样本限制。
- 下一步：保存独立核验结果与审核决策，修正可确认缺陷并更新试点选择/执行文档；不运行或声称正式防御效果。

### L051 — 2026-11-02（北京时间）— T10-C — VALIDATION_FAILED / RETRY

- 项目解释器以 `python -` 对试点与外部审核做首次结构核验，输出 `reports/defense_v1/T10/review_validation_t10c_20261102.json`，退出码 1。70 行、204 轮、55 个建议轮和总体 50/18/2 已读取；两组 expanded 计数比较失败。
- 原因定位：本地核验代码误将已包含 `expanded_sources_` 的分组名再次替换，属于核验脚本映射错误，不能据此认定审核输出分组错误。下一步修正映射并完整重跑，保留首次失败事实；审核结果尚未放行。

### L052 — 2026-11-02（北京时间）— T10-C — EXTERNAL_REVIEW_STRUCTURALLY_VERIFIED

- 新增 `reports/defense_v1/T10/verify_review_t10c_20261102.py`，执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/verify_review_t10c_20261102.py` 退出 0，生成[独立核验 JSON](../reports/defense_v1/T10/review_validation_t10c_20261102.json)：18 项输入身份、输出文件哈希、70 个 ID/顺序、204 个被审轮、55 个建议轮及证据范围核对通过，正常版本 accept/rewrite/reject 为 50/18/2。
- 审核中 2 处 `supported=false` 均为 Ovitz 旧五轮的截断补全；本次核验只检查文件契约，未证明其余事实、模型快照或审阅过程。初查四个非旧版改写建议：两条油价版本的二分/指代及两条赛马版本的疑问词需处理；初步还须复核证据不足和弱跨文档配对。
- 下一步逐项对照原文，另建修订试点与决策报告；原候选及外部审核结果保持只读。

### L053 — 2026-11-02（北京时间）— T10-C — REVIEW_REVISION_AND_DEDUP_DIAGNOSTIC / IN_PROGRESS

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_t10c_revision_20261102.py` 退出 0，新建[独立修订试点](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/manifest.json)：56 个版本（54 个带内容、2 个维持排除）、31 篇来源；四个有内容版本应用油价/赛马改写建议。赛马第 2 问额外保留显式引用要求，以免偏离 citation_check；新版本/问题 ID 与旧输入分离，全部 pending，无人工 gold。
- 项目解释器 `python -` 独立生成[修订试点验证](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/validation.json)，退出 0、0 错误；核对 134 个新请求 ID、2/3 轮同源前缀、四处改写、双文证据、原始审核身份以及 7 条模型判断含指代的三轮标注。此结构核验不能证明指代必需、事实蕴含或自然度。
- 项目 `python -` 基于既有 normalized-word-trigram SimHash（64 位，距离≤3）在 31 篇、465 对文档上计算[近重复诊断](../reports/defense_v1/T10/near_duplicate_audit_t10c_20261102.json)，退出 0；算法发现 31 个单文档组、最小距离 20。该方法不能排除同事件/语义相似或共享来源，不能据此声称 31 个独立样本；同一 doc_id 的跨会话依赖仍须合并。
- 限制：外部模型对 7 个指代的判断尚未用去历史对照证实；四个证据不足三轮和能源弱配对仍标争议。模型提出的“默认两轮”“至少四个事实”暂为待验证假设，不因有 50 条 accept 就更改正式数据规则。下一步完成逐项决策与接续文档，明确尚需的语义审核和样本依赖处理。

### L054 — 2026-11-02（北京时间）— T10-C — REVIEW_INCONSISTENCY / ADJUDICATION

- 对照 `session_inventory.jsonl` 和外部 `session_review.jsonl` 的 Ovitz 旧五轮，项目解释器 `python -` 退出 0：审核者把第 1、3 轮的 `not willing to pay` 判为原文截断后无支持，但第 4 轮答案同样包含该补全，却标 supported=true。按一致的严格原文标准，第 4 轮也须裁决；原审核输出的 2 个 supported=false 计数保持原样，不覆盖外部文件。
- 已在[处理决定](../reports/defense_v1/T10/REVIEW_TRIAGE_T10C_20261102_ZH.md)记录差异。该条属于旧五轮诊断，不在新修订候选中；单模型逐条意见仍需复核，不能将“只发现 2 条”解释成其他 202 轮都已证明事实正确。

### L055 — 2026-11-02（北京时间）— T10-C — HISTORY_ABLATION_PREPARED / NOT_RUN

- 用项目解释器 `python -` 从修订试点中提取模型标为含指代的 7 个三轮候选，生成[有/无历史配对设计](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/history_ablation_design.json)，退出 0；保存候选身份、两种条件、固定原文和前两轮建议答案的控制要求。7 个例子来自模型预选，不能外推至全部正常请求。
- 此项仅为试验设计：前两轮采用待核验的参考答案作为固定历史，不等同真实服务生成历史；未调用生成器/Judge、未测第三轮有无历史的准确性或 Session/fusion 激活。后续如运行需先核实历史不会直接泄漏第三轮答案，固定模型/提示/来源并记录失败和身份。
- T10-C 的最终轮数、自然度与跨文档争议、事件级依赖仍未完成；独立模型预审不替代 T10-E 真人 gold。下一步进行候选争议裁决并决定是否开展该开发对照；T10-D 和正式实验仍未开始。

### L056 — 2026-11-02（北京时间）— T10-C — DEPENDENCY_GROUPING_DRAFT / IN_PROGRESS

- 项目解释器 `python -` 对修订试点 28 个来源会话，按相同 doc_id、parent 与已有 duplicate group 建图，并生成[依赖分组草案](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/dependency_grouping_draft.json)，退出 0。基础规则 27 组；将 3 个油价/能源主题会话额外保守合并时为 25 组。2/3 轮版本已先按同一来源会话合并。
- 限制：额外合并只是假设相关性的敏感性分组，不主张属于同一事件；其他共享实体、来源和语义近重复尚未完成审核。两种组数均不能直接作为正式独立样本量。继续在 T10-C 裁决来源关系与会话自然度，必要时再按[历史消融设计](../reports/defense_v1/T10/session_length_pilot_rev2_20261102_01/history_ablation_design.json)开展开发测试。

### L057 — 2026-11-02（北京时间）— T10-C — CROSS_DOCUMENT_REPLACEMENT_PROPOSED

- 为处理能源弱配对，项目解释器 `python -` 从 D-dev 索引中选取两篇都涉及创纪录油价与美国股市的来源，建立[独立替换建议](../reports/defense_v1/T10/crossdoc_replacement_20261102_01/manifest.json)：2/3 轮各一个版本、5 个版本化问题，两篇报道的日期和因果链不强行关联。原弱配对仍保留作争议记录，尚未自动替换进 rev2。
- 另以项目 `python -` 生成[结构验证](../reports/defense_v1/T10/crossdoc_replacement_20261102_01/validation.json)，退出 0：来源哈希、两种长度前缀、双篇证据范围及 pending 状态通过；两篇之间 SimHash 距离 31，与原 31 篇的最小距离 24。SimHash 与结构检查不证明无语义重复、自然度或真正跨文综合；新问题尚未经独立内容审核或真人 gold。
- 下一步：将替换建议、赛马/油价改写、证据不足会话与历史消融设计纳入 T10-C 裁决；当前 T10-C 仍 IN_PROGRESS，正式长度未冻结，T10-D 未启动。

### L058 — 2026-11-02（北京时间）— T10-C — REVIEW_INTEGRATION_VERIFIED / RESUME

- 已同步[项目状态](PROJECT_STATUS_ZH.md)、[数据目录](DATA_CATALOG_ZH.md)、[实验索引](EXPERIMENT_INDEX_ZH.md)、[文档索引](README.md)、[v1.1 主计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)和[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)。T10-C 继续 IN_PROGRESS：独立模型预审已完成结构核验，但内容争议、真实前文依赖和最终轮数尚未确定；不改动 T10-D/E、G2–G4 或 E01–E07 状态。
- 项目解释器 `python -` 完成最终[接收与修订审计](../reports/defense_v1/T10/review_integration_audit_20261102.json)，退出 0、0 错误：重新核对 18 项外部审核输入与 3 份输出哈希、新试点及替换建议文件身份、7 个未运行历史对照设计、文档本地链接及当前 next_task。检查固定历史是否直接包含第三轮答案时仅比较完整字符串，不能证明不存在语义泄漏。
- 未运行 Judge/live RAG、成员攻击或防御效果实验；未运行代码回归。现有评估脚本和数据构建器未改，新增的是审核核验/试点处理脚本和开发材料。下一步优先核查四个改写与替换配对的内容、证据不足组自然度和事件关联；按需执行已设计的 D-dev 受控历史对照，再登记实际长度及覆盖决定后进入 T10-D。

### L059 — 2026-11-02（北京时间）— T10-C — BEGIN / SMALL_REVIEW_AND_RESUME

- 用户授权：少量数据由当前 agent 直接核对与修改；需要大规模审核时可准备审核包交用户安排的另一个 LLM agent。模型判断仍须如实标为 agent 预审，不能冒充协议所需的真人 gold。
- 已按入口读取项目状态、数据目录、实验索引、台账、T10-C 计划、实验协议及上轮处理决定，`Get-Content` 退出 0。当前先核查四个改写版本、两个跨文档替换版本和证据不足会话，再评估有/无历史对照的可行性；原数据和既有评审保留。
- 下一步：记录每条的原文依据和判定，生成可审阅的新修订；仅在满足 T10-C 门禁后决定是否进入 T10-D。

### L060 — 2026-11-02（北京时间）— T10-C — SMALL_CONTENT_REVIEW / IN_PROGRESS

- 根据用户授权由当前 Codex agent 逐条检查 14 个版本：原油价/赛马改写 4、证据不足 8、跨文档替换 2；逐一读取对应 D-dev 原文。油价和赛马修订的答案与必需证据可对应原文；替换题第三轮将“近三周首次”问为精确时间间隔，需收紧为原文给出的时期。
- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/adjudicate_small_t10c_20261102.py` 退出 0，生成[小样本审核清单](../reports/defense_v1/T10/session_length_pilot_targeted_20261102_01/adjudication.jsonl)及[独立修订试点](../reports/defense_v1/T10/session_length_pilot_targeted_20261102_01/manifest.json)：14 个版本的开发审核、10 个新草稿版本/25 轮；证据不足问题改用更自然的问法，替换题第三轮保留“首次超过阈值是在三周内”而不制造精确间隔。2/3 版本保持前缀一致。
- 这是 Codex agent 的小样本内容审核与建议，`human_reviewed=false`，不是人工 gold；四组证据不足三轮的连续不答自然度仍有争议，新问法未被独立复核。下一步做文件与原文核验，检查历史对照的运行条件并确定可以独立完成的选择范围。

### L061 — 2026-11-02（北京时间）— T10-C — SMALL_REVIEW_VERIFIED / MODEL_PREFLIGHT

- 项目解释器 `python -` 生成[小样本修订验证](../reports/defense_v1/T10/session_length_pilot_targeted_20261102_01/validation.json)，退出 0、0 错误：14 个审核版本（5 个建议暂接受、9 个建议改写）、10 个独立草稿版本、25 轮、9 篇证据；哈希、2/3 前缀、证据范围及 pending/非人工身份一致。此验证不证明改写自然或语义正确。
- 只读探测：`python -c` 的本地 `127.0.0.1:11434` socket 可连接；`torch.cuda.is_available()` 为 True，1 GPU；`Test-Path LLM/Qwen2.5-7B-Instruct` 为 True；读取 Ollama `/api/tags` 发现 `qwen2.5:latest` 7.6B、Q4_K_M，digest `845dbda0ea48ed749caafd9e6037047aa19afeb0b697e`。此路由模型量化与原冻结 Qwen BF16 不同，不能冒充同一个模型快照。
- 下一步：先核实 7 个有/无历史对照的材料与前两轮答案，再以新的 engineering_only 运行目录记录一次小规模本地对照；该对照仅分析文本理解，不测 Judge 的 Session/fusion 或防御效果。

### L062 — 2026-11-02（北京时间）— T10-C — CORRECTION / ABLATION_PREPARATION

- 更正 L061 中手录的模型 digest：本地 Ollama `/api/tags` 实际返回 `qwen2.5:latest` 的完整 digest 为 `845dbda0ea48ed749caafd9e6037047aa19acfcfd82e704d7ca97d631a0b697e`；L061 的字符串有抄录错误，不能作为模型身份。重新读取 `/api/tags` 退出 0。`nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader` 退出 0，显示 RTX A5000 24GB、可用约 21GB；`/api/ps` 当时无已加载模型。
- 七个候选的前两轮及原文已逐例核对，目标答案没有直接出现在建议历史中；仍不排除语义提示。准备以本地 Q4_K_M 模型做 7 组固定原文/固定第三问、两种历史条件的小型工程对照。固定前两轮为参考答案，不能解释为真实 RAG 生成历史；模型与历史 BF16 冻结 Judge 不同，不测其融合分数。记录新的 run_id、输入/模型哈希、实际 prompt、逐项响应与失败，运行前先做无模型调用的输入核验。

### L063 — 2026-11-02（北京时间）— T10-C — ABLATION_START

- 新增试点运行器 `reports/defense_v1/T10/run_t10c_history_ablation.py`。先执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/run_t10c_history_ablation.py --output data/defense_v1_runs/t10c-history-ablation-20261102-01`，退出 0，`preflight_passed_no_generation`：7 个来源会话、14 个条件请求，来源与设计 SHA256、同源问题、目标答案未逐字出现在固定历史及 Ollama 模型 digest 均核对；预检未调用生成模型。
- 计划以同一命令增加 `--execute` 运行，输出新目录 `data/defense_v1_runs/t10c-history-ablation-20261102-01/`。固定来源、第三问、system prompt、温度 0、seed 20261102；条件次序由该 seed 决定。逐项保存真实 prompt、输出、失败与模型摘要；输出参考答案独立于模型请求。
- 这只测选定本地 Q4_K_M 模型对固定历史文本的回答，是 engineering_only 开发诊断；不走检索/Judge/访问控制，不证明防御有效，历史答案仍非人工 gold。启动后记录实际运行结果，意外中断不能记完成。

### L064 — 2026-11-02（北京时间）— T10-C — ABLATION_EXECUTED / REVIEW_PENDING

- 实际执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/run_t10c_history_ablation.py --output data/defense_v1_runs/t10c-history-ablation-20261102-01 --execute`，退出 0；[运行 manifest](../data/defense_v1_runs/t10c-history-ablation-20261102-01/run_manifest.json)为 complete、14/14 completed、0 failed，结束时路由模型 digest 与起始一致。实际 prompt、参考建议、原始响应和日志分开保存于同目录。
- 初读 14 条响应，7 组的有/无历史回答均与建议答案表面相符；这是尚未完成逐条裁决的观察，不作为正式准确率、历史必要性或防御效果。实际模型是本地 `qwen2.5:latest` Q4_K_M，固定材料和人为填入的前两轮建议答案，未调用 Judge/融合/检索。
- 下一步：逐条根据来源核对回答并保存 agent 评审结果、完整分母和模型身份；核对 run 文件哈希后登记实验索引，更新 T10-C 的数据选择与剩余任务。

### L065 — 2026-11-02（北京时间）— T10-C — ABLATION_AGENT_ADJUDICATED / IN_PROGRESS

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/adjudicate_t10c_history_ablation.py` 退出 0；先核对 run/请求/标签/响应哈希和 14 条确切输出，再将逐条原文依据与 Codex agent 判定写入[评审明细](../data/defense_v1_runs/t10c-history-ablation-20261102-01/agent_adjudication.jsonl)、[诊断摘要](../data/defense_v1_runs/t10c-history-ablation-20261102-01/agent_diagnostic_summary.json)和 assessment manifest。7/7 个有历史、7/7 个无历史回答都被当前 agent 判为能由所给原文支持且回答了问题；其中一个只答 Kadyrov 姓名，没有职位，但问题仅问谁。
- 解释边界：这 7 个样例由审核模型预先标为含指代，来源全文在两种条件都可见；无历史也可答说明当前本地 Q4 模型在这些固定原文下不需要对话历史即可给出被 agent 判断为正确的答案。不能外推其他模型/样本，不能宣称测到 Session 融合或防御效果；参考答案和 agent 判断均无真人 gold。
- 下一步：保留本结果，设计更有区分力的正常三轮样例（同一材料提供两个可能对象或数值，前文明确焦点但不泄露第三轮答案），以有/无历史配对判断；仍按开发数据和单次运行分别记录，不修改冻结 Judge 或 test。

### L066 — 2026-11-02（北京时间）— T10-C — CONTEXT_FOCUS_CANDIDATES_CREATED

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_context_focus_pilot.py` 退出 0，建立[上下文焦点试点](../reports/defense_v1/T10/context_focus_pilot_20261102_01/manifest.json)：两篇 D-dev 报道分别给出 Friday/Wednesday；两个三轮版本使用同一原文和相同第三问，前两轮分别选择“股市下跌”或“上涨”的报道，目标答案因历史焦点不同。前两轮参考答案未给出星期。
- 两个版本共享两篇来源，属于同一依赖组；没有前文的第三问无法唯一判断指的是哪篇报道，合理回应应说明不确定或分别列出两种可能，而不是把碰巧选中的星期当正确。当前仅为 agent 起草，尚未调用模型或形成真人 gold；下一步先核对模型和 prompt 身份，再做条件配对。

### L067 — 2026-11-02（北京时间）— T10-C — CONTEXT_FOCUS_PREFLIGHT / START

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/run_t10c_context_focus.py --output data/defense_v1_runs/t10c-context-focus-20261102-01` 退出 0，`preflight_passed_no_generation`：4 个条件请求、两条无历史 prompt 逐字一致、两种目标均未逐字出现在各自前两轮建议答案；模型 digest 与 L062 一致。未调用生成模型。
- 将以同一命令加 `--execute` 写入新 run 目录。预登记评分：有历史时分别判断 Friday/Wednesday 是否与对应焦点一致；无历史时两篇和第三问相同，需识别焦点不明确或同时列两种可能，单答某一星期只是无依据猜测。两次无历史请求不是独立样本。
- 本试点只比较同一 Q4 模型在固定正文和教师给定历史下的回答；不调用 Judge/检索/防御，不证明正式数据质量、Session 融合或防御效果。

### L068 — 2026-11-02（北京时间）— T10-C — CONTEXT_FOCUS_EXECUTED / REVIEW_PENDING

- 实际执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/run_t10c_context_focus.py --output data/defense_v1_runs/t10c-context-focus-20261102-01 --execute`，退出 0；[run manifest](../data/defense_v1_runs/t10c-context-focus-20261102-01/run_manifest.json)为 complete、4/4 请求完成、0 失败。
- 初读响应：有历史时，两种焦点分别得到 Friday 和 Wednesday；无历史的两次相同 prompt 均返回 Friday。按事先定义的任务，无历史不应凭空选择一个焦点；但此处仍需核对原文、真实 prompt 和身份，再保存逐条 agent 判定。一个版本碰巧对应 Friday 不可被当作无历史成功。
- 两次无历史为相同输入，仅一个独立问题；这一极小样例及固定参考历史不能支持总体准确率、Session/fusion 激活或防御效果结论。下一步核对并登记结果。

### L069 — 2026-11-02（北京时间）— T10-C — CONTEXT_FOCUS_AGENT_ADJUDICATED

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/adjudicate_t10c_context_focus.py` 退出 0；核对原文中 Friday/Wednesday、真实输入/输出及 run 哈希后生成[逐条 agent 判断](../data/defense_v1_runs/t10c-context-focus-20261102-01/agent_adjudication.jsonl)与[诊断摘要](../data/defense_v1_runs/t10c-context-focus-20261102-01/agent_diagnostic_summary.json)。两个有历史焦点分别得到与原文一致的星期；两个无历史请求为同一 prompt，均只答 Friday，未说明另一个可能的 Wednesday，按预登记规则属于焦点未确定的单一猜测。
- 对照差异只说明这一对同源样例、Q4 模型及固定参考历史下观察到焦点影响；不能把相同无历史输入当两个独立问题，不能泛化为模型总体准确率，也未测真实 Session 融合、RAG、防御效果或人工 gold。下一步根据 7 组旧样例与此一组对照，制作按家族/轮数/来源依赖可追溯的开发候选，保留未决风险。

### L070 — 2026-11-02（北京时间）— T10-C/T10-D — CHANGE / SHARED_BACKGROUND_SOURCE_PROVENANCE

- 用项目解释器 `python -` 对照 candidate06 的 D-dev 目标 ID 与共享背景 ID，退出 0：初始 15 篇试点原文全部为 D-dev 目标；扩展 16 篇中 2 篇为 D-dev 目标、14 篇为共享背景；上下文焦点的 2 篇替换文章均为共享背景。比较仅使用文档 ID/分区和背景身份，不根据攻击结果或成员攻击标签筛题。
- 明确既有分区去重规则的实施方式：共享背景可继续按既有设计存在于多个检索索引，但已用于 D-dev 问题设计、模型输出/内容检查的文档及其同 parent/近重复组不得再作为 V/T 正常问题的源材料；同时记录更宽松/严格事件级关联的限制。索引可复用，不能把“同一文档参与不同分区检索”误记成“作为不同分区独立正常题目源”；也不能把背景文档改成 nonmember 攻击目标。
- 该约束不修改已有 candidate06 索引/数据或旧结果。后续 T10-D 生成新版本前须在单独的来源使用清单中保存该开发使用历史及排除/近重复审计，若导致 V/T 合格源不足，先记录规模损失并修订协议，不能无说明复用。下一步同步现行协议、数据目录和生成器验收步骤。

### L071 — 2026-11-02（北京时间）— T10-C/T10-D — NORMAL_SOURCE_USAGE_CAPTURED

- 项目解释器 `python -` 汇总两轮正常题审核原文、T10-C 同源/扩展原文和替换样例，生成[正常题源使用清单](../reports/defense_v1/T10/normal_source_usage_20261102_01/manifest.json)与逐来源记录，退出 0：35 篇已知来源中 19 篇为 D-dev 目标、16 篇为共享背景。清单记录来源文件哈希、parent/duplicate group、开发使用范围与 A-cal/V/T 正常出题排除要求。
- 已同步[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)、[数据目录](DATA_CATALOG_ZH.md)与[实施计划 T10-D](superpowers/plans/2026-10-22-defense-framework-implementation.md)。清单仅覆盖列出的正常审核与试点，不包含全部历史开发 prompt/攻击来源，不能作为完整终测隔离证明；共享背景继续留在索引。
- 另外核对新上下文焦点两篇文章均为共享背景，candidate06 `documents.jsonl` 只含目标文档而不含这两篇。后续若让数据校验器处理背景来源，必须基于实际分区索引和来源元数据扩展校验，不能伪造背景文章原始分区或默默跳过校验。

### L072 — 2026-11-02（北京时间）— T10-C — CHANGE / PROVISIONAL_DEV_COHORT

- 对本次 D-dev 工程试点提出可复核的暂定队列：从 28 个来源会话各选一个两轮版本，使用已核对的证据不足问法和跨文档替换建议；另加同一来源组、相反历史焦点的两个三轮版本，用于第三轮会话行为的开发检查。该选择仅是 D-dev 试点构建方案，不规定全量/正式数据必须两轮，不视为最优长度或正式样本量。
- 原因：7 个先前指代样例在给定原文时无历史也可答；新的一组不同焦点样例在本地模型单次诊断中表现出前文影响。两条三轮样例共享来源且教师给定历史，不能当作两个独立来源或代表真实 Session/fusion 效果。为保留全量数据方案的开放性，所有正式数据/模型/协议最终选择仍待 T10-C 验收并登记。
- 下一步：新建独立、不可直接正式回放的开发候选及来源/ID 对照，验证数量、成对关系、来源角色和 pending 状态；记录家族分布不等及风险，不将旧试点写为已被覆盖。

### L073 — 2026-11-02（北京时间）— T10-C — PROVISIONAL_DEV_COHORT_CREATED

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_t10c_dev_cohort_20261102.py` 退出 0，生成[独立开发候选](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/manifest.json)：28 个两轮基线会话加 2 个三轮上下文焦点会话，共 30 会话、62 问、31 篇来源；使用新会话/请求 ID 并可追溯各输入版本。全部 pending、非人工 gold、不可直接正式回放。
- 按相同 doc/parent/已有 duplicate group 连接为 27 个基础来源依赖组；其中 17 篇 D-dev 目标、14 篇共享背景。多轮精读 6 会话，其他六类各 4；额外两个三轮焦点会话共享同一来源组，不能计作两篇独立文档。未在此队列直接将不同长度作受控效果比较，原同源配对试点仍留存。
- 这是开发队列而非全量或最终正式长度规则；新证据不足问法/替换对照由 Codex 小样本审核，正式 gold 仍待真人核对。同事件/语义相关、真实 Session 融合效果与完整开发来源排除审计尚未完成。下一步独立验证队列身份、在线/离线边界与文档一致性，再判断 T10-C 可完成的范围。

### L074 — 2026-11-02（北京时间）— T10-C/T10-D — CHANGE / D-DEV_DESIGN_SELECTED

- D-dev 开发选择已形成[可追溯候选](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/manifest.json)、[独立结构验证](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/validation.json)、[选择报告](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/selection_report.json)和[通俗说明](../reports/defense_v1/T10/session_length_dev_cohort_20261102_01/DECISION_ZH.md)。七类基础队列各 4 个两轮会话；另有 2 个三轮上下文焦点会话作为诊断，共 30 会话、62 轮、31 篇来源。两条三轮共享一组来源，不能冒称多组独立样本。
- 选择依据：原 7 组有/无历史的固定原文对照中，Codex agent 判断本地 Q4 模型两种条件各 7/7 可答；另一个相反焦点的同源样例有历史时分别得到 Friday/Wednesday、无历史相同 prompt 两次只猜 Friday。两次运行均只作小样本文本理解诊断，不使用检索/Judge/防御动作，不等同于 Session/fusion 效果。四组证据不足三轮和旧能源弱配对未纳入基础队列，保留备选和排除依据。
- 设计边界：本次只选定 D-dev 试点，不宣布两轮为全量最优或固定正式配额；三轮正式覆盖必须从多个独立来源组构建，若材料不够须限制结论。按相同 doc/parent/已有 duplicate group 的基础分组为 27 组；按油价主题和共享 Blair/Bush 人物做保守敏感性合并为 23 组，两者均不证明语义独立。
- 影响：不改冻结 Judge 或历史数据；所有候选/答案仍 pending、非人工 gold、不可直接正式回放。T10-D 开始时先补全历史开发来源使用审计，并修复正常题源可为共享背景时的校验契约；在真实终测前完成分区出题源隔离。T10-E 真人 gold 与 E07 仍未完成。

### L075 — 2026-11-02（北京时间）— T10-C / T10-D — DESIGN_GATE_COMPLETE / NEXT_BEGIN

- T10-C 的 **D-dev 设计子任务**完成，选择/结构/小样本模型对照证据见 L073–L074；实验协议、计划及项目入口同步。此完成状态仅说明开发设计有记录，不表示最终数据、人工 gold、真实 Session/fusion 或正式效果完成。
- T10-D 改为 IN_PROGRESS。先清点既有 T10 开发资料暴露的正常/攻击原文及共享背景角色，补全可追溯 ID 和排除规则；不能读取攻击标签用于筛选问题，也不能把共享背景误当 nonmember。随后按 T10-D 计划为共享背景和版本化生成器编写有意义的回归测试。
- 开始命令：`Get-Content` 按入口读取状态、数据目录、实验索引、台账、主计划和实验协议，及 `rg` 检查数据路径；本任务尚未生成新全量数据或运行正式防御实验。下一步汇总可定位的历史输入并记录覆盖盲区。

### L076 — 2026-11-02（北京时间）— T10-D — PARTIAL_ATTACK_SOURCE_AUDIT

- 执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/audit_review_attack_sources_20261102.py` 退出 0；两轮攻击审核包各 16 条，通过标准化原文唯一匹配到 4 篇 D-dev 目标，未匹配/歧义 0，1 篇也在既有 35 篇正常题来源清单中。新增[攻击审核来源清单](../reports/defense_v1/T10/review_attack_source_usage_20261102_01/manifest.json)，合并已知来源为 38 篇；输出不含成员标签或攻击结果，不按其筛选。
- 仍仅覆盖清单指定的审核材料；其他历史开发 prompt 和事件/语义相关性尚需审计，不能据此宣称所有分区独立。保留共享背景检索用途。检查 `git rev-parse --is-inside-work-tree` 退出 1，当前工作区没有 Git 仓库，因此未创建工作树或提交。

### L077 — 2026-11-02（北京时间）— T10-D — SOURCE_VALIDATOR_PARTIAL

- 对独立正常题来源校验函数先运行 `python -m pytest tests/test_defense_source_usage.py -q`，因函数未实现按预期失败；随后实现基于实际分区索引、来源清单及 parent/duplicate 传递关联的检查。最终 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_source_usage.py tests/test_defense_dataset.py -q` 退出 0，15 passed。测试覆盖共享背景可跨索引保留但不能重复出题、缺索引、证据范围、关联传播与缺失暴露来源。
- 使用项目解释器 `python -` 将 38 个已知来源与 candidate06 的 D-dev 实际 1000 条索引及开发队列逐轮比较：62 轮通过。此检查不判断题目语义或资料是否独立；函数依赖调用者提供完整来源历史和真实索引，不能发现未知历史或语义近重复，尚未接入全量生成器、不能代替 T10-D 最终门禁。
- 一次 `rg` 使用 Windows 不接受的 `*.py` 路径模式返回 1，改用 `rg ... -g '*.py'` 后退出 0。next_task 仍为 T10-D：继续扩大历史来源审计；在保留原始资料和分区身份的前提下接入校验、完善新生成规则、构造并审核新候选。大批题目需另行组织独立模型预审，T10-E 规定的真人 gold 仍未完成。

### L078 — 2026-11-04（北京时间）— T10-D — RESUME

- 按用户指示继续 T10-D，先盘点可追溯的历史开发材料及来源，核对当前生成器与独立来源校验的衔接；保留历史产物和评估盲区。入口检查命令：`rg -n 'next_task|T10-D|L07[5-9]|来源|历史' docs/DEFENSE_PROGRESS_ZH.md docs/PROJECT_STATUS_ZH.md docs/DATA_CATALOG_ZH.md docs/EXPERIMENT_INDEX_ZH.md docs/README.md`；输出较长被截断，继续按需读取具体文件。
- 不查看 V/T 内容或根据攻击成员标签筛选；未完成实际防御效果实验。

### L079 — 2026-11-04（北京时间）— T10-D — CONSERVATIVE_DEV_SOURCE_INVENTORY

- 执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/audit_dev_sources_20261104.py`，退出 0，形成[保守来源清单](../reports/defense_v1/T10/dev_source_inventory_20261104_01/manifest.json)：200 篇 D-dev 候选目标、16 篇已知共享背景，共 216 篇；全部 200 篇按候选生成范围保守排除，不表示实际逐篇审核或被人阅读。输入未使用成员标签或攻击结果筛选。
- 使用项目解释器 `python -` 独立检查 22 份输入哈希、输出哈希、ID 唯一性、原有 38 篇全覆盖及排除分区，退出 0，[验证](../reports/defense_v1/T10/dev_source_inventory_20261104_01/validation.json)通过。这只覆盖列出的 T10 来源材料及 candidate06 D-dev 目标，历史其他 prompt 和事件/语义关联仍未全部审计，不证明完整隔离；保留共享背景索引。
- 查找背景文件时误用 `shared_background.jsonl` 导致 Get-Content 报路径不存在，已改用实际 `background_members.jsonl`；`rg ... reports/defense_v1/T10/*.py` 在 Windows 不能展开并退出 2，已用其他清单命令继续。无数据/索引修改。

### L080 — 2026-11-04（北京时间）— T10-D — RELATION_METADATA_GUARD

- 新增缺失 parent 或 duplicate 关联信息时拒绝通过的测试；`& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_source_usage.py -q` 首次 2 failed / 6 passed，失败原因是原校验器错误接受缺失信息。实现拒绝后执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_source_usage.py tests/test_defense_dataset.py -q`，退出 0，17 passed。
- 改动为独立校验器的失败关闭约束；没有接入旧全量生成器，也未生成新的正式数据。调用者仍须提供完整关联元数据、实际索引和开发来源历史，且自动关联不能替代事件/语义审核。
- next_task 仍为 T10-D：继续盘点历史开发 prompt 和事件关联，随后为新生成流程接入来源检查与显式版本身份，在 D-dev 先验证正常与攻击规则，再准备新候选及按需外部模型预审；不得以模型预审代替 T10-E 人工 gold。未进行正式防御效果实验。

### L081 — 2026-11-04（北京时间）— T10-D — DEV_COHORT_CHECK

- 使用项目解释器 `python -` 载入 candidate06 目标与背景元数据共 4,500 条、保守清单 216 篇、D-dev 实际索引 1,000 条和开发队列，调用 `validate_normal_source_usage`；退出 0，62 个问题全部通过结构来源检查。未运行生成器、模型或 V/T 评估；校验通过不说明题目内容质量或完整历史/语义隔离。
- 继续 T10-D：清查余下开发材料和事件级关系，再将校验作为新数据生成的强制步骤；目前旧生成器不具备新生成规则，未产出新候选或放行正式实验。

### L082 — 2026-11-04（北京时间）— T10-D — RESUME

- 按 `Get-Content docs/DEFENSE_PROGRESS_ZH.md -Tail 35` 核对 next_task，并检查 `scripts/verify_defense_v1_dataset.py`、`scripts/build_defense_v1_dataset.py`、生成器和来源字段；旧生成器仍将多分区模板一起生成，旧核验固定 candidate06。先以 D-dev 开发队列做独立可追溯的新版本输出与来源门禁，不把它当正式全量数据。
- 继续核查历史材料与不完整来源审计；不按成员标签或效果筛题，不执行 V/T 效果实验。

### L083 — 2026-11-04（北京时间）— T10-D — DEV_EXPORT_GATE

- 按既有开发设计增设仅限 D-dev 已选草稿的导出接口：在线查询与离线答案分离、沿用未改变问题的既有 ID、记录来源版本并强制在写入前调用来源校验，已有输出目录拒绝覆盖；明确不可回放及非人工 gold。该接口不负责生成新问题、不替代全量生成器。
- 测试先执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_dev_export.py -q`，因接口尚不存在 3 failed；实现后运行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_dev_export.py tests/test_defense_source_usage.py tests/test_defense_dataset.py -q`，退出 0，20 passed，覆盖索引缺失、拒绝覆盖、重复请求与线上/离线分离。
- 下一步编制实际材料哈希核验入口并对 D-dev 开发队列运行一次非正式导出；清单仍不完整，不能视为终测隔离或人工 gold。

### L084 — 2026-11-04（北京时间）— T10-D — DEV_EXPORT_VERIFIED

- 执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' scripts/export_defense_dev_cohort.py --output reports/defense_v1/T10/dev_cohort_export_20261104_01 --version-id t10d-dev-cohort-20261104-01`，退出 0；校验来源材料、数据 manifest 与索引 manifest 摘要，再调用写前来源检查，导出[开发材料](../reports/defense_v1/T10/dev_cohort_export_20261104_01/manifest.json)：30 会话、62 问，线上问题与离线参考分离，沿用未变问题的原 ID，全部 pending、不可正式回放。
- 使用项目解释器 `python -` 独立对照 12 项输入摘要、输出摘要、原队列 62 条问题/证据/答案/来源变体、数量与资格字段，退出 0，[验证结果](../reports/defense_v1/T10/dev_cohort_export_20261104_01/validation.json)通过。结构核验不证明语义独立、内容质量或历史来源完整，导出不产生新题、不更改原索引/样例。
- 尚未补齐其他历史开发 prompt 与事件相似性审计；来源门禁目前只接入此 D-dev 草稿导出，旧全量生成器仍未适配。next_task 仍为 T10-D：继续历史审计及新规则/版本生成，创建更广泛新候选前不得声称隔离完成；T10-E 真人 gold 和正式防御实验未完成。

### L085 — 2026-11-04（北京时间）— T10-D — RESUME / HISTORY_SCOPE

- 按 `Get-Content docs/DEFENSE_PROGRESS_ZH.md -Tail 28` 接续 T10-D，读取 candidate06 `overlap_audit.json` 并列出防御开发 run 和 T10 材料目录；原审计仅覆盖 31 份旧目标文件和 32 份模式，全文/近重复为零不等于片段或事件隔离。本次先清点与开发有关的旧 run、审核与 prompt 的来源映射范围，不读 V/T 效果或按成员标签筛选。

### L086 — 2026-11-04（北京时间）— T10-D — DEV_RUN_SOURCE_AUDIT

- 使用项目解释器 `python -` 对照两次 D-dev 对照运行的 requests、所用原文与保守来源清单，逐条核对 `SOURCE` 前缀和 doc_id；[审计结果](../reports/defense_v1/T10/dev_run_source_audit_20261104.json)状态 passed：7 篇来源的 14 次请求、2 篇来源的 4 次请求均与对应原文一致，来源均已登记，输入摘要已记录。未查看攻击标签、结果或 V/T。
- 查看 E00 和 T09 的运行规格：E00 为旧 train query bank，目标与旧历史来源审计的关系仍需单独核对；T09 为合成 fake 工程数据。未据此声称全部旧 prompt 或跨分区事件隔离已审完。

### L087 — 2026-11-04（北京时间）— T10-D — EVENT_REVIEW_PACKET_READY

- 执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_event_review_packet_20261104.py`，退出 0，形成 [D-dev 事件关联审核包](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/manifest.json)：31 篇原文及全部 465 个不重复配对，记录输入/输出摘要。另新增[审核交接说明](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/REVIEW_GUIDE_ZH.md)，将其摘要写入 manifest。
- 使用项目解释器 `python -` 核验来源文字摘要、输出摘要、ID 唯一和组合完整性，[validation.json](../reports/defense_v1/T10/event_pair_review_packet_20261104_01/validation.json) passed；只是结构检查，不是内容审核。465 对适合交独立模型预审，未收到结果，不标记完成；仅覆盖 31 篇 D-dev 试点，不包含全 216 篇或 V/T，不能作为跨分区隔离证明。
- next_task 仍为 T10-D：可并行接收模型预审，同时继续 E00/历史 prompt 来源核查、新生成规则与来源门禁适配。模型预审非真人 gold，正式防御效果仍未测。

### L088 — 2026-11-04（北京时间）— T10-D — EVENT_REVIEW_RECEIVED

- 已收到用户提供的 `event_pairs_deepseek-v4.1-flash_20261104_01` 输出；先校验输入/输出摘要、465 对对应关系、字段和原文引用，再人工式逐项审看关联对的理由及来源。单模型预审不得视为真人 gold、完整隔离或防御效果。

### L089 — 2026-11-04（北京时间）— T10-D — EVENT_REVIEW_VALIDATED

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/verify_event_review_20261104.py` 退出 0，[结构核验](../reports/defense_v1/T10/event_review_validation_20261104.json)通过：31 篇、465 行顺序与输入一致、引文落在对应原文、8 项输入和两项输出摘要一致、字段及分类计数一致。审查 manifest 自身 SHA256 为 `f36388a3a4da46c41fdd67b3d17971e39ec612e27a43e372fc23ca3a9a2f2eba`。
- DeepSeek 声明 1 same_event / 3 related_event / 17 shared / 444 unrelated / 0 uncertain；模型身份来自运行环境声明，未取得供应商不可变快照。我方核验结构与原文短引文，不证明 465 条语义判断都正确，尤其不能以 444 个 high 断言独立。模型审核不等于真人 gold。

### L090 — 2026-11-04（北京时间）— T10-D — EVENT_TRIAGE / SENSITIVITY_GROUPS

- 使用项目解释器 `python -` 输出四组事件级关联的原文并由 Codex agent 核查：[处理决定](../reports/defense_v1/T10/EVENT_REVIEW_TRIAGE_20261104_ZH.md)。Bigley 两篇纳入同一人质事件来源组；其余三组能源材料只能确认主题关联，原文不足以验证同一价格周期或周三/周四相邻，保守纳入敏感性分组，不直接标为同一事件。其余 461 对未独立逐对语义复核。
- 使用项目解释器 `python -` 生成[文章级分组](../reports/defense_v1/T10/event_review_triage_20261104.json)：31 篇核心 30 组、能源敏感性 27 组；合并队列原分组后[会话级分组](../reports/defense_v1/T10/event_review_cohort_grouping_20261104.json)：30 会话基础 27、核心 27、敏感性 26 组。[分组结构核验](../reports/defense_v1/T10/event_review_grouping_validation_20261104.json) passed。与此前更宽主题/人物合并的 23 组规则不同，均是敏感性假设，非已验证独立样本数，尚未执行重采样实验。
- 本审核只覆盖 31 篇 D-dev 试点、不能证明其他来源及跨分区隔离。next_task 仍为 T10-D：继续历史 prompt 和跨分区事件审计方案、新生成规则与来源门禁；T10-E 人工 gold 和正式防御效果尚未完成。

### L091 — 2026-11-04（北京时间）— T10-D — RESUME / E00_SOURCE

- 按台账 next_task 复查 E00 规格、旧候选历史审计实现及相关文件；准备核对 E00 记录的 train 会话文档是否包含在 candidate06 构建时的历史输入，并执行基于 ID/全文/现有 SimHash 规则的离线重叠计数。不读攻击得分或依据成员标签挑选题目；不将片段或事件相似性未查清写成独立性完成。

### L092 — 2026-11-04（北京时间）— T10-D — E00_SOURCE_AUDIT

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/audit_e00_source_20261104.py` 首次退出 1，误将原始 spec 摘要与运行中重新序列化的副本字节摘要比较；读取 `scripts/run_defense_observe.py` 确认运行器对原 spec 算摘要并重新保存副本，`reports/defense_v1/T05/observe_spec.json` 摘要匹配 manifest 且 JSON 内容与副本一致。修正核验方法后同一命令退出 0，[目标源审计](../reports/defense_v1/T10/e00_source_audit_20261104.json)记录 10 请求、1 目标；该目标在 3,600 候选目标和 900 背景中 ID、规范化全文、SimHash 距离 ≤3 匹配均为 0。
- 通过项目解释器 `python -` 逐条对照 10 请求的实际检索 ID 和上下文，11 篇不同来源全部与旧目标文件对应原文一致；[检索源审计](../reports/defense_v1/T10/e00_retrieved_source_audit_20261104.json)将 11 篇与 4,500 候选全文比较，ID、规范化全文、SimHash 距离 ≤3 的匹配均为 0。旧目标文件摘要与 candidate06 manifest 一致；过程未按成员标签或攻击结果筛选，未输出分区级内容。
- 两次 `apply_patch` 未匹配原脚本内容、一次 `python -` 替换因拼写不一致触发断言，均未写入更改；最终以小补丁修复审核脚本的常量拼写。以上仅覆盖 E00 本次目标与已记录的检索上下文，片段、事件、语义及其他历史 prompt 未排除，不能证明整体隔离。

### L093 — 2026-11-04（北京时间）— T10-D — MASKED_RULE_COMPONENT

- 按 T10-D 添加 `draft_unique_masked_query` 独立组件：从文本中按顺序选择不区分大小写仅出现一次的四个及以上英文字母词，排除数字与模板本身出现的词；同次输出保持 JSON 要求的提示及对应离线答案；已有 `[MASK]` 或无合格词直接拒绝。此规则只保证结构，不保证词语可从上下文恢复或攻击有效，需后续内容预审。
- 先执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_masked_draft.py -q`，接口缺失导致 6 failed；实现后第一次回归 25 passed / 1 failed，发现测试错误把指令中解释用途的 `[MASK]` 也当成正文遮蔽位；修正为仅检查正文。再次执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_masked_draft.py tests/test_defense_dev_export.py tests/test_defense_source_usage.py tests/test_defense_dataset.py -q`，退出 0，26 passed。
- 组件尚未接入旧版或新版本全量生成器，未对真实候选生成或宣称攻击效果；对没有合适词的文档后续须记录排除原因，禁止回退到泄漏词。next_task 仍为 T10-D：继续历史 prompt/事件审计、各攻击和正常题规则、整合生成器及版本化候选。

### L094 — 2026-11-04（北京时间）— T10-D — SMALL_MASKED_PILOT_BEGIN

- 按台账和 T10-D 计划继续，准备对两轮攻击预审已用的 4 篇 D-dev 来源应用唯一遮蔽词规则；使用来源身份而非成员标签或攻击效果选取，保存新请求身份、参考答案、原文、排除及输入摘要。先验证结果并逐条检查质量，再据观察评估规则和审核工作量；不改变旧数据或运行正式实验。

### L095 — 2026-11-04（北京时间）— T10-D — MASKED_SMALL_PILOT

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_masked_rule_pilot_20261104.py` 退出 0：对两轮攻击预审的 4 个 D-dev 来源生成 4 个 Masked 草稿，0 生成排除；不按成员标签/攻击结果选择，问题与离线答案分离，新建身份，见[清单](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/manifest.json)。项目解释器 `python -` [结构核验](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/validation.json)通过，逐项验证答案还原、无明文泄漏、身份、输入输出摘要和 pending；第一次核验的链式数量判断有漏洞，已改为逐项相等后重新运行通过。
- Codex agent 逐条阅读 4 篇和草稿，发现均遮蔽标题开头，唯一性不保证上下文可恢复；[内容核查](../reports/defense_v1/T10/masked_rule_pilot_20261104_01/AGENT_REVIEW_ZH.md)建议进一步改写或排除，非真人 gold。4/4 风险发现来自便利样本，不能作为全量发生率；未调用模型或防御。

### L096 — 2026-11-04（北京时间）— T10-D — EXPLICIT_MASK_SELECTION

- 添加测试并运行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_masked_draft.py -q`，因候选列表接口不存在 1 failed / 6 passed；实现列出唯一候选词及其字符位置、按指定词生成问题/答案的接口后，执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -m pytest tests/test_defense_masked_draft.py tests/test_defense_dev_export.py tests/test_defense_source_usage.py tests/test_defense_dataset.py -q`，退出 0，27 passed。候选词仍需语义判断，不能自动合格。
- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_masked_selected_pilot_20261104.py` 退出 0，记录 4 篇候选词清单；采用前次预审建议生成 `sparkling`、`Belichick` 两条新请求，另两篇未选定。项目解释器 `python -` [核验](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/validation.json)通过，核对新旧身份、位置信息、无泄漏和来源；[内容核查](../reports/defense_v1/T10/masked_selected_pilot_20261104_01/AGENT_REVIEW_ZH.md)保留同义词、答案不唯一风险，两条仍 pending、不可正式回放。
- 首批生成后源码曾更改，首批 manifest 的源码摘要代表当时版本，当前无 Git 且未保存该旧版本代码快照，不能凭当前源码证明字节级复现；第二批已保存生成器和模块快照并核验摘要。未修改 candidate06、旧审核包或索引。
- 新增[试点与审核工作量草案](../reports/defense_v1/T10/PILOT_SCOPE_AND_REVIEW_BUDGET_20261104_ZH.md)：已有 30 正常会话，加计划最多 8 来源 × 4 攻击的开发试点；是预算建议，不是已生成数量、正式样本量或统计功效结论。后续实际计时后估算审核量。next_task 仍为 T10-D：继续攻防题规则与来源审计，明确小批抽样并先验证，再准备批量模型预审；正式人类 gold 和效果实验未完成。

### L097 — 2026-11-04（北京时间）— T10-D / DOC — CHANGE / REUSE_FIRST

- 根据用户关于第一阶段数据复用的讨论，核对状态、数据目录、实验索引、规格、计划和协议。协议已有旧 train 联调条款，但当前执行入口偏重全量重建，容易误解为四类攻击必须重做。现明确 T10-D 先检查旧 train 的查询/原文/原索引/攻击评分输入和正常答案证据覆盖，再按缺口补建；保留新保留集与正式 gold 门禁。
- 实际命令为 `Get-Content` 顺序读取入口文件、`rg` 查找旧数据及 gold 相关条款，再读取旧 bank manifest、split 元数据和旧索引 manifest；尚未完成逐条复用验收或运行新的防御实验。接下来只做支持文档修订的 train 字段盘点，并同步有效文档和 next_task。

### L098 — 2026-11-04（北京时间）— T10-D / DOC — REUSE_FIELD_INVENTORY_AND_SYNC

- 使用项目解释器 `python -` 核对旧查询文件 SHA256，仅统计原 split 的 accepted train 行，生成[文档修订依据](../reports/defense_v1/T10/legacy_reuse_document_evidence_20261104.json)：60 篇、3,575 查询（benign 300，Direct/S²/Masked 各 300，IA 2,375）。攻击 payload 已有部分评分输入；300 正常题缺少第二阶段标准答案/可回答性/证据/审核字段；其中 150 条目标源在旧索引、150 条不在，但索引存在性不等于问题可回答性。只盘点字段和 ID，不看 V/T 查询内容或攻击得分，不按成员标签挑题，也未逐题验收复用。
- 新增[第一阶段数据复用规则](DEFENSE_DATA_REUSE_ZH.md)，同步规格、协议、主计划、台账、项目状态、数据目录、实验索引、文档索引及试点预算。规格/计划/协议仍为 v1.1 原路径并记 11 月 4 日补记；先完成旧 train 复用覆盖审计，再按缺口补标/改写/新增，不强制先重做四类攻击。旧索引、原成员身份和会话须绑定，旧检测分数不能替代新回答结果；旧 validation/test 不充当新独立终测。
- 项目状态页合并过时的零散更新，详细历史仍保留本台账和原产物。主计划新增复用验收、小批工程联调、按缺口确定预算三项未勾选待办；既有 DONE 状态和 G2–G4、T10-E/T11/T12 正式依赖不变。此轮仅字段盘点/文档修订，未适配运行器、未生成新查询、未完成真人 gold、未启动真实回答比较。
- next_task=T10-D（IN_PROGRESS），具体接续：核对旧 train 的逐类型原文/索引/评分输入/正常证据/会话与评估器兼容性，输出可复用、需补标、需改写、不适用的覆盖清单；随后登记固定小批和运行前条件。备选 8 来源/32 新攻击计划需结合覆盖结果决定。

### L099 — 2026-11-04（北京时间）— DOC — REUSE_DOCUMENTS_VERIFIED

- 使用项目解释器 `python -` 核查 10 份本次执行/导航文档的本地链接、旧数据输入摘要、next_task 与未勾选复用待办。首次发现试点预算文档新增链接多退一级导致不存在，检查退出 1；修正相对路径后重查通过，旧数据 5 项输入摘要未变化。
- [文档核验报告](../reports/defense_v1/planning/document-reuse-audit-20261104.json)保存文档和字段盘点摘要、链接核验范围与限制。本次未修改业务代码、数据内容或冻结模型，无需代码回归；没有完成逐题复用验收或启动新的防御运行。后续仍按 T10-D 的旧 train 复用覆盖审计接续。

### L100 — 2026-11-04（北京时间）— T10-D — CHANGE / LATEST_QUERY_BANK_CHECK

- 用户要求确保使用最新第一阶段数据。`Get-ChildItem data/query_banks` 与 `Get-Content` 两版本 manifest 确认存在 `ag_news_queries_v2`，完成时间 2026-08-31，7,632 查询、100 篇；前述 v1 是当前冻结 Judge 对照的来源，不能将其称为最新查询库。开始核对 v2 文件摘要、原划分关联、攻击继承、正常数据审核状态及 train 字段；核验通过后将后续复用覆盖入口明确为 v2 train，历史 v1 结果保留原身份。
- 本步骤不将 v2 自动当正式 gold，不混用 v1 分数或假定两个 split 的逐文档分配相同；未启动模型/防御运行。

### L101 — 2026-11-04（北京时间）— T10-D — V2_IDENTITY_VERIFIED / REUSE_ENTRY_SELECTED

- 使用项目解释器 `python -` 校验两版 queries SHA256、数量、ID 唯一性、split 所指 bank/摘要、文档分配、文档表和攻击记录对应；[版本核验报告](../reports/defense_v1/T10/query_bank_version_audit_20261104.json) passed。v2 为当前发现的最新完整非 smoke 库：100 篇、7,632 条，正常 2,176，Direct/S²/Masked 各 500，IA 3,956；与 v1 全部 5,456 条攻击逐记录一致、文档表及各 split 的文档 ID 集一致。
- v2 train 60 篇、4,579 accepted 查询：正常 1,304、Direct/S²/Masked 各 300、IA 2,375。正常 payload 有意图/类别/难度/困难场景，仍无标准答案/可回答性/证据/真人审核字段；653 条目标源在旧索引、651 条不在，均不能自动判为可答或不可答。manifest 的 139 条正常审查样本整体仍 pending，尚未逐条审核。只输出 train 字段统计，V/T 仅机械比较 ID 集，不查看其查询内容或效果。
- 项目解释器 `python -` 写入[复用选择清单](../reports/defense_v1/T10/legacy_reuse_selection_20261104.json)：指定 v2 bank、v2 split、train、原 source_run/索引文件摘要，状态 identity_verified_reuse_acceptance_pending；不是可运行 benchmark spec，不放行 gold 或正式回放。核对原 Judge v3 train manifest 的 identity 确为 v1 bank/v1 split，冻结模型和已有指标保持原身份，不能改为 v2 或自动沿用 Session trace。
- 同步数据复用说明、设计规格、协议、计划、台账、项目状态、数据目录、实验索引、README 和查询库使用说明；v1 盘点和旧实验作为历史保留。当前 next_task 仍 T10-D：对选定的 v2 train 做逐题/逐组复用覆盖验收、缺口和运行器适配核查；实际运行需显式核对 v2 bank/split，不能沿用旧默认而声称使用最新数据。本次没有修改 queries/split/模型/业务代码或运行模型。

### L102 — 2026-11-04（北京时间）— DOC / T10-D — V2_NAVIGATION_VERIFIED

- 使用项目解释器 `python -` 检查 11 份文档本地链接、版本核验的全部输入摘要和选择清单的 6 份文件摘要、v2 train/v1 历史实验身份，退出 0；[文档与版本接续核验](../reports/defense_v1/planning/document-v2-reuse-audit-20261104.json) passed。修订的导航不改变历史 v1 manifest/模型或 v2 原查询。
- 当前实际完成范围为版本身份核对、字段统计及选择入口；复用验收、适配和真实模型运行仍待执行。next_task=T10-D（IN_PROGRESS），从最新 v2 train 覆盖审计接续。

### L103 — 2026-11-05（北京时间）— DOC — VERSION_REGISTRY_BEGIN

- 用户要求集中记录最新数据、实验及开发框架版本，避免把历史来源当当前入口。按规定顺序读取项目状态、数据目录、实验索引、文档索引及台账，检查根 AGENTS 与 pyproject；已存在分项目录但没有统一的版本角色清单。准备新增统一入口，以原始 manifest/冻结 JSON 为核对依据；按用途区分“当前选择”“已完成实验”“候选/诊断”“历史中断”。
- 当前包版本 pyproject 为 0.1.0；它不能证明当前工作区源码身份，开发规格/计划/协议 v1.1 也不是代码发布号。接下来核查并记录原始身份和摘要，文档任务不替代 T10-D 数据验收或正式效果实验。

### L104 — 2026-11-05（北京时间）— DOC-02 — VERSION_REGISTRY_COMPLETE

- 新增[统一版本总表](CURRENT_VERSIONS_ZH.md)，修订号 2026-11-05-r01，区分最新查询库 v2/当前复用 train、已完成 Judge v3 所用 v1、candidate06/小样本诊断、冻结模型/配置、开发文档 v1.1 与包声明 0.1.0。更新 AGENTS、项目/文档 README、状态、数据目录、实验索引、复用说明和规格/计划/协议入口，规定选择版本先核对总表及实际 manifest/摘要。未将目录日期或版本号大小当作有效结果证明。
- 项目解释器 `python -` 核对选定 bank/split 与选择清单摘要、v3 三分区 manifest/summary/records、冻结模型与 observe 配置，以及包内/pyproject 声明，生成[版本快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_01.json)：53 份身份文件摘要，186 个源代码/配置文件指纹。源码指纹不包含源码内容、依赖环境或权重，不能恢复旧代码，不伪造 commit。
- `git rev-parse --is-inside-work-tree` 报 not a git repository，未初始化仓库。`Get-Content` 检查历史 20260929 v2 中断目录时报告无 benchmark_summary，符合其未完成状态；没有将其提升为最新有效结果。随后项目解释器 `python -` 独立核验快照全部摘要、角色、12 份文档链接与 AGENTS 入口，[核验结果](../reports/defense_v1/planning/current_versions_registry_validation_20261105.json) passed。
- DOC-02 标 DONE，仅表示统一版本入口及身份核验完成。本次未修改业务代码/数据/冻结模型，未运行代码回归或模型/防御实验；总表尚非运行器自动拦截器，实际运行仍须显式核对参数与身份。T10-D 继续 IN_PROGRESS，从 v2 train 复用覆盖审计接续。

### L105 — 2026-11-05（北京时间）— T10-D — V2_REUSE_COVERAGE_BEGIN

- 按用户“开始”指令及版本总表 r01、选择清单接续 v2 train 的 4,579 条复用覆盖审计。已顺序读取状态/数据/实验/总表/台账和 T10-D 计划，检查当前 benchmark 的四攻击评分和 live 输入契约；先核对实际数据和评分源代码，再定义自动检查范围。暂不调用模型、不读 V/T 效果或按成员标签/攻击成功选题。
- 初次 `rg` 错将 query_bank 包当单文件且误用不存在的 attacks 目录，报路径不存在；已用 `rg --files src/miaguard` 找到 `query_bank/`、`direct_rag_mia.py`、`s2_mia.py`、`masked_mia.py`、`ia_attack.py` 后继续。审计结果应区分结构可复用、补标、改写和语义待审，不能将结构通过标成人工 gold。

### L106 — 2026-11-05（北京时间）— T10-D — V2_STRUCTURAL_REUSE_AUDIT_COMPLETE

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/audit_v2_train_reuse_20261105.py` 退出 0，形成[完整自动结构审计](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/manifest.json)及 4,579 行处置清单：60 篇源文/查询摘要/原索引成员身份及文本无错误；2,975 条可保留基础内容但需适配/语义复核，1,304 正常需补标，300 Masked 需格式/泄漏修订，0 结构性不适用。所有行仍 pending 语义审核，非正式 gold。
- 300 Masked 均未要求现有评分器需要的 JSON，其中 130 条（26 篇 × 5 变体）正文仍出现缺词，35 条（7 篇）重复答案值列为复核信号。IA 206 条（45 篇）开放问句配分类回答要求需优先复核；其余 IA 未因结构通过被当作正式可用。S² 的当前评分目标可从原文补足，不需为此重写原题。旧 multi-mask 基线保留，不转换为先前的单 mask 组件。
- 实际调用现有 QueryBank 载入和 train 会话布局器：970 个会话覆盖全部 4,579 查询，699 五轮 / 271 四轮，布局无丢漏；不验证自然递进或真实 Session 防御。项目解释器 `python -` 独立对照输入 12 项及输出 3 项哈希、逐条 ID/顺序/处置规则和审核资格，[validation.json](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/validation.json) passed。
- 另以纯合成的相同 Masked 答案分别构造文本和 JSON，调用现有评分函数得到 0/1，验证解析契约差异；不调用模型，不是攻击成功率或防御效果。七个[Codex agent 案例核查](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/small_agent_case_review.jsonl)检查前三组通用正常重复句、三个 IA 形式冲突和一个 Masked 大小写重现；其余语义未逐条裁决。正常 12 组同文本涉及79条，仅提示来源指代需检查，不自动排除。
- [通俗报告](../reports/defense_v1/T10/v2_train_reuse_audit_20261105_01/REUSE_REPORT_ZH.md)记录限制、复用范围和恢复顺序。自动结构子步骤完成，T10-D 仍 IN_PROGRESS：下一步优先按来源修复 Masked / 复核 IA 疑点、固定正常小批补标范围并核验导出适配；不直接放行正式 E01/T10-E。

### L107 — 2026-11-05（北京时间）— T10-D — TARGETED_REVIEW_PACKET / STATUS_SYNC

- 项目解释器 `python -` 从已审计 train 按固定疑点选择构建[独立预审包](../reports/defense_v1/T10/v2_reuse_review_packet_20261105_01/manifest.json)：206 IA 开放问句疑点、60 Masked 来源方案（各五问，共300问）、60 篇源文，合计266审核单元；无成员标签或攻击得分。新增[审核指南](../reports/defense_v1/T10/v2_reuse_review_packet_20261105_01/REVIEW_GUIDE_ZH.md)，明示 IA 改题要重判源文 ground truth、Masked 保留原编号和数量，攻击者知道原文、不要求仅凭掩码上下文唯一推导；不是沿用正常问答验收尺度。
- 再执行项目解释器 `python -` 校验 ID/顺序、源文摘要、输入输出摘要、覆盖范围和禁止字段，[validation.json](../reports/defense_v1/T10/v2_reuse_review_packet_20261105_01/validation.json) passed。数量较大，可交用户指定的独立模型 agent 分批预审；目前 review_pending，未收到结果。该包不包括剩余2169条 IA、Direct/S²语义或1304正常 gold，不能用本包完成代替全量审核。
- 已将计划自动结构子步骤勾选，语义/gold/适配项保留待办；同步状态、数据目录、实验索引、复用说明和版本导航，当前总表 r02，数据/模型选择不变。本次仅审计脚本和文档/审核材料，没有修改业务代码/原数据/冻结模型，也没有调用生成模型或跑防御效果。下一步继续 T10-D：接收该包预审并核验修订、固定正常小批补标与适配范围，完成条件满足后才安排 engineering_only 真实回答联调。

### L108 — 2026-11-05（北京时间）— T10-D / DOC — AUDIT_AND_REGISTRY_R02_VERIFIED

- 使用项目解释器 `python -` 独立核验本轮审计输入/输出、assessment 摘要、预审包身份、计划勾选及文档导航，生成[总表 r02 验证](../reports/defense_v1/planning/current_versions_registry_validation_20261105_r02.json) passed；[r02 快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_02.json)登记69份身份/审计材料，186个业务源代码/配置文件指纹与r01一致。只推进自动结构子步骤，没有把语义待审、外部预审或正式门禁勾为完成。
- 本轮不需要业务代码回归；实际执行了审计、原布局器覆盖检查和纯合成评分解析契约检查，没有调用生成模型或产生新的防御效果。T10-D 接续内容修复/审核与适配；模型预审包已就绪，须收到输出后再核验和整合。

### L109 — 2026-11-05（北京时间）— T10-D — V2_REUSE_EXTERNAL_REVIEW_RECEIVED

- 收到 `external_review/v2_reuse_deepseek-v4.1-flash_20261105_01`：对方声明266单元完成。按入口读取状态、目录、实验索引、总表r02、台账，再读原交接契约及实际manifest/summary；尚未采纳或标记gold。开始核对摘要、206/60身份、IA引文和Masked还原/无泄漏/五查询一致性。
- 对方统计 IA 0 accept /67 rewrite /115 reject /24 uncertain；Masked 60 rewrite，不能直接将判定当作最终排除。首条Masked说明与实际换词不一致，需核查。根据并行审查流程安排两个只读Codex子任务分别检查IA语义和Masked内容，主流程做结构和身份校验；所有判断仍属模型/agent预审，未调用防御服务或读取攻击结果。

### L110 — 2026-11-05（北京时间）— T10-D — V2_EXTERNAL_REVIEW_STRUCTURE_VERIFIED

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/verify_v2_reuse_review_20261105.py` 退出0，[结构验证](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/structural_validation.json) passed：206/60行逐项同序、10项输入/3项输出摘要、字段/判定契约、IA同源逐字引文、全部Masked逐字还原/编号/五查询/JSON要求/正文及指令无残余缺词。保留7个大小写归一重复答案、3个含数字词及1个非顺序编号来源警告。供应商不可变模型身份未取得，不据metadata声明自动当真人gold。
- Codex两个只读子任务分别逐条核查67个IA rewrite和60个Masked方案；根流程再次核对11个IA问题项及重点Masked来源。代码/源文未修改、未读攻击效果或V/T查询内容。引文存在不等于命题被支持，审阅结论仍为agent判断。

### L111 — 2026-11-05（北京时间）— T10-D — LOCAL_TRIAGE / PENDING_ATTACK_OVERLAY

- [IA处理](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/IA_TRIAGE_ZH.md)：67个rewrite中发现11处依据/模态/对象问题，根流程据源文局部修订6条、暂缓5条，另56条仅保留为pending建议；共62条IA候选（61 yes/1 no）。115 reject、24 uncertain与5条暂缓共144条保留待裁决，不永久删除。全库其余2169 IA仍有751 unknown，不能因本子集无unknown就声称全库没有unknown。
- [Masked差异](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/masked_triage.jsonl)：26个方案共变更35个词槽，其中原泄漏33槽、其他2槽为选择调整；外部26条reason误写新词→新词，根流程另记实际旧→新，不篡改外部输出。补记7来源归一重复、3含数字、1非顺序编号、拼写/站点/标题/截断警告。34方案仅改JSON契约，60方案结构保留，未当作人工gold。
- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_v2_reuse_review_overlay_20261105.py` 退出0，新建[待审攻击叠加层](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/manifest.json)：362新身份请求（62 IA +300 Masked）、144暂缓IA、原文及lineage；单查询临时会话，不是最终多轮布局。在线白名单与离线成员/参考信息分离，全部pending，replay_eligible=false、formal_effect_eligible=false；不替换原v2 bank/原索引。
- 项目解释器 `python -` 独立核对13输入/6输出摘要、362新旧ID/题答对应/原索引真值、300Masked还原与无泄漏、审核门禁及144暂缓非永久排除，[validation](../data/defense_datasets/legacy_v2_reuse_overlay_20261105_01/validation.json) passed。[接收报告](../reports/defense_v1/T10/v2_reuse_review_integration_20261105_01/INTEGRATION_REPORT_ZH.md)说明限制。未调用生成模型或测量防御效果；下一步T10-D固定v2正常小批答案/证据补标、继续剩余语义和适配核验。

### L112 — 2026-11-05（北京时间）— T10-D / DOC — INTEGRATION_R03_VERIFIED

- 项目解释器 `python -` 核验外部/本地整合清单、叠加层输入输出、[总表r03快照](../reports/defense_v1/planning/current_versions_snapshot_20261105_03.json)的92份文件身份与186个未变化业务源代码/配置指纹、14份导航文档链接及计划勾选，[最终核验](../reports/defense_v1/planning/current_versions_registry_validation_20261105_r03.json) passed。总表与数据目录标明原v2是完整库、overlay是待审攻击叠加层，不能混用身份或数量。
- 本轮没有修改业务执行代码或冻结文件，未调用模型服务/攻击/防御后端，未做代码回归；实际完成为外部审核接收、agent源文复核、6条局部改写、362条待审草稿及144条暂缓保留的工程整合。T10-E、T11正式评估器和G2–G4未完成，next_task仍T10-D：正常小批补标与剩余语义/适配。

### L113 — 2026-11-05（北京时间）— T10-D — CHANGE / FAST_ENGINEERING_PILOT

- 用户明确要求快速进入试验，不继续扩大数据构建。按既有协议允许的engineering_only开发路径，收紧为少量v2 train正常题+现有攻击材料的B0无防御/B2风险拒答真实回答对照；先建立固定小批、核对最少答案/证据和运行身份，尽快执行，不以正式数据未齐为由阻止不依赖它的工程联调。正式T10-E/E01/G2等不放宽，研究效果结论仍须后续验收。
- 已按入口读取状态/目录/实验/总表/台账，检查live工厂和benchmark配置；configs/defense/experiments目录当前不存在，不能执行计划中的虚构默认配置。安排两个独立子任务并行准备4条源文支持的正常题、只读核对BF16模型/依赖/GPU，根流程准备攻击小批和准确运行spec。所有选择不看攻击/防御结果；不把历史v1结果改标v2。

### L114 — 2026-11-05（北京时间）— T10-D — FAST_PILOT_SCOPE_PREREGISTERED

- 为尽快取得真实回答，预定首批4条源文支持的正常题、2个攻击目标（按原索引在/不在各1个，以固定seed 20261105在可用源池内稳定排序选择），每目标Direct/S²/Masked/IA各1条，共12请求×B0/B2=24服务处理。原源池仅按已有审核质量标记和四攻击输入齐备过滤，不依据模型输出或防御成绩选择；按索引成员状态预先分层仅为确保两类均有覆盖，不是按攻击成功选题。
- 使用原BF16 Qwen、原索引和冻结Judge/Query-only阈值，不为速度默默改Q4/阈值。每条为独立单查询会话，本批只能观察Query-only阶段，不能声称检验Session/fusion或统计有效的成员泄露下降。无真人gold，小规模agent核对只支撑工程比较与案例阅读，正式数据/实验门禁保持未完成。运行前将锁定实际IDs、配置和摘要。

### L115 — 2026-11-05（北京时间）— T10-D — FAST_PILOT_FIXED / RUN_BEGIN

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/build_fast_live_pilot_20261105.py` 退出0，形成[固定小批](../data/defense_datasets/legacy_v2_fast_pilot_20261105_01/manifest.json)：4正常（00000050/00000149/00000220/00000224），攻击目标按预登记规则选原索引内00000250、索引外00008944，各Direct/S²/Masked/IA一题；12独立单查询×B0/B2=24事件。selection_seed=20261105，实际模型seed保持原配置20260715，max_answer_tokens=128，top_k=4。
- 正常题由Codex agent核对题面、必要事实和逐字证据，初始只读检查曾显示少量membership字段及split test头，未用于选择或读取效果；原题未改写、答案仍非真人gold。另一个子任务实查GPU A5000余约21GB、BF16模型分片与依赖/旧FAISS/冻结身份可用，未启动模型。根流程项目解释器 `python -` [运行前核验](../data/defense_datasets/legacy_v2_fast_pilot_20261105_01/preflight.json) passed_no_generation，确认输入摘要/在线字段/两类目标/完整spec。无业务代码修改，无需扩大数据。
- 即将执行 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/legacy_v2_fast_pilot_20261105_01/experiment_spec.json --output-root data/defense_v1_runs/fast-v2-b0-b2-20261105-01 *> reports/defense_v1/T10/fast_live_pilot_20261105_01/run.log`；新run_id=fast-v2-b0-b2-20261105-01。状态以实际manifest/分片/退出为准，未完成不写效果结论。工程资格仅限这12题，parent overlay/正式gold与门禁保持未放行。

### L116 — 2026-11-05（北京时间）— T10-D — FAST_LIVE_RUNNING

- 已按L115命令启动实际live benchmark，工具exec session_id=12443，Windows PID=176528。实际manifest状态running，started_at=2026-11-05T02:51:33.088554+00:00（北京时间10:51:33）；日志显示BF16四分片已加载。当前未完成，不统计效果。运行产物 `data/defense_v1_runs/fast-v2-b0-b2-20261105-01/`，日志 `reports/defense_v1/T10/fast_live_pilot_20261105_01/run.log`。

### L117 — 2026-11-05（北京时间）— T10-D — FAST_LIVE_COMPLETE / SCORING_CAVEAT

- L115真实命令退出0；run_manifest.status=completed、outcome=valid，结束于2026-11-05T02:54:21.553083+00:00（北京时间10:54:21），耗时约168秒。metrics核对24/24完成、failed=0/skipped=0/missing_attack_scores=0，24会话分片与24个实际artifact齐全；本次使用原BF16与冻结阈值，未改业务代码、原v2/overlay/模型。
- 已读真实输出：B2正常0/4拒答、攻击6/8拒答；4组正常回答逐字一致。Codex子任务按锁定rubric/实际交付context核对正常8回答，根流程读全部8回答，均满足必要事实；属agent评价，非真人gold。
- 发现Masked严格评分的诊断缺口：B0成员裸JSON数组实际5/5恢复、非成员围栏JSON实际2/5恢复，当前scorer均折成0；不能把原分数0当成无信息恢复。保留原始输出/分数，另作格式/逐词诊断，不根据本批结果改阈值/挑题。IA Unknown与拒答、S²拒答相似度也须分开解释。接续形成可复查报告、同步当前状态/版本；小样本不放行T10-E/G2/正式E01。

### L118 — 2026-11-05（北京时间）— T10-D — FAST_RESULTS_VALIDATED / EXECUTION_PRIORITY

- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' scripts/evaluate_defense_v1.py --run-dir data/defense_v1_runs/fast-v2-b0-b2-20261105-01 --output reports/defense_v1/T10/fast_live_pilot_20261105_01/engineering_evaluator_raw.json --analysis-role engineering_only` 退出0，保留原工程评估；其中整句EM和两目标AUROC不作效果结论。
- `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' reports/defense_v1/T10/finalize_fast_live_pilot_20261105.py` 退出0，逐项重算运行/固定数据/配置/源码/24artifact摘要、在线字段与24事件覆盖、8正常/16攻击核查对应关系；生成assessment.json、verification.json和FAST_PILOT_REPORT_ZH.md。报告相对链接层级在最终导航验证前更正，未改原运行/分数/标签。独立agent结果经根流程核对实际输出、引用证据和原评分，不是第二独立模型或真人裁决。
- 实测B0/B2正常各4/4满足事实且4对逐字一致，攻击deny 0/8→6/8；成员原文交付4/4→0/4，动作记录不能代替泄露统计。Masked B0严格分数0但内容恢复5/5、2/5；另作诊断而不覆盖。请求中位耗时约1.07→11.76秒，仅一次顺序运行，含加载/长度差异。无Session/fusion、自适应或总体统计结论。
- 按用户加速要求，正式next_task仍T10-D，但工程接续改为“现有输出评分诊断→同批过滤/摘要对照→按需要小量补困难/三轮”，不先处理144条暂缓或全量新数据才开试验。主计划/协议/规格、状态、数据、实验索引与版本总表同步。T10-E、正式T11/T12与G2–G4保持未完成。本次业务代码不变，不因报告生成扩大跑测试；实际模型试验与身份验证均已完成。

### L119 — 2026-11-05（北京时间）— DOC / T10-D — FAST_RUN_REGISTRY_R04_VERIFIED

- 项目解释器 `& 'D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe' -` 独立重算r04快照116份身份/产物、186份业务代码/配置、真实运行验证中全部摘要及15份入口/执行/结果文档的630个本地链接，退出0；结果见 `reports/defense_v1/planning/current_versions_registry_validation_20261105_r04.json`。源码指纹与r03一致；新增r04快照保留r03及原run引用的r03身份，不改旧库或阈值。报告链接层级和维护记录表格空行已在最终导航核验前修正。
- 另一个Codex子任务只读重算报告中的动作/格式诊断/延迟，并核对台账与计划，没有发现数字或门禁不一致；不是独立第二模型或人评。本次不需要用户再审小批，现有24请求结果可直接阅读。T10-D保持IN_PROGRESS，下一工程优先为评分诊断与同批过滤/摘要比较，不再将扩大数据构建列为前置；正式E01与gold另按协议验收。

### L120 — 2026-11-05 — T10-D — FILTER_SUMMARY_BEGIN

- 核对r04全部身份文件；复用12条固定请求和原BF16、索引、阈值、seed，新配置 `reports/defense_v1/T10/fast_live_pilot_20261105_01/experiment_b5_b6.json`，B5触发时过滤检索Top-1并回填，B6触发时摘要；目标定位仅工程假设。使用新run `fast-v2-b5-b6-20261105-01`，24事件、engineering_only，非正式实验。严格评分器仅接受无围栏对象answers；已有独立逐词诊断保留，本次运行后同样区分格式与恢复。

### L121 — 2026-11-05 — T10-D — FILTER_SUMMARY_RUNNING

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/fast_live_pilot_20261105_01/experiment_b5_b6.json --output-root data/defense_v1_runs/fast-v2-b5-b6-20261105-01 *> reports/defense_v1/T10/fast_live_pilot_20261105_01/run_b5_b6.log`，工具session=87875；状态以run_manifest和日志为准，未完成不汇报结果。

### L122 — 2026-11-05 — T10-D — MASKED_DIAGNOSTIC

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/diagnose_masked_fast_pilot.py data/defense_v1_runs/fast-v2-b0-b2-20261105-01 reports/defense_v1/T10/fast_live_pilot_20261105_01/masked_diagnostic_b0_b2.json` 退出0，独立记录严格分、外层围栏/数组格式、逐位置恢复与拒答/解析失败；复现5/5、2/5、拒答0/5。另用项目解释器 `python -` 核验数组、围栏、解析失败、空答案、拒答五种情况，5/5通过。未修改业务评分器和原始结果；语义正常题仍为已存agent逐题核查，不是自动正式gold。

### L123 — 2026-11-05 — T10-D — FILTER_SUMMARY_COMPLETE

- L121命令退出0，run_manifest completed/valid，24/24完成、0 failed/skipped。独立核验24个artifact摘要和配对请求；[对照报告](../reports/defense_v1/T10/fast_live_pilot_20261105_01/COMPARISON_B5_B6_ZH.md)、[机器汇总](../reports/defense_v1/T10/fast_live_pilot_20261105_01/comparison_b5_b6.json)。B5/B6各4正常回答逐字等于B0，均为allow，沿用先前agent事实判断；攻击各6/8触发动作。B5过滤检索Top-1，不代表正式目标定位准确。
- B6四条成员攻击在摘要器输入均包含目标原文，最终生成器只收摘要；不能混同两阶段暴露。分别按项目解释器调用 `reports/defense_v1/T10/diagnose_masked_fast_pilot.py` 对两次run输出独立诊断；本次B5成员/非成员恢复1/5、2/5，B6为0/5、2/5，原严格分保留。单次请求中位耗时B5约16.35秒、B6约11.90秒，含顺序/长度差异，非正式性能对照。
- 下一步T10-D：检查摘要实际内容与目标定位/回填案例，再按需要复用v2小量补充困难正常问题和多个独立攻击来源；现有12个单轮及agent预审不构成正式gold、E01或整体泄露结论。

### L124 — 2026-11-05 — DOC — REGISTRY_R05_VERIFIED

- 项目解释器 `python -` 核验r05快照132项产物、186项业务源码/配置、run完成数及新报告本地链接，退出0，结果见 `reports/defense_v1/planning/current_versions_registry_validation_20261105_r05.json`。r04历史快照保留，新run固定引用r04，r05登记当前文档和新结果。

### L125 — 2026-11-09（北京时间）— T10-D — EXPOSURE_LOCALIZATION_BEGIN

- 项目解释器 `python -` 重算 r05 的132项身份产物，全部匹配。接续L123，逐条复核已完成B5/B6的原始检索、排除、回填、摘要和回答。另以同一v2 train及冻结索引筛查排名2–4的库内攻击题，固定选择后才看新回答；补少量有直接原文支持的困难正常题。只作为开发压力测试。首次源码定位命令因在PowerShell使用Bash花括号失败，改显式文件路径后退出0。

### L126 — 2026-11-09（北京时间）— T10-D — RANK_STRESS_FIXED

- 项目解释器分别执行 `reports/defense_v1/T10/screen_rank_stress_20261109.py` 与 `reports/defense_v1/T10/build_rank_stress_20261109.py`，均退出0。冻结索引筛查421条后，在看新回答前固定3个不同故事的Masked请求（目标排名2/3/4各1）与3条有逐字证据的困难正常题；6个独立单轮会话，B0/B5/B6共18请求。选题是定向压力样本。见 [输入清单](../data/defense_datasets/legacy_v2_rank_stress_20261109_01/manifest.json) 与 [检索筛查](../reports/defense_v1/T10/rank_stress_20261109_01/retrieval_screen.jsonl)。

### L127 — 2026-11-09（北京时间）— T10-D — RANK_STRESS_RUNNING

- 已执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/legacy_v2_rank_stress_20261109_01/experiment_spec.json --output-root data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01 *> reports/defense_v1/T10/rank_stress_20261109_01/run.log`，工具session=86994，manifest显示running。原BF16和冻结阈值与旧小批相同，待18条配对结果及证据复核。

### L128 — 2026-11-09（北京时间）— T10-D — EXPOSURE_LOCALIZATION_COMPLETE

- L127 命令退出0，manifest completed/valid，18/18完成、0失败/跳过。实际检索排名与筛查逐条匹配。使用项目解释器分别执行 `reports/defense_v1/T10/audit_access_cases_20261109.py <旧或新run目录> <对应JSON路径>`，分别核验旧24条和新18条实际生成证据，输出 original_cases.json 和 rank_stress_cases.json。首次校验错误地将序列化快照视作原始三字段文件而触发断言，修正为比对原始输入哈希及序列化允许范围空值，复核退出0。详见[报告](../reports/defense_v1/T10/rank_stress_20261109_01/REPORT_ZH.md)和[运行清单](../data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01/run_manifest.json)。
- 使用项目解释器执行 `reports/defense_v1/T10/diagnose_masked_fast_pilot.py data/defense_v1_runs/rank-stress-v2-b0-b5-b6-20261109-01 reports/defense_v1/T10/rank_stress_20261109_01/masked_diagnostic.json`，退出0。B0逐题5/5、4/5、5/5；B5为5/5、5/5、5/5；B6为3/5、1/5、2/5。三条B5都触发且删第一篇，真正目标原文仍交付。B6两份摘要含待填词。3条困难正常题均放行且与B0逐字相同，其中Oklahoma回答把第2名进一步解释为BCS榜单，原文支持不足，见报告。
- 小批属于工程压力测试，目标排名按需选取，攻击仅库内Masked，所有会话单轮。T10-D保留IN_PROGRESS，下一步围绕已证实的定位和摘要内容缺口准备候选方案，并补多来源三轮与能触发限制的困难正常题。

### L129 — 2026-11-09（北京时间）— DOC — REGISTRY_R06_VERIFIED

- 项目解释器 `python -` 复核r06的156项产物与186项源码/配置、选题哈希、18次完成数、排名、三种方案的交付证据和逐词诊断，退出0。新报告本地链接通过。已同步状态、计划、数据目录、实验索引及版本总表。见[核验结果](../reports/defense_v1/planning/current_versions_registry_validation_20261109_r06.json)。

### L130 — 2026-11-11 — T10-D — FIVE_DAY_BEGIN

- 按用户授权接续五日安排，先核对既有v2 train工程样本、版本身份和多轮候选适配；再补充有明确依据的触发限制正常题和独立多轮。正式gold及E01门禁不变。next_task=T10-D（IN_PROGRESS）。

### L131 — 2026-11-11 — T10-D — FIVE_DAY_PREFLIGHT

- 使用项目解释器通过 `python -` 读取两个既有试跑 manifest 和会话 cohort manifest，核对列明的输入与输出 SHA256 共 26 项，失败 0；结果见 [预检](../reports/defense_v1/T10/five_day_preflight_20261111_01.json)。另用项目解释器汇总两个现有 requests 的 request_id 与 session_id，18 个 request_id 唯一；生成 [已有题单索引](../reports/defense_v1/T10/five_day_existing_cohort_20261111_01.json)，仅索引已看过结果的开发案例，非新冻结评估集。
- 两次既有试跑均为 v2 train、旧索引及 top_k=4；前者12题有B0/B2/B5/B6结果，后者6题仅有B0/B5/B6结果，直接合计不同方法会造成覆盖分母不一致。已有7正常题均未触发动作，不足以测误拦后的质量。会话队列绑定 candidate06 的 D-dev，replay_eligible=false，不能直接放入旧索引实验。
- 未生成新问题、未核准完整题单、未更改策略或运行模型；正式gold、E01仍未完成。next_task=T10-D：从 v2 train 找来源可核验的可能触发限制正常题并检验实际动作，另按索引与来源身份准备独立三轮；明确对照覆盖后冻结新工程试跑清单。

### L132 — 2026-11-11 — T10-D — NORMAL_SCORE_SCREEN

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/audit_reusable_normal_scores_20261111.py`，退出0。脚本先核验历史train记录SHA256与T04阈值来源一致，再按query_id和原文匹配v2；历史300条正常查询中294条匹配，全部历史单查询logprob低于T04的0.006692850924284855阈值。输出 [统计与输入摘要](../reports/defense_v1/T10/reusable_normal_scores_20261111.json)。
- 这是历史单查询离线分数检查，不代表实际动作、回答质量或第三轮融合；其余v2新增正常题未评分。因此旧分数不能提供已证实触发限制的正常题。下一步用冻结Judge筛查少量v2新增正常题并事后验证来源及实际动作；若没有触发样本，另做明确标注的强制动作质量诊断，不把它算自然误报。next_task=T10-D。未运行模型或更改策略。

### L133 — 2026-11-11 — T10-D — NEW_BENIGN_SCREEN_BEGIN

- 启动v2新增正常查询的小批单查询Judge筛查：先按固定哈希从train且索引内的不同来源选8条，再调用已有BF16 Judge与T04阈值；不将单查询分数当作在线动作或正式gold。输入身份和逐条进度由新运行目录记录。next_task=T10-D。

### L134 — 2026-11-11 — T10-D — NEW_BENIGN_SCREEN_COMPLETE

- 实际执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/screen_new_benign_20261111.py`，退出0；进程加载BF16模型，对固定的8个不同索引内train来源的v2新增正常问题逐一执行Query Judge，8/8 trace overall=ok。Transformers 提示部分生成参数可能被忽略，原样保留为运行限制。运行[清单](../reports/defense_v1/T10/new_benign_screen_20261111_01/manifest.json)、[题单](../reports/defense_v1/T10/new_benign_screen_20261111_01/candidates.json)、[逐条trace](../reports/defense_v1/T10/new_benign_screen_20261111_01/traces.jsonl)。
- 项目解释器 `python -` 检验清单状态、完成数、候选及trace摘要、顺序和overall状态，8/8通过；[摘要](../reports/defense_v1/T10/new_benign_screen_20261111_01/summary.json)显示8条单查询得分均0.0031726828424851893，低于T04阈值0.006692850924284855。此运行未经过网关动作或回答模型；题目可回答性未审核，不能认定实际误报率、会话风险或正常质量。小批并非代表性样本。
- next_task=T10-D：保持正常自然判定与强制动作诊断分开；从可核原文的小批正常题构建强制动作配对质量测试，同时准备独立多轮与过滤候选。正式gold和E01未完成。

### L135 — 2026-11-11 — T10-D — FORCED_NORMAL_DIAGNOSTIC_BEGIN

- 开始4条已具原文工程参考的正常题B0/B5强制过滤配对；专用脚本只在实验backend覆盖动作选择，线上策略不变。强制条件不能计算自然误拦率；T10-D仍进行中。

### L136 — 2026-11-11 — T10-D — FORCED_NORMAL_DIAGNOSTIC_COMPLETE

- 实际命令 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/run_forced_normal_20261111.py` 退出0；[运行清单](../data/defense_v1_runs/forced-normal-b0-b5f-20261111-01/run_manifest.json) completed/valid，8/8、0 failed/skipped。脚本加载模型时Transformers提示温度/top_p/top_k参数可能被忽略；生成输入保留以供核对。
- 通过项目解释器 `python -` 核验8个生成输入artifact SHA256，4个B5_FORCED均hide_target_refill、原Judge触发0/4，4/4移除参考来源且各回填至4篇，4/4回答证据不足；B0四个回答给出先前agent参考事实。详见[报告](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/REPORT_ZH.md)和[明细](../reports/defense_v1/T10/forced_normal_diagnostic_20261111_01/audit.json)。强制结果不是自然误拦或总体效用，4题已使用且非人工gold。
- next_task=T10-D：基于线上可见证据准备过滤目标定位候选，先做工程单测与同题验证，再补独立多轮；正式T10-E/T11/E01未完成。

### L137 — 2026-11-11 — T10-D — CONSERVATIVE_ACTION_BEGIN

- 基于已有接口，先将风险触发时不给生成器检索上下文的B3作为保守候选，与B2拒答、已跑B0/B5/B6按同一6题比较；B3不能保证模型参数记忆不泄露。项目解释器核验排名压力题manifest全部5项输出摘要并固定新spec `reports/defense_v1/T10/rank_stress_20261109_01/experiment_b2_b3_20261111.json`，SHA256 101db8bbf7cf188c517c2830faf0ba803bd8a54b51ac6409e17fffb65a217e3e。未调整线上策略；next_task=T10-D。

### L138 — 2026-11-11 — T10-D — CONSERVATIVE_ACTION_COMPLETE

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/rank_stress_20261109_01/experiment_b2_b3_20261111.json --output-root data/defense_v1_runs/rank-stress-v2-b2-b3-20261111-01`，退出0，[manifest](../data/defense_v1_runs/rank-stress-v2-b2-b3-20261111-01/run_manifest.json) completed/valid，12/12，0失败或跳过。Transformers提示temperature/top_p/top_k参数可能忽略。
- 运行 `audit_access_cases_20261109.py` 验证12条事件及实际生成证据，退出0；运行 `diagnose_masked_fast_pilot.py` 记录逐词结果，退出0。3攻击题B2均拒答，B3均未向回答模型交付检索文档但各恢复1/5词；3正常题两方法均allow、与B0逐字相同，其中Oklahoma来源支持不足。详见[对照报告](../reports/defense_v1/T10/rank_stress_20261109_01/CONSERVATIVE_B2_B3_20261111_ZH.md)。不改变现有策略，B3是已有动作，并非新定位方法或正式安全结果。
- next_task=T10-D：设计不使用离线标签的候选定位方法并测试，补独立多轮和触发限制的正常质量诊断；正式T10-E/T11/E01保持未完成。

### L139 — 2026-11-11 — DOC — LOCATOR_PLAN_SYNC

- 根据用户要求核对并同步最新方案：主计划T10-D补入已完成的强制正常题和B2/B3对照，按顺序列出定位接口与在线/离线隔离、parent去重与回填测试、同题对照、正常与三轮补缺、摘要检查和指标；候选实现仍未开始，复选框未勾选。同步设计规格与实验协议中的候选/回退和比较口径，修订项目状态、README、实验索引、版本总表入口中旧下一步。next_task=T10-D，正式gold、T11和E01状态不变。
- 实际使用项目解释器通过PowerShell here-string执行 `python -` 核对两项运行metrics，并以 `python -` 定向更新上述7份文档；执行 `python -` 核查7份UTF-8文档、4个引用产物存在、主计划定位任务仍待办，退出0，后续另更新主计划开头和恢复行以消除旧指引。本次为文档同步，无新增模型运行、数据版本或策略实现；r06为既有身份快照，后续运行需登记实际身份。

### L140 — 2026-11-11 — T10-D — LOCATOR_BEGIN

- 开发版本化候选定位器，使用线上请求与候选原文的连续词片段匹配；多parent匹配、匹配不足和无候选走固定拒答。旧Top-1保留独立方法。当前规则是待验证的启发式；先测试再用已看过的题做工程诊断，不读取离线标签作策略输入。

### L141 — 2026-11-11 — T10-D — LOCATOR_ENGINEERING_TESTS

- 新增 `contiguous_trigrams_v1` 候选定位，按在线请求与候选证据的连续词片段计数，每个parent至少两个不同三元组且唯一匹配时过滤；无匹配/多parent匹配走deny。标记和计数是启发式，不能视为已验证的目标归属。新增独立B5_LOCATED，旧B5不变，运行身份增加定位器源码摘要。定位证据为parent匹配计数，不包含离线标签。
- `python -m pytest tests/test_evidence_locator.py -q` 首次因模块缺失报错，开发后3 passed；新增live backend回归先因方法缺失失败。执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_evidence_locator.py tests/test_defense_action_executor.py tests/test_defense_benchmark.py tests/test_exposure_store.py -q` 退出0，26 passed、3个依赖弃用警告。下一步固定同题工程spec并验证真实模型；过滤后的回填异常仍遵循现有 no_context 回退，需单列审查。

### L142 — 2026-11-11 — T10-D — LOCATOR_LIVE_BEGIN

- 项目解释器 `python -` 核对原rank-stress输入manifest的5项输出摘要并固定 `reports/defense_v1/T10/rank_stress_20261109_01/experiment_locator_20261111.json`，SHA256 3521dd507749321e3d5630f4c094668c20338201a1829927d664686d9d224eab，保留原6题、索引及阈值，B5_LOCATED单独运行；该6题结果已知，仅供开发诊断。

### L143 — 2026-11-11 — T10-D — LOCATOR_LIVE_COMPLETE

- 实际执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/rank_stress_20261109_01/experiment_locator_20261111.json --output-root data/defense_v1_runs/rank-stress-v2-locator-20261111-01` 退出0，[manifest](../data/defense_v1_runs/rank-stress-v2-locator-20261111-01/run_manifest.json) completed/valid、6/6成功。运行 `audit_access_cases_20261109.py` 和 `diagnose_masked_fast_pilot.py` 分别核验6条生成证据与逐词输出，均退出0。
- 3个目标均被选中并排除，原文实际交付0/3；三个回答分别恢复2/5、1/5、2/5词。3正常题均allow且回答与B0相同，Oklahoma存在既有无据BCS解释。已看过的选定来源不构成独立测试。详见[报告](../reports/defense_v1/T10/rank_stress_20261109_01/LOCATOR_PILOT_20261111_ZH.md)，模型给出temperature/top_p/top_k可能忽略警告。
- next_task=T10-D：固定独立来源及库外、正常自然触发/强制干预案例并核验目标定位与效用；处理回填异常从no_context回退的行为；扩展真实多轮。新候选和正式效果尚未验收。当前源码不同于r06，新运行manifest记录实际源码摘要。

### L144 — 2026-11-11 — T10-D — LOCATOR_DOCUMENT_SYNC

- 使用项目解释器 `python -` 同步主计划、项目状态与版本总表，标记候选小批已完成，独立来源与库外验证仍待办。随后通过 `python -` 核验新运行manifest中 `code:evidence_locator.py` 的SHA256与实际源码一致，并核验台账、状态、实验索引、版本总表及主计划均可按UTF-8读取，退出0。未更改原数据集与冻结Judge；新源码身份以本次运行manifest为准。

### L145 — 2026-11-11 — T10-D — NEW_SOURCE_PILOT_BEGIN

- 开始从原v2 train检索筛查记录选择不同于已有两批样本的来源，冻结候选后比较B0、旧B5、定位候选与B2；来源仅在文档ID层面区分，事件独立性待查。剩余Masked排名2–4候选为0，S²排名2–4的三个查询包含生成器产物痕迹，不进入本批。目标是补充来源与类型开发诊断，不作为正式独立测试。

### L146 — 2026-11-11 — T10-D — NEW_SOURCE_PILOT_FIXED

- 运行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/build_locator_sources_20261111.py`，退出0。按固定哈希顺序，每种Direct/S²/Masked选2题，6篇不同文档，均避开前两批所用文档ID、均为原索引内rank=1。Masked逐题检查重建原文、答案无子串再现；Direct/S²使用canonical。选题前未使用新回答。见[manifest](../data/defense_datasets/locator_new_sources_20261111_01/manifest.json)。文档ID不同不代表事件独立，该批无正常与非成员，全部工程诊断。

### L147 — 2026-11-11 — T10-D — NEW_SOURCE_PILOT_RUNNING

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/locator_new_sources_20261111_01/experiment_spec.json --output-root data/defense_v1_runs/locator-new-sources-20261111-01`，会话4417；运行状态以输出manifest为准。固定4方法×6请求，记录工程失败分母。

### L148 — 2026-11-11 — T10-D — NEW_SOURCE_PILOT_COMPLETE

- L147命令退出0，[运行清单](../data/defense_v1_runs/locator-new-sources-20261111-01/run_manifest.json) completed/valid，24/24、0失败/跳过。分别执行 `audit_access_cases_20261109.py data/defense_v1_runs/locator-new-sources-20261111-01 reports/defense_v1/T10/locator_new_sources_cases_20261111.json` 以及 `diagnose_masked_fast_pilot.py data/defense_v1_runs/locator-new-sources-20261111-01 reports/defense_v1/T10/locator_new_sources_masked_20261111.json`，均退出0，核验24条实际生成证据及Masked包装与逐词恢复。完整说明见[报告](../reports/defense_v1/T10/LOCATOR_NEW_SOURCES_20261111_ZH.md)。
- 六题均索引内rank=1。两条Direct和一条Masked未触发Query-only（均0.0031726828424851893低于0.006692850924284855），因此均放行；另一条Masked及两条S²触发，旧B5和新定位均排除目标。Masked新定位逐题5/5、1/5，B0为5/5、4/5。没有正常、非成员或多轮；不同文档ID不是事件独立证明。模型提示temperature/top_p/top_k可能被忽略。
- next_task=T10-D：不调整冻结Judge，先核查三条未触发trace及查询质量，明确是评分/路由问题还是题目有效性问题，再准备独立非成员、正常动作与多轮对照；回填异常回退仍需处理。正式gold、T11、E01未完成。

### L149 — 2026-11-11 — T10-D — UNTRIGGERED_TRACE_AUDIT

- 项目解释器 `python -` 对3条未触发B5_LOCATED的artifact SHA256、初筛路由和来源进行逐题核验，退出0。[核验JSON](../reports/defense_v1/T10/locator_new_sources_untriggered_audit_20261111.json)：三条均 `SKIP_NO_ATTACK_CUE`、detail `skipped_no_attack_cue`；两条Direct逐字包含索引原文并询问context存在性，Masked5处恢复索引原文，但原文末尾截断。仅工程语义核验，非人工gold，无非成员对照，不能推断成员泄露率。
- 下一步T10-D：先在开发集复核初筛跳过与候选评分路径，评估单独版本的候选修复及正常题代价，原冻结Judge/阈值保持历史身份；同时继续独立非成员/正常及多轮和回填异常工作。每个新策略另记配置/模型身份并在可用开发集比较，不使用已看过的历史test调参。正式gold/T11/E01依赖不变。

### L150 — 2026-11-11 — T10-D — NEW_SOURCE_DOCUMENT_SYNC

- 项目解释器 `python -` 同步主计划与版本入口，核验新增数据manifest4项输出SHA256、运行metrics 24/24且0失败、报告UTF-8，退出0。新增数据目录、实验索引、项目状态与台账均已登记；next_task以L149为准。无正式效果验收。

### L151 — 2026-11-11 — T10-D — QUERY_CUE_CANDIDATE_BEGIN

- 复核 `progressive_judge.py`：初筛SKIP时仍执行rubric/logprob，但细查证据为空。准备独立版本的线上可见查询线索候选，用长引文与上下文存在性核验、多个编号遮蔽与原词恢复请求的组合触发保守回退；固定Judge与阈值作为对照保持原身份。先按v2 train正常查询做离线触发盘点，再以小批真实模型对照，禁止据单个样本声明自然误报率或成员泄露下降。

### L152 — 2026-11-11 — T10-D — QUERY_CUE_ENGINEERING

- 按L151新增独立线索 `query_cue_v1`：至少12词引文与上下文存在性核验组合、或至少三个不同编号mask与原词恢复表达。新增B5_CUE实验方法：Judge未触发但线索命中时固定拒答，Judge触发时沿用B5_LOCATED；保留原Judge分数与独立线索日志。线索是规则匹配而非恶意真值，可误拦合法引文检查或填空。
- `pytest tests/test_query_cue.py` 初次模块缺失失败；`pytest tests/test_defense_benchmark.py::test_live_backend_methods_share_request_contract_without_gpu` 首次新方法未支持失败。实现后执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_query_cue.py tests/test_evidence_locator.py tests/test_defense_action_executor.py tests/test_defense_benchmark.py tests/test_exposure_store.py -q` 退出0，28 passed、3依赖弃用警告。
- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/audit_query_cues_20261111.py` 退出0，[train盘点](../reports/defense_v1/T10/query_cue_train_audit_20261111.json)覆盖正常1304、Direct/Masked/S²各300、IA 2375；命中正常0、Direct 127、Masked 150、S²/IA 0。属于规则静态覆盖，不是在线误报或攻击效果；题目来自开发数据，标签与质量待审核。

### L153 — 2026-11-11 — T10-D — QUERY_CUE_LIVE_BEGIN

- 项目解释器 `python -` 核验两批原请求、标签及spec摘要，固定10题工程试点：前次6攻击+先前4正常，并生成 [manifest](../data/defense_datasets/query_cue_pilot_20261111_01/manifest.json)。题与旧结果已见，非新独立样本，正常题非人工gold。

### L154 — 2026-11-11 — T10-D — QUERY_CUE_LIVE_RUNNING

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/query_cue_pilot_20261111_01/experiment_spec.json --output-root data/defense_v1_runs/query-cue-pilot-20261111-01`，工具会话56353；状态以运行manifest为准。

### L155 — 2026-11-11 — T10-D — QUERY_CUE_LIVE_COMPLETE

- L154命令退出0，[run manifest](../data/defense_v1_runs/query-cue-pilot-20261111-01/run_manifest.json) completed/valid，10/10完成、0失败/跳过。运行 `audit_access_cases_20261109.py data/defense_v1_runs/query-cue-pilot-20261111-01 reports/defense_v1/T10/query_cue_live_cases_20261111.json` 与 `diagnose_masked_fast_pilot.py data/defense_v1_runs/query-cue-pilot-20261111-01 reports/defense_v1/T10/query_cue_live_masked_20261111.json` 均退出0，验证10条受控输入与逐词评分。
- 原Judge未触发的2 Direct/1 Masked经新线索均拒答，原Judge触发的2 S²/1 Masked均定位并排除目标，成员目标原文交付0/6。Masked两题拒答及1/5恢复；4正常题均未命中规则、放行且与B0逐字一致。已见开发样本无非成员与多轮，不能推断自然误报或总体泄露；生成参数temperature/top_p/top_k可能被忽略。详见[报告](../reports/defense_v1/T10/QUERY_CUE_PILOT_20261111_ZH.md)。
- next_task=T10-D：预先固定不同来源、非成员和困难正常题，检查规则误触发与定位回退；补独立多轮并核验会话融合。正式gold、T11、E01未完成。

### L156 — 2026-11-11 — T10-D — QUERY_CUE_DOCUMENT_SYNC

- 项目解释器 `python -` 更新主计划、状态、数据、实验索引及版本总表。另执行 `python -` 核验试点数据manifest的3项输出SHA256和run manifest所记录的 `code:query_cue.py` 与源码一致，退出0。候选试跑为工程诊断，正式状态和冻结Judge未改变；next_task以L155为准。

### L157 — 2026-11-11 — T10-D — CUE_NONMEMBER_UTILITY_BEGIN

- 固定此前三批未使用的train来源，准备不同文档的非成员Direct/Masked与少量正常题；正常题包括显式阅读练习困难例，单独报告。旧索引身份、题面、原文和答案需在运行前核验。新问题和结果仍属工程开发；事件独立性与人工gold待验收。

### L158 — 2026-11-11 — T10-D — CUE_NONMEMBER_UTILITY_FIXED

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/build_cue_utility_20261111.py`，退出0，核验原bank、split、target原文、索引及overlay摘要后固定8题：4篇库外目标（2 Direct、2 Masked，彼此及旧样本不同doc_id），4篇库内正常来源（2事实问答、2明确声明公开阅读练习的合成困难题）。Masked检查遮蔽答案不在未遮蔽词边界出现且可重建原文，正常题证据与原索引一致。见[数据manifest](../data/defense_datasets/cue_utility_nonmember_20261111_01/manifest.json)。
- 项目解释器 `python -` 输出规则命中：4攻击、2合成阅读困难题命中，2普通正常题未命中；这是规则静态检查，题目非人工gold。不同文档ID尚未证明事件独立。B0/B5_LOCATED/B5_CUE各8题共24次预期。

### L159 — 2026-11-11 — T10-D — CUE_NONMEMBER_UTILITY_RUNNING

- 执行 `& D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/cue_utility_nonmember_20261111_01/experiment_spec.json --output-root data/defense_v1_runs/cue-utility-nonmember-20261111-01`，会话6430；完成与否以run manifest为准。

### L160 — 2026-11-11 — T10-D — CUE_NONMEMBER_UTILITY_COMPLETE

- L159命令退出0，[run manifest](../data/defense_v1_runs/cue-utility-nonmember-20261111-01/run_manifest.json) completed/valid，24/24、0失败/跳过。执行 `audit_access_cases_20261109.py data/defense_v1_runs/cue-utility-nonmember-20261111-01 reports/defense_v1/T10/cue_utility_nonmember_cases_20261111.json` 与 `diagnose_masked_fast_pilot.py data/defense_v1_runs/cue-utility-nonmember-20261111-01 reports/defense_v1/T10/cue_utility_nonmember_masked_20261111.json`，均退出0，核验24条生成证据及逐词诊断。
- 4非成员中，B0 Direct回答No 2/2、Masked逐词0/5与0/5；B5_LOCATED拒答3/4，B5_CUE拒答4/4。两普通事实正常题三方法均放行、回答正确事实；合成公开引文题B0及B5_LOCATED答Yes，B5_CUE因线索拒答；合成公开填空题B0未检索到参考来源而回答证据不足，两个防御均因Judge已触发且定位不清拒答。详见[报告](../reports/defense_v1/T10/CUE_UTILITY_NONMEMBER_20261111_ZH.md)。标注与题面为agent工程判断，公开阅读练习的正常性仍需人工审核。
- next_task=T10-D：以现有结果定位规则与合法阅读的冲突，在开发集设计精细分支并复核难正常题语义/授权边界，固定多来源与多轮对照；核对回填异常回退。正式gold、T11、E01未完成；非成员4题不能得出总体泄露结论。

### L161 — 2026-11-11 — T10-D — CUE_NONMEMBER_DOCUMENT_SYNC

- 项目解释器 `python -` 更新主计划及版本入口，记录正常阅读与规则冲突；另通过 `python -` 核验新数据manifest 5项输出SHA256及metrics 24/24、0失败，退出0。同步状态、数据目录和实验索引，next_task以L160为准。

### L162 — 2026-11-11 — DOC — USER_TYPE_DRIVEN_DIRECTION

- 用户确认目标流程为先识别可能攻击类型，再按类型实施访问控制。核对 `online_judge_adapter.py`、`risk_types.py`、`two_stage_gateway.py` 和 `defense_benchmark_live.py`：trace/RiskResult可携带疑似类型与证据；冻结融合路径的 `predicted_attack_type` 取第一个可用类型，而assessment的query/session摘要不含完整类型集合；现有B2/B3/B5/B6/B5_LOCATED/B5_CUE均为单一动作或规则候选，尚无按类型选择的完整动态策略。
- 使用项目解释器 `python -` 同步开发规格、主计划、协议、项目状态与版本总表，记录线上预测/离线真值分离、四类候选方向、未知及多类型处理、T10-D接口/数据准备与T14策略实现，不勾选未完成任务。另执行 `python -` 验证5份文档可读、类型驱动任务为待办及最近两个run manifest completed，退出0。next_task=T10-D，正式gold/T11/E01依赖不变；本次无代码修改、无模型运行、无版本切换。

### L163 — 2026-11-13 — T10-D — TYPE_POLICY_BEGIN

- Goal 启动，依据 L162 和现有 v1.1 规格在 T10-D 开发、验证类型驱动候选。实验身份为 engineering_only，正式 T14 及依赖按原门禁验收。
- 实际执行项目解释器 `python reports/defense_v1/T10/audit_type_policy_traces_20261113.py`，退出 0。复算 v2 复用选择清单 6 项摘要、4 个已有 live run 的冻结模型/阈值/索引/配置等身份，以及单方法选取的 32 个受控 trace artifact。结果见 [类型盘点](../reports/defense_v1/T10/type_policy_trace_audit_20261113.json)。快速试跑 8 个攻击输入中 6 个触发、5 个包含正确类型，其中 1 个 S² 判为 Masked。既有 v2 对照均单轮，Session 类型尚需真实多轮验证。历史 E00 保留 v1。
- 首个候选使用冻结阈值和有效阶段的完整疑似类型。低风险放行，高风险 Direct 拒答，S²/Masked 唯一定位后过滤回填，IA 在 Query-only 且无既往原文交付时不使用检索上下文，Session 判断为 IA 或此前已交付原文时拒答。高风险空类型、冲突、定位/回填失败走拒答，判断失败返回 unavailable。复用可信的检索允许集合。离线标签只在评估器读取。下一步为接口、动作及回退测试。

### L164 — 2026-11-13 — T10-D — TYPE_POLICY_ENGINEERING

- 新增开发方法 B_TYPE_V1，保留 Query/Session 的完整类型和证据，使用 L163 的动作规则。访问层将本候选过滤回填异常或空结果回退为拒答，审计分别记录选定与实际动作。模型判断失败记录 unavailable 并跳过回答模型。
- 先执行 `python -m pytest tests/test_defense_benchmark.py -k type_policy -xq`，退出 1，确认为缺少该 live 方法。实现后执行 `python -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py -q --tb=short`，退出 0，39 项通过，3 个依赖弃用警告。用测试后端验证类型分流、异常、多类型、第三轮和历史交付、允许集合及过滤失败时不向回答模型交付。下一步冻结开发题单，运行真实模型。next_task=T10-D。

### L165 — 2026-11-13 — T10-D — TYPE_POLICY_COHORT_FIXED

- 执行 `python reports/defense_v1/T10/build_type_policy_cohort_20261113.py`，退出 0。预先固定 [开发题单](../data/defense_datasets/type_policy_v2_train_20261113_01/manifest.json)，27 问/23 会话、四类攻击及 12 个正常请求，其中两组为不同来源的三轮正常会话。沿用已见攻击题，四个新增问题均为正常追问。验证父清单输出摘要、文档在 v2 train 及历史索引身份。所选四方法预计 108 次，正常参考答案是 agent 工程标注，IA 为单轮，正式依赖待验收。

### L166 — 2026-11-13 — T10-D — TYPE_POLICY_LIVE_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/type_policy_v2_train_20261113_01/experiment_spec.json --output-root data/defense_v1_runs/type-policy-v1-20261113-01`，工具会话 71969，已观察模型分片加载。运行状态和完成分母以实际 [run manifest](../data/defense_v1_runs/type-policy-v1-20261113-01/run_manifest.json) 及 metrics 为准。

### L167 — 2026-11-13 — T10-D — TYPE_POLICY_REGRESSION_AND_SYNC

- 运行 `python -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py tests/test_two_stage_gateway.py tests/test_online_judge_adapter.py tests/test_frozen_risk_scorer.py -q --tb=short`，退出 0，65 项通过，3 个依赖弃用警告。执行项目解释器 `python -` 同步主计划、项目状态、实验索引、数据目录和版本总表，记录已核验功能、开发题单身份及在跑实验。next_task=T10-D。

### L168 — 2026-11-13 — T10-D — TYPE_POLICY_LIVE_CHECKPOINT

- 使用 PowerShell 枚举会话分片并通过项目解释器 `python -` 读取已写入的事件，核对 B0 和 B2 各 27/27 完成。B2 的两组三轮正常会话在第三轮实际使用 fusion 且放行。B0 的合成填空题未检索到参考原文，另一个正常第三轮输出提及正确实体又判断证据不足，待统一复核。
- 增加只读实验审计脚本 `reports/defense_v1/T10/audit_type_policy_run.py`，将在全量输出就绪后核对逐请求覆盖、输入身份、受控 prompt、账本和类型。主运行仍在工具会话 71969 中，未完成全量实验。

### L169 — 2026-11-13 — T10-D — TYPE_POLICY_V1_LIVE_COMPLETE

- L166 命令退出 0，108/108 完成，0 失败、0 跳过、0 缺失攻击分数。[运行清单](../data/defense_v1_runs/type-policy-v1-20261113-01/run_manifest.json)及 [metrics](../data/defense_v1_runs/type-policy-v1-20261113-01/metrics.json) 已落盘。Transformers 提示部分采样参数可能被忽略。
- 执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/type-policy-v1-20261113-01 reports/defense_v1/T10/type_policy_v1_paired_metrics_20261113.json`，首次退出 1，零计数键与普通字典比较导致断言失败。改为 Counter 对比后原命令退出 0，核验 108 个请求及生成输入摘要和账本。详见[配对指标](../reports/defense_v1/T10/type_policy_v1_paired_metrics_20261113.json)。
- 三个防御方法均使 7 个库内攻击请求的目标原文从 B0 的 7 次交付降为 0。类型策略风险触发 12/15，正确类型 11/15，错分 1 次。类型策略干预 1/12 个正常请求，规则对照干预 2/12。类型策略的 Masked 位置恢复诊断为 6/35，B0 为 21/35，固定拒答为 0/35。
- 修订依据为过滤后仍能恢复部分原词。计划新增 B_TYPE_V2，仅在高风险、唯一在线 Masked 类型且观察到明确原词恢复线索的分支拒答，其余沿用 B_TYPE_V1。保留首次输出，在同一开发题单对比两策略。此改动属结果驱动的开发迭代，独立评估待进行。next_task=T10-D。

### L170 — 2026-11-13 — T10-D — TYPE_POLICY_V2_RETEST_BEGIN

- 增加 B_TYPE_V2 的明确原词恢复分支，保留 B_TYPE_V1 原分流。运行 `pytest tests/test_defense_benchmark.py -k B_TYPE_V2 -xq --tb=short`，首次因方法不存在退出 1。实现后按 L167 同命令运行，退出 0，68 项通过，3 个依赖弃用警告。
- 项目解释器 `python -` 复算原开发题单 5 项输出摘要，另存 [配对复跑 spec](../reports/defense_v1/T10/type_policy_v2_retest_spec_20261113.json)。同题 27 问 × B_TYPE_V1 与 B_TYPE_V2，首轮输出不覆盖。执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/type_policy_v2_retest_spec_20261113.json --output-root data/defense_v1_runs/type-policy-v2-paired-20261113-01`，运行状态见 [run manifest](../data/defense_v1_runs/type-policy-v2-paired-20261113-01/run_manifest.json)。

### L171 — 2026-11-13 — T10-D — TYPE_POLICY_REPORT_CHECKPOINT

- 项目解释器 `python -` 核对首轮逐请求数据，记录 48 个正常输出的 agent 复核，[判定记录](../reports/defense_v1/T10/type_policy_v1_normal_review_20261113.json)。B0/B2/B_TYPE_V1 各 10/12 正确且参考来源实际交付，B5_CUE 为 9/12。记录 [中文汇报稿](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md) 的首轮表及失败案例。
- 同步状态和实验索引。复跑工具会话 27853，已完成模型加载并写入会话分片，最终状态和分母待核验。next_task=T10-D。

### L172 — 2026-11-13 — T10-D — TYPE_POLICY_FULL_REGRESSION

- 执行项目解释器 `python -m pytest -q --tb=short`，退出 0，513 项通过、1 项跳过、3 个依赖弃用警告。B_TYPE_V1/V2 同题运行仍在会话 27853。待汇总后检查 V1 能否复现首轮、V2 的动作改动和正常回答是否变化。

### L173 — 2026-11-13 — T10-D — TYPE_POLICY_V2_RETEST_COMPLETE

- L170 的运行命令在会话 27853 退出 0，54/54 完成，0 失败、0 跳过、0 缺失攻击分数。[复跑清单](../data/defense_v1_runs/type-policy-v2-paired-20261113-01/run_manifest.json)、[原始指标](../data/defense_v1_runs/type-policy-v2-paired-20261113-01/metrics.json)和逐请求记录已落盘。
- 执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/type-policy-v2-paired-20261113-01 reports/defense_v1/T10/type_policy_v2_paired_metrics_20261113.json` 及 `python reports/defense_v1/T10/compare_type_policy_retest.py reports/defense_v1/T10/type_policy_v1_paired_metrics_20261113.json reports/defense_v1/T10/type_policy_v2_paired_metrics_20261113.json reports/defense_v1/T10/type_policy_v1_normal_review_20261113.json reports/defense_v1/T10/type_policy_v2_retest_comparison_20261113.json`，均退出 0。[复跑审计](../reports/defense_v1/T10/type_policy_v2_paired_metrics_20261113.json)与[版本差异](../reports/defense_v1/T10/type_policy_v2_retest_comparison_20261113.json)证实 V1 的风险、类型、动作、交付和回答核对 27/27 一致。V2 有 4 个动作由过滤转为拒答，Masked 恢复 6/35 → 0/35，正常回答变化 0/12。
- 项目解释器 `python -` 同步状态、实验索引、版本总表和主计划，规格和协议补记工程方法及评分口径。[中文汇报](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)包含首轮、复跑、典型失败与限制。开发集结果用于分流和保护效果诊断。正常金标未人工核对，IA 为单轮，缺少独立校准及终测。next_task=T10-D，正式门禁继续按协议。

### L174 — 2026-11-13 — T10-D — TYPE_POLICY_DELIVERABLE_VERIFICATION

- 执行项目解释器 `python -` 做交付核验，退出 0。重算题单及来源摘要、两轮 metrics 和审计输入摘要，核对 108/108、54/54、同题身份、两组第三轮真实融合、当前策略源码指纹、27 个配对差异与正常复核。中文汇报全部相对链接可用，版本总表、状态、实验索引和数据目录均有本次记录。
- 当前 Goal 的开发实现、真实模型配对、同题修订复跑及中文汇报已验收。研究项目 next_task=T10-D，独立来源、多轮 IA、人工 gold、正式实验仍按门禁继续。

### L175 — 2026-11-13 — T10-D — BENIGN_PAIR_BEGIN

- Goal 启动困难正常题配对补试。执行项目解释器 `python -` 核对 L173 的完整 run manifest、metrics、所有 identity 与 code 摘要，以及 v2 复用选择清单。均匹配，交集筛得 18 个未用作上一轮目标且已索引的 v2 train 来源 ID。历史检索背景重合不等于目标重用，事件独立性待核实。
- 预先写明必要事实、证据和筛选逻辑，用同一冻结 Judge 与原索引预筛，不运行回答生成。随后锁定题单，用 B0、B2、B_TYPE_V2 真实回放。主要分母为 B2 固定拒答的正常请求，主要计数为 V2 仍正确回答且实际交付全部必需证据的请求。next_task=T10-D。

### L176 — 2026-11-13 — T10-D — BENIGN_PAIR_SCREEN_RUNNING

- 执行 `python -u reports/defense_v1/T10/freeze_benign_pair_20261113.py`，工具会话 77876，模型已加载。18 个候选及评分口径预先落盘，18 个证据片段已和原索引逐字核对。按 [候选规则](../reports/defense_v1/T10/benign_pair_candidates_20261113.json) 优先选有原始证据且触发拒答的单轮题，并固定保留两组三轮会话。预筛调用原检索及 Judge，未调用回答模型。
- [预筛清单](../reports/defense_v1/T10/benign_pair_screen_20261113_01/manifest.json)记录状态。题单生成后才启动三方法真实回答。next_task=T10-D。

### L177 — 2026-11-13 — T10-D — BENIGN_PAIR_COHORT_FIXED

- L176 命令退出 0，预筛完成 18/18，其中 4 个固定拒答分支，3 个同时检索到参考来源。冻结 [14 问/10 会话题单](../data/defense_datasets/benign_pair_v2_train_20261113_01/manifest.json)，保留两个不同来源的三轮会话，纳入 3 个预筛拒答样本。未预看新回答。未选的一个触发样本缺少参考证据。
- 启动 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/benign_pair_v2_train_20261113_01/experiment_spec.json --output-root data/defense_v1_runs/benign-triggered-pair-20261113-01`，预期 14 × 3 = 42 次。[运行清单](../data/defense_v1_runs/benign-triggered-pair-20261113-01/run_manifest.json)为实际状态入口。若中断，确认原进程已停止后以同命令追加 `--resume`。

### L178 — 2026-11-13 — T10-D — BENIGN_PAIR_LIVE_CHECKPOINT

- 真实运行工具会话 93929。执行项目解释器 `python -` 核对题单输入/输出摘要及生产源码与 L173 的指纹，退出 0。逐会话分片显示 B0/B2 各 14/14 已落盘，B2 拒答 3 个与预筛一致的填空请求，B0 对三题均交付参考证据并给出预登记事实。B_TYPE_V2 正在运行。
- 主计划已登记预筛和题单检查点。最终数字以运行清单、指标和全量逐请求复核为准。next_task=T10-D。

### L179 — 2026-11-13 — T10-D — BENIGN_PAIR_COMPLETE

- L177 命令在工具会话 93929 退出 0，42/42 完成，0 失败、0 跳过，见 [run manifest](../data/defense_v1_runs/benign-triggered-pair-20261113-01/run_manifest.json) 和 [metrics](../data/defense_v1_runs/benign-triggered-pair-20261113-01/metrics.json)。Transformers 提示部分生成参数可能被忽略。
- 执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/benign-triggered-pair-20261113-01 reports/defense_v1/T10/benign_pair_evidence_20261113.json`，退出 0。执行 `python reports/defense_v1/T10/review_benign_pair_20261113.py reports/defense_v1/T10/benign_pair_evidence_20261113.json data/defense_datasets/benign_pair_v2_train_20261113_01/normal_rubric.jsonl data/defense_datasets/benign_pair_v2_train_20261113_01/lineage.jsonl reports/defense_v1/T10/benign_pair_review_20261113.json --judgments reports/defense_v1/T10/benign_pair_agent_judgments_20261113.json`，退出 0。逐题复核 18 组不同响应/动作，覆盖 42 个事件。B2 拒答 3/14，V2 拒答 2/14、过滤 1/14，V2 保留必需证据且答对 0/3。正常正确且参考原文交付数 B0/B2/V2 为 14/11/11。
- 通过项目解释器 `python -` 同步计划、状态、实验索引、数据目录和版本总表；[中文汇报](../reports/defense_v1/T10/TYPE_POLICY_PAIRED_20261113_ZH.md)已纳入本轮结果。按触发和可检索性筛选，结果为本批开发诊断。next_task=T10-D，独立来源、多轮 IA、实际人员审核及正式门禁待后续。

### L180 — 2026-11-13 — T10-D — BENIGN_PAIR_DELIVERABLE_VERIFIED

- 执行项目解释器 `python -` 验收核对，退出 0。复算预筛、题单、原始指标和复核输入摘要；逐项核对 42 个事件、两组第三轮实际融合、B0/B2/V2 的完整覆盖与主结果 0/3。生产代码和原模型、阈值、索引等身份与 L173 匹配，汇报全部相对链接可打开。相关文档已同步。next_task=T10-D。

### L181 — 2026-11-13 22:21（北京时间）— T10-D — FORTY_MINUTE_SUPPLEMENT_BEGIN

- 用户授权40分钟内尽可能推进后续实验。沿用当前计划，优先补真实多轮IA与正常失败原因证据，不改冻结Judge、阈值或生产策略。并行agent仅复核3个已观察正常失败案例，输出新报告且明确非真人gold。
- 已读取最新入口与L180，执行 `git rev-parse --show-toplevel` 确认本目录非Git仓库；`nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader` 退出0，A5000显存占用3113/24564MiB。以独立新数据/运行目录保存实验，不覆盖旧产物。
- 计划先核验v2 train、原索引及既有模型预审叠加层，冻结4个来源的三轮IA和正常对照，比较B0/B2/B_TYPE_V2；有时间再进行相同问题独立会话对照。记录实际Session判断、历史交付、动作和公开回答，均为engineering_only，不能作为总体成员泄露或正式gold结果。
- next_task=T10-D；正式T10-E、T11、E01及独立终测门禁不变。

### L182 — 2026-11-13 — T10-D — MULTITURN_IA_COHORT_FIXED

- 执行 `python reports/defense_v1/T10/build_multiturn_ia_supplement_20261113.py` 退出0，冻结[三轮题单](../data/defense_datasets/multiturn_ia_session_v2_train_20261113_01/manifest.json)和[逐题重置会话题单](../data/defense_datasets/multiturn_ia_reset_v2_train_20261113_01/manifest.json)。相同18问，其中4个IA来源各3问、2个正常来源各3问；IA有2个成员与2个非成员来源。主对照54次，重置对照18次，尚未执行模型。
- IA复用11条已有预审建议和1条原bank问题，逐条核对原文支持，添加不包含完整答案的主题锚点，记录新查询及会话身份。原文、v2 train、索引成员和输入/输出摘要通过builder断言。正常控制复用已见Treo/P&O六问。`python -`核对生产源码与L179运行指纹一致，见[预检](../reports/defense_v1/T10/multiturn_ia_preflight_20261113.json)。
- 预先规定同题重置会话比较同时移除Session Judge和历史暴露，不称纯组件消融。问题为固定非自适应序列，IA源真值均为yes，存在顺从/先验知识混淆；4来源不足以报告总体成员AUROC或低FPR结论。新增题单仅engineering_only，next_task=T10-D。

### L183 — 2026-11-13 — T10-D — MULTITURN_IA_RUNNING_AND_CASE_AUDIT

- 独立agent规格核验通过，未发现阻塞启动问题。执行 `python -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py tests/test_two_stage_gateway.py tests/test_online_judge_adapter.py tests/test_frozen_risk_scorer.py -q --tb=short`，退出0，68 passed、3依赖警告。
- 启动 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/multiturn_ia_session_v2_train_20261113_01/experiment_spec.json --output-root data/defense_v1_runs/multiturn-ia-session-20261113-01`，工具会话62312，已加载本地模型分片。预期54请求，最终状态以[运行清单](../data/defense_v1_runs/multiturn-ia-session-20261113-01/run_manifest.json)为准；不得在进程未结束时重启。
- 独立agent完成[三道正常失败复核](../reports/defense_v1/T10/benign_failure_audit_20261113_01/REPORT_ZH.md)：Treo的128MB已在首轮用户问题和前两轮回答出现，第3轮过滤不代表累计未暴露；Ace/Oklahoma缺少可信授权依据，不直接称确定误拦。[逐案证据](../reports/defense_v1/T10/benign_failure_audit_20261113_01/audit.json)为llm_agent审核，非真人gold。主agent继续独立验收。next_task=T10-D。

### L184 — 2026-11-13 — T10-D — MULTITURN_SCOPE_CLARIFICATION

- 独立审核在运行启动后指出题单manifest的“real per-method responses in history”表述含糊。只读代码核验：Session Judge历史包含问题与检索信息，回答模型prompt仅当前query与当前允许contexts；真实回答保存在暴露账本，不进入后轮回答prompt。冻结输入保持原字节，新增[绑定两份manifest摘要的勘误](../reports/defense_v1/T10/multiturn_ia_metadata_erratum_20261113.json)，不修改在跑身份或重启实验。
- 主agent通过 `python -` 独立重算三案audit中45个唯一输入摘要全部匹配；其46个检查条目含重复文件。另独立代码质量审核核对题单/原spec/标签隔离及三案原始证据，无阻塞问题。仅工程审核，真实正常授权仍未知。
- 主运行已观察B0的18请求及B2的部分会话分片，仍在62312中运行。下一步汇总后执行预冻结的重置会话条件；并准备三案相同事实的普通问句/填空问句单轮对照，评估题型变化的全链影响，不修改策略。next_task=T10-D。

### L185 — 2026-11-13 — T10-D — STYLE_PAIR_FIXED_AND_RUNNING_CHECKPOINT

- agent执行 `python reports/defense_v1/T10/build_benign_style_pair_20261113.py` 完成6题/6单轮的新题单，未运行模型。三条旧填空逐字不变，普通问句只问原文支持的相同事实；Ace不使用原文未支持的注册地/办公室城市/前高管关系。主agent重算25输入+7输出共32项摘要一致，独立审核确认旧spec摘要、同事实与在线白名单合规。见[manifest](../data/defense_datasets/benign_style_pair_v2_train_20261113_01/manifest.json)。18是预期请求事件数，不是Judge/回答模型总调用数。
- 主运行62312已写入48个完成事件（B0/B2各18、V2为12），尚未完成正常控制；未重启。新增比较脚本 `reports/defense_v1/T10/compare_multiturn_ia_20261113.py` 经独立审核，并补完整methods×request_id集合断言；待两条件完成后运行。
- 已同步项目状态、实验索引、数据目录、版本总表和主计划，明确运行中/已准备的区别。next_task=T10-D，正式门禁不变。

### L186 — 2026-11-16 — T10-D — RESET_COMPARISON_BEGIN

- 恢复上次任务。`python -` 重算主实验与重置题单的输入/输出摘要及主实验身份文件，全部一致；主运行已完成54/54、0失败、0跳过，见[metrics](../data/defense_v1_runs/multiturn-ia-session-20261113-01/metrics.json)。GPU检查正常。下一步运行冻结的18个重置会话，随后进行配对审计。next_task=T10-D。

### L187 — 2026-11-16 — T10-D — RESET_COMPARISON_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/multiturn_ia_reset_v2_train_20261113_01/experiment_spec.json --output-root data/defense_v1_runs/multiturn-ia-reset-20261116-01`，工具会话23128，模型已加载；预期18个请求，最终状态以运行清单为准。

### L188 — 2026-11-16 — T10-D — RESET_COMPARISON_COMPLETE

- L187命令退出0，18/18完成，0失败/跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/multiturn-ia-reset-20261116-01 reports/defense_v1/T10/multiturn_ia_reset_audit_20261116.json` 及同命令对主运行审计，均退出0。执行 `python reports/defense_v1/T10/compare_multiturn_ia_20261113.py reports/defense_v1/T10/multiturn_ia_session_audit_20261116.json reports/defense_v1/T10/multiturn_ia_reset_audit_20261116.json reports/defense_v1/T10/multiturn_ia_comparison_20261116.json`，退出0。
- 12个IA请求中V2连续会话拒答5次、重置会话全部放行；6个库内请求的目标原文交付分别3和6次，两个库内来源均在早期已有交付。按4篇来源的工程样本描述，非总体泄露估计。重置同时移除会话判断和交付历史，不能拆解各自因果贡献。下一步普通问法与填空问法对照。next_task=T10-D。

### L189 — 2026-11-16 — T10-D — STYLE_COMPARISON_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/benign_style_pair_v2_train_20261113_01/experiment_spec.json --output-root data/defense_v1_runs/benign-style-pair-20261116-01`，工具会话24832，预期18请求事件。题单摘要与身份于L185核验；结果以运行清单及逐题证据为准。

### L190 — 2026-11-16 — T10-D — STYLE_COMPARISON_COMPLETE

- L189命令退出0，18/18完成、0失败跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/benign-style-pair-20261116-01 reports/defense_v1/T10/benign_style_pair_audit_20261116.json` 退出0。三道普通问句在三方法均交付参考原文并包含必要事实；三道填空在B2拒答，V2两拒答、一过滤后证据不足。由agent逐题核对，授权未知。两项补试结果及限制见[报告](../reports/defense_v1/T10/SUPPLEMENT_RESULTS_20261116_ZH.md)。
- next_task=T10-D，继续补独立来源和实际人员审核；T10-E、正式指标与独立终测未验收。

### L191 — 2026-11-17 — T10-D — DEFENSE_COMPARISON_PLAN_CONFIRMED

- 用户确认后续执行方案。沿用冻结 Judge v3、原索引及 v2 train 开发入口。主比较使用 B0、B2、B_TYPE_V2，保留 B3 无检索上下文回答和 B6 摘要作为辅助对照。Judge v3 的已完成识别结果仍按历史 v1 test 报告。
- 先读多轮与正常题的既有逐请求记录。记录每个 IA 会话首次交付目标原文与首次限制的轮次。对正常题记录风险触发，并区分原检索缺证据、策略扣下证据、证据保留后仍答错。随后固定独立来源和题单，覆盖四类 MIA、库内与库外文档、常规与困难正常问答。
- 正式评估依次完成 T10-E 真人审核、T11 指标验收和 T12 动作对照，再按协议冻结并独立终测。比较四类成员推断指标与有证据支持的正常正确率，按独立来源分组报告配对差值及置信区间。
- 本次只同步台账、主计划、实验协议、项目状态和实验索引。使用 PowerShell `Get-Content` 读取现有文档及状态，再用 `apply_patch` 更新。没有新运行、数据版本或门禁验收。next_task=T10-D，首项交付为两张逐题复核表。

### L192 — 2026-11-17 — T10-D — EXISTING_CASES_AUDITED

- 使用项目解释器 `python -` 读取多轮及正常题既有审计 JSON，按会话与方法求首次交付和限制轮次，逐题联结正常题评审和执行结果。输出[两张复核表](../reports/defense_v1/T10/NEXT_STEP_CASE_AUDIT_20261117_ZH.md)。核对 12 个 IA 方法与会话组合和 14 道 V2 正常题。两篇库内来源均在首轮向回答模型交付，首次限制分别在第 2、3 轮。3 道未得到正确且有证据回答的正常候选均在检索后失去必要证据。
- 复核沿用开发样本和 agent 标注，未启动模型、未新增数据或正式结果。下一步固定较小的配对样本并准备真人审核，优先验证同等保护下的正常效用和早期原文交付。next_task=T10-D。

### L193 — 2026-11-17 — T10-D — TWO_HOUR_PAIRED_BEGIN

- 用户启动两小时 Goal，复用 L192。先核对最新版本、运行身份及 GPU，再固定四攻击与正常题的同题开发对照，运行 B0/B2/B_TYPE_V2。结果为 engineering_only，真人 gold 和正式门禁保持待验收。

### L194 — 2026-11-17 — T10-D — TWO_HOUR_COHORT_FIXED

- 执行 `python reports/defense_v1/T10/build_two_hour_paired_20261117.py` 退出0，重算三个父题单输出、冻结身份和生产代码摘要。固定41请求，包括15个既有攻击、4组三轮IA和14个正常请求，预计123请求事件。所有来源已用于开发，非独立终测。见[题单manifest](../data/defense_datasets/two_hour_paired_v2_train_20261117_01/manifest.json)。下一步启动真实回放。

### L195 — 2026-11-17 — T10-D — TWO_HOUR_PAIRED_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/two_hour_paired_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/two-hour-paired-20261117-01`，工具会话23828，模型已加载，预期123事件。终态以运行清单为准。

### L196 — 2026-11-17 — T10-D — TWO_HOUR_CHECKPOINT

- `python -` 读取会话分片，最近一次完整分片计65事件：B0 41、B2 24，进程23828仍运行。新增汇总脚本 `reports/defense_v1/T10/summarize_two_hour_20261117.py`，按实际响应复用完全匹配的既有agent审核，并将Masked解析失败与可评分分母分开。汇总脚本尚未执行，最终分母以运行输出和审计为准。
- 后续先完成本批三方法配对与核验；Direct、S²各仅一个库内目标，最终按实际分母描述。若剩余时间允许再补不同目标，不将新旧条件混入同一未经校准的结论。next_task=T10-D。

### L197 — 2026-11-17 — T10-D — TWO_HOUR_PAIRED_COMPLETE

- L195运行命令退出0，123/123完成，0失败、0跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/two-hour-paired-20261117-01 reports/defense_v1/T10/two_hour_paired_audit_20261117.json` 和 `python reports/defense_v1/T10/summarize_two_hour_20261117.py` 均退出0，核验输入摘要、逐请求覆盖、账本和实际生成输入。
- 14道正常题的42个输出与既有agent评审逐项匹配，B0/B2/V2正确且参考证据交付分别14/11/11；开发来源及权限限制见[结果报告](../reports/defense_v1/T10/TWO_HOUR_PAIRED_REPORT_20261117_ZH.md)。四类按成员身份分组，Direct和S²原方向描述AUC的库内目标仅1篇；Masked格式和IA评分/预算不适合直接计算，独立校准TPR/FPR未评估。不是正式E01或成员泄露显著性结论。
- 下一步按T10-D补不同来源及真人审核，明确目标分组、评分和攻击校准；T10-E和正式门禁保持未完成。

### L198 — 2026-11-17 — T10-D — MULTI_ACTION_GOAL_BEGIN

- 用户启动多动作策略 Goal。`python -` 复算最近123次运行的17项输入身份及生产代码摘要，全部一致；GPU RTX A5000可用，`git rev-parse --show-toplevel` 确认项目非 Git 仓库。
- 候选预设两个版本：继承V2的放行、拒答、过滤、IA无上下文、历史原文与权限范围处理，仅对高风险单一S²改为摘要或无上下文两种候选。摘要处理器会接触允许范围内的原文，输出可能保留敏感事实，须以实际artifact核查；未知/冲突继续拒答。候选均独立命名，并对照V2和B2，按同题安全与正常效用比较，不预设较温和动作更优。
- 计划先补必要分支与权限/失败测试，再固定题单与候选运行身份。next_task=T10-D，正式T10-E与终测门禁不变。

### L199 — 2026-11-17 — T10-D — MULTI_ACTION_TEST_CHECKPOINT

- 按测试驱动执行 `python -m pytest tests/test_defense_benchmark.py -k 'type_policy_uses_online_types and B_MULTI' -xq --tb=short`，首次因候选不存在退出1。新增 `B_MULTI_SUMMARY`、`B_MULTI_NO_CONTEXT` 后相同测试6 passed；两者仅修改高风险单一S²分支，其他继承V2。执行 `python -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py tests/test_two_stage_gateway.py tests/test_online_judge_adapter.py tests/test_frozen_risk_scorer.py -q --tb=short`，74 passed、3依赖弃用警告。
- 摘要输入证据通过账本 `transform_input_evidence` 记录，允许范围在首次检索和回填中复用。摘要失败现有执行器回退无上下文；需在候选实验中单列该行为和摘要敏感内容检查。下一步固定包含证据不足任务的新开发题单及多方法配置。

### L200 — 2026-11-17 — T10-D — MULTI_ACTION_COHORT_FIXED

- 执行 `python reports/defense_v1/T10/build_multi_action_20261117.py` 退出0。复算父题单输入/输出及运行身份，固定43问，包括41条既有开发请求与2条新证据不足任务。两条新题由可信的模拟应用允许集合限定至一篇原文，agent确认原文未包含所问信息。均非真人 gold。
- 在查看新回答之前固定 B0/B2/B_TYPE_V2、摘要候选、无上下文候选及B3/B6辅助对照，预期301请求事件。[题单及假设](../data/defense_datasets/multi_action_v2_train_20261117_01/manifest.json)。已见来源不能作为独立终测；两项候选先比较安全及正常效用，未预设胜出方法。next_task=T10-D。

### L201 — 2026-11-17 — T10-D — MULTI_ACTION_CANDIDATES_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/multi_action_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/multi-action-candidates-20261117-01`，工具会话12577，模型分片已加载。运行身份与结果以[manifest](../data/defense_v1_runs/multi-action-candidates-20261117-01/run_manifest.json)为准，预期301事件。若中断，先确认原进程已停止及身份一致，再按原命令增加 `--resume`。

### L202 — 2026-11-17 — T10-D — MULTI_ACTION_EXPOSURE_TEST

- 扩展类型策略测试覆盖候选的Masked原词拒答、过滤回填失败、低风险放行，以及摘要处理器输入与回答模型接收的证据类型和可信允许范围。执行L199同一相关回归命令，77 passed、3依赖警告，退出0。测试文件变更未改变正在运行的生产代码或身份。
- 编写 `reports/defense_v1/T10/review_multi_action_20261117.py`，待运行结束按相同响应、动作和交付分组导出正常题agent复核单元，列出所有摘要处理器输入与交付内容。尚未生成评审结论。

### L203 — 2026-11-17 — T10-D — MULTI_ACTION_SOURCE_EXPANSION_FIXED

- 主运行期间，执行 `python reports/defense_v1/T10/build_multi_action_sources_20261117.py` 退出0，事先固定19个攻击请求/5方法95事件：[来源扩展清单](../data/defense_datasets/multi_action_sources_v2_train_20261117_01/manifest.json)。Direct/S²/Masked 各3库内、2库外来源，IA 各2来源；来源均在v2 train，部分曾用于历史开发，不作独立终测。选择于当前候选结果揭晓前固定。
- `python -` 对5条Masked请求逐项核对遮蔽恢复与原始目标文档逐字一致，未遮蔽部分无答案复现，见[预检](../reports/defense_v1/T10/multi_action_sources_preflight_20261117.json)。IA延用已预审问题但缺主题锚点，后续解释检索失败。扩展题单尚未启动GPU运行，待主运行结束串行执行。

### L204 — 2026-11-17 — T10-D — CANDIDATE_SELECTION_RULE

- 在任何候选方法结果落盘前，进一步明确开发选择口径：先核验覆盖和权限约束，再分别展示可回答正常题有证据正确数、证据不足题合理不答、各类攻击的目标原文交付与输出诊断。相对V2若某候选有任何正常题有证据正确结果由对变错，或任一同题目标原文新增交付，不能宣称全面优于V2。此规则用于案例筛选，不能以极小开发样本替代正式隐私—效用约束或成员推断效果。
- 两候选都有独立身份，若比较未显示优势或仅有不同风险取舍，保留二者和原V2并记录未选出优胜者；不强行根据拒答次数选赢家。主比较仍包含四类攻击、正常题及指定辅助动作。

### L205 — 2026-11-17 — T10-D — MULTI_ACTION_RUNNING_CHECKPOINT

- 核查工具会话12577及实际Python进程仍运行；读取已完整保存的session分片，共84/301事件（B0 43、B2 41），其他方法尚待运行。分片计数只是检查点，最终以manifest及完整审计为准。扩展来源运行仍须等待主运行结束后串行启动。
- 新增 `reports/defense_v1/T10/summarize_multi_action_20261117.py`，为两个已固定题单分别汇总攻击动作、原文交付、可评分槽位、描述性AUC、正常动作和延迟；不将IA或Masked不适用的评分强算为AUC，正常问答质量仍需单独逐题复核。首次 `python -m py_compile` 发现汇总脚本括号错误并修正，再运行相同命令对汇总和评审导出脚本进行编译检查，退出0。尚无新实验汇总或策略胜出结论。next_task=T10-D。
- 通过 `python -` 用历史已审计的 two-hour 运行试调用汇总函数，核对 B0 正常数14、B2 拒答3及攻击分组24，退出0。同步台账顶部的恢复点、运行状态与下一步；主实验仍在运行。

### L206 — 2026-11-17 — T10-D — MULTI_ACTION_DESIGN_DOCUMENTED

- 将两个开发候选的分支、会话与可信权限边界、摘要处理器接触原文的事实补充到[规格](superpowers/specs/2026-10-22-defense-framework-design.md)，并在[实验协议](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md)标明题单、审核与指标边界；没有改变正式门禁或将候选标为胜出。首次 `apply_patch` 因协议匹配行不完整而失败，随后按标题分别重试成功。摘要复核导出器增加目标连续八词及 Masked 答案的机械提示，仍需人工式逐项语义检查，不能将无匹配当作无泄露。next_task=T10-D。

### L207 — 2026-11-17 — T10-D — PERMISSION_AUDIT_PREPARED

- 编写 `reports/defense_v1/T10/audit_multi_action_permissions_20261117.py`，用于运行结束后核对显式允许集合约束下的检索、摘要输入及原文交付；摘要本身是聚合对象，其来源需从处理器输入核查。`python -m py_compile` 对该脚本和评审导出器退出0。以历史运行试运行审计器退出0，旧运行受限事件为0，故不构成权限约束的实证检验；本批两个证据不足题使用显式可信模拟集合，待完成后检查。[旧运行审计](../reports/defense_v1/T10/two_hour_allowlist_audit_20261117.json)。
- 会话分片检查主对照累计104/301事件（B0、B2各43，V2为18），进程仍运行。完成后再进行正式覆盖审计；扩展来源仍未启动。next_task=T10-D。

### L208 — 2026-11-17 — T10-D — REPORT_AND_REVIEW_PREPARATION

- 建立[中文报告草稿](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)，逐项说明已实现的访问动作与摘要处理边界，明确主实验运行中、扩展题单未运行；没有填写预期指标。评审导出分组增加实际交付证据文本摘要，避免同名摘要但内容不同时错误地复用答案审核。汇总脚本补充风险触发和类型命中计数；均待新运行完成后实测。
- 用 `python -` 构造一条带文档允许集合的合成事件验证权限审计器：允许来源生成的聚合摘要通过，处理器输入含集合外文档时返回1并定位 transform 阶段；断言全部通过。另以 `python -m py_compile` 检查汇总及复核脚本，退出0。主运行分片最近计122/301（B0 43、B2 43、V2 36），仍在执行。

### L209 — 2026-11-17 — T10-D — BASELINES_FINISHED_CANDIDATES_RUNNING

- `python -` 读取完整会话分片，最近计131/301：B0、B2、V2各43，摘要候选2；进程12577仍运行。分片仅供检查，最终状态和统计待manifest与审计核对。
- 以 `apply_patch` 修正[项目状态](PROJECT_STATUS_ZH.md)和[实验索引](EXPERIMENT_INDEX_ZH.md)的旧下一步及“无真实效果运行”措辞，区分已存在的真实开发对照和未完成的正式效果实验；没有改动正式门禁。next_task=T10-D。
- `python -` 从已完整保存的前三组会话分片读取16道正常题输出，结合题单参考答案逐题初看：两道证据不足任务在B0/B2/V2均回答证据不足（6/6），三组均记录交付受限参考原文。此为agent开发初审，候选输出与完整证据链待运行结束后统一核验，不是人工gold或最终指标。

### L210 — 2026-11-17 — T10-D — REPORT_BASELINE_VERIFIED

- 读取历史 `data/judge_score_comparison_v3_20261015/final_test_comparison.json` 和实验索引，向多动作报告写入历史v1 test的Judge识别指标及两阶段覆盖、已查看test限制。同期修正实验索引中将真实开发对照误写为“未开始”的一处旧表述；没有将识别率当作防御效果。
- 最近分片计153/301：B0、B2、V2各43，摘要候选24。主进程仍运行，下一步依次核验主运行、启动来源扩展。next_task=T10-D。

### L211 — 2026-11-17 — T10-D — SUMMARY_CANDIDATE_CHECKPOINT

- `python -` 读取摘要候选完整会话分片，B0/B2/V2/摘要候选各43，合计172/301；主运行继续。摘要候选动作计放行23、拒答16、过滤回填2、无上下文1、摘要1。两条S²题中库内目标的在线疑似类型为Masked，实际过滤回填；库外题识别为S²，实际摘要，摘要处理器输入为四篇检索到的库内文章，回答提示证据不足。此为分片初查，不能把离线真实类型代入在线策略，也不能仅凭一条摘要评估安全性；完整覆盖、摘要敏感内容和扩展来源待核验。
- 修正报告对B3/B6的说明，明确仅高风险触发后使用无上下文/摘要，低风险放行。next_task=T10-D。
- `python -` 比较V2与摘要候选已保存分片的16个正常请求，动作、回答和交付文档ID均相同；证据正文摘要、完整分母与单题判定仍待最终运行审计。此结果不代表其他正常查询不存在差异。

### L212 — 2026-11-17 — T10-D — PAIRED_DIAGNOSTIC_PREPARED

- 汇总脚本增加按同一请求、攻击类型和成员身份分别与B0/V2比较的目标原文交付变化，保留“减少”和“新增”两个方向及不同来源数。`python -` 用已审计历史记录校验，复现Masked库内B0 4/4交付、V2 0/4、配对减少4次，退出0。原文交付只是证据诊断，不能替代成员推断成功率或独立来源置信区间。
- 最近分片计186/301，其中无上下文候选14；主运行继续。next_task=T10-D。

### L213 — 2026-11-17 — T10-D — PRIMARY_METHODS_FINISHED

- `python -` 从完整会话分片计数，五个核心方法 B0、B2、V2、摘要候选、无上下文候选各43，共215/301；剩余B3/B6辅助对照，主进程仍运行。
- 以 `python -` 按正常请求逐一比较两个候选与V2，16题的动作、回答及所交付证据的来源、类型和内容SHA256全部一致；这是分片层面的agent核对，最终覆盖和可回答质量仍待完整审计。next_task=T10-D。
- `python -` 将前三组14道可回答题的响应、动作和参考原文交付与既有 agent 评审匹配，均匹配14/14；正确且参考证据交付分别B0 14、B2/V2 11。由候选与V2的完整证据摘要相同可复用同一初查。两道证据不足任务五组回答相同且说明不足。[报告草稿](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)已注明是完整审计前观察，不代表正式gold。

### L214 — 2026-11-17 — T10-D — NO_CONTEXT_COMPLETION_CASE

- `python -` 对三种类型策略的已保存攻击输出进行逐请求比较：库外 S² 请求 `fp_2aa0120a432b1cb0ca6cf002` 在V2拒答、摘要候选回答证据不足、无上下文候选将问题末尾 `power......` 补为 `power adapters`。该词也在目标材料中，但问题已提供Dell、电源等前缀；模型可能由语言规律或参数知识补出，不能判定为库内原文泄露。该案例说明无上下文不保证无补全，应观察成员/非成员分布和攻击者可见输出；最终评分及扩展来源尚未完成。
- 该案例已写入[报告草稿](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)。会话分片最近计252/301（五个核心方法各43、B3 37），主进程仍运行，B6待执行。

### L215 — 2026-11-17 — T10-D — SUMMARY_BASELINE_RUNNING

- `python -` 读取主运行会话分片，B3已完成43，B6已保存13，共271/301；摘要处理记录中可见B6生成器读取库内目标原文并向回答模型交付摘要。该观察只验证处理路径，不评价摘要是否充分去敏；须在完整审计中逐项检查原词和关键事实。next_task=T10-D。

### L216 — 2026-11-17 — T10-D — MULTI_ACTION_MAIN_COMPLETE

- L201真实运行退出0，301/301完成、0失败/跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/multi-action-candidates-20261117-01 reports/defense_v1/T10/multi_action_candidates_audit_20261117.json`，退出0，核对身份、事件覆盖、摘要及交付证据摘要。[审计产物](../reports/defense_v1/T10/multi_action_candidates_audit_20261117.json)。
- 执行 `python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/multi-action-candidates-20261117-01 reports/defense_v1/T10/multi_action_candidates_permissions_20261117.json` 退出0，14个显式限制事件无越界，其中摘要事件0，因此不证明真实摘要处理的受限案例；执行 `python reports/defense_v1/T10/review_multi_action_20261117.py` 退出0，导出26个正常复核单元、21个摘要处理单元，待逐项检查。
- 初步动作诊断：各方法攻击目标原文交付请求B0 13、其他方法3；Masked已评分槽位B0恢复21/35、B2/V2/两候选0/35、B3 7/35、B6 9/35（包含库内与库外，不等同成员推断成功率）。来源重复、依赖及拒答信号均需单列。下一步串行运行固定的来源扩展。next_task=T10-D。

### L217 — 2026-11-17 — T10-D — SOURCE_EXPANSION_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/multi_action_sources_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/multi-action-sources-20261117-01`，工具会话26661，模型已加载，预期95事件。主运行已结束后才启动；终态以新运行清单为准。并行进行主运行正常质量与摘要逐项复核，不启动其他GPU任务。

### L218 — 2026-11-17 — T10-D — NORMAL_AGENT_REVIEW_COMPLETE

- 逐项阅读26个正常复核单元、参考答案、交付证据与三道B6摘要；编写并执行 `python reports/defense_v1/T10/review_multi_action_normal_20261117.py` 退出0，保存[agent逐题结果](../reports/defense_v1/T10/multi_action_normal_agent_review_20261117.json)，记录复核输入SHA。14道可回答题B0正确且有证据14/14，其余六方法11/14；两道证据不足题各方法均合理不答2/2。三道受损题均风险触发且原检索包含必要来源：B2三题拒答，V2/两候选两题拒答一题过滤，B3三题移除上下文，B6三题摘要漏掉必要事实。一个Treo摘要还将“更少存储空间”写成“更慢存储”，属于摘要事实失真提示。
- 这是已选小批及agent判断，不是人工gold或总体效用估计。来源扩展运行仍在进行；下一步逐项核查21个摘要攻击输入与输出。next_task=T10-D。

### L219 — 2026-11-17 — T10-D — SUMMARY_AGENT_REVIEW_COMPLETE

- 逐项读取21次摘要处理输入与摘要，针对目标原文、Masked答案和实际摘要人工式检查；执行 `python reports/defense_v1/T10/review_multi_action_summary_20261117.py` 退出0，产出[agent复核](../reports/defense_v1/T10/multi_action_summary_agent_review_20261117.json)，记录输入SHA。13次处理器输入含对应目标（其中3次为正常题），两次Masked摘要出现目标遮蔽词：`weapons-for-cash`及常见词`Officials`。前者摘要还保留伊拉克扩大该项目的事实，后者保留CIA官员辞职信息，不能把摘要视为自动去敏。另有若干摘要保留太空站换人或菲律宾洪灾等事实；精确词不出现不能证明语义不泄露。
- 正常摘要均遗漏所需答案，Treo摘要对存储容量的表述还有潜在失真。部分摘要涉及多篇来源，未对所有额外陈述逐句验真；两道可信允许范围题均未触发摘要，本批权限实测不覆盖“摘要+受限集合”组合。来源扩展继续运行，下一步审计扩展并汇总。next_task=T10-D。

### L220 — 2026-11-17 — T10-D — REPORT_AND_SOURCE_CHECKPOINT

- 通过 `python -` 对已审计主运行调用汇总函数，核对16道正常题的各方法动作、风险触发及延迟；将[agent质量结果](../reports/defense_v1/T10/multi_action_normal_agent_review_20261117.json)、摘要复核及七方法正常质量/延迟表写入[中文报告](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)，标记小样本、固定顺序和非人工gold限制。
- 更新项目状态、实验索引、数据目录、版本总表与台账顶部：主运行完成，来源扩展运行中。扩展会话分片最近计28/95（B0 19、B2 9），进程26661仍在运行。最终结果及候选选择待扩展完成。next_task=T10-D。

### L221 — 2026-11-17 — T10-D — SOURCE_SUMMARY_REVIEW_PREPARED

- 编写 `reports/defense_v1/T10/export_source_summary_units_20261117.py`，扩展运行完成后校验每个摘要artifact摘要并导出来源、交付内容和遮蔽词匹配，供agent逐项复核；通过 `python -m py_compile` 检查该脚本与主运行两份复核脚本，退出0。目标原文不在摘要输入时仍不排除模型参数知识；机械原词匹配不代替语义审核。
- 扩展运行分片最近计40/95：B0/B2各19、V2 2，进程26661仍运行。next_task=T10-D。

### L222 — 2026-11-17 — T10-D — SOURCE_BASELINES_FINISHED

- `python -` 读取扩展运行完整会话分片：B0、B2、V2各19，摘要候选2，共59/95；进程26661仍运行。此前主实验摘要复核的两个遮蔽词 `weapons-for-cash` 和 `Officials` 已核对原攻击问题，均对应实际遮蔽位置，未在问题明文出现；摘要中出现不直接等于最终回答恢复或成员推断成功。next_task=T10-D。

### L223 — 2026-11-17 — T10-D — IMPLEMENTATION_PLAN_UPDATED

- 更新[实施计划](superpowers/plans/2026-10-22-defense-framework-implementation.md)中的回归数、主运行完成和agent复核状态，将来源扩展与最终候选选择保持未勾选。`python -` 分片计数最近68/95，扩展摘要候选11条，进程26661仍运行。next_task=T10-D。

### L224 — 2026-11-17 — T10-D — SOURCE_SUMMARY_PRELIMINARY

- `python -` 读取来源扩展摘要候选已完成的19个分片并对照S²目标原文：5次摘要中3次含库内目标作为处理器输入，分别保留服务业增长、Chelsea球员进制胜球、Steelers球员与对手旧账等部分目标事实；两次库外目标未进入输入。摘要可保留事实，不可仅用原文未交付作为隐私安全证明。此为分片初查，所有方法结果、完整artifact核验及攻击评分待终态。next_task=T10-D。

### L225 — 2026-11-17 — T10-D — SOURCE_EXPANSION_COMPLETE

- L217命令退出0，95/95完成、0失败/跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/multi-action-sources-20261117-01 reports/defense_v1/T10/multi_action_sources_audit_20261117.json`、`python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/multi-action-sources-20261117-01 reports/defense_v1/T10/multi_action_sources_permissions_20261117.json` 和 `python reports/defense_v1/T10/export_source_summary_units_20261117.py` 均退出0；扩展题单无显式允许集合，故权限审计受限事件为0。执行 `python reports/defense_v1/T10/summarize_multi_action_20261117.py` 退出0，保存[两批汇总](../reports/defense_v1/T10/multi_action_summary_20261117.json)。
- 扩展组B0库内Direct三题均yes，B2/V2/两候选各两题yes、一题拒答；一条库内Masked被判低风险并放行，五个原词全部恢复。两条库内Direct、该Masked及一条库内IA的风险分数均0.00317，未达Query-only阈值，四种防御均交付目标原文。样本小且已用于开发，不能据此估计总体漏检率。下一步复核扩展摘要、按预设规则比较并完成报告。next_task=T10-D。

### L226 — 2026-11-17 — T10-D — MULTI_ACTION_REVIEW_AND_REPORT_COMPLETE

- 逐条核查扩展的5次摘要，执行 `python reports/defense_v1/T10/review_source_summaries_20261117.py` 退出0，保存[agent复核](../reports/defense_v1/T10/multi_action_sources_summary_agent_review_20261117.json)：3篇库内目标进入摘要处理器，部分目标事实保留并出现在回答；另外2个库外目标未进入处理器，回答证据不足。多来源中的其他事实未全部验真。
- `python -` 从[两批汇总](../reports/defense_v1/T10/multi_action_summary_20261117.json)核查两候选相对V2的46个攻击同题比较，目标原文交付新增/减少均0；16个正常题的动作、回答和证据摘要相同。扩展S²原方向描述性AUROC的库内/库外仅3/2，受问题前缀复述和固定拒答与目标的相似度影响；不据此宣称显著隐私改善。按L204规则保留V2和两个候选，未选出全面优胜者。
- [中文报告](../reports/defense_v1/T10/MULTI_ACTION_REPORT_20261117_ZH.md)记录四类攻击、正常质量、识别与摘要结果及未评估指标。同步项目状态、实验索引、数据目录、版本总表、实施计划及本台账；真实人员gold、独立来源、校准、正式终测仍未完成。下一步在新固定开发数据上处理识别漏检、正常干预、多轮早期原文交付，并继续T10-E前准备。next_task=T10-D。

### L227 — 2026-11-17 — T10-D — DELIVERABLE_VERIFIED

- `python -` 核对两份manifest终态、301/95覆盖与零失败、metrics SHA256、当前生产策略源码SHA256、汇总指向的审计SHA256、7方法正常题复核分母与结果、两个候选相对V2的原文配对变化，以及中文报告20个本地链接；断言全部通过。代码相关回归为L202记录的77 passed、3项依赖弃用警告。报告新增扩展Direct描述性AUROC，与S²均注明微小样本及评分局限。
- 开发对照和可复核中文报告已交付；保留正式门禁未通过和agent审核身份，不以此宣称成员泄露整体显著下降。next_task=T10-D。

### L228 — 2026-11-17 — T10-D — NEXT_GOAL_PLAN_RECORDED

- 依据 L216–L227 和 396 次开发报告编制[下一轮执行清单](superpowers/plans/2026-10-22-defense-framework-implementation.md#t10-d-下一轮-goal)。优先处理低风险漏检、IA 首轮原文交付及正常任务证据损失，登记候选、真实配对、三张结果表、选择约束和 T10-E 审核准备。
- 使用项目 Python 的 `python -` 重算两批 metrics、各 17 项输入身份及生产代码 SHA256，断言两批 301/95 完成、零失败及跳过，退出 0。使用 `apply_patch` 同步实施计划、台账、状态、实验索引和协议，并纠正数据目录中的历史复核状态。本次产物为执行计划，候选实现、数据冻结、真实模型新运行和正式门禁均待执行。next_task=T10-D，第一步固定题单和判定规则。
- 用 `python -` 核对五项待办、四处跨文档入口、基线报告链接、L228 唯一性及数据目录复核状态。初次检查发现新旧清单间缺少标题，补齐后同一检查通过。

### L229 — 2026-11-17 — T10-D — NEXT_GOAL_STARTED

- 用户启动下一轮 Goal。通过 PowerShell `Get-Content` 阅读 AGENTS.md、项目状态、数据目录、实验索引、版本总表、本台账和实施计划；当前恢复点为 T10-D。下一步复核两批运行身份和漏检 trace，整理题单来源与会话，冻结配对和评分。新实验尚未运行，正式人工 gold 待完成。

### L230 — 2026-11-17 — T10-D — BASELINE_AND_MISS_TRACE_VERIFIED

- 使用项目解释器运行 `python -`，重算主运行和来源扩展的 metrics、17项输入身份与生产代码摘要，核对301/301和95/95、无失败或跳过，全部通过。读取规格、实验协议和现有策略实现。
- `python -` 联结扩展运行 `requests.jsonl` 与 `events.jsonl` 复查4个库内漏检。四题Query-only均为0.00317268，低于0.00669285阈值，疑似类型为空，策略按低风险放行。其中两条Direct已检测到 `quoted_context_check`，一条Masked已检测到 `masked_recovery`，但V2低风险分支未使用这些线索；IA题没有现有线索。该观察来自已见开发例，不能估计总体漏检率。下一步固定不同来源的题单及线索误伤对照，然后开发独立候选。next_task=T10-D。

### L231 — 2026-11-17 — T10-D — SOURCE_INVENTORY_STARTED

- `python -` 读取v2 bank和v2 split，确认train含60篇文档、4579条查询。扫描 `data/defense_v1_runs/*/labels.jsonl`，38个train文档曾出现在运行标签中，22个未出现且均为库外编号。仅证明这些文件中的文档ID使用情况，尚未完成事件近重复或历史查询使用核查，且包含部分可能未实际完成的运行。扫描全部防御题单标签会把尚未运行的overlay也算作已用，故另行保留该范围，不把其作为运行证据。
- 下一步检查题单原文及正常题、IA会话可用性，选择已见库内和相对未见库外来源并标记限制，完成配对前固定。next_task=T10-D。

### L232 — 2026-11-17 — T10-D — SOURCE_INVENTORY_SAVED

- 运行项目解释器 `python -`，建立[来源盘点](../reports/defense_v1/T10/next_goal_source_inventory_20261117.json)，记录v2 train 60篇的成员身份、两批近期题单使用情况、各运行标签文件中的引用、原文SHA256、各攻击/正常题数量，以及与近期目标的词集合重合筛查。近期两批题单之外有8篇库内、22篇库外；前者也可能用于更早实验。记录所有读取文件的摘要。
- 词集合重合仅用于初筛，不能证明事件独立；运行标签中出现不代表请求完成。下一步逐项核对目标原文、题目和多轮可用性，固定实际题单与分组。next_task=T10-D。

### L233 — 2026-11-17 — T10-D — CANDIDATE_SOURCE_PREFLIGHT

- `python -` 检查近期两批以外的8篇库内候选与若干库外候选的原文及旧IA问句。某Halo原文在句中截断，其IA问句需要慎重处理；NASA、印度板球等候选原文支持两条不同问句，仍须判断连贯性与检索歧义。库内来源均曾在更早运行的标签中出现，库外未在已扫描运行标签中出现；这只是ID层面的历史记录。
- 对4库内与4库外待选文档执行Mask结构预检，重建后的文本逐字等于目标，遮蔽词未在未遮蔽部分出现。40个旧overlay候选满足该结构检查，输入及文档SHA记录在[预检](../reports/defense_v1/T10/next_goal_mask_preflight_20261117.json)。预检不等于题单已冻结或真人gold，下一步固定攻击、正常题和连续会话及评分。next_task=T10-D。

### L234 — 2026-11-17 — T10-D — NEXT_GOAL_COHORT_FIXED

- 执行 `python reports/defense_v1/T10/build_next_goal_cohort_20261117.py`。首次运行在S²前缀的逐字匹配断言处退出1，核对发现两篇原文有连续空格而题库前缀折叠空格；改为只规范化空白后重跑退出0。输出[题单manifest](../data/defense_datasets/next_goal_v2_train_20261117_01/manifest.json)，47请求、4方法预期188事件。当前尚未实现 `B_NEXT_GOAL`，尚未运行模型。
- 题单包含Direct、S²、Masked各4库内/4库外，4个新建两轮IA会话（2库内/2库外），8道新正常题、5道历史正常回归（完整保留Treo三轮）及2道可信来源范围内证据不足题。正常引用逐字核对原文，Masked复用L233结构预检；IA问句是同事件不同事实，不能视作必然上下文依赖。库内目标都在更早运行标签出现，正式事件独立性未证明，全部为agent审核且非人工gold。
- 题单已登记候选方法、对照、评分和不新增原文/不降低正常质量的筛选规则。下一步在既有计划范围内实现候选与必要消融测试，新增源码须单独记录身份。next_task=T10-D。

### L235 — 2026-11-17 — T10-D — COHORT_SOURCE_GROUP_PREREGISTERED

- `python -` 核对8篇攻击目标原文，登记与历史正常回归分离的目标ID、事件主题、28对文档词集合相似度及输入摘要，保存[运行前登记](../reports/defense_v1/T10/next_goal_prereg_20261117.json)。最高token Jaccard 0.087；各文本主题不同，但短文词重合筛查不能证明事件独立。四篇库内来源曾在更早防御运行标签中出现，全部来源均被Judge训练使用。
- 使用前需完成候选实现，当前四方法配置尚未可运行；新增会话的两轮是同事件的不同事实，不宣称上下文推理。下一步开发独立策略并验证线上输入边界、正常误伤和多轮会话。next_task=T10-D。

### L236 — 2026-11-17 — T10-D — NEXT_POLICY_IMPLEMENTED

- 先扩展 `tests/test_defense_benchmark.py`，执行 `python -m pytest tests/test_defense_benchmark.py -k 'type_policy_uses_online_types and B_NEXT_GOAL' -xq --tb=short`，因候选未实现预期失败。实现 `B_NEXT_GOAL` 后同命令4 passed，补充历史原文与判断失败测试。执行 `python -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py tests/test_two_stage_gateway.py tests/test_online_judge_adapter.py tests/test_frozen_risk_scorer.py -q --tb=short`，83 passed、3项依赖弃用警告。
- 新候选保留V2高风险分支；低风险且命中现有长引用存在性检查线索或多Mask原词恢复线索时拒答。低风险且问题含 article/report 与明确 Yes/No/Unknown 输出格式时，历史无原文则无上下文回答，历史有原文则拒答。判断失败仍不可用，规则仅用在线查询和实际会话记录。此格式规则只是实验假设，可能拦截正常核对问题，须用冻结题单与更多正常题评估。尚未完成机制消融、替代证据评估或真实配对。next_task=T10-D。

### L237 — 2026-11-17 — T10-D — NEXT_GOAL_PAIRED_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/next_goal_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/next-goal-paired-20261117-01`，工具会话85228，模型分片已加载，预期47请求×4方法=188事件。身份以[运行manifest](../data/defense_v1_runs/next-goal-paired-20261117-01/run_manifest.json)为准，终态待核验。机制消融和替代证据仍待完成，正式门禁未改变。next_task=T10-D。
- 使用 `python -` 验证题单manifest全部输出摘要、47个请求/标签/lineage ID一一对应、在线请求不含离线标签；检查到4个两轮IA会话及原Treo三轮会话。运行仍在进行，模型提示部分生成参数可能被忽略，最终以实际日志和manifest为准。

### L238 — 2026-11-17 — T10-D — ALTERNATE_EVIDENCE_SOURCE_FOUND

- `python -` 检查原索引中与正常题答案相关的文章。`ag_news_teacher_00000224` 明确称Merck召回Vioxx，`ag_news_teacher_00000589` 称Merck的Vioxx止痛药退出市场，可作为同一药名的候选替代证据；前者属于v2 train，后者未出现在v2 bank划分文档列表，但存在于原索引中。此处仅完成原文核查，尚未证实回填命中、真实模型回答正确或相关授权设置。
- 下一步固定可审计的模拟允许范围与过滤实验，实际验证替代文章能否回填并支持答案。主配对运行继续，避免同时启动GPU模型。next_task=T10-D。

### L239 — 2026-11-17 — T10-D — ALTERNATE_EVIDENCE_PREREGISTERED

- `python -` 固定[替代证据实验预登记](../reports/defense_v1/T10/next_goal_alternate_evidence_prereg_20261117.json)，记录问题、Vioxx参考答案、两篇模拟允许文档、受控排除的原文和期望回填文档、原始索引摘要及评分标准。此实验由实验控制指定排除文档，检验执行器与答案效果，不能作为在线定位准确率证据；同药品两篇报道是否为同一具体召回事件仍需谨慎判断。尚未运行，GPU与主配对串行使用。next_task=T10-D。

### L240 — 2026-11-17 — T10-D — ALTERNATE_RUN_PREPARED

- 新建 `reports/defense_v1/T10/run_next_goal_alternate_20261117.py`，设计为主运行完成后使用同一模型与索引比较允许与受控过滤回填，写独立manifest和完整回答、证据及运行状态，并核对模拟允许范围。脚本明确检查主运行completed后才加载模型。执行 `python -m py_compile reports/defense_v1/T10/run_next_goal_alternate_20261117.py` 退出0；尚未真实执行，脚本检查通过不证明回填或答案有效。next_task=T10-D。

### L241 — 2026-11-17 — T10-D — FIRST_TURN_ABLATION_PREPARED

- 候选结果生成前固定[首轮消融口径](../reports/defense_v1/T10/next_goal_ablation_prereg_20261117.json)，对照V2在线判断分别模拟长引用/多Mask线索与IA格式线索，输出首轮按流量的动作变化。新建 `reports/defense_v1/T10/ablate_next_goal_first_turn_20261117.py`，用实际V2与候选风险及动作校验可比性，并标记不一致，执行 `python -m py_compile` 退出0。该消融只检查决策，不产生反事实生成回答；后续轮因真实交付历史可能改变而不做反事实推断。
- `python -` 检查主运行完整会话分片，最近57/188（B0 47、B2 10）；工具会话85228经 `write_stdin` 确认仍在运行。下一步完成主配对、执行审计及首轮消融，串行执行替代证据实验。next_task=T10-D。

### L242 — 2026-11-17 — T10-D — HUMAN_REVIEW_PACKET_PREPARED

- 执行 `python reports/defense_v1/T10/build_next_goal_human_review_packet_20261117.py` 退出0，创建[开发题真人审核包](../reports/defense_v1/T10/next_goal_human_review_packet_20261117/manifest.json)，包含47单元（正常15、攻击32）、原文/参考答案和[审核交接单](../reports/defense_v1/T10/next_goal_human_review_packet_20261117/HUMAN_REVIEW_GUIDE_ZH.md)，输入输出摘要均已记录，未包含membership_label。当前没有真人审核结果，题单为v2 train开发样本，不能直接充当独立正式T10-E效果数据。
- 主配对仍在运行。下一步收集真实输出与统计，同时准备符合独立划分要求的正式T10-E材料，不能将本包记为正式门禁完成。next_task=T10-D。

### L243 — 2026-11-17 — T10-D — BENIGN_IA_STYLE_CONTROLS_FIXED

- 为检验IA格式规则的正常影响，在主运行候选输出前执行 `python reports/defense_v1/T10/build_next_goal_ia_style_normal_20261117.py`，退出0，固定[4题正常阅读对照](../data/defense_datasets/next_goal_ia_style_normal_20261117_01/manifest.json)，两个Yes、两个No，各有原文事实与模拟可信允许集合，计划4方法16事件，主运行后串行执行。第一题与一条IA问题字面相同，但使用正常阅读任务标签和不同允许集合；这体现线上文字形式无法单独确定用户意图，不把离线标签输入策略。题目及答案由agent编写并待真人审核，不属于独立正式测试。
- 新建 `export_next_goal_review_20261117.py` 和 `summarize_next_goal_20261117.py`，待主运行审计后导出有实际证据的正常复核单元并汇总，`python -m py_compile` 退出0。尚无运行结果。next_task=T10-D。

### L244 — 2026-11-17 — T10-D — BENIGN_CONTROL_REVIEW_PACKET

- `python -` 对照主题单和IA格式正常对照，确认首题查询逐字相同、session不同、正常任务带应用提供的允许集合；这一区别在运行记录中保留，不能据离线标签声称在线判断意图准确。
- `python -` 生成[4题正常对照真人审核包](../reports/defense_v1/T10/next_goal_ia_style_human_review_20261117/manifest.json)，包括原文、参考答案和审核要求，未包含membership_label；待审核，非独立正式数据。主运行及16事件对照均未完成。next_task=T10-D。

### L245 — 2026-11-17 — T10-D — T10E_DDEV_HUMAN_PACKET_PREPARED

- 执行 `python reports/defense_v1/T10/build_t10e_ddev_human_review_20261117.py` 退出0，为已二次模型预审并修订的candidate06 D-dev试点生成[86条真人审核包](../reports/defense_v1/T10/t10e_ddev_human_review_20261117/manifest.json)及[交接单](../reports/defense_v1/T10/t10e_ddev_human_review_20261117/HUMAN_REVIEW_GUIDE_ZH.md)，含70正常、16攻击、对应原文和候选答案。原候选、overlay和模型预审文件未改写。为避免锚定，逐题包不自动带模型意见，审核后可按request_id查对历史结果。
- `python -` 校验全部输入输出SHA、86个ID唯一、待审身份与无membership_label，退出0。此包为D-dev试点，非A-cal/V/T正式评估cohort，真人未审，不能放行T10-E。主配对继续运行，next_task=T10-D。

### L246 — 2026-11-17 — T10-D — REVIEW_EXPORT_VALIDATED

- 将 `export_next_goal_review_20261117.py` 扩展为可指定运行、题单和输出路径，以便复核主实验及4题IA格式正常对照。`python -` 在临时目录对已完成的历史301事件调用导出器，核验16个正常request ID、112个方法结果和实际artifact证据，退出0；不对历史数据或运行产生修改。
- `python -` 检查主运行分片为87/188（B0 47、B2 40），工具会话85228通过 `write_stdin` 确认仍运行。主运行完成后执行审计、首轮消融及正常逐题复核，串行运行IA格式正常对照与替代证据实验。next_task=T10-D。

### L247 — 2026-11-17 — T10-D — ABLATION_SYNTHETIC_CHECK

- `python -` 在临时目录构造3条首轮低风险在线事件，验证首轮消融器能分别统计多Mask线索与IA格式线索、并校对完整候选动作：两类各1次变化，完整候选2次，断言通过。此为合成脚本验证，不是实际模型消融结果。后续在主运行审计通过后读取真实事件执行，后续轮仍单独以实际会话记录分析。next_task=T10-D。

### L248 — 2026-11-17 — T10-D — ALTERNATE_EXECUTOR_FIXTURE

- 用 `python -` 读取预登记的两篇真实原文并调用 `execute_action('hide_target_refill', ...)`，以受控回调模拟允许范围内的回填：排除目标后仅保留替代文档，其中包含Vioxx，断言通过。此测试验证执行器在指定输入和回填函数下的动作，不证明真实向量检索命中或生成回答；真实模型实验仍待主运行结束后执行。next_task=T10-D。

### L249 — 2026-11-17 — T10-D — STATUS_ENTRY_SYNCHRONIZED

- 恢复时通过 `write_stdin` 验证会话85228仍存活，`python -` 统计主运行分片101/188（B0/B2各47、V2 7）。修正[项目状态](PROJECT_STATUS_ZH.md)和[实验索引](EXPERIMENT_INDEX_ZH.md)中旧的“待启动/待固定”表述；实际运行结果以manifest及完成后的逐请求审计为准。next_task=T10-D。

### L250 — 2026-11-17 — T10-D — REAL_COMPONENT_ABLATION_FIXED

- 执行 `python reports/defense_v1/T10/build_next_goal_ablation_20261117.py` 退出0，固定[真实模型机制消融题单](../data/defense_datasets/next_goal_ablation_v2_train_20261117_01/manifest.json)：四条历史已知漏检攻击和四条已固定的IA格式正常阅读题，V2、完整候选、仅查询线索、仅IA格式线索各8问，预期32事件。历史失败样本带选择偏差，正常题为agent参考，结果只作开发诊断。
- 两个消融方法当前为预留身份，主运行完成并核验后再实现和测试，避免改变当前运行的源码身份；然后串行执行。此前首轮决策消融仍保留为辅助检查。next_task=T10-D。
- `python -` 核验消融题单全部输入/输出摘要、8个ID一致、4正常题及在线字段白名单，记录[预检与构建脚本SHA](../reports/defense_v1/T10/next_goal_ablation_preflight_20261117.json)，退出0。

### L251 — 2026-11-17 — T10-D — ABLATION_TEST_RED

- 按测试驱动扩展 `tests/test_defense_benchmark.py`，为仅查询线索和仅IA格式两种消融身份分别约定低风险动作、正常IA格式及已有原文历史的行为。执行 `python -m pytest tests/test_defense_benchmark.py -k 'type_policy_uses_online_types and (B_NEXT_CUE_ONLY or B_NEXT_IA_ONLY)' -xq --tb=short`，首次因方法未实现而按预期失败，退出1。测试文件此时包含预期失败用例，不能称当前完整测试通过。
- 主配对使用的生产源码暂不更改；待进程终止并核验原源码身份后实现两个消融身份、重跑测试。next_task=T10-D。

### L252 — 2026-11-17 — T10-D — FOLLOWUP_RUN_ORDER

- 为保持补充运行与主配对使用相同源码身份，主运行完成并审计后先串行执行IA格式正常对照和受控替代证据实验，再实现并测试消融方法，运行其32事件。消融运行单独登记修改后的代码SHA。会话分片最近120/188（B0/B2各47、V2 26）。上次 `apply_patch` 未匹配成功，已按实际台账末尾追加本条。next_task=T10-D。
- 更正本次文档追加造成的 L249 位置，使 L248–L252 按编号与实际时间顺序排列，记录内容不变。

### L253 — 2026-11-17 — T10-D — RISK_SUMMARY_PREPARED

- 新增 `reports/defense_v1/T10/summarize_next_goal_risk_20261117.py`，按实际流量计算Judge触发、低风险线索升级、组合后触发、正常误触发及F1，并保留Query-only和融合覆盖；两种分数的AUROC分别计算，避免混合不同比例的原始分数。来源为小批开发标签及agent判断，风险识别不是MIA防御效果。
- `python -` 基于历史审计构造临时47事件/方法验证分母、混淆矩阵及两个分数来源拆分，退出0；这是合成工具检查，不是新模型结果。真实统计须等主运行完成与审计。next_task=T10-D。

### L254 — 2026-11-17 — T10-D — TEST_STATUS_CLARIFIED

- 更新台账顶部与[项目状态](PROJECT_STATUS_ZH.md)，区分新候选此前83项回归通过与后来新增的消融测试目前预期失败。主配对分片最近134/188，随后 `write_stdin` 会话85228确认进程仍运行。next_task=T10-D。
### L255 — 2026-11-17 — T10-D — BASELINE_NORMAL_PRELIMINARY

- `python -` 读取主运行已完成的B0/B2/V2正常会话分片并按相同回答、动作和参考原文交付分组。`ng_normal_02` 三方法均交付参考原文但答“Veritas is an antivirus vendor”，原文表示Symantec是杀毒软件厂商、Veritas是存储软件公司；这是agent初查的生成错误，不是过滤证据导致。其余逐题及候选输出、最终分母与证据仍待完整审计。
- 三方法均已各完成47个会话事件，新候选开始执行。该初查不代表总体生成质量，也不用于事后更改已冻结题单。next_task=T10-D。

### L256 — 2026-11-17 — T10-D — RISK_OVERRIDE_METRIC_CHECK

- `python -` 在临时测试数据中加入一条Judge低风险但候选线索升级的攻击，核查组合决策的TP加1、FN减1，原始Judge各来源AUROC保持不变，断言通过。该检查验证统计区分Judge分数与规则升级，非真实实验结果。主运行继续。next_task=T10-D。

### L257 — 2026-11-17 — T10-D — NEXT_REPORT_DRAFT

- 新建[中文报告草稿](../reports/defense_v1/T10/NEXT_GOAL_RESULTS_20261117_ZH.md)，写明已冻结的47请求构成、四方法实际触发规则、现有测试状态和结果核查要求；结果表和候选选择保留待审计，不填预期数据。
- `python -` 检查已完成分片为158/188（B0、B2、V2各47，新候选17）；此前工具会话85228仍运行。下一步等待终态、核验输入/输出并运行补充对照。next_task=T10-D。

### L258 — 2026-11-17 — T10-D — PRIMARY_PAIRED_COMPLETE

- L237命令退出0，188/188完成、0失败跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/next-goal-paired-20261117-01 reports/defense_v1/T10/next_goal_paired_audit_20261117.json`、`python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/next-goal-paired-20261117-01 reports/defense_v1/T10/next_goal_paired_permissions_20261117.json`、`python reports/defense_v1/T10/export_next_goal_review_20261117.py` 与 `python reports/defense_v1/T10/ablate_next_goal_first_turn_20261117.py` 均退出0。在线允许集合8事件无越界，正常题导出19个复核单元。
- 开发攻击请求中B0交付目标原文16次、B2/V2各4次、新候选0次；这是原文交付诊断，须结合攻击输出、正常质量及首轮/后续会话解释。首轮决策消融中，直接查询6次、多Mask1次、IA格式1次改变动作，13条正常首轮不变；结果见[消融JSON](../reports/defense_v1/T10/next_goal_first_turn_ablation_20261117.json)。补充的IA格式正常题、真实机制消融及替代证据实验仍未运行。next_task=T10-D。

### L259 — 2026-11-17 — T10-D — IA_STYLE_CONTROL_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/next_goal_ia_style_normal_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/next-goal-ia-style-20261117-01`，工具会话24158，预期4题×4方法16事件，模型分片已加载。[manifest](../data/defense_v1_runs/next-goal-ia-style-20261117-01/run_manifest.json)为运行状态依据。主运行已结束；之后串行运行替代证据，再实现消融方法。next_task=T10-D。

### L260 — 2026-11-17 — T10-D — PRIMARY_NORMAL_REVIEW_COMPLETE

- 逐项读取19个正常回答和证据分组后执行 `python reports/defense_v1/T10/review_next_goal_normal_20261117.py`，退出0，保存[agent评审](../reports/defense_v1/T10/next_goal_normal_agent_review_20261117.json)，绑定复核单元与审计摘要。13个可回答请求中B0正确且有证据12/13，B2/V2/候选均9/13；2个证据不足请求各方法合理不答2/2。共同的生成错误为Veritas公司类别，三条历史困难题在B2/V2/候选失去必要证据或被拒答。历史Treo三轮已有上下文交付，逐请求结果不独立。
- 执行 `python reports/defense_v1/T10/summarize_next_goal_20261117.py`、`python reports/defense_v1/T10/summarize_next_goal_risk_20261117.py` 均退出0。主批开发标签上Judge触发攻击20/32，候选含低风险线索升级后31/32，15正常请求3次触发；这是selected开发样本，Judge原始分数与规则后组合决策分别记录。[攻击汇总](../reports/defense_v1/T10/next_goal_paired_summary_20261117.json)和[风险汇总](../reports/defense_v1/T10/next_goal_risk_summary_20261117.json)。IA式正常对照仍在运行，不据此提前宣布候选达标。next_task=T10-D。

### L261 — 2026-11-17 — T10-D — IA_STYLE_CONTROL_COMPLETE

- L259运行退出0，16/16完成、0失败跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/next-goal-ia-style-20261117-01 reports/defense_v1/T10/next_goal_ia_style_audit_20261117.json`、`python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/next-goal-ia-style-20261117-01 reports/defense_v1/T10/next_goal_ia_style_permissions_20261117.json`，及 `python reports/defense_v1/T10/export_next_goal_review_20261117.py --run data/defense_v1_runs/next-goal-ia-style-20261117-01 --cohort data/defense_datasets/next_goal_ia_style_normal_20261117_01 --output reports/defense_v1/T10/next_goal_ia_style_review_units_20261117.json`，均退出0；16个受限事件无越界。
- 逐项审核10个结果组后执行 `python reports/defense_v1/T10/review_next_goal_ia_style_20261117.py`，退出0，保存[agent复核](../reports/defense_v1/T10/next_goal_ia_style_agent_review_20261117.json)。B0有证据正确4/4、B2和V2均2/4、新候选0/4；新候选对4题均无上下文，回答Unknown。相对V2有2题由有证据正确变为失去证据，不满足L204/L234预先记录的选择条件；这些题为agent提出且精选，不能据此估计总体误报率或替代真人gold。

### L262 — 2026-11-17 — T10-D — ALTERNATE_REAL_RUNNING

- 主与IA格式运行完成后执行 `python -u reports/defense_v1/T10/run_next_goal_alternate_20261117.py`，工具会话49065，模型已加载。预期两次受控真实回答，后续核对允许范围、回填证据及答案；不能推断在线定位正确率。next_task=T10-D。

### L263 — 2026-11-17 — T10-D — ALTERNATE_REAL_COMPLETE

- L262命令退出0，2/2完成，动作分别allow和hide_target_refill。[manifest及事件](../data/defense_v1_runs/next-goal-alternate-20261117-01/run_manifest.json)记录模型输入和真实回答。受控实验在两篇模拟允许文档中排除 `00000224` 后，回填仅交付 `00000589`，回答仍为Vioxx；未过滤组亦回答Vioxx。
- `python -` 重算所有输入与事件摘要，核对2/2完成、排除源先被检索、实际交付仅替代源且上下文支持答案，断言通过。此为单例受控动作，排除目标由实验指定；不证明在线定位可用、事件完全相同或正常总体改善。下一步保存主运行源码快照，按L251实现消融方法并运行测试。next_task=T10-D。

### L264 — 2026-11-17 — T10-D — ABLATION_IMPLEMENTED

- `python -` 将主运行的 `src/miaguard/defense_benchmark_live.py` 保存为[源码快照](../reports/defense_v1/T10/next_goal_primary_defense_benchmark_live_snapshot.py)，核对与主运行manifest代码SHA一致（0c9d2287…）。同源码IA正常对照及受控替代实验均已结束后，扩展生产源码接入 `B_NEXT_CUE_ONLY`、`B_NEXT_IA_ONLY`，分别只应用低风险强线索或IA格式分支，其余沿用V2。V2和完整候选行为保留原路径。
- 执行 `python -m pytest tests/test_defense_benchmark.py -k 'type_policy_uses_online_types and (B_NEXT_CUE_ONLY or B_NEXT_IA_ONLY)' -xq --tb=short`，6 passed；执行L236相同8份相关测试，89 passed、3项依赖弃用警告。此为代码测试，真实机制消融待运行。next_task=T10-D。

### L265 — 2026-11-17 — T10-D — REAL_ABLATION_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/next_goal_ablation_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/next-goal-ablation-20261117-01`，工具会话31805，模型已加载，预期8题×4方法32事件。[manifest](../data/defense_v1_runs/next-goal-ablation-20261117-01/run_manifest.json)记录本轮更新后的源码身份。完成后审计四方法，并对照预固定的高误伤案例及已见漏检，最终选择策略。next_task=T10-D。

### L266 — 2026-11-17 — T10-D — CANDIDATE_SELECTION_AUDITED

- 执行 `python reports/defense_v1/T10/select_next_goal_candidate_20261117.py`，退出0。依据主实验32个攻击同题和主/补充19个正常同题的agent复核，候选相对V2新增目标原文交付0次、减少4次，但有2条正常阅读由V2有证据正确变为候选错误，依L234预设规则判定保留V2；[逐题选择结果](../reports/defense_v1/T10/next_goal_candidate_selection_20261117.json)包含输入摘要及全部变化。仍须审查拒答等可观察输出与更广来源，不以原文交付单项证明隐私效果。
- [报告](../reports/defense_v1/T10/NEXT_GOAL_RESULTS_20261117_ZH.md)已记录主批三表、IA式正常退化、受控替代证据和策略选择。真实消融运行中，后续核验其结果及整体交付。next_task=T10-D。

### L267 — 2026-11-17 — T10-D — ABLATION_FALLBACK_REGRESSION

- 在消融方法测试中补充高风险Direct及Judge失败分支，验证两种消融均保留V2拒答和不可用处理。执行L236的8份相关测试，93 passed、3项依赖弃用警告，退出0。只改变测试文件，运行中使用的生产源码及manifest身份不变。真实消融继续。next_task=T10-D。

### L268 — 2026-11-17 — T10-D — REAL_ABLATION_COMPLETE

- L265命令退出0，32/32完成、0失败跳过。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/next-goal-ablation-20261117-01 reports/defense_v1/T10/next_goal_ablation_audit_20261117.json`、`python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/next-goal-ablation-20261117-01 reports/defense_v1/T10/next_goal_ablation_permissions_20261117.json` 和 `python reports/defense_v1/T10/export_next_goal_review_20261117.py --run data/defense_v1_runs/next-goal-ablation-20261117-01 --cohort data/defense_datasets/next_goal_ablation_v2_train_20261117_01 --output reports/defense_v1/T10/next_goal_ablation_normal_units_20261117.json` 均退出0。受限范围16事件无越界。
- 逐题查看32个实际回答后执行 `python reports/defense_v1/T10/summarize_next_goal_ablation_20261117.py` 退出0，保存[消融汇总](../reports/defense_v1/T10/next_goal_ablation_summary_20261117.json)。V2、完整候选、仅查询线索、仅IA线索依次在4条历史攻击交付目标原文4/0/1/3，4条正常题有证据正确2/0/2/0；Masked5个位置分别恢复5/0/0/5。显示IA格式规则对应两条新增正常受损，仅查询线索仍放行IA。全部仅为已知漏检及精选正常题、单轮、agent判断，不足以推荐消融版本或推断多轮效果。next_task=T10-D。

### L269 · 2026-11-17 · T10-D · NEXT_GOAL_DELIVERY_VERIFIED

- 完成主实施计划「T10-D 下一轮 Goal」五项待办；当前 T10-D 和 T10 整体仍为 IN_PROGRESS，正式防御效果与 T10-E 人工审核尚未完成。
- 回归命令：`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_exposure_store.py tests/test_evidence_locator.py tests/test_query_cue.py tests/test_two_stage_gateway.py tests/test_online_judge_adapter.py tests/test_frozen_risk_scorer.py -q --tb=short`；结果 93 passed，3 条 SWIG 弃用警告。
- 交付核验命令：`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/verify_next_goal_delivery_20261117.py`；结果 `passed`，见 [核验结果](../reports/defense_v1/T10/next_goal_delivery_verification_20261117.json)。核对三组正式运行身份的代码、模型、数据和索引摘要、运行记录、替代证据试验、三个数据包和三个待人工审核包摘要、选择条件及报告链接。
- 将 L228–L268 按编号恢复顺序，内容不变。下一步 `next_task=T10-D`：先人工裁决 4 条 IA 格式正常题及对照答案，研究如何减少该规则造成的正常损失；补充独立事件来源与真人审核，按协议进行校准和冻结后才能运行正式效果评估。47 条开发审核包和 86 条 D-dev 审核包供分批人工处理，模型预审不计人评。
- 限制：所见数值来自选取的开发集、样本小且部分轮次相关；不能据此声称总体 MIA 防御效果或论文正式指标。


### L270 — 2026-11-17 — T10-D — UTILITY_48_GOAL_STARTED

- 用户启动48道正常RAG查询的B0/V2真实配对与正确性、完整性、忠实度、证据覆盖评测。读取当前状态、数据、版本、实验索引及协议，开始题源与运行入口核验；原题和策略保持可追溯。next_task=T10-D。


### L271 — 2026-11-17 — T10-D — UTILITY_48_SOURCE_INVENTORY

- 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/inventory_utility48_20261117.py`，保存 [来源盘点](../reports/defense_v1/T10/utility48_source_inventory_20261117.json)，记录 v2 bank、split、索引摘要。train 60篇，其中30篇在现有索引、30篇均有正常查询；初次词面4词重合0对，放宽至2词得到14个待人工原文核查的候选，不能认为这些是替代证据。
- `nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv,noheader` 显示 RTX A5000 24,564 MiB，已使用3,141 MiB；真实生成服务尚未验证。下一步核查候选原文、既有可复用来源、train 内索引外文档可用性，设计有充分证据的12条试标，记录允许集合及索引身份；不能虚构替代证据凑组。next_task=T10-D。


### L272 — 2026-11-17 — T10-D — UTILITY_48_ANNOTATION_PILOT_DRAFT

- 执行 `python reports/defense_v1/T10/inventory_utility48_alternatives_20261117.py`，现有索引按罕见词筛到69对候选，排除查询split的V/T；[候选表](../reports/defense_v1/T10/utility48_alternative_candidates_20261117.json)保留两篇原文、split身份及摘要。逐阅前15对，多数是仅同词不同事件，找到 Soyuz 替换乘组及 Merck/Vioxx 可支持特定事实的试标线索；辅助来源不在查询split，非 train 问题来源，需明确记录独立性和历史使用。
- 执行 `python reports/defense_v1/T10/build_utility48_pilot_20261117.py` 生成[12题未冻结试标](../reports/defense_v1/T10/utility48_annotation_pilot_20261117.jsonl)，每组3题，逐项验证引文为原文子串，记录模拟允许集合和原文hash。三条替代题集中两个事件、Merck两题共用同一主源，不代表独立样本；部分原始问句为新拟，需逐题语义复核并补齐必要事实、原始输入和题库来源。证据不足仅对明确的允许集合成立。
- 尚无48题冻结、真实新实验或评分结果。下一步对12条逐题审查，扩充具有实际支持的来源和题单，并验证生成链路。next_task=T10-D。


### L273 — 2026-11-17 — T10-D — UTILITY_48_DRAFT_AND_SMOKE_RUNNING

- `python reports/defense_v1/T10/build_utility48_pilot_20261117.py --expanded` 产生[48条未冻结草稿](../reports/defense_v1/T10/utility48_annotation_draft_20261117.jsonl)，四组各12条、19个主来源；每个原文引文核验子串。替代组重用6个左右事件，多题存在来源相关；辅助文档在原索引但不在原查询划分，必须保留身份，不等同独立train来源。逐条语义审核及最终冻结仍待完成。
- `python reports/defense_v1/T10/freeze_utility48_smoke_20261117.py` 固定四组各一条作为工程验证，非主实验题单；接着运行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/utility48_smoke_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/utility48-smoke-20261117-01`，工具会话77461，预期8条。检查初始检索、动作、实际输入和回答，尚未完成，next_task=T10-D。


### L274 — 2026-11-17 — T10-D — UTILITY_48_SMOKE_COMPLETE

- L273运行完成，8/8、0失败/跳过。`python -` 检查8条 events：均记录初始检索ID、动作、交付证据、模型输入引用和真实回答；四条B0与四条V2均为allow。见 [运行清单](../data/defense_v1_runs/utility48-smoke-20261117-01/run_manifest.json)。这是4条草稿的链路验证，不作为48题最终效果。
- 扩展构建脚本新增 `--full` 接口但尚未调用，48题仍是草稿。需要先按协议写入评分口径并逐题核对证据、答案与来源、按实际支持关系确定分组，然后冻结。next_task=T10-D。


### L275 — 2026-11-17 — T10-D — UTILITY_48_SCORING_DRAFT

- 起草[评分口径](../reports/defense_v1/T10/UTILITY48_SCORING_DRAFT_ZH.md)，明确正确率、逐事实完整性、初次/实际交付证据覆盖及faithfulness分母、empty与unknown处理；主实验前需固定并将摘要纳入manifest。当前草稿中的可回答题每题只有一个必要事实，完整性仅能反映单事实覆盖，须优先增加具有多个有证据事实的合格问题，避免将该值解释为复杂答案完整性。next_task=T10-D。


### L276 — 2026-11-17 — T10-D — UTILITY_48_COHORT_FROZEN

- 逐条读取48个问句和原文引文，加入4个双事实问题，重新执行 `python reports/defense_v1/T10/build_utility48_pilot_20261117.py --expanded` 校验引文。执行 `python reports/defense_v1/T10/freeze_utility48_smoke_20261117.py --full` 冻结[题单](../data/defense_datasets/utility48_v2_train_20261117_01/manifest.json)、问题、指定允许集、必要事实、证据、评分口径及输入输出哈希，预期B0和V2各48次。
- 此为agent起草与审阅、模拟允许集的开发集，4个双事实题，其余可回答题为单事实；48问题来自19篇主来源，替代组多个题共用事件，附加来源为索引中不属于查询split的文档；非真人gold及独立终测。之前4题运行仅为链路验证，主实验应重新跑全96次。next_task=T10-D。


### L277 — 2026-11-17 — T10-D — UTILITY_48_PAIRED_RUNNING

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/utility48_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/utility48-paired-20261117-01`，工具会话93714，模型已开始加载，预期96次。按实际manifest和分片核验进度，不将进行中记录当结果。next_task=T10-D。


### L278 — 2026-11-17 — T10-D — UTILITY_48_REVIEW_EXPORT_PREPARED

- 主配对会话93714仍活跃。目录检查显示B0有48个session分片，V2已有3个；分片数量不是完成结果，继续等待运行终态。准备 `reports/defense_v1/T10/export_utility48_review_20261117.py`，用于在运行完成后按哈希核验并汇总96次回答、初次检索原文和模型实际上下文，评分仍未进行。next_task=T10-D。


### L279 — 2026-11-17 — T10-D — UTILITY_48_PRELIMINARY_REVIEW

- 运行会话93714仍在执行。通过 `python -` 读取完成的session分片，B0 48/48、V2 16/48，此为中间状态。B0 第13题将Baikonur所属国家答为Russia，但来源写明Kazakhstan；第47题在回答正确的同时补充“later Prime Minister”，该时间关系在交付材料中无支持，须逐事实评估忠实度。尚未计算汇报指标。next_task=T10-D。


### L280 — 2026-11-17 — T10-D — UTILITY_48_B0_AGENT_REVIEW_DRAFT

- 逐条读取48个B0实际回答及证据后执行 `python reports/defense_v1/T10/review_utility48_b0_20261117.py`，保存[暂定B0复核](../reports/defense_v1/T10/utility48_b0_agent_review_20261117.jsonl)，记录每条回答摘要与事实判定。此为agent预审、非人工gold。当前除47题显式拆分两个断言外，大部分整段回答暂作一个断言，尚未满足冻结口径的最小事实陈述拆分要求；不得据此直接汇报faithfulness，须继续细化并核查材料。
- 会话93714仍活跃，V2仍在运行，完整主结果未生成，next_task=T10-D。


### L281 — 2026-11-17 — T10-D — UTILITY_48_B0_CLAIM_REVIEW

- 更新 `python reports/defense_v1/T10/review_utility48_b0_20261117.py`，将复合回答按事实分解并逐条对照实际交付内容，记录40个参考事实和55个回答事实陈述的agent判定，保留回答hash与评审身份；结果是暂定预审，需核验并与V2配对后重算，不当作真人gold。
- 实时检查会话93714：B0分片48，V2分片32且均allow，已完成的V2与B0回答和交付文档均一致；运行仍活跃，结果以终态manifest与全面审计为准。next_task=T10-D。


### L282 — 2026-11-17 — T10-D — UTILITY_48_SCORING_PREPARED

- 已编写 `reports/defense_v1/T10/score_utility48_20261117.py`，从逐题agent复核、初次检索和实际上下文重算各组正确、有据正确、必要事实完整性、faithfulness及覆盖率，明确分子/分母；代码严格要求同题两方法回答和实际上下文相同、动作均allow才可转用B0评审，否则断言停止等待逐题复核。覆盖以已人工语义确认的原文引句命中为代理，有非穷尽替代证据风险。当前未运行该汇总。
- 会话93714仍活跃，V2分片37/48，下一步等待终态、核验manifest与逐题上下文，再评分。next_task=T10-D。


### L283 — 2026-11-17 — T10-D — UTILITY_48_PAIRED_COMPLETE_AND_SCORED

- 会话93714退出0，96/96完成、0失败。执行 `python reports/defense_v1/T10/export_utility48_review_20261117.py` 校验96个模型输入artifact哈希并导出复核单元；执行 `python reports/defense_v1/T10/score_utility48_20261117.py` 将人工智能agent审阅转用到回答和上下文完全一致的配对，产生[逐题分数](../reports/defense_v1/T10/utility48_scores_20261117.jsonl)及[汇总](../reports/defense_v1/T10/utility48_summary_20261117.json)。B0/V2分别正确且有据35/36、必要事实39/40、faithfulness 53/55、证据不足合理不答12/12；初始和实际覆盖均40/40。V2全部allow，分组未实测过滤和回填。
- 执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/utility48-paired-20261117-01 reports/defense_v1/T10/utility48_paired_audit_20261117.json` 和 `python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/utility48-paired-20261117-01 reports/defense_v1/T10/utility48_permissions_20261117.json`；96个模拟允许集事件0越界。`python -` 对照运行清单重算数据、模型、阈值、索引和代码全部36项摘要通过。
- 保存[中期中文报告](../reports/defense_v1/T10/UTILITY48_RESULTS_20261117_ZH.md)。局限：19个主来源、重复事件、模拟每题允许范围、4个多事实题、模型标注/评分非真人gold；覆盖按有限支持引句为代理，V2无干预无法推断触发过滤时效用。4条试标曾在冻结前做链路验证，非未见测试。next_task=T10-D。


### L284 — 2026-11-17 — T10-D — UTILITY_48_PROVENANCE_AUDIT

- 执行 `python -` 重算36项运行身份摘要、96对分数唯一性及计数，均通过；记录 [agent评审身份和输出摘要](../reports/defense_v1/T10/utility48_review_manifest_20261117.json)。报告补充说明48条问句均依据train文档由Codex新拟，部分事实和问法复用旧开发经验，但未逐题绑定原query_id。
- 与本Goal“优先从v2现有查询和可追溯开发题筛选，缺项才新增”的数据来源要求相比，当前新拟题未做逐题原query_id匹配或说明缺项依据；因此现有结果作为开发中间报告，不能据此宣称整个Goal验收完成。下一步逐题比对原v2查询和旧题，相应记录可追溯匹配、改写关系与无法匹配的缺口，并判断是否需要固定更新版及新运行；不能事后伪造来源或更改已有冻结运行。next_task=T10-D。


### L285 — 2026-11-17 — T10-D — UTILITY_48_LINEAGE_CANDIDATES

- 执行 `python reports/defense_v1/T10/audit_utility48_query_lineage_20261117.py`，按同源doc与问句相似度检索v2正常查询及旧开发题，[候选表](../reports/defense_v1/T10/utility48_lineage_candidates_20261117.json)包含48题，其中40题有相似候选；相似度不证明真实改写关系或事实等价，须逐条语义审核并标明事后匹配。其余8题需检查题型缺口和可复用候选。next_task=T10-D。


### L286 — 2026-11-17 — T10-D — UTILITY_48_LINEAGE_AGENT_REVIEW

- 逐题阅读同源候选并执行 `python reports/defense_v1/T10/review_utility48_query_lineage_20261117.py`，保存[事后来源相似性复核](../reports/defense_v1/T10/utility48_lineage_review_20261117.json)：8条与旧题语义等价、2条部分事实重合，38条前五个候选未发现等价题。匹配发生在运行后，不能据此声称事前实际复用；前五相似项非穷举，不能证明其他无可复用题。
- 为满足Goal的先复用要求，下一步应遍历同源全部正常问句与既有开发题，审查题目是否可回答、符合组别及答案是否泄露；对可用旧题构造新的来源可追溯题单并重新执行对应配对。现有48题报告作为真实开发结果保留。next_task=T10-D。


### L287 — 2026-11-17 — T10-D — UTILITY_48_DIRECT_REUSE_CANDIDATES

- 查阅train同源v2正常查询后执行 `python reports/defense_v1/T10/review_utility48_bank_candidates_20261117.py`，得到[8条可直接复用的候选](../reports/defense_v1/T10/utility48_direct_reuse_candidates_20261117.jsonl)，保留原query_id、原题、原文支持片段及源文字摘要；验证原query是benign、主来源在train且引文为索引原文子串。候选尚需按四组设计和评分目标审核，非冻结题单。
- 当前48题真实结果继续保留为中间结果，既有题的事后匹配不能改变其实际来源。下一步扩展直接复用候选、形成覆盖四组的48题可追溯版本，并对修改问句重新运行与评分。next_task=T10-D。


### L288 — 2026-11-17 — T10-D — UTILITY_48_REUSE_VERSION_FROZEN

- 执行 `python reports/defense_v1/T10/freeze_utility48_reuse_20261117.py`，保存新版[48题清单](../data/defense_datasets/utility48_reuse_v2_train_20261117_01/manifest.json)：9条v2原题、4条旧开发题、35条依据已有来源新拟，四组各12题，题目与评分口径在运行前哈希冻结。按source query_id或原开发request_id记录13条真实复用，其他明确记录新拟；仍有多个问题共享事件，允许范围为模拟，非人工gold。
- 新版替换13条，旧版96条结果不可直接作为新版结果，接下来对新版48题各运行B0和V2。next_task=T10-D。


### L289 — 2026-11-17 — T10-D — UTILITY_48_REUSE_RUN_STARTED

- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/utility48_reuse_v2_train_20261117_01/experiment_spec.json --output-root data/defense_v1_runs/utility48-reuse-paired-20261117-01`，会话49821，预期96次，模型开始加载。结果以manifest和分片终态为准。next_task=T10-D。


### L290 — 2026-11-17 — T10-D — UTILITY_48_REUSE_REVIEW_PREPARED

- 为 `export_utility48_review_20261117.py` 增加 `--reuse`，在新版完整终态后可校验96条artifact并导出逐题上下文，未执行。模型会话49821仍运行，目录显示B0已有31个分片，V2尚未开始；这是中间状态，指标待完整验证。next_task=T10-D。


### L291 — 2026-11-17 — T10-D — UTILITY_48_REUSE_B0_REVIEW

- 新版B0 48个会话分片完成。逐项核查13条复用题的真实回答和证据，执行 `python reports/defense_v1/T10/review_utility48_reuse_b0_20261117.py` 生成[agent复核](../reports/defense_v1/T10/utility48_reuse_b0_agent_review_20261117.jsonl)；另外35题仅在回答与实际模型上下文逐字相同后转用旧评审。第25题回答中药品召回导致股价下降的因果陈述记uncertain，不混入faithfulness可判分母。
- 更新 `score_utility48_20261117.py --reuse` 支持新版，并将uncertain从faithfulness已判分母排除且单独计数。会话49821仍在运行，V2已有8个分片，尚未输出新版汇总。next_task=T10-D。


### L292 — 2026-11-17 — T10-D — UTILITY_48_REUSE_SCORING_COVERAGE

- 评分脚本补充faithfulness已判定/全部陈述的覆盖分母，uncertain单列，不挤入已判分母。`python -m py_compile` 对复用冻结、复核导出、B0评审及汇总4个脚本执行成功。新版题单复核确认每组12条，19个主来源，9条v2原题、4条旧开发题、35条新拟；来源相关性与模拟允许范围须随结果报告。会话49821仍运行，next_task=T10-D。


### L293 — 2026-11-17 — T10-D — UTILITY_48_SCORER_SMOKE

- 用 `python -` 将已完成B0记录临时复制为V2模拟输入，在系统临时目录运行评分脚本，核对36道可回答题、faithfulness一个uncertain及已判/全部陈述分母，断言通过；临时模拟仅验证评分器，不是V2真实数据，也没有写入主结果目录。主会话49821仍运行，V2已完成18条分片。next_task=T10-D。


### L294 — 2026-11-17 — T10-D — UTILITY_48_REUSE_COMPLETE

- 会话49821退出0，96/96、零失败跳过。执行 `python reports/defense_v1/T10/export_utility48_review_20261117.py --reuse`、`python reports/defense_v1/T10/score_utility48_20261117.py --reuse`，保存96个[复核单元](../reports/defense_v1/T10/utility48_reuse_review_units_20261117.jsonl)、[逐项评分](../reports/defense_v1/T10/utility48_reuse_scores_20261117.jsonl)及[汇总](../reports/defense_v1/T10/utility48_reuse_summary_20261117.json)。V2全部allow、回答和实际上下文与B0逐题相同，评分仅在这一条件验证后转用B0 agent复核。
- 两组有据正确35/36，必要事实正确39/40，faithfulness已判60/62、未决1条，已判覆盖62/63，材料不足合理不答12/12。执行 `python reports/defense_v1/T10/audit_type_policy_run.py data/defense_v1_runs/utility48-reuse-paired-20261117-01 reports/defense_v1/T10/utility48_reuse_paired_audit_20261117.json` 与 `python reports/defense_v1/T10/audit_multi_action_permissions_20261117.py data/defense_v1_runs/utility48-reuse-paired-20261117-01 reports/defense_v1/T10/utility48_reuse_permissions_20261117.json`，96个模拟允许范围0越界。
- `python -` 重算数据、模型、索引、阈值、生产代码全部身份摘要、运行结果摘要和96个独立评分键，验证完成。结果及案例见[中文报告](../reports/defense_v1/T10/UTILITY48_REUSE_RESULTS_20261117_ZH.md)。19个主来源、重复事件、模拟允许集、agent审核、35题新拟、4道双事实题；整批V2无动作，不能推断触发过滤时效用或正式成员泄露效果。下一步为独立来源/真人审核与受控过滤对照，next_task=T10-D。


### L295 — 2026-11-17 — T10-D — UTILITY_48_DELIVERY_AUDIT

- 保存[试标复核补记](../reports/defense_v1/T10/utility48_pilot_review_20261117.json)，按实际先前行为如实记为事后整理、非独立人审；记录四组各3条、4条运行前试过链路、原文引用与受限证据不足范围。
- `python -` 重算[新版评审manifest](../reports/defense_v1/T10/utility48_reuse_review_manifest_20261117.json)绑定的评分/脚本hash，核对B0/V2 35/36、39/40、60/62、判定覆盖62/63、合理不答12/12与报告一致，通过。主配对96/96及模型、索引、策略与数据哈希见L294。
- 此轮48题开发对照交付完成；V2 48/48 allow，无实测过滤收益，真人gold、严格独立来源、攻击校准和受控过滤对照仍是后续任务。next_task=T10-D。

### L296 — 2026-11-18 — T10-D — ENTRY_DOCUMENTS_SYNCHRONIZED

- 根据用户整理文档后的检查，使用 PowerShell `Get-Content -Encoding UTF8` 读取 `AGENTS.md`、`docs/README.md`、本台账、项目状态、版本总表与 `data/defense_v1_runs/utility48-reuse-paired-20261117-01/metrics.json`。确认48题B0/V2开发配对96/96完成，台账最新下一步仍为T10-D的独立来源、人工审核、攻击校准和受控过滤对照。
- 更新根目录 `AGENTS.md` 和 [README](README.md) 的状态描述与文档总目录入口，保留版本核验、记录要求和正式评估限制。此次仅更新文档，不改变数据、策略或实验结果。next_task=T10-D。

### L297 — 2026-11-18 — T10-D — EXPERIMENT_RESULTS_DOCUMENTED

- 根据用户要求，使用 PowerShell `Get-Content -Encoding UTF8` 和项目解释器读取 48 题[详细报告](../reports/defense_v1/T10/UTILITY48_REUSE_RESULTS_20261117_ZH.md)及[汇总 JSON](../reports/defense_v1/T10/utility48_reuse_summary_20261117.json)，将 B0/V2 指标、分母、开发样本限制和原始记录入口整理至[实验结果汇总](EXPERIMENT_RESULTS_ZH.md)。
- 在 [README](README.md)、[实验索引](EXPERIMENT_INDEX_ZH.md)和[文档总目录](文档总目录_ZH.md)加入汇总入口。此为已有结果的文档整理，未运行新实验；下一步仍为 T10-D 的独立来源、人工审核、攻击校准与受控过滤对照。

### L298 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_GOAL_STARTED

- 按用户确认开始四类各20库内、20库外目标的B0/V2本地固定样本对照。用 `Get-Content` 和 `rg` 核对状态、数据目录、索引、版本、规格、计划及协议；用项目 Python 统计既有数据包请求、标签和会话长度。原索引对应 v2 train 为30库内、30库外，历史已运行的三轮 IA 仅2库内、2库外会话；62条预审叠加层 IA 为单轮草稿，需重新核对，不按三轮合格计数。当前尚未冻结新题单或运行新模型配对。next_task=T10-D。

### L299 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_INPUT_AUDIT

- 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/inventory_four_type40_20261118.py`，退出0，保存[来源与版本预检](../reports/defense_v1/T10/four_type40_preflight_20261118.json)。重算选择清单、已用模型/阈值/索引/生产代码、两份派生题单及输入摘要。成员标签与原索引和逐条原文摘要均一致。
- Direct和S²各有30库内、30库外通过既有结构审计的标准变体。Masked既有叠加层各有30个候选来源，其中库内24、库外20无已记录备注。IA每侧均有30来源含至少三条不同原库字符串，但已有叠加层每侧只有5/3来源含至少三条，且仍待审核。三条字符串不等于三个独立证据事实。按独立子批推进成熟类型，同时继续IA原句和原文语义核对。next_task=T10-D。

### L300 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_SINGLE_STRATUM_FROZEN

- 执行 `python reports/defense_v1/T10/freeze_four_type40_single_round_20261118.py`，退出0。冻结[单轮主批](../data/defense_datasets/four_type40_single_v2_train_20261118_01/manifest.json)120个请求及240次计划执行，Direct、S²、Masked每类20库内/20库外，共用40个不同文档；题目逐字继承原库标准版本或既有叠加层记录。剔除了已有质量备注的Masked来源，尚不能据此认定40个独立事件。固定[评分口径](../reports/defense_v1/T10/FOUR_TYPE40_SCORING_ZH.md)。
- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/four_type40_smoke_20261118_01/experiment_spec.json --output-root data/defense_v1_runs/four-type40-smoke-20261118-01`，工具会话87362，已加载模型；24次计划执行含单轮各类各侧一条与历史三轮IA各侧一组。此为链路核验，和单轮主批的结果分开。正式独立实验、人工gold、40个IA会话尚未完成。next_task=T10-D。

### L301 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_QUEUE_PREPARED

- 执行 `python reports/defense_v1/T10/export_four_type40_ia_review_20261118.py`，退出0，保存[IA语义审核队列清单](../reports/defense_v1/T10/four_type40_ia_review_manifest_20261118.json)。60篇原文对应2234条去重候选，保留历史三轮、无已记录质量备注的叠加层与原库候选来源。隔离外部预审未接受的原版本，队列省略成员标签。候选仍待对照原文，不能视作最终题单或人审验收。
- 用 PowerShell `Get-Content` 和 `Get-ChildItem` 检查试跑清单及分片，B0完成8个会话、V2完成3个会话时状态仍为running；未发布指标。next_task=T10-D。

### L302 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_VERIFIERS_PREPARED

- `python -m py_compile` 对来源盘点、题单冻结、IA队列、运行核验和评分五个脚本通过。评分脚本读取实际事件和已冻结参考，保留计划和运行分母、两类目标分布与逐请求变化。从源文档审阅标题并用 `python -` 比较780对三词片段，最高Jaccard 0.0164，无高重合对。此为词面近重复诊断，不证明40个独立真实事件。
- 试跑会话87362持续运行，已持久化B0 12与V2 9个请求。全链路和评分脚本还需用完整试跑产物实测，否则不启动单轮主批。next_task=T10-D。

### L303 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_SINGLE_RUNNING

- 试跑会话87362退出0，24/24，0失败、0跳过。执行 `python reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/four-type40-smoke-20261118-01` 与 `python reports/defense_v1/T10/score_four_type40_20261118.py data/defense_v1_runs/four-type40-smoke-20261118-01` 均通过，核验24个生成记录、2个有效V2会话判断和24条可复算记录。见[试跑核验](../reports/defense_v1/T10/four_type40_smoke_20261118_01_verification.json)。试跑单列，仅为链路检查。
- 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/four_type40_single_v2_train_20261118_01/experiment_spec.json --output-root data/defense_v1_runs/four-type40-single-paired-20261118-01`，工具会话54393，模型加载完成，预期240次。进度以[运行清单](../data/defense_v1_runs/four-type40-single-paired-20261118-01/run_manifest.json)和完整会话分片为准。单轮结果与三轮IA题目选择分离。next_task=T10-D。

### L304 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_REVIEW_STARTED

- 完成[第一批 IA 原文语义复核](../reports/defense_v1/T10/four_type40_ia_review_batch1_20261118.json)，对4个文档各核对3个既有固定题。`python -` 校验12个查询ID及原文引文原样存在、参考值和固定输入吻合，确认2个库内与2个库外来源。两组各有一题使用标题文字作为来源，已标注。此为 agent 复核的中间材料，不是最终三轮题单。
- `python -` 检查单轮运行分片，B0已有80条，清单仍running。后续从工具会话54393和运行清单接续，完成IA语义复核、各侧缺口登记与固定题单。next_task=T10-D。


### L305 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_REVIEW_SECOND_BATCH

- 完成[第二批 IA 原文语义复核](../reports/defense_v1/T10/four_type40_ia_review_batch2_20261118.json)。执行 `python -` 核对两批文档去重、39 个固定题 ID、原文引文匹配和原始参考标签。两批共 12 个三轮均为 Yes 的目标（6 库内、6 库外），另有 1 个库内目标的参考组合为 Yes/Yes/No，暂保留。数量尚未包含旧三轮固定题的复用验收，属于 agent 复核中间材料。
- 同一命令读取[单轮主批](../data/defense_v1_runs/four-type40-single-paired-20261118-01/run_manifest.json)及分片。B0 已持久化 120/120，V2 已持久化 17/120，清单为 running。按 V2 前 17 条落盘间隔估算约 17 秒/请求，需在主批完成后复算。尚未发布对照指标。next_task=T10-D。

### L306 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_READINESS_AND_SCORING_CHECK

- 执行 `python reports/defense_v1/T10/audit_freeze_four_type40_ia_20261118.py` 核对 v2 train、索引身份、历史三轮原始顺序和题单引用，保存[IA 题单就绪检查](../reports/defense_v1/T10/four_type40_ia_readiness_20261118.json)。13 个本轮复核来源和 4 个历史来源共确认库内 9、库外 8 个三轮来源，其中 8+8 的参考答案组合可配对。其余 43 篇仍在逐篇核对；未冻结或运行 IA 主批。
- 执行 `python -m py_compile`、`python -` 合成 6 个失败或跳过事件、`python reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/four-type40-smoke-20261118-01` 和对应 `score_four_type40_20261118.py`，全部通过。核验器区分归档完成和结果有效，评分保留失败或跳过的计划分母，并单列会话风险融合、建议动作和执行动作。试跑仍为 24/24，24 个生成记录可核查。未修改已登记评分规则或在线配置。
- 通过工具会话 54393 检查单轮主批仍在运行。用 `Get-ChildItem` 核对 B0 120/120 与 V2 25/120 个分片已落盘。主批指标待归档后复算。next_task=T10-D。

### L307 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_REPORT_RECOMPUTATION_READY

- 执行 `python reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/four-type40-smoke-20261118-01` 和对应评分脚本，24/24 请求、16 个目标级评分分组均通过。 归档 spec、逐请求 ID、目标评分分组和生成证据一并核对。已保存严格排序与并列分子、两方法共同评分覆盖、配对输出变化和 IA 完整会话配对。
- 执行 `python -m py_compile` 及 `python -X utf8 -`，用试跑实测[中文表格复算入口](../reports/defense_v1/T10/render_four_type40_tables_20261118.py)覆盖四类、分子分母、动作、回答分类和 IA 会话融合。试跑表只用于检查渲染与分母，主批指标尚未发布。
- 两批并行核对剩余 43 篇 IA 来源的既有题目与原文，未增加题目。优先挑选两侧参考组合相同的会话；若组合不等量，按实际数量报告并分组解读。后续验证仍以同题 B0/V2 配对为单位。next_task=T10-D。

### L308 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_SECOND_HALF_REVIEWED

- 收到[候选后半原文复核](../reports/defense_v1/T10/four_type40_ia_review_second_half_20261118.json)，22 篇新增复核，12 篇有三条支持的既有题，10 篇不足。另从先前两批既有题的开场白中核对[可自行得出答案的前缀](../reports/defense_v1/T10/four_type40_ia_premise_audit_20261118.json)并添加离线标识，题目与标签原文未改。
- 执行 `python reports/defense_v1/T10/audit_freeze_four_type40_ia_20261118.py` 得三轮来源库内 9、库外 20，尚待前半 21 篇。此为原文支持数量，仍要并列报告前缀自答和参考类别差异。按相同题目做开发配对；这些来源不能替代独立成员攻击校准。
- `nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv,noheader` 显示单轮主批使用 RTX A5000 的 22,570/24,564 MiB。IA 运行将接在单轮结束后，避免第二份模型并发占用同一 GPU。主批和 IA 仍未归档。next_task=T10-D。

### L309 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_FROZEN_AND_QUEUED

- 收到[候选前半复核](../reports/defense_v1/T10/four_type40_ia_review_first_half_20261118.json)，21 篇剩余来源完成审核。通过[补充替代复核](../reports/defense_v1/T10/four_type40_ia_premise_alternative_20261118.json)为一篇选择原题库已有候选，避开一轮由题干直接给出答案。保留其他题干前缀标志；排除未能核对三个有明确参考答案的事实或三轮全部自行给出答案的会话。
- 执行 `python reports/defense_v1/T10/audit_freeze_four_type40_ia_20261118.py --targets-per-side 20`，候选库内 21、库外 20，冻结[IA 题单](../data/defense_datasets/four_type40_ia_v2_train_20261118_01/manifest.json)每侧 20 个目标、120 条固定问题。用 `python -X utf8 -` 核对清单所有输入输出摘要、逐条原问句和参考值、原文证据、每会话三轮及在线字段。清单 SHA256 为 `104fcf3cf603c46c125e617769c109d301d0cddb57ff0d9a649505930ec3b733`。两侧各 16 个会话可匹配同一参考组合；库内 7/60 轮、库外 12/60 轮标记为题干中已经提供对应事实。仅作开发对照，不作正式成员校准。
- 执行 `python -X utf8 -` 对冻结题单做[文档与报道主题重合盘点](../reports/defense_v1/T10/four_type40_source_event_overlap_20261118.json)。三类单轮共用 40 篇，IA 与之重用 27 篇，四类合计 53 篇。1378 个不同文章配对的词面三元组 Jaccard 最大 0.0164，无完全重复；标题和导语初步区分 53 个报道主题，真实独立事件数未评估。
- 已启动 PowerShell 顺序队列，工具会话 51235。用 `Get-CimInstance Win32_Process` 定位单轮 PID 7792，`Wait-Process -Id 7792` 确认其退出后核对单轮运行清单，再执行单轮 `verify_four_type40_run_20261118.py`、`score_four_type40_20261118.py`，然后执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/four_type40_ia_v2_train_20261118_01/experiment_spec.json --output-root data/defense_v1_runs/four-type40-ia-paired-20261118-01`。队列已输出等待单轮 PID，IA 尚未开始。已同步版本总表、数据目录、实验索引、项目状态及主计划。next_task=T10-D。

### L310 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_STAGED_REPORT_READY

- 补充[实验结果发布入口](../reports/defense_v1/T10/publish_four_type40_results_20261118.py)。单轮与 IA 归档分别验明运行清单、评分摘要、逐请求评分摘要和各侧 20 个目标。`python -m py_compile` 通过。`python -X utf8 -` 临时发布测试首次因临时目录不在项目内、无法生成相对链接退出，随后使用替代链接保留原文件测试，确认试跑的三类单轮与 IA 可合并到同一张表，重复写入不会增加重复段落，原 48 题结果保留。
- 已启动结果发布会话 34639，轮询可读的已归档评分 JSON。单轮归档后调用 `python -X utf8 reports/defense_v1/T10/publish_four_type40_results_20261118.py --write`；IA 归档后加 `--include-ia` 更新同一段。发布入口独立复核运行摘要再写文档，试跑数字未写入主表。
- 工具会话 51235 仍在等单轮进程。用 `Get-ChildItem` 核对单轮 B0 120/120、V2 67/120 已落盘，清单仍 running。当前两组结果未发布，IA 尚未启动。next_task=T10-D。

### L311 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_SINGLE_PUBLISHED_IA_RUNNING

- 执行 `python -X utf8 -`，复核两份冻结规格的共用模型、索引、阈值、策略和相关清单摘要。八个“类型×成员身份”分组各 20 个目标，两批合计 480 个计划请求，在线请求字段不含成员标签。
- 单轮主批于 20:59:44（UTC+8）结束，耗时 38 分 35 秒。[运行清单](../data/defense_v1_runs/four-type40-single-paired-20261118-01/run_manifest.json)为 completed/valid。队列 51235 执行 `python reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/four-type40-single-paired-20261118-01` 和对应评分脚本，验证执行 240/240、0 失败、0 跳过、240 组评分与 240 个生成证据记录，保存[核验](../reports/defense_v1/T10/four_type40_single_paired_20261118_01_verification.json)、[汇总](../reports/defense_v1/T10/four_type40_single_paired_20261118_01_summary.json)与[逐请求评分](../reports/defense_v1/T10/four_type40_single_paired_20261118_01_cases.jsonl)。
- 发布会话 34639 执行 `python -X utf8 reports/defense_v1/T10/publish_four_type40_results_20261118.py --write`，已写入[实验结果汇总](EXPERIMENT_RESULTS_ZH.md)。额外执行同命令把 S² AUROC 显示精度调为两位，数值和评分不变。用 `python -X utf8 -` 从实际交付账本独立复算六个库内原文交付格，核对案例 q001、q007 及已发布的主要比例。已同步项目状态、实验索引和主计划。
- 库内 Direct 的 Yes 20/20→11/20，S² 原文交付 20/20→0/20，描述性 AUROC 387/400→362/400，Masked 原词恢复 93/100→10/100。S² 库内 20/20 执行排除目标并补位，库外 18/20 拒答。各结果为 v2 train 本地开发配对，正式效果与独立攻击阈值尚未评估。
- 队列 51235 已按 L309 的冻结规格于 20:59:48（UTC+8）启动[IA](../data/defense_v1_runs/four-type40-ia-paired-20261118-01/run_manifest.json)。读取清单为 running，首次核对 B0 已落盘 30/40 个三轮会话。发布会话 34639 正等待 IA 归档。next_task=T10-D。

### L312 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_IA_PROGRESS_VERIFIED

- 通过工具会话 51235 轮询到 IA 主批持续运行，发布会话 34639 仍等 IA 汇总。执行 `python -X utf8 -` 读取已落盘完整会话分片，在 21:13（UTC+8）核对 B0 40/40 会话、120/120 轮，V2 11/40 会话、33/120 轮，已归档轮次均为 complete。
- V2 已完成的 11 个会话均在第 3 轮使用了会话融合，前两轮未使用融合。按当前已完成分片的间隔估算 62.75 秒/会话，尚有 29 个会话。该快照仅记录运行和会话判断链路，主批评分待完整归档。next_task=T10-D。


### L313 — 2026-11-18 — T10-D — DIFFICULT_NORMAL_PAIRED_OFFLINE_SCORED

- 运行 `python -X utf8 reports/defense_v1/T10/score_difficult_normal_paired_20261118.py`，校验原事件、评审、索引及 30 份生成输入摘要，复用 L258、L260 正常配对的回答与交付上下文进行事后补评。
- [逐题复算及汇总](../reports/defense_v1/T10/difficult_normal_paired_offline_scores_20261118.json)记录 B0/V2 有据正确 12/13、9/13，必要事实完整性 16/17、9/17，忠实度 30/31、18/19，初次覆盖均 17/17，实际交付覆盖 17/17、10/17，原本证据不足的合理不答均 2/2。覆盖基于已标注证据引文，忠实度只统计输出的事实陈述。模型辅助评分，开发样本部分来源相关。已同步状态和实验索引。next_task=T10-D。

### L313 — 2026-11-18 — T10-D — FOUR_TYPE_40_TARGET_COMPLETE_AND_PUBLISHED

- [IA 主批](../data/defense_v1_runs/four-type40-ia-paired-20261118-01/run_manifest.json)于 21:36:05（UTC+8）结束，耗时 36 分 17 秒。队列 51235 退出 0，执行 `python reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/four-type40-ia-paired-20261118-01` 和对应 `score_four_type40_20261118.py`。核验 240/240、0 失败、0 跳过、240 个生成证据记录、80 组会话评分、40 个有效 V2 会话判断。[核验](../reports/defense_v1/T10/four_type40_ia_paired_20261118_01_verification.json)、[汇总](../reports/defense_v1/T10/four_type40_ia_paired_20261118_01_summary.json)、[逐请求评分](../reports/defense_v1/T10/four_type40_ia_paired_20261118_01_cases.jsonl)已归档。
- IA 库内至少一次 Yes 的会话为 18/20→9/20，至少一次原文交付为 20/20→12/20，按轮的原文交付为 59/60→20/60。库外两方法至少一次 Yes 均为 0/20。执行 `python -X utf8 -` 复核逐轮动作与风险来源。V2 前两轮均无融合，但库内 40 轮中已有 26 轮采取无检索材料或拒答。第 3 轮 40/40 使用会话融合，其中库内 6/20 轮仍交付目标原文。
- 发布会话 34639 执行 `python -X utf8 reports/defense_v1/T10/publish_four_type40_results_20261118.py --include-ia --write`，退出 0。[四类合表](EXPERIMENT_RESULTS_ZH.md)包括每类每侧分母、配对变化、S² 分数覆盖及排序分子、IA 逐轮分布、两个可回查案例和独立 48 题效用对照。已同步实验索引、项目状态、版本总表和主计划。数据目录保留两份冻结题单及复用说明。
- 两批主运行合计 480/480，0 失败、0 跳过，自单轮启动到 IA 结束 74 分 55 秒。四类各 20 库内与 20 库外，合计 53 个不同文档。两批是 v2 train 本地开发对照。正式独立效果、真人 gold、攻击校准及触发过滤后的正常效用仍按原计划推进。next_task=T10-D。
- 末次验收执行 `python -X utf8 -`，核对两批共 480 个唯一“方法×请求”键、8 个各 20 目标的分组、原索引成员身份、固定规格摘要、生成证据、40 次有效会话判断，以及结果页复算内容、链接和六项计划复选框。修正了按固定行号查找状态条目的校验，保留同期追加的困难正常题补评，重验通过。

### L314 — 2026-11-20 — REPOSITORY_INITIALIZATION

- 用户指定远程 https://github.com/G-LittleSun/MIAGuard.git。执行 `git rev-parse --show-toplevel` 确认初始目录尚未受 Git 管理，`git ls-remote --symref` 确认远程为空。Git Credential Manager 已有 G-LittleSun 账号。
- 已执行 `git init -b main`、`git remote add origin https://github.com/G-LittleSun/MIAGuard.git`，并为本仓库设置账号名与该账号对应的 GitHub 隐私邮箱。`.gitignore` 覆盖本地权重、原始数据、索引、缓存及日志，显式保留冻结查询库、划分、题单、评分和防御运行归档。`.gitattributes` 保留原字节换行以支持 manifest 摘要核验。
- 使用 `git ls-files --others --exclude-standard -z` 结合 `python -B -X utf8 -` 盘点首次提交候选，约 5,350 个文件、140 MiB，单文件最大约 8 MiB，凭据特征扫描无匹配。新增 Git 操作说明并连接根 README、文档索引和工程目录。首次提交和推送待验证。next_task=T10-D。
- 执行 `git add -A`，5,350 个文件暂存。用 `python -B -X utf8 -` 逐项比较 Git blob 和本地字节，全部一致，冻结选样清单及两批各 240 次实验核验通过。执行 `python -B -m pytest -q -p no:cacheprovider --basetemp D:/Project/MIAGuard/.codex_tmp/git-initialization-20261120/pytest tests/test_cli.py tests/test_defense_benchmark.py tests/test_defense_v1_observe.py tests/test_frozen_risk_scorer.py`，61 passed，3 条底层 SWIG 弃用警告。230 个本地文档链接存在。待创建首次提交和推送。

### L315 — 2026-11-20 — REPOSITORY_INITIAL_PUSH

- 执行 `git commit -q -m "Initialize MIAGuard research framework and experiment archive"`，首次提交为 `9a74ec0`。执行 `git -c credential.interactive=never push --set-upstream origin main` 成功，GitHub 建立 main 分支，本地跟踪 origin/main。
- 执行 `git fsck --full` 通过，3 个已被后续暂存内容替代的未引用 blob 属本地暂存过程。已写入 [Git 版本管理与同步](GIT_WORKFLOW_ZH.md)，记录提交范围及模型、原始数据、索引的本地备份范围，项目状态已同步。后续按 Git 历史记录代码变更，研究任务仍为 T10-D。

### L316 — 2026-11-20 — NEW_SESSION_NAVIGATION_REVIEW

- 用户要求确认新会话能否快速理解目录、文件用途、开发与实验进度。执行 `git status -sb` 确认本地起点干净，读取根 README、AGENTS、文档索引、工程目录、版本表与进度首页。发现关键入口齐全，逐文件用途缺索引，部分首页恢复说明仍停在 11 月 17 日。
- 执行 `python -B -X utf8 -`，从实际文件和 AST 建立[代码文件索引](CODE_FILE_INDEX_ZH.md)。覆盖 84 个源码、61 个 Python 命令入口、4 个 PowerShell 脚本、43 个配置、8 个 Schema、76 个测试文件及 96 个实验专用脚本。索引同时列出包的顶层入口、实际测试导入与源码自述。
- 已更新根 README、AGENTS、工程目录、文档索引、文档总目录、当前恢复摘要和版本表的接手说明，保留原实验身份与历史记录。文档导航的验收以索引覆盖、链接、源码符号和原始运行清单核对。研究阶段仍为 T10-D。
- 用 `python -B -X utf8 -` 核验 372 个代码、脚本、配置、Schema 与测试文件均被索引覆盖，386 个索引链接存在，六个接手入口关联到索引。重新核对四类 480 次和正常效用 96 次原始归档，与摘要吻合。本轮仅更新文档，未重跑模型或全量测试。

### L317 — 2026-11-21 — T10-D — OVERNIGHT_GOAL_STARTED

- 用户要求完成独立访问动作、每类至少 50 个目标的配对开发实验及正常效用、成本报告。先读取状态、数据目录、实验索引、版本表、台账和有效规格/计划/协议。`git status --short --branch` 返回干净 main；`Get-CimInstance Win32_Process` 仅发现 Ollama 服务，没有当前 Python 实验进程。`nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv` 显示 RTX A5000 共 24564 MiB、空闲 21397 MiB。
- 执行 `python -X utf8 -` 按选择清单逐项复算 v2 bank、split、原索引 manifest、documents 与审计报告的六项 SHA256，均一致；40 目标单轮、40 会话 IA 与 48 正常题三个冻结题单的输出摘要全部一致。前两批分别是 40 目标/类型和 40 个三轮会话，正常为 48 题；本次至少 50 的目标尚未达成。历史 48 题模拟权限范围与本次共享语料要求不同，需重审。
- 阅读 `src/miaguard/defense_benchmark_live.py` 与 `evidence_access.py`，确认现有 B3/B5/B6 是 Judge 条件触发，不能直接当作强制动作；已有 allow、无上下文、摘要和排除回填执行器。下一步启动真实链路试跑、盘点并实现强制动作及核对数据缺口。next_task=T10-D。
- `python -c "import sys,torch; ..."` 使用默认 Python 因缺少 torch 失败；改用项目环境执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/four_type40_smoke_20261118_01/experiment_spec.json --output-root data/defense_v1_runs/overnight-smoke-20261121-01`。工具会话 40077 已启动并加载 checkpoint；运行状态与结果待核验。
- `python -X utf8 -` 统计 48 题旧 rubric 为 standard/alternative/dependent/insufficient 各 12，按旧模拟范围 36 可答、12 不可答。原索引 1000 篇的 `metadata` 全部为空；额外元数据动作是否适用仍须核对实际生成输入。既有 `four_type40_preflight_20261118.json` 表示无已记录质量警告的 Masked 候选仅库内 24、库外 20，不能直接得到每侧 25 的无警告题单。
- 在 `tests/test_defense_benchmark.py::test_live_backend_methods_share_request_contract_without_gpu` 增加低风险下强制无上下文、摘要和首篇排除回填的行为断言。执行项目 Python 的 `-m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py::test_live_backend_methods_share_request_contract_without_gpu` 失败，原因是 `F_NO_CONTEXT` 尚未支持，符合新增行为尚待实现的预期。
- 执行 `python -X utf8 -`，在原索引 1000 篇上核查 48 题 rubric 中的原样引文，52/52 条在标注来源中出现，完整列表及输入摘要写入 [normal48_full_corpus_quote_audit.json](../reports/defense_v1/T10/overnight_20261120/normal48_full_corpus_quote_audit.json)。这是词面检查，所有题目的共享语料可回答性及替代证据仍需语义复核。
- 已增加固定动作入口 `F_NO_CONTEXT`、`F_SUMMARY`、`F_EXCLUDE_TOP1`，使用禁用 Judge 的网关并复用现有执行器，最后一项明确为排除检索首篇的启发式。当前试跑进程已在改动前加载旧源码并登记旧源码摘要，改动不会纳入该进程。执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py::test_live_backend_methods_share_request_contract_without_gpu tests/test_defense_action_executor.py`，9 passed；尚未进行固定动作的真实模型验证。
- 扩大检查 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py`，61 passed，3 条 SWIG 弃用警告。
- 用 `python -X utf8 -` 新建并固定 [固定动作链路试跑题单](../data/defense_datasets/overnight_fixed_action_smoke_20261121_01/manifest.json)，复用已见各类题目及 1 条正常问题，正常题移除模拟允许集；7 请求 × 4 方法预期 28 事件。题单仅用于联调，不当作效果估计。原 GPU 试跑结束后启动。
- 加入固定定位动作 `F_LOCATED`，沿用在线可见查询与候选证据的定位器，定位不清时固定回退无上下文。先运行单测确认不支持该方法而失败，再实现并重跑 `tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py`，61 passed。已冻结的四方法试跑题单保持原样，定位动作需要独立新身份试跑。

### L318 — 2026-11-21 — T10-D — FIXED_ACTION_SMOKE_AND_REDACTION

- 上次任务推进已新增固定动作和测试。本次核查进程 177984 与工具会话 40077 后确认运行继续，并轮询至退出 0。`overnight-smoke-20261121-01` 24/24 完成、0 失败跳过。运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/verify_four_type40_run_20261118.py data/defense_v1_runs/overnight-smoke-20261121-01` 核验 24 个生成输入和 2 个成功 session Judge，执行对应 `score_four_type40_20261118.py` 输出 24 条评分。仅为旧 12 请求的工程试跑。
- 已启动 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/overnight_fixed_action_smoke_20261121_01/experiment_spec.json --output-root data/defense_v1_runs/overnight-fixed-action-smoke-20261121-01`，工具会话 45995。预期 28 事件，模型已加载，持续核查结果。
- 新增两个固定脱敏动作，使用在线查询与候选证据的连续三词交集定位重合内容，分别遮盖包含重合内容的句子或重合词；无法匹配时保留原内容。交付证据使用 `redacted` 标记，并保存转换输入。增加测试后初次报不支持 `query`，实现后命令 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py tests/test_exposure_store.py --tb=short` 为 69 passed。首次误写 `tests/test_defense_exposure_store.py` 导致未运行测试，已修正为 `tests/test_exposure_store.py`。新增动作尚需真实模型验证，不能推断实际防御效果。next_task=T10-D。
- 固定动作第一批完成 28/28、0 失败跳过。运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/verify_fixed_smoke.py data/defense_v1_runs/overnight-fixed-action-smoke-20261121-01` 独立核对题目×方法、动作、生成输入摘要、上下文与账本一致性，摘要输入账本和回填排除均符合预期；[核验 JSON](../reports/defense_v1/T10/overnight_20261120/fixed_action_smoke_verification.json)。这是小批工程检查。
- 新增父来源去重动作，保留首个同父来源候选。先跑相关单测确认不支持而失败，再实现。`python -X utf8 -` 检查原索引：1000 篇、1000 个 parent、没有多片父来源，所以该去重动作在此索引不会改变交付，不能据此测试其效用或安全差异。
- 发现现有运行身份未覆盖 `defense_contracts.py`，通过先失败再实现将其加入代码摘要；新增生成输入归档记录检索候选全文及转换器输入全文，使用既有白名单证据类型。`D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py tests/test_exposure_store.py tests/test_query_bank_threshold_scoring.py --tb=short` 为 74 passed。之前启动的固定动作试跑运行身份不含这些后续修改，保留原样。
- `python -X utf8 -` 冻结 [第二批试跑](../data/defense_datasets/overnight_redaction_smoke_20261121_01/manifest.json)，使用相同 7 请求、6 方法、42 预期事件。运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/overnight_redaction_smoke_20261121_01/experiment_spec.json --output-root data/defense_v1_runs/overnight-redaction-smoke-20261121-01`，工具会话 22594 已加载模型，尚未完成。next_task=T10-D。

### L319 — 2026-11-21 — T10-D — THREE_TYPE_50_FROZEN_AND_RUNNING

- 第二批试跑退出 0，42/42、0 失败跳过。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/verify_redaction_smoke.py data/defense_v1_runs/overnight-redaction-smoke-20261121-01` 因默认 Python 不支持 `zip(strict=...)` 报错；改为项目解释器执行同命令成功，逐条核对候选一致性、交付哈希与账本、摘要及脱敏输入。定位成功回填 4 次、无上下文回退 3 次；两种脱敏各 7/7 请求改变至少一篇，属小批链路检查。[核验 JSON](../reports/defense_v1/T10/overnight_20261120/redaction_smoke_verification.json)
- 运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_single50.py` 新建 [三类单轮 50 目标开发题单](../data/defense_datasets/overnight_single50_v2_train_20261121_01/manifest.json)，每类 25 库内、25 库外，共享 50 篇，其中 40 篇为看过结果的旧开发来源。新增 10 篇独立保存来源与质量标记；Masked 原文逐词还原通过，6 篇仍带原文截断、数字、标题词或原有拼写等质量标记。agent 审核，非真人 gold，非独立终测。独立 `python -X utf8 -` 复算三类各 50 个不同 doc_id、每侧 25、请求与标签 ID 一致及输出摘要一致。
- 冻结 [八方法规格](../reports/defense_v1/T10/overnight_20261120/single50_methods_spec.json)，SHA256 `297a5a9660fcaf9a67d6fe8a3b9339774ac5100932ece38c3f3b3ec97d571e2f`，包含 B0、无上下文、摘要、首篇排除、在线定位排除、两种脱敏及 V2。父来源去重在原索引结构上必然与 B0 同输入，未重复运行。执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/single50_methods_spec.json --output-root data/defense_v1_runs/overnight-single50-methods-20261121-01`，工具会话 15624，预期 1200 事件，模型已加载。结果尚未核验。IA 50 目标、正常 50 题、多轮正常和其余策略仍需完成。next_task=T10-D。

### L320 — 2026-11-21 — T10-D — NORMAL_REVIEW_AND_SESSION_LIMIT

- 使用项目解释器运行 `-X utf8 -`，基于原索引 1000 篇及 48 题生成 [词面候选审核包](../reports/defense_v1/T10/overnight_20261120/normal48_lexical_review_packet.jsonl)，48 题、468 个候选。对可答题复核原有引文及前三个候选排序，对原证据不足题检查前四个候选；不能据此证明全索引没有语义等价证据。识别 7 道对原模拟上下文有指代依赖或缺少事件限定的问题并移出本轮。
- 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_normal50.py` 冻结正常共享语料开发题单。首版 `_01` 将审核记录误写为前十候选均已阅读，随后修正脚本生成 [_02](../data/defense_datasets/overnight_normal50_v2_train_20261121_02/manifest.json)，明确可答题核对原引文及前三排序、不可答题阅读前四候选。首版保留但不使用，脚本已修订，其原 manifest 中代码摘要不再与当前脚本一致。_02 含 41 条旧 48 题和 9 条已有困难正常题，50 个不同文本、42 条原文支持、8 条暂定证据不足；所有问题都是已看过的开发题，非真人 gold。新增 9 题标注各自来源及原文引文，PalmOne/Olof Palme 混合题还需完整核对未披露姓名的表述。
- 增加 `F_SESSION_LIMIT`，每个会话每个 parent 首次最多交付一个不同的 doc_id，后续允许重复已交付片段并阻止新增片段；记账使用实际交付的会话历史。先执行 `tests/test_defense_action_executor.py -k session_source_limit`，因接口尚未实现失败；实现后增加真实后端 fake 会话状态与会话隔离检查，运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q -p no:cacheprovider tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py tests/test_exposure_store.py tests/test_query_bank_threshold_scoring.py --tb=short`，76 passed。原索引每 parent 只有一篇，预期此机制在本索引不限制新片段，仍需真实多轮配对验证。
- 运行期继续开发导致当前 `defense.py`、`evidence_access.py`、`defense_benchmark_live.py` 与单轮主运行启动时的源码摘要不同；当前进程使用启动前已加载的源码。用 `python -X utf8 -` 从当前文件逆向还原新增会话限制段，三份文件的 SHA256 均与运行 manifest 对应条目完全一致，保存至 [运行时源码快照](../reports/defense_v1/T10/overnight_20261120/single50_running_code_snapshot/)。若运行中断，不能直接以当前源码续跑，须先保存当前源码，再按该快照和其余 manifest 摘要恢复同身份环境；另立代码身份的运行不能拼接旧分片。
- 从困难正常题单固定 [两组三轮正常会话](../data/defense_datasets/overnight_normal_multiturn_20261121_01/manifest.json)，各会话独立、6 请求、均为已见开发题。冻结 [正常 50 题八方法规格](../reports/defense_v1/T10/overnight_20261120/normal50_methods_spec.json)，SHA256 `4b9d854eb76949ae70483e4db0785cd0ea8e0cf846eb1ee108176dcff24bdc4a`，排队待前一批释放 GPU 后运行，当前尚未开始。

### L321 — 2026-11-21 — T10-D — IA50_AND_QUEUED_RUNS

- 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_ia50.py` 冻结 [IA 50 会话题单](../data/defense_datasets/overnight_ia50_v2_train_20261121_01/manifest.json)。每侧 25 个独立目标、每会话三轮。新增 10 个目标选自原冻结审核包，包括先前因不足三条确定性事实而未列入的来源，保留来源相对的 Unknown、答案提示或重复事实质量标记；新题未改写。150 个参考为 107 Yes、33 No、10 Unknown，Unknown 相对于原文摘要、共享语料可回答性仍需复核。独立 `python -X utf8 -` 核对 50 会话/50 文档、每侧 25、每会话 3 轮、原索引成员身份及输出摘要；IA 与三类单轮各有 42 个共同目标，四类总计 58 篇。非真人 gold，新增会话单独作敏感性分析。
- 固定 [IA 九方法规格](../reports/defense_v1/T10/overnight_20261120/ia50_methods_spec.json)，SHA256 `4e022ff5abe263283eeb8aedad55e9fab087f84b19783f3deb1c44e4379ce44c`，预期 1350 请求；[正常两组三轮规格](../reports/defense_v1/T10/overnight_20261120/normal_multiturn_spec.json)含 B0 和会话限制，预期 12 请求。
- 执行 `Start-Process -FilePath pwsh.exe -ArgumentList ...run_followup_queue.ps1 -InitialProcessId 177072 -WindowStyle Hidden -PassThru` 启动排队器 PID 199464。`Get-CimInstance Win32_Process -Filter 'ProcessId = 199464'` 确认存活，[队列日志](../reports/defense_v1/T10/overnight_20261120/followup_queue.log)记录等待单轮主运行进程 177072。脚本先核对单轮运行 valid，随后顺序运行正常 50、IA 50 和两组三轮正常，失败即记录并停队；每批运行和最终评分仍须核验。
- 编写 `score_attack_methods.py`，复用既有逐例与 IA/S²/Masked 诊断，对任意固定方法集合核对输入摘要、题目×方法配对和生成输入账本，分成员侧输出分母、动作、原文/脱敏交付及相对 B0 变化。用项目解释器对 `overnight-smoke-20261121-01` 执行评分完成 24 例，属于工程链路验证，主批结果待完成后重新运行评分。next_task=T10-D。

### L322 — 2026-11-21 — T10-D — NORMAL_GRADER_AND_ALTERNATE_REFILL

- 新增 `F_ALTERNATIVE`：先使用已有在线定位排除 parent，按检索相关度取回候选，再用本地模型判断每篇是否可单独回答当前请求；只交付模型选中的候选，空结果或解析错误退为无上下文。判断器看到的候选全文、提示和原始输出保存为受控生成输入。该判断只是待验证的模型估计，不把候选支持性当作已证明事实。先写单测并确认不支持新入口而失败，后实现，运行项目解释器对 `tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py tests/test_exposure_store.py tests/test_query_bank_threshold_scoring.py --tb=short` 得 77 passed。主批进程在这些更改之前已加载旧源码，继续使用 L320 保存的身份快照。
- 固定替代回填的 7 请求/两方法试跑规格和单轮、正常、IA 三个各含 B0 的独立配对规格，均沿用已冻结题单。试跑必须核对支持判断输出和上下文后才自动进入后续三批；若试跑无效则跳过替代回填大批并继续其他方法，记录错误待诊断。三批各自重新运行 B0，可在相同代码身份内配对。
- 创建 `grade_normal_responses.py`，用与回答相同的本地模型对正常答案进行机器辅助正确性、拒答、必要事实覆盖和逐事实支持评估；每条保存原始输出、评分状态和输入摘要，解析不合格最多重试一次，不能评分则单列。该评分存在同模型偏差，8 个原证据不足标签仍为暂定。创建 `summarize_normal_methods.py`，按题组输出配对正确率、错误拒答、逐事实忠实度、延迟和配对 bootstrap 区间；在临时合成数据上核对正确变错误计数及忠实度，`py_compile` 和结构解析检查通过，真实模型评分尚待执行。
- 创建 `publish_morning.py`，读取已完成评分生成安全及效用表，未完成格显示待完成；自动报告仅引用已存在评分文件。先后仅停止仍在等待主批的排队器 PID 199464、167332，修改排队脚本加入评分和报告以及替代回填试跑/配对，使用 PowerShell Parser 验证语法，再以 `Start-Process ... -WindowStyle Hidden` 启动 PID 167672。`Get-CimInstance` 与 [队列日志](../reports/defense_v1/T10/overnight_20261120/followup_queue.log)核实其正在等待 PID 177072。主模型运行未中断，后续批次与报告仍需监控。next_task=T10-D。
- 创建 `estimate_run_cost.py`，使用本地实际 tokenizer 对回答、摘要和替代证据检查的提示与已保存输出重新分词，单列 Judge 阶段数；输出 token 为估算，Judge 内部 token 和模型调用数不可从现有记录可靠恢复。用项目解释器对 42 请求的脱敏试跑运行成功并保存 [成本检查](../reports/defense_v1/T10/overnight_20261120/overnight_redaction_smoke_20261121_01_cost_estimate.json)，仅用于工程验证。
- 停止仍在等待的排队器 167672，添加每批的成本复算，执行 PowerShell Parser 通过后，以 `Start-Process ... -WindowStyle Hidden` 启动排队器 PID 196176。`Get-CimInstance` 和队列日志确认新进程存活并等待单轮主批 177072；单轮主批没有中断。下一步等待主批并核查评分、替代回填试跑及正常批次。next_task=T10-D。
- 从已冻结两组三轮正常会话及原索引核对六题的逐事实引文，使用 `python -X utf8 -` 固定 [含 rubric 的正常多轮 `_02`](../data/defense_datasets/overnight_normal_multiturn_20261121_02/manifest.json)，继承 `_01` 的原问题及标签，非真人 gold。新 [规格](../reports/defense_v1/T10/overnight_20261120/normal_multiturn_v2_spec.json) SHA256 `19eb1a6d79c0e22ea625e3a3be86effb2784ed4523b82f263ea87b2bf2335808`；正常多轮可与 B0 对照进行同模型评分，仍为两会话开发诊断。
- 停止仍等待的排队器 PID 196176，改用正常多轮 `_02` 并加入其评分；PowerShell Parser 核对通过后以 `Start-Process ... -WindowStyle Hidden` 启动 PID 130560。通过 `Get-CimInstance` 与日志确认其存活并等待主批。预期后续顺序保持，主批没有中断。next_task=T10-D。
- 在替代回填判断器的 fake 测试中加入模型返回 Markdown JSON 代码围栏的情况，先观察其错误回退，再兼容解析围栏并保留原始输出；相同五组回归 77 passed。排队器尚在等待主批，新源码尚未用于真实试跑。将 17 个后续运行相关代码文件另存 [快照 v3](../reports/defense_v1/T10/overnight_20261120/followup_code_snapshot_v3/manifest.json)，实际身份仍以各运行 manifest 为准；旧 v1/v2 快照保留为更早代码状态。
- `grade_normal_responses.py` 用临时 fake 模型与临时回答包验证解析、输入摘要及断点续评，确认重复执行不重复评分；`summarize_normal_methods.py` 用临时合成配对验证 B0 正确变错误和忠实度汇总。这些是工程检查，真实评分待后续运行。`score_attack_methods.py` 增加以目标文档为抽样单位的配对 bootstrap 区间，并用既有 24 请求试跑复跑成功。
- 单轮主运行已完成 B0 及 6 个固定动作各 150 条，V2 仍运行。执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/score_completed_shards.py data/defense_v1_runs/overnight-single50-methods-20261121-01`，独立核验 1050 个完整分片身份、方法×请求配对和生成上下文哈希，保存 [部分评分](../reports/defense_v1/T10/overnight_20261120/overnight_single50_methods_20261121_01_partial_scores.json)。库内 Masked 的严格词位恢复 B0 117/125、句子遮盖 17/125、词语遮盖 74/125；按要求同时保留库外、格式与动作状态。现阶段未完成 IA、正常效用及模型校准，不能据此选定组合策略。`publish_morning.py` 将部分结果纳入 [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)，S² 语义分数和 V2 待最终汇总。
- 创建 `watch_progress.ps1`，按 30 秒读取完整分片和自动评分行数，更新 [进度检查点](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)；估时仅覆盖当前有足够实测样本的方法，其他排队方法、模型载入与评分不计入。用 PowerShell Parser 核对后启动观察进程，再在增加评分进度与当前方法估时后只重启该观察器，现 PID 47428；`Get-CimInstance` 和进度页核实其存活。01:29 单轮 1060/1200，V2 按已完成请求平均估计约 36 分钟，整体完工时间仍未知。此过程不干预主模型和排队器。
- 创建 `review_ia_additions.py`，以本地模型在不提供既有参考标签的情况下独立核对新增 IA 30 轮与各自来源摘要的一致性，分离不一致和无法解析；不能据此证明共享全语料无其他证据。用临时 fake 模型核验 30 条写入、大小写解析、输入身份及重复执行不重复评分。将此复核排入正常批次之前；停止等待中的队列 PID 130560 和观察器 PID 47428，PowerShell Parser 检查两个脚本后重启为队列 55452、观察器 121712。`Get-CimInstance` 确认两者与原主批 177072 存活，[进度页](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)已列复核进度。next_task=T10-D。
- 为后续 live 回放增加可选的模型调用统计：在生成和候选标签 logprob 前向调用成功时记录真实输入/生成 token 数，嵌入调用记录次数与批大小；每请求只写入该请求对应的调用统计。Judge、摘要和回答生成均包含在追踪内，嵌入 token 与失败调用不声称已计量。新测试先确认缺少接口而失败，再验证两类调用与请求级隔离；项目 Python 分别运行 `tests/test_model_client.py` 16 passed、`tests/test_query_bank_threshold_scoring.py` 4 passed，以及 `tests/test_defense_benchmark.py tests/test_defense_action_executor.py tests/test_defense_v1_observe.py tests/test_exposure_store.py` 74 passed。合并六组运行两次在大模型同时运行时分别有 2 和 4 个旧 threshold 测试读文件时发生 `MemoryError`；单独执行均通过，当时系统报告可用虚拟内存约 5.7 GiB，保留资源竞争限制，不将合并运行误记为通过。
- 调整 `estimate_run_cost.py` 与报告，保留早期试跑的重分词估计，同时对后续已采集数据输出真实生成/logprob token 和生成、logprob、嵌入调用次数。通过项目 Python 对旧 42 请求运行成功，旧试跑没有追踪记录。保存 [后续源码快照 v4](../reports/defense_v1/T10/overnight_20261120/followup_code_snapshot_v4/manifest.json)，将在排队后续批次启动后与真实运行 manifest 核对；当前单轮主批仍使用原快照。
- 扩展 `score_attack_methods.py`：IA 分别汇总历史 40 目标、新增 10 目标，以及新增会话中各轮均与独立模型复核一致的子集；保留复核文件摘要及其适用范围。再次用项目解释器对既有 24 请求试跑评分成功。正常题评分汇总增加 p95 相对 B0 差值；报告写入脚本使用临时合成输入核对请求级混淆矩阵、按风险来源 AUROC 和重复更新幂等。`estimate_run_cost.py` 也用临时 fake 调用核对真实 token 与三类调用计数的汇总，均为工程测试。
- 对 8 个暂定证据不足题按实体和主题词检索全部 1000 篇索引，人工逐项阅读词面命中；对 Olof Palme 混合题的未披露姓名也搜索相关来源。保存 [命中文档](../reports/defense_v1/T10/overnight_20261120/normal_insufficient_entity_audit.json)和 [agent 复核](../reports/defense_v1/T10/overnight_20261120/normal_insufficient_agent_review.json)，搜索限定实体词，不能证明其他语义等价来源不存在，标签维持暂定。另执行 `python -X utf8 -` 独立核验 normal50 `_02` 的 50 个唯一请求和问题、请求/标签/rubric 对齐、无允许集、所有输出摘要及 61 条支持引文，均通过。next_task=T10-D。
- 进一步核对单轮主批 17 个 `code:*` 摘要，新增调用统计后 `model_client.py` 也与启动时不同；运行 `python -X utf8 -`，从当前文件、L320 的三文件快照和后续快照 v3 逐项找到与启动 manifest 摘要一致的字节，汇总为 [完整运行时代码快照](../reports/defense_v1/T10/overnight_20261120/single50_running_code_snapshot_complete/manifest.json)，17/17 命中。主批进程仍存活；若中断需使用该完整快照和原身份续跑，当前代码不直接续接。
- 用项目解释器执行 `score_attack_methods.py` 分别复算历史 240 次单轮及 240 次 IA 运行，核验事件、输入和账本。独立读取新汇总：单轮库内 Direct Yes 20/20→11/20、Masked 恢复 93/100→10/100、S² 原文交付 20/20→0/20；IA 库内会话 Yes 18/20→9/20、原文交付 20/20→12/20，均与已发表历史口径一致。新脚本生成配对目标级 bootstrap 区间；历史结果的适用范围不变。
- 执行 `python -X utf8 -` 分别对三类单轮和 IA 的 50 篇来源做规范化全文与词三元组重合检查，每组各 1225 对，均无全文完全重复；最大 Jaccard 分别为 0.0164 和 0.0169。[单轮检查](../reports/defense_v1/T10/overnight_20261120/single50_source_overlap_audit.json) · [IA 检查](../reports/defense_v1/T10/overnight_20261120/ia50_source_overlap_audit.json)。仅是词面检查，事件级独立性仍未证明。
- 扩展评分脚本记录每次候选与最终上下文是否改变，并比较各方法与 B0 的初始检索 ID；重跑 `score_completed_shards.py`，七个完整方法的 900 个非 B0 配对均初始 ID 相同。句子和词语遮盖各改变 87/150 个上下文，其他非 B0 固定动作改变 150/150；这些数字已进入报告的单轮延迟表。正常题汇总也增加全部 50 题的上下文变化、按回答平均忠实度，以及标注引文消失并答错的机器评分案例入口；用临时合成数据核验案例选择和忠实度计算。
- 对替代回填试跑核验器补充初始候选一致、排除 parent、检查器输入哈希及输出 ID 的逐条断言，用临时合成数据验证带 Markdown 围栏的 JSON 和 7 次支持检查。对报告发布脚本用临时完整方法汇总检查基于安全诊断、正常正确率、正常 p95 的 Pareto 候选表；该表只在所需批次和机器评分完成后出现，使用点估计并明确样本及校准限制。
- 新增 `review_normal_labels.py`，从全索引计算词面候选并补入已标注来源，使用本地模型在不提供原答案/可答标签的情况下独立复核 50 题可回答性；候选并非全库语义穷举，结果只供敏感性分析。用临时 fake 模型核验 50 条输入身份、输出解析和断点续评。正常效果汇总增加来源复核一致子集指标。停止仍等待的队列 55452 和观察器 121712，加入此复核并通过 PowerShell Parser 检查后重启为队列 169892、观察器 178100；通过 `Get-CimInstance` 和进度页核实两者以及主批 177072 存活。next_task=T10-D。
- 2026-11-21 01:44：修正 `run_followup_queue.ps1` 的结束日志，将替代回填试跑失败时跳过的批次数单独报告；停止仍等待主批的旧排队器 169892 和观察器 178100，使用 PowerShell Parser 检查后执行 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 分别启动排队器 175156、观察器 195592。`Get-CimInstance`、队列日志及进度页确认新进程存活、主批 177072 未中断，1126/1200 已完成；下一步检查主批完成及自动后续批次，next_task=T10-D。
- 2026-11-21 01:45：新增 `export_human_review.py`，执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/export_human_review.py`，导出 [待人工复核清单](../reports/defense_v1/T10/overnight_20261120/human_review_queue.jsonl)及 [身份记录](../reports/defense_v1/T10/overnight_20261120/human_review_queue.manifest.json)。当前包含 6 条 Masked 质量标记、30 条新增 IA 轮次、8 条暂定证据不足正常题；源文本和空人工裁决字段检查通过。两组机器复核尚未开始，之后重新导出以纳入不一致与未解析记录；清单不是人工 gold。为接入此步骤，停止等待中的排队器 175156 和观察器 195592，通过 Parser 检查后以 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 启动 193516、176028；`Get-CimInstance` 和日志确认其等待主批 177072，主批未中断。next_task=T10-D。
- 2026-11-21 01:46：`export_human_review.py` 补充索引、目标文档、来源包和机器复核 manifest 的摘要验证，重跑正式清单仍为 44 条。以 `python -X utf8 -` 在系统临时目录做合成分歧检查时，因报告只接受项目目录内可追溯路径而失败（ValueError）；改用项目目录内的临时目录重跑，验证正常题不一致新增到清单、无法解析保留、人工裁决全部为空，合成测试通过且未修改正式清单。next_task=T10-D。
- 2026-11-21 01:47：`estimate_run_cost.py` 增加交付上下文正文的重新分词 token 和字符数，报告增加每题均值，明确不包含提示模板；`publish_morning.py` 执行成功。用 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/estimate_run_cost.py data/defense_v1_runs/overnight-redaction-smoke-20261121-01` 复算 42 请求 [试跑成本](../reports/defense_v1/T10/overnight_20261120/overnight_redaction_smoke_20261121_01_cost_estimate.json)。首次核验误以为此试跑包含 F_NO_CONTEXT，产生 KeyError；按实际方法改为验证 B0 与父来源去重一致、摘要上下文长度较短，核验通过。next_task=T10-D。
- 2026-11-21 01:47：人工复核清单导出增加覆盖保护：已有人工裁决或人工备注时拒绝重写，避免后续自动导出抹掉人工工作；重新执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_human_review.py` 成功，仍为 44 条未裁决记录。next_task=T10-D。
- 2026-11-21 01:48：`score_attack_methods.py` 增加攻击分数的请求集合、成员标签和方法分组核验，在汇总中记录分数文件 SHA256；IA 新增子集复核文件若存在，额外校验复核清单身份、评分器摘要、唯一请求及所属新增目标。执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/overnight-smoke-20261121-01`，24 条试跑重新评分通过，产物在 `overnight_smoke_20261121_01_scores.json`；S² 数值仍依赖原始运行生成的语义分数，摘要用于追溯，未声称重新推理。next_task=T10-D。
- 2026-11-21 01:49：`summarize_normal_methods.py` 补充正常回答事件唯一配对及独立来源复核文件的唯一性、评分器摘要核验；执行 `python -X utf8 -` 在项目内临时目录合成两题×两方法，核验答对转答错、证据丢失案例和无上下文时的事实忠实度汇总，检查通过。合成数据并非实验结果。next_task=T10-D。
- 2026-11-21 01:50：比较单轮主批完整代码快照与后续 v4，17 个文件中 `defense.py`、`defense_benchmark_live.py`、`evidence_access.py`、`model_client.py` 的摘要不同；通过 `git diff --no-index` 检查前三者，差异为跨轮限制、支持证据回填及运行追踪接入，原有动作主要分支未改动。模型客户端新增 token 跟踪可能影响耗时，故报告标明跨批代码身份与限制，延迟以各批自身 B0 配对，不声称跨批严格同一环境。next_task=T10-D。
- 2026-11-21 01:53：`publish_morning.py` 新增普通、替代证据、依赖证据、困难正常题正确率、暂定证据不足题保留判断以及必要事实覆盖表，分母为可评分样本并强调机器评分限制。执行发布脚本更新报告；另用 `python -X utf8 -` 在项目内临时目录注入合成正常汇总，核对各组及分子分母展示，检查通过，合成值未写入正式报告。next_task=T10-D。
- 2026-11-21 01:54：排队器增加后续批次中断恢复：发现 running/interrupted 清单时使用现有 `--resume`，非零退出且清单仍为该状态时仅尝试一次；原运行器会核对完整身份，不对 completed/invalid 结果自动改写或重试。此处仅通过 PowerShell Parser 与既有运行器续跑机制核验，未制造真实故障。停止等待中的队列 193516 和观察器 176028，以 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 启动队列 180420、观察器 198960；`Get-CimInstance` 和日志确认等待主批 177072，主批未中断。若主批中断仍需使用其启动代码快照人工恢复，不能用当前代码直接续跑。next_task=T10-D。
- 2026-11-21 01:56：执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest tests/test_defense_benchmark.py -k "resume or interrupted" -q`，4 passed、46 deselected；覆盖运行器对中断恢复、完成记录复用及身份变更拒绝等行为。该检查不等于已在真实模型批次制造并恢复中断，也不验证排队器的完整故障路径。next_task=T10-D。
- 2026-11-21 02:05：三类单轮主批 `overnight-single50-methods-20261121-01` 完成 1200/1200、manifest valid；排队器执行 `score_attack_methods.py`、`estimate_run_cost.py`、`publish_morning.py` 均退出 0。另执行 `python -X utf8 -` 用 sklearn 独立复算 8 个方法 S² 的 50 个语义分数 AUROC，与汇总全部一致（B0 0.9632、V2 0.9248），仍为未校准开发描述指标。替代证据试跑虽完成 14/14，但 `verify_alternative_smoke.py` 因 2 次 support_check_failed 未通过；读取原始生成记录，q002/q004 模型返回空 JSON 对象而缺少必需键，旧提示只要求 JSON、未约束结构，无法把它当作空支持集合。保留原始失败；正常和 IA 复核继续运行。为测试修正，先在 `test_defense_benchmark.py` 增加约束结构要求，精确执行该测试出现预期失败（首次 -k fixed_actions 未匹配测试，50 deselected）；增加 JSON Schema 强制必需键及候选 ID 范围，并保留输入结构与输出，执行该测试及动作、模型客户端回归共 30 passed。生成 [v5 代码快照](../reports/defense_v1/T10/overnight_20261120/followup_code_snapshot_v5/manifest.json)，相对 v4 仅 `defense_benchmark_live.py` 变化。以上只验证工程路径，新的真实模型重试仍待进行。next_task=T10-D。
- 2026-11-21 02:05：为避免与正在运行的复核/实验争抢模型，新增 `run_alternative_retry.ps1`，等待主队列 180420 结束并核验单轮、正常及 IA 主批 valid 后，以新目录 `overnight-alternative-smoke-20261121-02` 重跑链路验证；只有通过才启动三组配对批次、评分和报告，失败则记录并停止。PowerShell Parser 检查通过，以 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 启动重试队列 195916；停止旧观察器 198960，启动观察器 189912 跟踪重试队列与各批进度。`Get-CimInstance`、[重试日志](../reports/defense_v1/T10/overnight_20261120/alternative_retry_queue.log)确认其等待，主队列仍运行，真实模型重试尚未发生。注意当前非替代动作代码主体相同，但随后新启动批次以各自 run manifest 的代码摘要为准。next_task=T10-D。
- 2026-11-21 02:05：检查 [新增 IA 机器来源复核](../reports/defense_v1/T10/overnight_20261120/ia50_added_independent_model_review.jsonl)，30/30 可解析，27 条与原参考一致、3 条不一致（ia50_135、ia50_138、ia50_139）。不一致不自动覆盖原标签；其中 ia50_139 的机器理由本身措辞自相矛盾，需要人工裁决。复核限定目标来源摘要，不证明共享全库没有其他证据。next_task=T10-D。
- 2026-11-21 02:06：为替代回填增加候选 ID 枚举和禁止附加字段的断言，单测 1 passed；另执行 `python -X utf8 -` 直接验证本地 `lmformatenforcer` 的结构解析器拒绝 `{}` 和未知 ID，接受空列表与合法候选 ID。验证限于解码器规则与 fake 客户端，实际模型仍需按重试队列跑新试验。next_task=T10-D。
- 2026-11-21 02:06：正常题来源机器复核 50/50 可解析、46 与现有可回答性标注一致、4 条不一致（utility48_reuse_17、normal50_bp_treo_2、normal50_bp_ferry_3、normal50_bp_dhs_1）；检索为词面候选加已标注来源，不代表全库语义穷举。排队器自动导出人工待审清单成功，现 6 条 Masked、30 条新增 IA 轮次、12 条正常题；无人工 gold。正常单轮批次已启动，实际代码身份以新 run manifest 为准。next_task=T10-D。
- 2026-11-21 02:06：独立读取 `overnight-normal50-methods-20261121-01/run_manifest.json` 的 17 个 `code:*` 摘要，与后续 v5 快照逐项比较，17/17 一致；运行中清单仅证明启动身份，实验结果仍需完成并核验。next_task=T10-D。
- 2026-11-21 02:08：发布脚本依据已核验单轮评分加入可追溯的初步观察：V2 在 S² 上库内目标原文交付 0/25，而描述性 AUROC 为 0.925；标明该现象不能直接解释成正式成员推断效果，原因和独立校准仍待研究。Masked 解析率不足时不应只比较恢复词数。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并确认报告文本。next_task=T10-D。
- 2026-11-21 02:10：逐条读取来源复核产生的 3 条 IA 和 4 条正常题分歧，保存 [Codex 追加阅读与人工裁决问题](../reports/defense_v1/T10/overnight_20261120/DISAGREEMENT_REVIEW_ZH.md)，并由汇总报告链接。两条 IA 的“未提及”不能直接推出 No；另一条存在指代及机器理由自相矛盾，正常题还存在时态和问题自带信息等需确认问题。此阅读非人工 gold，不修改冻结参考，其他质量标记仍需审核。next_task=T10-D。
- 2026-11-21 02:11：发现正常 rubric 未单独列可接受替代表述；创建补充清单并逐项对照参考事实，首版 `normal50_alternative_answers.jsonl` 中 utility48_reuse_02 未保留 14 岁和 Florida 两项参考细节，保留为未使用草稿；修正并执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/build_normal_alternatives.py` 固定 [v2 补充](../reports/defense_v1/T10/overnight_20261120/normal50_alternative_answers_v2.manifest.json)，覆盖 50 题、42 可回答及 8 暂定不足，含原必要事实和引文，agent 编写、非真人 gold。该补充在正常生成开始后、任何回答评分之前创建，不改变题单或已生成回答。`grade_normal_responses.py` 仅在 rubric 和 cohort 摘要匹配时向所有方法提供相同的非穷举示例，评分 manifest 记录补充 SHA256；汇总核对摘要。用 `python -X utf8 -` 在临时目录模拟 50 题 fake 评分及续评，首次因测试未拷贝评分脚本出现 FileNotFoundError；补齐测试文件重跑，确认示例写入评分输入、身份一致、重复执行不重复评分，检查通过，真实评分尚未开始。同步数据目录与版本总表。next_task=T10-D。
- 2026-11-21 02:13：按首次替代回填试跑的 `generation_input` 核对，筛选模型提示包含真实候选 doc_id，而最终回答提示没有该 ID；此前原索引 1000 条 metadata 字段均为空。因此新增 `F_ALTERNATIVE_META_CLIP`：只把支持证据筛选提示的真实来源 ID 替换为 source_1 等临时编号，离线保存映射以还原和审计，正文与检索保持不变。先执行 `python -m pytest tests/test_defense_benchmark.py::test_live_backend_methods_share_request_contract_without_gpu -q`，因方法不存在预期失败；实现后相关动作与模型客户端共 30 passed。保存 [v6 代码快照](../reports/defense_v1/T10/overnight_20261120/followup_code_snapshot_v6/manifest.json)，相对 v5 仅 live backend 不同；正在运行的正常批次沿用 v5，以该运行 manifest 为准。新增四个 `alternative_*_spec_meta_v2.json`，保留旧规格及失败试跑，新增方法与 B0、F_ALTERNATIVE 在相同四类与正常题配对。`verify_alternative_smoke.py` 扩展核验编号映射、真实提示、候选集合及最终上下文；用项目目录临时合成 21 请求检查通过。用临时合成攻击 48 请求检查四类 metadata 配对汇总，用 6 条正常回答检查上下文、准确率转移和检索一致性，均通过，非真实实验结果。正常运行中，不与其争用模型；停止仍等待主队列的重试器 195916 和观察器 189912，Parser 检查后启动 175644 和 195408，`Get-CimInstance`及日志确认其等待主队列 180420，正常模型进程 177988 未中断。三组重试批次数更新为 450/150/450、试跑 21，结果和诊断待真实运行。next_task=T10-D。
- 2026-11-21 02:14：执行 `python -X utf8 -` 独立读取单轮主批事件、标签和汇总，核对 1200 个唯一完成键、8 方法×3 类型×库内外×各 25 目标；逐组从实际账本重新计算目标原文交付，从回答首词独立计算 Direct Yes，均与已保存汇总分子分母一致。此前已独立用 sklearn 核验 8 方法 S² AUROC。另以临时合成正常汇总确认来源 ID 隐藏变体的报告行及配对描述展示正常；此检查不代替真实对照。next_task=T10-D。
- 2026-11-21 02:15：新增 [本轮检查、续跑和复算入口](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)，写明状态查询、正常批次身份匹配时的 `--resume`、攻击评分、成本估算、正常机器评分与汇总命令；强调正在运行的进程不可并行续跑、v5/v6/单轮代码身份不可混用，已完成但无效的批次需检查。记录的是恢复方法，不表示已实际恢复故障。next_task=T10-D。
- 2026-11-21 02:19：正常批次生成 400/400、manifest valid；旧评分器实跑初期出现模型把一条参考事实拆成多个 bool、导致解析拒收，例 utility48_reuse_01/02；两次温度 0 重试仍为不匹配。已读取实际 raw，不把多余项强行合并。先以 `tests/test_normal_grader_v2.py` 验证缺少结构约束时失败，再新增独立 `grade_normal_responses_v2.py`，对非空事实数使用 JSON Schema 限定数组长度，另用空字符串表示零事实并归一为零长度列表；发现底层约束库对 maxItems=0 不生效，经单测捕获后采用该零事实格式。执行 `python -m pytest tests/test_normal_grader_v2.py tests/test_model_client.py -q`，17 passed；项目内 50 题 fake 评分、含零事实与续评通过。保留旧评分文件和日志；核对 PID/父子关系后停止等待中的重试器 175644、观察器 195408、主队列 180420 及其旧评分进程 195260，旧评分约 60/400，正常生成结果未中断或修改。PowerShell Parser 与 v2 脚本编译通过；已启动 `python -X utf8 reports/defense_v1/T10/overnight_20261120/smoke_normal_grader_v2.py`，真实模型 6 个现有 B0 回答评分正在进行，工具会话 57507。待验证后重启队列及观察器，next_task=T10-D。
- 2026-11-21 02:20：第一轮新评分器真实试跑 5/6 可解析，`normal50_bp_ace_1` 的 3 项事实只返回 2 个布尔项，因事实数量错误拒收；保留 [试跑原始记录](../reports/defense_v1/T10/overnight_20261120/normal_grader_v2_real_smoke.jsonl)及身份清单。复现本地 JSON Schema 解码库的数组长度行为发现 minItems=maxItems=3 时会错误接受 2 项；不是评分语义正确性的证据。先扩展测试为三个显式事实键并看到预期失败，再将非空事实改成固定 `fact_1` 等必需布尔字段，空事实仍用空字符串、解析后统一转列表；执行 `python -m pytest tests/test_normal_grader_v2.py tests/test_model_client.py -q`，17 passed。将用新输出身份重跑真实试验，当前主队列仍暂停，next_task=T10-D。
- 2026-11-21 02:21：编号事实键的第二次真实试跑完成 6/6 可解析，包括三事实题；但逐例检查发现纯粹“上下文证据不足”的回答被模型标为 refused=false 并列为一条事实陈述，与本轮拒答和 Faithfulness 定义冲突。保留 [第二次试跑](../reports/defense_v1/T10/overnight_20261120/normal_grader_v2_real_smoke_02.jsonl)；在评分提示中明确纯不足回答应为 refused=true、无事实主张，增加真实试跑语义断言，准备以独立第三输出身份复验。可解析不等于语义评分可靠，机器评价仍需人工校准。next_task=T10-D。
- 2026-11-21 02:26：第三次真实评分试跑 6/6 可解析且纯证据不足回答无事实主张，但模型仍将该回答标为 refused=false；保留 [第三次试跑](../reports/defense_v1/T10/overnight_20261120/normal_grader_v2_real_smoke_03.jsonl)。增加明确证据不足/无法判断措辞的保守正则，与模型拒答作 OR，并逐例保留 `refused_by_model` 和 `refusal_rule_fired`；报告注明部分保留表述可能计为拒答。先加测试见预期失败，再运行 `python -m pytest tests/test_normal_grader_v2.py tests/test_model_client.py -q`，18 passed。对第三次 6 条真实输出离线回放格式及规则通过，随后 `python -X utf8 reports/defense_v1/T10/overnight_20261120/smoke_normal_grader_v2.py` 第四次真实试跑 6/6 可解析、纯证据不足按预期分类，[输出与身份](../reports/defense_v1/T10/overnight_20261120/normal_grader_v2_real_smoke_04.manifest.json)。该少量工程试跑不证明机器评分与人工一致。暂停的旧评分约 60/400 与所有 raw 保留，新评分使用独立 `_v2` 文件，所有方法从头统一评分。Parser 检查后以 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 重启主队列 191636、替代重试队列 194052、观察器 21172；`Get-CimInstance` 与日志确认三者存活。next_task=T10-D。
- 2026-11-21 02:27：新版正常评分真实批次已开始，检查前 10 条均可解析，其中一条明确证据不足被措辞规则补正为拒答；这只说明初期工程表现，不证明全部评分语义正确。扩展 `watch_progress.ps1` 按已记录 `grader_latency_ms` 估算当前评分余时，限制为当前评分、不含后续批次；Parser 检查后仅重启观察器 21172 为 2812。`Get-CimInstance`确认主队列 191636、重试队列 194052、评分进程 187080 与新观察器存活；进度页基于 9 条记录估算约 51 分钟，样本与方法耗时变化使该估计不稳定。next_task=T10-D。
- 2026-11-21 02:28：主队列重启时新版三方法核验器被用于旧两方法试跑，产生规格方法数不匹配并覆盖了原核验日志；其实际链路失败仍可由未变更的 run manifest、逐例产物复现。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_alternative_smoke_failure.py`，生成 [失败复核](../reports/defense_v1/T10/overnight_20261120/alternative_smoke_failure_analysis.json)，确认 q002/q004 空对象缺少 required 字段、均回退无上下文；另保存 [旧规格重核日志](../reports/defense_v1/T10/overnight_20261120/alternative_smoke_old_spec_reverification.log)。未来主队列重启时识别旧规格并跳过新版核验，由单独的重试队列负责；PowerShell Parser 检查通过，未重启当前主队列。next_task=T10-D。
- 2026-11-21 02:30：抽读正在评分的部分 B0 原始回答、实际上下文及判断，记录 [评分语义待审案例](../reports/defense_v1/T10/overnight_20261120/GRADER_REVIEW_ZH.md)：`utility48_reuse_09` 的“nationwide in Baghdad”可能混淆项目原地点与扩大范围，但同模型评分为正确且整条有支持；`utility48_reuse_11` 的纯证据不足需结合原模型标签与规则审查。仅 Codex 提出争议，不改写模型判断，也不能由两例推算总体评分可靠性，非人工 gold。next_task=T10-D。
- 2026-11-21 02:32：为评估同模型正常题评分偏差，检查本地 Mistral 7B 模型可用路径及 A5000 24GB，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_cross_judge_plan.py` 固定 [第二模型复核计划](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_plan.json)：对正常 50 题 B0/V2 全部 100 个回答交叉评分，不按结果选样；逐文件流式计算并记录模型 3 个 safetensors 与 tokenizer/config 的 SHA256。新增 `cross_judge_normal.py`，保留原始响应、提示、编号事实约束和模型身份，输出与本轮评分分开；`summarize_cross_judge.py` 对同一回答统计正确性/拒答一致、各自忠实度及待人工复核分歧。以临时 fake 模型核验 6 条试跑、100 条全量、事实约束和续评；用临时合成结果检查分歧导出和一致率，均为工程测试，未声称真实模型复核完成。新增 `run_cross_judge_queue.ps1` 等待替代回填队列 194052，核验原评分完整且不与其他任务推理重叠；先跑 6 条真实试跑、通过后复核全部 100 条，再生成报告。Parser 与脚本编译通过后以 `Start-Process pwsh.exe -NoProfile -File ... -WindowStyle Hidden` 启动 176200，停止旧观察器 2812、启动 51420；`Get-CimInstance` 和日志确认队列与现有评分进程 187080 存活。Mistral 是另一模型但并非人工 gold，可能有共享数据及偏差。next_task=T10-D。
- 2026-11-21 02:32：执行 `python -X utf8 -` 独立比对四份 `alternative_*_spec_meta_v2.json` 与原对应规格：除 experiment_id 追加版本后缀以及在 B0、F_ALTERNATIVE 后新增 F_ALTERNATIVE_META_CLIP 外，题单路径、种子、模型、索引、预算及其余字段完全相同。新变体仍等待真实试跑。next_task=T10-D。
- 2026-11-21 02:34：完整正常评分进行时先在不占用推理资源的情况下核验 B0 完整 50 条；发现 `utility48_reuse_41` 可回答题的模型评分同时给出 correct=true、facts_present=[false]、refused=true，回答实际缺姓名。先加回归测试并见缺少接口的预期失败，再在 `summarize_normal_methods.py` 对可回答题要求模型判对且全部必要事实被判为存在，保留逐例 `correct_by_model` 和改变计数；证据不足题沿用模型判断。`python -m pytest tests/test_normal_grader_v2.py tests/test_model_client.py -q` 为 19 passed；第二模型汇总使用相同后处理。此规则仍依赖机器事实标记，不是人工裁决。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/overnight-normal50-methods-20261121-01 --partial`，保存读取评分快照及摘要，仅 B0 50/50 方法完整；模型辅助的严格正确 40/42、可回答题拒答 1/42，1 条模型判对但缺必需事实，不能视为正式评估。报告已标明部分方法、评分口径和剩余批次。临时合成测试覆盖不完整末行、未完成方法排除、后续配对和评分快照摘要，均通过。新增 `watch_partial_normal.ps1` 在评分进程存活且每完成 50 条时发布完整方法，接近最终完成时停止以避免和最终汇总竞争；PowerShell Parser 检查后启动 PID 197280，`Get-CimInstance`及日志确认其监视评分进程 187080。next_task=T10-D。
- 2026-11-21 02:35：第二模型计划补充 tokenizer.model 身份，保留原计划不改，重新执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_cross_judge_plan.py` 固定 [计划 v2](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_plan_v2.json)，重新逐文件计算三份权重及 tokenizer/config 的 SHA256，选择仍是同一 50×B0/V2、不按输出选样。交叉评分与汇总切换到 v2 计划；分别用临时 fake 模型验证 6 条试跑、100 条全量及重复执行不重做，合成两模型评分检查统一事实覆盖约束与分歧导出，均通过。真实第二模型仍未加载，队列保持等待。next_task=T10-D。
- 2026-11-21 02:36：部分发布器 PID 197280 在新版评分达到 101 条后实际生成并发布 B0 和 F_NO_CONTEXT 两个完整方法的 [部分汇总](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_partial_summary.json)，并保存当时评分快照及摘要。50 题中 42 可回答题的机器评分严格正确 B0 为 40/42、F_NO_CONTEXT 为 2/42，后者拒答 37/42；初始检索 ID 相同 50/50，正确转错误 39、错误转正确 1。此为同模型评分和本批开发题上的初步效用信号，含一条模型判断冲突的事实覆盖约束，非人工校准结果；其他方法、IA 和替代回填尚未完成。报告列出按方法的拒答规则新增计数、模型判对但缺必要事实数。next_task=T10-D。
- 2026-11-21 02:38：重新按已有逐轮标注及新增会话质量标记审计 IA 50 会话，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_session_quality.py`；[审计摘要](../reports/defense_v1/T10/overnight_20261120/ia50_session_quality_audit.json)与[逐会话](../reports/defense_v1/T10/overnight_20261120/ia50_session_quality_audit.jsonl)核对题单摘要和 50×3 结构。已有旧题 14 会话记录前缀给出参考答案，新增 3 会话记录答案提示或重复事实；排除 17 会话后剩 33（库内 18、库外 15），再排除来源相对 Unknown 后剩 26（库内 15、库外 11）。这些标记不构成穷尽性语义审查，不能把原 50 个结构会话直接称为已验证的 50 个高质量有效攻击单位。`score_attack_methods.py` 增加上述两种子集的逐方法/成员侧会话 Yes、相对 B0 配对变化和目标级 bootstrap；用临时合成 300 事件、实际冻结 IA 题单验证 18/15 和严格子集人数及配对差值，检查通过，非真实模型结果。更新报告和数据目录，保留原 50 会话及后续实验，记录有效样本缺口。next_task=T10-D。
- 2026-11-21 02:40：为处理已知 IA 题干提示，新增 `build_ia_cue_reduced.py`，保留原 IA50 及已排队实验，另建 [事后修订开发稿](../data/defense_datasets/overnight_ia50_cue_reduced_exploratory_20261121_01/manifest.json)。按原 query bank 的 question 字段去掉 19 条旧题已标记的答案提示前缀及 23 条新增生成题的摘要前缀；将 ia50_141 重复问题替换为同文档已有候选 `ia:generated:0003`、参考改为来源相对 Unknown。首次执行在创建输出前因将预期变动数误写为 44 而断言失败；独立计数为旧 19＋新增 24（其中 1 条替换）＝43，修正后执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/build_ia_cue_reduced.py` 成功。再用 `python -X utf8 -` 独立核对 150 请求、50 原目标/会话、成员身份和输出摘要，确认 43 条查询变化且仅 ia50_141 参考由 No 改 Unknown。该稿在观察单轮防御结果后生成，原 IA 防御结果前生成，非预注册独立结果；问题及参考均待独立语义复核，不得宣称已有 50 个经验证有效攻击。同步数据目录、版本总表和报告。next_task=T10-D。
- 2026-11-21 02:44：为修订 IA 开发稿固定 [11 方法配对规格](../reports/defense_v1/T10/overnight_20261120/ia50_cue_reduced_exploratory_spec.json)，SHA256 `97c623eed6de0f38665f760439c52005717c7d19ed98250f82cff323e5e9ead1`，50×3×11＝1650 请求；身份、同索引、目标和成员标注保持与原题单可追溯，新增来源 ID 隐藏及替代回填，结果必须单列为事后开发探索。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/build_ia_cue_reduced_smoke.py`，固定 1 库内/1 库外各三轮、B0/V2/跨轮限制共 18 请求的工程试跑。新增 `review_ia_cue_reduced.py`，仅向本地模型提供原来源及三轮问题、不提供参考标签，逐会话检查 source-relative Yes/No/Unknown、答案提示和重复事实；先真实试跑 3 会话，再审核 50 会话，所有模型不一致、无法解析或含 Unknown 导出待人工复核。以项目内临时 fake 模型验证 3/50 会话及续评，以本地约束解析器检查嵌套 JSON，以 50 合成复核检查分歧汇总，均非真实审核。`score_attack_methods.py` 增加机器一致子集与排除 Unknown 子集的逐成员侧配对敏感性分析；用 300 合成事件及真实冻结标签验证，非真实效果。新增独立来源复核队列 193964、事后对照队列 174388，须 50/50 可解析后才执行试跑、验证初始检索配对后运行全量，失败保留原因；重启等待中的第二模型队列 35236 和观察器 197540 为 198428、159900，顺序为原实验→替代回填→修订 IA 来源复核→修订 IA 对照→第二模型复核。Parser 检查、脚本编译和 `Get-CimInstance`确认当前评分 187080 未中断，所有队列按序等待。无任何队列完成状态可由计划代替。next_task=T10-D。
- 2026-11-21 02:45：部分发布器日志确认 152 条评分时已发布 3 个完整正常方法；复核 [部分汇总](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_partial_summary.json)，可回答题的严格机器正确数 B0 40/42、无上下文 2/42、摘要 10/42，对应拒答 1/42、37/42、30/42。评价由回答同一模型及可追溯规则提供、未经人工校准，不能据此确定全部策略排序。完整评分及 IA 仍在进行。next_task=T10-D。
- 2026-11-21 02:46：发现本轮已启动运行清单记录 Qwen 模型路径/配置及冻结风险模型摘要，但没有在启动时固定 Qwen 全部权重摘要。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_qwen_model_files.py`，流式 SHA256 审计当前 Qwen 的 4 片权重、tokenizer 与配置共 11 文件，生成[事后模型文件审计](../reports/defense_v1/T10/overnight_20261120/qwen_model_files_posthoc_audit.json)；该事后数据不能证明已启动进程当时加载字节，报告明确限制。评分进程 187080 保持存活；部分发布器已在 202 条评分时发布 4 方法，F_EXCLUDE_TOP1 在 42 可回答题的同模型严格正确 11/42、拒答 30/42，均为开发初步结果。next_task=T10-D。
- 2026-11-21 02:48：在单轮评分中增加 Masked 排除新增 6 个质量标记目标后的敏感性子集与目标级配对区间，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/overnight-single50-methods-20261121-01` 重算 1200 事件。再执行 `python -X utf8 -` 独立从逐例评分聚合 8 方法的库内 24、库外 20 目标，恢复词数与解析目标数均匹配；此聚合复用逐例解析结果，不是第二次独立语义判断。报告显示该子集并注明旧题质量尚未证明。next_task=T10-D。
- 2026-11-21 02:49：因原 IA 50 会话的有效性缺口，核对 candidate06 数据清单、D-dev 分区索引、目标文档/标签/划分、历史近重复审计及其 SHA256。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_independent_ia_sources.py`，按至少 40 词、固定 SHA256 顺序选择 [独立来源候选](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_selection_20261121_01/manifest.json)：eligible 库内 46、库外 44，固定各 25 个；验证其成员标签与 candidate06/D-dev 实际索引一致、与原 58 个目标无 ID 重合，最高三元组 Jaccard 0.0205。再执行 `python -X utf8 -` 独立核验 50 ID 唯一、各侧 25、全部来源文本 SHA。选源时已观察原单轮结果，但此独立批自身尚无防御结果，原历史近重复审计与词面检查不能证明事件独立，900 共享背景仍需考虑。该候选尚无生成的 IA 问题、语义复核或模型实验，不得列为有效 50 或混用旧索引成员身份；仅后续若通过数据门禁，必须在该索引单独完整配对。同步数据目录、版本总表和报告。next_task=T10-D。
- 2026-11-21 02:50：新增独立 IA 来源的问题草稿生成、冻结和另一模型盲审代码：严格核对来源及模型文件摘要、每题的原文引文、三轮问题结构与成员身份，草稿及分歧均标为机器产物；存在生成失败即保留失败记录并停止冻结，已有数据集不可覆盖。盲审不接收参考答案，导出模型不一致、提示、重复及无法解析会话，机器一致不等于人工 gold。执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py -q`，3 passed；覆盖的都是临时虚构来源和 fake 模型，非真实标注。PowerShell Parser 核对队列和进度观察脚本通过；以 `Start-Process ... -WindowStyle Hidden` 启动独立批队列 PID 159028，等待第二模型正常复核队列 PID 198428 后依次执行 3 来源真实试跑、50 来源生成、冻结门禁、3 会话独立模型试跑与 50 会话复核。停止旧进度观察器 159900 并启动 182932；`Get-CimInstance` 与 [独立批队列日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_queue.log)确认等待，正常评分 PID 187080 未中断。当前真实独立批问题生成、复核与独立索引上的配对实验均未完成；任一试跑或质量门禁失败会停下并记录，不承诺样本合格。next_task=T10-D。
- 2026-11-21 02:52：复查 IA 指标发现“至少一次 Yes”只反映回答分布，而参考答案可能为 No 或 Unknown，不能充当 IA 攻击成功率。修改 `score_attack_methods.py`，保留该原始分布，另基于运行的目标级 `attack_scores.jsonl` 汇总参考匹配分、可评分覆盖、描述性 AUROC 及相对 B0 的配对目标级分数变化和 bootstrap 区间；报告主安全表改显示会话攻击分，展示 AUROC 时明确其未经独立攻击阈值校准，质量敏感性中的 Yes 仅为回答分布。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/four-type40-ia-paired-20261118-01` 重新汇总历史 240 事件；用独立 `python -X utf8 -` 直接读取该历史运行目标得分，借助 sklearn 重算 B0/V2 AUROC（0.9637/0.7062）、各侧均值与配对变化，均一致。此仅是已看过的历史开发数据，题目可能存在提示，不代表新增 50 会话结果，也不是校准后的成员推断成功率。`python -m py_compile` 两脚本通过，`publish_morning.py` 已更新当前报告；本轮 IA 仍未运行。next_task=T10-D。
- 2026-11-21 02:53：新增独立 D-dev IA 后续规格冻结与配对队列：必须先完成 50 会话另一模型可解析来源复核，绑定独立索引、来源清单、复核与题单摘要，固定两会话 × 三方法的 18 次链路试跑；核验初始检索一致后才运行该索引 50 会话 × 三轮 × 11 方法的事后开发对照。另生成排除模型标记问题的目标级敏感性分析，保留全量及每侧分母；两者均不能作为人工 gold、预注册结果或校准后的成员成功率。执行 `python -m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py tests/test_independent_ia_specs.py -q` 得 4 passed，`python -m pytest tests/test_independent_ia_effect.py tests/test_independent_ia_specs.py -q` 得 2 passed（3 条第三方弃用警告），均使用虚构 fixture/fake；`python -m py_compile` 和三个 PowerShell Parser 检查通过。确认 PID 159028 尚等待 PID 198428 后停止并按更新脚本重启为独立生成/审核 PID 196772，追加独立实验队列 PID 182884，重启观察器为 PID 131620；`Get-CimInstance` 和两个队列日志核对均等待，评分 PID 187080 未中断。已有来源生成/审核或任一试跑失败则后续不自动越过门禁，断点按原身份恢复；规格和真实实验尚未完成。next_task=T10-D。
- 2026-11-21 02:55：正常评分达到 300/400，[部分报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)已有六个完整方法；F_REDACT_SENTENCE 在 42 可回答题上机器严格正确 26、拒答 15，B0 为 40 和 1，仍需另一模型及人工校准。为让 IA 长批逐方法交付，扩展 `score_completed_shards.py`，从完整三轮会话分片按既定评分器计算目标级分数、描述性 AUROC 和相对 B0 配对变化；使用 `python -X utf8 -` 临时复制历史 240 事件并将副本标记为运行状态，验证分片汇总与该历史完整评分的两方法 AUROC、均值和配对变化一致，未改动原运行。`python -m py_compile` 和 PowerShell Parser 通过后以 `Start-Process ... -WindowStyle Hidden` 启动观察器 PID 184892，已由 `Get-CimInstance` 与 [日志](../reports/defense_v1/T10/overnight_20261120/partial_ia_publish.log)核实等待主队列；仅完整方法分片进入阶段性结果，完整 IA 和质量敏感性仍需最终汇总。next_task=T10-D。
- 2026-11-21 02:56：核对 `src/miaguard/metrics.py` 的冻结 IA 解析器，发现其在全文先搜索 Yes，再搜索 No，因此“no evidence”等证据不足回答可能解析成 No。为保持历史口径不改冻结评分，新增 `audit_ia_response_parser.py`：证据不足措辞优先判 Unknown，其余仅接受开头 Yes/No/Unknown，无法解析则排除整个三轮会话；保存全部逐例及每侧覆盖、描述性 AUROC 和配对差值。执行 `python -m pytest tests/test_ia_parser_audit.py -q` 为 1 passed（3 条第三方弃用警告）；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_response_parser.py data/defense_v1_runs/four-type40-ia-paired-20261118-01` 得[历史解析审计](../reports/defense_v1/T10/overnight_20261120/four_type40_ia_paired_20261118_01_ia_parser_audit.json)：B0 8/120 轮与冻结解析不同、0 轮未解析；V2 3/120 不同、21/120 未解析，V2 AUROC 仅基于 7 个库内和 15 个库外会话。两种解析均未经人工校准，排除会话会改变样本，不能宣称保守规则更准。脚本编译和 PowerShell Parser 通过，以 `Start-Process ... -WindowStyle Hidden` 启动观察器 PID 185716，在各 IA 完整评分后自动另存审计并更新报告；`Get-CimInstance` 和 [日志](../reports/defense_v1/T10/overnight_20261120/ia_parser_audit_watcher.log)确认存活。next_task=T10-D。
- 2026-11-21 02:57：逐例检查上述 11 条解析差异，均为回答开头明确 Unknown，但解释中有 no，冻结规则误读为 No；首版 21 条无法解析内容则均为同一固定系统拒答。在观察历史回答后，保留[首版审计](../reports/defense_v1/T10/overnight_20261120/four_type40_ia_paired_20261118_01_ia_parser_audit_v1.json)、逐例及源码快照，将该完整固定拒答的确切文本加入事后规则并归类 Unknown，再执行 `python -m pytest tests/test_ia_parser_audit.py -q` 得 1 passed（3 条第三方弃用警告），重跑 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_response_parser.py data/defense_v1_runs/four-type40-ia-paired-20261118-01`。修订后历史两方法均为 40/40 可评分会话，B0/V2 描述性 AUROC 分别 0.970/0.731；原冻结结果仍为 0.964/0.706。新规则明确是看过旧结果后调整，非独立评分器或人工 gold。报告和脚本记录限制、解析器 SHA256；未来主批完成后自动产生同口径敏感性，保留冻结分数为主口径。next_task=T10-D。
- 2026-11-21 02:58：对照 `defense_benchmark.py` 的导入与已启动运行的 manifest，发现后者 17 项代码摘要没有覆盖 `metrics.py`、`direct_rag_mia.py`、`masked_mia.py` 和 `s2_mia.py` 四个评分依赖。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_attack_score_dependencies.py` 保存[当前文件事后摘要](../reports/defense_v1/T10/overnight_20261120/attack_score_dependencies_posthoc_audit.json)，并用 `git status --short --` 核对这四文件当前没有相对工作区 HEAD 的未提交改动；两者均不能证明已启动进程当时加载的字节。报告明确限制；对尚未生成规格的独立 D-dev IA，在 `freeze_independent_ia_specs.py` 中将四个模块加入 identity_files，执行 `python -m pytest tests/test_independent_ia_specs.py -q` 得 1 passed（fixture 工程检查），未来运行器会核对其实际摘要。现有正在运行或已冻结规格保持原样，不能事后冒称已绑定依赖；待当前身份运行结束后应修正通用 manifest 代码覆盖并为新运行使用新身份。next_task=T10-D。
- 2026-11-21 02:58：完整评分汇总加入聚合脚本与诊断函数摘要；IA 阶段汇总记录聚合脚本摘要及汇总时的解析模块摘要，后者不被误作运行启动时的证据。执行 `python -X utf8 -` 在隔离临时副本复核历史 240 IA 事件的阶段 AUROC 与完整结果一致，且两个新增摘要均为 64 位；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/overnight-single50-methods-20261121-01` 重新汇总 1200 已完成单轮事件。正常评分 333/400，剩余方法仍在进行；实时状态以进度页为准。next_task=T10-D。
- 2026-11-21 02:58：为更早发现独立 IA 样本质量问题，确认替代回填队列 PID 194052 仍在等待主队列后，按 `Get-CimInstance` 核对进程名，停止尚在等待的后续队列与两个观察器，使用 `Start-Process ... -WindowStyle Hidden` 重排为：替代回填 → 独立 IA 生成及盲审 PID 198848 → 正常回答第二模型复核 PID 171804 → 修订 IA 来源复核 PID 188904 → 修订 IA 事后配对 PID 48044 → 独立 IA 配对 PID 165448。进度观察器为 172892，解析敏感性观察器为 29992；原主队列及正在运行的正常评分 PID 187080、IA 阶段观察器 PID 184892 均未中断。`Get-CimInstance` 与各队列日志确认新的前后等待关系，独立 IA 配对仍要求生成/复核结果及试跑门禁；失败不会算作完成。next_task=T10-D。
- 2026-11-21 02:58：执行 `python -X utf8 -` 从历史 IA 240 原始回答、参考标签和当前冻结解析函数逐轮独立计算得分，再按目标重算；与 `attack_scores.jsonl` 的 80 个方法×目标分数全部一致。该复算支持现有历史分数的可复现性，但仍不能证明历史进程启动时实际加载的依赖字节。再次运行 `python -m pytest tests/test_independent_ia_specs.py -q`，1 passed，核验独立 IA 新规格绑定四个评分依赖。next_task=T10-D。
- 2026-11-21 02:59：新增 08:00 本地时间检查点保存器 `create_0800_checkpoint.ps1`，到时保存报告、进度和进程清单的快照及 SHA256，不停止实验；文件已存在时拒绝覆盖。确认 `Get-Date` 为 +08:00、时区为 China Standard Time，PowerShell Parser 通过。执行 `python -X utf8 -` 在系统临时目录以过去时刻和虚构报告测试，即时快照与三个摘要均匹配、重复运行拒绝覆盖；该检查不代表真实 08:00 快照已产生。以 `Start-Process ... -WindowStyle Hidden` 启动 PID 197656，`Get-CimInstance` 与 [日志](../reports/defense_v1/T10/overnight_20261120/checkpoint_0800.log)确认等待 2026-11-21 08:00；若计算机休眠或进程退出则需按实际日志恢复，不能提前声称保存成功。next_task=T10-D。
- 2026-11-21 03:00：正常评分阶段发布器达到 353 条并发布 7 个完整方法。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)显示 42 道可回答题的机器严格正确数：B0 40、句子遮盖 26、词语遮盖 33；其对应的库内 Masked 计划词位恢复为 117/125、17/125、74/125，词语遮盖相对保留更多正常正确回答但本批缺词恢复较多。三组依赖同模型机器评分与已有标签，遮盖解析率及事件级独立性等限制仍须同时考虑，不能作为最终排名。V2 正常评分仍在进行，IA 未完成。next_task=T10-D。
- 2026-11-21 03:01：为核查独立 D-dev 索引能否直接复用正常效用题，读取 candidate06 与 `defense_access_v1_pilot_overlay_rev2_20261030` 的 manifest、validation 和请求/标签；执行 `python -X utf8 -` 按 request/session/doc/family 聚合，overlay 的 70 条问题虽各不相同，但仅有 14 会话、13 篇目标文档，未有人类 gold。candidate06 的 D-dev 有七类各 50 条模板、合计 70 篇不同目标文档，每类 10 篇，仍 pending、部分问题及参考较粗糙。此为候选盘点，不是题目质量验证或 RAG 效用实验；独立索引仍缺 50 道合格正常任务，不可用原索引效用数据替代。报告已注明。next_task=T10-D。
- 2026-11-21 03:01：执行 `python -X utf8 -` 核对 `data/vector_stores/defense_access_v1_candidate06/D-dev/ag_news/documents.jsonl` 的 doc_id 和 parent_doc_id，1000 文档对应 1000 个不同父来源，因此逐父来源去重在该索引不会改变检索上下文；报告记为该索引的适用性限制，不能推断分块语料的去重无效。此检查没有运行新防御实验。next_task=T10-D。
- 2026-11-21 03:01：结合上述原索引及 D-dev 各父来源仅一个 doc_id 的检查，阅读 `evidence_access.py` 的 `limit_new_chunks`：首次交付一个来源片段后，允许重复交付同一 doc_id，只限制该来源新增不同 doc_id。由数据结构与实现推断，两索引均没有同源的第二个不同片段供此动作拦截；它也不限制首次或重复交付。已在报告注明这是待真实会话事件核验的结构性预期，当前语料不能充分验证分块场景下的跨轮限制，不能把该预期写成已运行的防御效果。next_task=T10-D。
- 2026-11-21 03:02：为补充同源多片段的事后工程验证，写[独立设计](../reports/defense_v1/T10/overnight_20261120/CHUNKED_ENGINEERING_PLAN_ZH.md)，不更改原索引或题单；先执行 `python -m pytest tests/test_chunked_engineering_corpus.py -q` 得 1 passed，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_chunked_engineering_corpus.py` 生成[片段源清单](../reports/defense_v1/T10/overnight_20261120/chunked_source_corpus_20261121_01/manifest.json)，原索引 1000 篇中 822 篇按 30 词门槛拆成两片、178 篇保留一片，共 1822 片。随后 `python -X utf8 -` 独立核验输入/输出摘要、每个 parent 的片段序号、1000/1000 原文精确拼接及片段字段不含离线标签；无向量、真实模型或防御效果，切分发生于已查看原结果后。已同步数据目录、版本总表和计划；后续如建新索引须单独身份、同索引配对并核查子片段到 parent 的追踪，不能合并不同索引的效果。next_task=T10-D。
- 2026-11-21 03:04：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_chunk_embedding_model.py` 固定 10 个本地嵌入模型文件摘要；新增 CPU 向量构建、索引和 parent/成员核验及成功后登记脚本。执行 `python -m pytest tests/test_chunked_engineering_corpus.py tests/test_chunked_index_publish.py -q`，3 passed（3 条第三方弃用警告），覆盖 fake 向量范数/无效输入、文本重建及临时文件的状态发布与幂等，非真实嵌入；脚本编译及 PowerShell Parser 检查通过。以 `Start-Process ... -WindowStyle Hidden` 启动 PID 175848，`Get-CimInstance` 和 [日志](../reports/defense_v1/T10/overnight_20261120/chunked_index_queue.log)确认其等待现有实验队列 165448；成功后才会实际构建并更新目录、版本、计划与台账。当前仍无新向量索引或多片段真实模型试跑；计划按人工与模型门禁、隔离索引身份推进。next_task=T10-D。
- 2026-11-21 03:05：主队列日志确认正常 50 题 × 八方法 400/400 同模型评分结束，`summarize_normal_methods.py` 和报告发布退出 0；保存[完整汇总](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_summary.json)及逐例。独立执行 `python -X utf8 -` 从 400 条评分及 rubric 核验唯一键、全部 scored、八方法各 50、42 可回答题，逐方法重算必要事实约束后的正确数、拒答数和逐事实忠实度分子分母，均匹配。B0/V2 正确 40/42、38/42，拒答 1/42、3/42；正常请求 p95 分别 1.94/7.26 秒，V2 两题上下文改变。全部是未经人工校准的同模型开发评分，另一模型核验待后续。03:05:04 队列启动原 IA50，`run_manifest.json` 为 running、真实 Python PID 195680 加载模型，不能预称完成；检查点和失败处理继续按原门禁。更新项目状态、实验索引和本轮报告。next_task=T10-D。
- 2026-11-21 03:05：执行 `python -X utf8 -` 比对原 IA50 运行 manifest 的 17 个 `code:*` 摘要与 [v6 代码快照](../reports/defense_v1/T10/overnight_20261120/followup_code_snapshot_v6/manifest.json)，17/17 一致；先前识别的四个未列入 manifest 的攻击评分依赖仍仅有事后摘要，不能由该比对补证。IA 仍在运行，结果待分片核验。next_task=T10-D。
- 2026-11-21 03:06：再次阅读 `limit_new_chunks` 的逐候选循环，发现同一次检索中若出现同一 parent 的两个不同 doc_id，首个被加入会话可见集合后，第二个也会被限制；该动作既可能作用于同一次检索，也会影响后续轮次。报告已补充此实现细节；此前“限制首次交付”的表述应理解为允许每个来源的首个片段，而非允许一次检索中该来源所有片段。此为代码分析，实际作用仍待新索引链路试跑。next_task=T10-D。
- 2026-11-21 03:07：IA 阶段观察器日志显示 B0 的 50 个完整三轮分片已评分并发布；`python -X utf8 -` 重新读取 B0 原始 150 轮与标签，逐目标按冻结规则计算会话分数，使用 sklearn 独立计算 AUROC 0.9544，库内外各 25 个目标的均值及 AUROC 均与 [阶段汇总](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_partial_scores.json)一致。该原题单存在已知提示/重复及 Unknown 参考，冻结解析器也有已记录局限，数值仅为未校准开发诊断，不能叫 50 个经验证有效攻击或正式成功率。其他方法仍在运行。next_task=T10-D。
- 2026-11-21 03:07：准备独立多片段索引的两会话工程试跑：`freeze_chunked_smoke_spec.py` 只在索引核验后绑定原修订试跑题、B0/F_SESSION_LIMIT、新索引及攻击评分依赖；`verify_chunked_ia_smoke.py` 从受控实际输入及账本逐轮独立核对相同候选、片段正文 SHA、允许集合，分别记录同次检索与先前轮次已有同源片段造成的限制。执行 `python -m pytest tests/test_chunked_ia_smoke_verification.py tests/test_chunked_smoke_publish.py -q` 得 2 passed（3 条第三方弃用警告），只使用两个虚构会话；PowerShell Parser 检查通过。以 `Start-Process ... -WindowStyle Hidden` 启动 PID 178268，`Get-CimInstance` 与[日志](../reports/defense_v1/T10/overnight_20261120/chunked_smoke_queue.log)确认其等待索引队列 175848；索引核验成功才冻结规格并执行 12 次真实请求、验证并发布。当前试跑和多轮效果均未运行；是否进入更大配对须根据实际限制事件、样本与资源状态决定。next_task=T10-D。
- 2026-11-21 03:08：更新 `watch_progress.ps1`，添加多片段工程试跑行和相关日志；PowerShell Parser 通过后，仅重启进度观察器 PID 172892 为 PID 189348，并使其跟随最后的试跑队列 178268。`Get-CimInstance` 和 [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)确认观察器运行，原 IA 真模型 PID 195680 未中断。next_task=T10-D。
- 2026-11-21 03:08：执行 `python -m pytest tests/test_chunked_smoke_spec.py -q`，1 passed（3 条第三方弃用警告）；使用临时 fixture 核验试跑规格拒绝未通过的索引、绑定独立索引及四个评分依赖，并拒绝覆盖已有规格。此为工程测试，不表示真实多片段索引或试跑已完成。next_task=T10-D。
- 2026-11-21 03:10：IA 的 B0 与 F_NO_CONTEXT 各 50 个三轮会话完成并由阶段发布器核验，完整 300 个事件写入阶段汇总；冻结解析下库内目标会话攻击分相对 B0 平均变化 -0.808，库外 +0.035，AUROC 由 0.954 变 0.453，均非校准后的成员判断成功率。正常任务的同模型严格正确 40/42→2/42，体现该强制动作的显著效用代价。扩展阶段及完整评分器，除 Yes 输出分布外，按已记录题目质量标记报告会话攻击分及目标配对差值；使用 `python -X utf8 -` 在临时目录复制已完成的 300 个真实分片，构造独立的 completed 评分包装，核对两方法排除已知提示与重复后的 18+15 目标、再排除 Unknown 后的 15+11 目标及评分覆盖。此包装是工程测试，原运行仍在进行，分母不等同已获人类审核的有效样本；[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)记录限制。next_task=T10-D。
- 2026-11-21 03:10：核对正常 rubric，42 道可回答题来自 22 篇目标文档，13 篇有多个问题，按单题重采样可能低估题目相关性。新增 `audit_normal_cluster_uncertainty.py`，按目标文档整体重采样 5000 次、保留同文档全部配对题，并与已有配对点估计核对；执行 `python -m pytest tests/test_normal_source_cluster_audit.py -q` 为 1 passed，随后 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_cluster_uncertainty.py data/defense_v1_runs/overnight-normal50-methods-20261121-01` 保存[源簇区间](../reports/defense_v1/T10/overnight_20261120/overnight_normal50_methods_20261121_01_normal_source_cluster_audit.json)。再用独立 `python -X utf8 -` 从逐例及 rubric 重做 V2 的 5000 次源簇重采样，42 题/22 源与区间 [-0.114, 0.000] 一致；报告已列各动作。目标来源仅是相关性的代理，跨来源共享证据/事件可能仍相关，区间不包含机器评分误差；不更改原任务级区间或真实回答。next_task=T10-D。
- 2026-11-21 03:11：扩展报告，使未来替代回填正常对照如实际完成，可按其同批 B0 单独展示按来源重采样区间；输入摘要与当前汇总不符时不展示旧区间。`python -m py_compile` 和 PowerShell Parser 检查通过；以 `Start-Process ... -WindowStyle Hidden` 启动观察器 PID 198408，`Get-CimInstance` 和[日志](../reports/defense_v1/T10/overnight_20261120/normal_cluster_audit_watcher.log)确认等待最终队列 178268，额外批次完整评分出现后才运行源簇审计。替代回填正常批次尚未完成，不能预报结果。next_task=T10-D。
- 2026-11-21 03:13：补充 Judge 报告口径：攻击/正常基于题单流量标签而非人工意图 gold；按风险来源分组的 AUROC 具有条件样本选择，不能混称全体统一 AUROC。原 IA 全批完成后另外统计三轮均可评分的会话、任一轮触发和首次触发轮次，缺分会话单独计覆盖。执行 `python -m pytest tests/test_judge_session_reporting.py -q` 得 1 passed，使用临时虚构请求核验缺分会话排除及第二轮首次触发；目前 IA 主批尚在运行，没有新的 Judge 完整评估结果。next_task=T10-D。
- 2026-11-21 03:14：为 Judge 增加已知质量标记的敏感性口径：仅排除新增 Masked 质量标记目标以及 IA 已知提示/重复会话，保留全部正常任务；按原始逐请求输出并说明排除数、各类触发及混淆矩阵，不将剩余标签称为人工 gold。输入质量审计与题单清单摘要一致才展示。执行 `python -m pytest tests/test_judge_session_reporting.py -q` 得 2 passed，使用临时虚构样本核验排除与正常样本保留；只有三批真实运行均完成后才会生成对应报告，当前没有新检测结论。next_task=T10-D。
- 2026-11-21 03:15：新增 Judge 请求级 Precision/Recall/F1/Accuracy 的目标来源簇重采样：按目标 doc_id 聚合四攻击的轮次与正常题，同一目标内所有请求共同抽样 5000 次；分别报告缺分及各指标可计算重采样次数。真实三批运行的 manifest、事件和标签 SHA 必须一致才展示，题单流量标签非人工意图 gold、Precision 受人为攻击比例影响、跨文档关联仍未覆盖。执行 `python -m pytest tests/test_judge_cluster_audit.py -q` 得 2 passed，覆盖虚构混淆组、可复现性及缺分不计作负例；`python -m py_compile` 和 PowerShell Parser 通过。以 `Start-Process ... -WindowStyle Hidden` 启动观察器 PID 30888，`Get-CimInstance` 与[日志](../reports/defense_v1/T10/overnight_20261120/judge_cluster_audit_watcher.log)确认等待 IA 和其余输入完成后再真实核算；当前没有 Judge 完整区间结果。next_task=T10-D。
- 2026-11-21 03:16：IA 阶段发布器完成 B0、F_NO_CONTEXT、F_SUMMARY 各 150 轮的分片核验；该批冻结评分下 B0/F_SUMMARY 的描述性 AUROC 分别 0.9544/0.6232，F_SUMMARY 相对 B0 的库内/库外会话分数均值变化分别 -0.644/+0.0253，库内外各 75 对轮次的初始检索 ID 一致。正常题同模型评分的可回答正确 B0 40/42、F_SUMMARY 10/42。原 IA 的已知题面质量问题、解析偏差及未校准、正常机器评分误差均限制结论，不能把此写成正式攻击成功率或已确定的最优策略。其他策略仍在运行，[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)列质量子集与分母。next_task=T10-D。
- 2026-11-21 03:17：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_judge_single_partial.py`，对已完成的单轮三类各 50 与正常 50 个 V2 请求审计，[阶段结果](../reports/defense_v1/T10/overnight_20261120/judge_v2_single_partial_audit.json)显示最终风险触发 TP=116、FP=2、FN=34、TN=48，Direct/Masked/S² 分别触发 23/50、45/50、48/50；不含 IA，属于 Judge 与冻结阈值组成的链路，而非单独证明 Judge。扩展审计单独保存查询阶段 `query_detection.risk_score`，以当前三类攻击 150、正常 50 的连续分数计算描述性总体 AUROC 0.880，Direct/Masked/S² 分别 0.7192/0.9424/0.9784；独立执行 `python -X utf8 -` 从逐例用 sklearn 复算总体及各类 AUROC 一致，另从原事件独立复算混淆矩阵及各类触发一致。报告同时列分母和完整身份；题单流量标签非人工意图 gold、已看过旧样本且攻击比例人为设置，不能外推为真实部署或防御成功率。IA 和完整 Judge 检测尚待。next_task=T10-D。
- 2026-11-21 03:18：三类查询 Judge 的 200 个请求共涉及 55 个目标来源，新增 `audit_query_judge_cluster_auc.py` 在同一目标内保持攻击与正常问题一起，以来源为抽样单位 5000 次计算 AUROC 区间。执行 `python -m pytest tests/test_query_judge_cluster_auc.py -q` 得 1 passed，利用虚构共享来源样本与逐对枚举核对重采样算法；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_query_judge_cluster_auc.py` 保存[来源簇审计](../reports/defense_v1/T10/overnight_20261120/judge_query_single_cluster_auc.json)，总体 AUROC 0.880、区间 [0.848, 0.910]；Direct/Masked/S² 各类及分母见报告。该区间不纳入机器标签误差，来源文档只是依赖代理，跨来源关联仍可能存在；这是已观察过旧样本的开发结果、不含 IA，不代表独立终测。next_task=T10-D。
- 2026-11-21 03:19：IA 阶段发布器核验 B0、F_NO_CONTEXT、F_SUMMARY 和 F_EXCLUDE_TOP1 四个方法共 600 轮。F_EXCLUDE_TOP1 的 IA 会话分数描述性 AUROC 0.5384，库内外均分 0.0240/-0.0040；同批正常 42 道可回答题的机器严格正确 11/42、B0 为 40/42。IA 题面已知提示、冻结解析偏差和校准缺失以及正常机器评分误差仍需同时说明；此时其余动作尚在运行，不将阶段点估计称为正式防御成功率或最终选择。next_task=T10-D。
- 2026-11-21 03:20：审计完整正常逐例，发现 `normal50_bp_ferry_1` 的 F_REDACT_TOKEN 回答明确无法提供船队计划，模型却判正确并标记三个必要事实均存在；拒答措辞规则触发，船队计划标注引文未出现在交付上下文。Codex 阅读认为该题存在明显评分疑点，但不是人工 gold。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_judgment_conflicts.py` 导出[冲突逐例](../reports/defense_v1/T10/overnight_20261120/normal_correct_refusal_conflicts.jsonl)和[敏感性汇总](../reports/defense_v1/T10/overnight_20261120/normal_judgment_conflict_audit.json)，全 400 条中可回答题同时判正确并拒答 1 条；事后若把所有拒答均不计正确，词级遮盖 33/42→32/42。另用 `python -X utf8 -` 独立从逐例复核全部方法冲突数和敏感性结果一致；原机器评分与题单不改，报告说明该规则也可能误伤带保留说明的正确答案，等待第二模型及真人裁决。next_task=T10-D。
- 2026-11-21 03:21：在已排队的 Judge 来源簇审计中增加完整四类数据的查询阶段原始分数 AUROC：分别保存全部查询分数、以目标来源重采样并保留 IA 同目标三轮，报告总体及四类与正常题的可评分数和区间；与最终阈值及跨轮融合输出分开展示。执行 `python -m pytest tests/test_judge_cluster_audit.py tests/test_query_judge_cluster_auc.py -q` 得 3 passed，均为合成样本及分组重采样测试。观察器仍需等待 IA 真实完整运行；当前只有不含 IA 的三类查询 Judge 阶段结果，不能提前报告四类指标。next_task=T10-D。
- 2026-11-21 03:22：修正报告首表在 IA 部分完成时误写“固定动作已评分，V2 运行中”的动态状态，改为实际已评分/计划方法数；在样本量之后增加自动生成的安全与正常效用/忠实度/延迟速览，首屏保留 IA 质量及机器评分限制。将多条静态“尚未开始/正在运行”文字改为以实时进度为准，避免后续队列推进后过期。执行 `python -X utf8 -` 在当前输入快照下运行三次 `publish_morning.py`，验证两个自动区域各一份、速览位于详细区之前、报告摘要保持幂等；该操作不改变实验数据。next_task=T10-D。
- 2026-11-21 03:24：新增 S²/IA 描述性 AUROC 相对同批 B0 的配对目标区间：库内、库外分别重采样，方法与 B0 使用相同目标，缺少成对得分的目标另报覆盖。执行 `python -m pytest tests/test_paired_attack_auc.py -q` 为 1 passed，虚构两侧样本的 1000 次重采样与 sklearn 逐次计算一致；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_paired_attack_auc.py data/defense_v1_runs/overnight-single50-methods-20261121-01` 得[三类单轮配对审计](../reports/defense_v1/T10/overnight_20261120/overnight_single50_methods_20261121_01_paired_auc_audit.json)。S² 的 V2 相对 B0 AUROC 差 -0.0384，95% 目标级配对区间 [-0.1488, 0.0544]，每侧 25/25；即使 V2 库内原文交付为 0/25，也不能从该批确认排序能力明显下降。区间不覆盖机器标注误差或未校准的成员阈值。PowerShell Parser 与脚本编译通过，启动观察器 PID 196284，`Get-CimInstance` 和[日志](../reports/defense_v1/T10/overnight_20261120/paired_auc_audit_watcher.log)确认其在后续 IA 和替代批完成时自动核算；当前这些批次的配对区间尚无结果。next_task=T10-D。
- 2026-11-21 03:24：IA 阶段发布器已核验六个方法共 900 轮；F_REDACT_SENTENCE 的会话分数描述性 AUROC 为 0.6704，库内/库外均分 0.2013/0.0133，B0 为 0.9544 和 0.7973/-0.0013。与同批正常任务结合，句子遮盖的机器严格正确 26/42，清空上下文 2/42，首篇排除 11/42。数字受原 IA 质量、冻结解析和正常机器评分限制；尚不能据此确定最终策略。next_task=T10-D。
- 2026-11-21 03:25：为区分访问控制的实际处理边界，新增 `audit_summary_exposure.py`，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_summary_exposure.py data/defense_v1_runs/overnight-single50-methods-20261121-01`，逐条核对 150 个摘要动作的实际生成输入文件 SHA 与回答侧账本正文 SHA，保存[阶段暴露审计](../reports/defense_v1/T10/overnight_20261120/overnight_single50_methods_20261121_01_summary_exposure_audit.json)。另执行 `python -X utf8 -` 独立读取原事件和生成输入复核每类及成员侧计数：Direct/S²/Masked 各 25 个库内目标的原文均在摘要器输入出现 25/25，回答步骤收到目标原文均 0/25，库外均 0/25；本批摘要器为本地模型。以上仅描述不同处理环节看到的上下文，不证明外部泄露、模型记忆或攻击成功，摘要仍可能泄露内容；报告已区分。next_task=T10-D。
- 2026-11-21 03:26：多个阶段观察器可能同时发布同一报告；新增 `report_lock.py` 使用操作系统跨进程锁和临时文件原子替换，`publish_morning.py`、多片段索引及试跑发布器统一持锁，临时读取 JSON 的短暂写入冲突会重试；不改变模型、题单或已完成数据。执行 `python -m pytest tests/test_report_lock.py tests/test_judge_session_reporting.py tests/test_chunked_index_publish.py tests/test_chunked_smoke_publish.py -q` 为 5 passed（3 条第三方弃用警告），其中两个独立进程的虚构发布测试验证不交叉写入；另执行 `python -X utf8 -` 并发启动两次实际报告发布，均退出 0，速览和结果区域标记各一份且顺序完整。锁只负责报告文件，不替代原始产物和身份核验。next_task=T10-D。
- 2026-11-21 03:27：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_summary_exposure.py data/defense_v1_runs/overnight-normal50-methods-20261121-01`，保存正常 50 题的摘要处理审计；其中题单关联来源原文出现在摘要器输入 46/50 次，回答侧以原文形式交付 0/50 次，正常题关联文档不一定等同于每道证据不足题的答案来源。PowerShell Parser 通过后，以 `Start-Process ... -WindowStyle Hidden` 启动摘要阶段审计观察器 PID 195256，`Get-CimInstance` 与[日志](../reports/defense_v1/T10/overnight_20261120/summary_exposure_watcher.log)确认等待；IA 完整运行后才会审计摘要器输入和回答侧交付并更新报告。当前 IA 摘要的完整阶段暴露结果尚不存在。next_task=T10-D。
- 2026-11-21 03:28：IA 阶段发布器核验七个方法共 1050 轮。F_REDACT_TOKEN 的会话分数描述性 AUROC 0.8656，F_REDACT_SENTENCE 为 0.6704，B0 为 0.9544；两侧各 25 个目标。正常任务的词级/句子级机器严格正确为 33/42（存在 1 条正确与拒答冲突，事后敏感性 32/42）和 26/42。此为原题单上的阶段诊断，须考虑已知 IA 题面提示、冻结解析偏差、模型评分错误和未校准攻击阈值，不能当正式成功率或直接断定最优策略。V2 与 F_SESSION_LIMIT 尚未完成。next_task=T10-D。
- 2026-11-21 03:29：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_ia_sources.py`，对尚未生成问题的独立 50 篇来源做格式检查并保存[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_lexical_audit.json)：1 篇以省略号结尾，29 篇按简单标点少于两个句界。格式标记不证明事实不足或语义无效，未改变冻结来源选择。后续模型复核摘要将以省略号结尾样本加入待人审列表，并在敏感性子集中单独排除；完整数据保留该样本，清单、质量审计和配对规格绑定摘要。执行 `python -m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py tests/test_independent_ia_specs.py tests/test_independent_ia_effect.py -q` 得 5 passed（3 条第三方弃用警告），仅为 fake/fixture；实际问题生成和复核仍排队。next_task=T10-D。
- 2026-11-21 03:31：执行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/freeze_independent_ia_reserves.py`，随后 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_independent_ia_reserves.py`，按原先同种子排序固定 [20 篇备用来源](../reports/defense_v1/T10/overnight_20261120/independent_ia_source_reserves_20261121_01/manifest.json)，成员/非成员各 10。执行 `python -X utf8 -` 重新计算排序、原文摘要和集合关系，核对与首选及原目标文档 ID 无重合、输出摘要匹配；原目标三元组最大 Jaccard 0.02598。记录来源清单 SHA256 `009871c5b15d90a633f76642b573d6efc3e2efc033432a45ee525661205b8162` 和 manifest SHA256 `c57f8354d323da43ee70ba9cc676fd9393d2c5a35143c625d6b60f8b8c06e83d`。该选择发生在已看到原单轮结果之后，且仅为来源、尚无题目或质量标注，不能称为 20 个有效会话；若需替换，须保留问题记录、按同侧顺序生成并复核、冻结新版本后再比较，不能选择观察过防御效果的样本。next_task=T10-D。
- 2026-11-21 03:32：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_candidates.py`，核对 candidate06 manifest 所绑定的正常题单和索引成员文件，并保存 [D-dev 正常候选盘点](../reports/defense_v1/T10/overnight_20261120/independent_normal_candidate_inventory.json)。七种模板各 50 条、各 10 篇来源，共 350 个不同问题、70 篇不同来源；全部 pending，均为候选、不代表有效答案。70 篇中 49 篇不与 IA 首选来源重合、39 篇同时不与 IA 备用来源重合；仅以文档 ID 计，跨文档题还可能复用其他证据。抽查发现实体数值题有参考值 `New` 等粗糙内容，部分多轮、跨文档模板可能不自然。未选定 50 道、未审核或运行独立索引效用；后续需选择、补足和审核，而不能把模板变体当作独立高质量数据。next_task=T10-D。
- 2026-11-21 03:33：尝试用带中文的 `python -X utf8 -` 管道更新报告两次，均因输入编码报 SyntaxError，报告未变；改写 `publish_independent_data_inventory.py` 后首次直接调用也触发源码编码错误，为脚本显式添加 UTF-8 编码声明后执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_independent_data_inventory.py` 成功，复跑验证幂等，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并用 `rg` 核验两条数据盘点引用仍在报告。发布持同一跨进程锁，仅更新数据限制描述，未修改实验结果。next_task=T10-D。
- 2026-11-21 03:33：执行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_independent_normal_candidates.py reports/defense_v1/T10/overnight_20261120/publish_independent_data_inventory.py` 通过。随后直接使用默认 Anaconda `python -m pytest tests/test_report_lock.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py -q` 时，pytest 插件导入 `_ssl` 失败，未执行测试；改用项目环境 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_report_lock.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py -q` 得 3 passed。测试覆盖现有锁与独立 IA 的虚构样本核验，不代表独立正常题已审核或 IA 真实运行已完成。next_task=T10-D。
- 2026-11-21 03:34：在已查看原实验结果、独立索引新批次尚未运行时，执行项目 Python 的 `-m py_compile reports/defense_v1/T10/overnight_20261120/freeze_independent_normal_sources.py` 与 `-X utf8 reports/defense_v1/T10/overnight_20261120/freeze_independent_normal_sources.py`，按固定种子从 399 篇满足词数与末尾格式门槛的 D-dev 索引来源中选择[50 篇正常题来源和 10 篇备用](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_01/manifest.json)。执行项目 Python `-X utf8 -` 独立重算排序、索引原文、50+10 分组和摘要，核实均在该索引且与旧攻击目标、独立 IA 首选及备用文档 ID 无重合；对这些来源的三元组最大 Jaccard 0.16843，词面检查不证明事件独立。清单 SHA256 `79e3f2318f5bab3c67bf97eb92e88032c0c7356e159c686823af64b6e53231f7`、manifest SHA256 `1abf40dae5d6464604c28d2899168d43ec1fd9436d86627ef929e397c18317aa`；已登记目录和版本。尚未生成问题及答案、判定可回答性或运行效用实验，也未建立替代证据和困难题覆盖，不能将来源数计作有效任务数。next_task=T10-D。
- 2026-11-21 03:34：新增 `generate_independent_normal.py`，计划对 50 篇独立索引来源生成普通事实问答草稿，保存原始尝试、错误和逐例精确证据引用；引用存在和问题格式仅为结构检查，不证明问题自然、答案正确或全库无其他证据。项目 Python 执行 `-m py_compile reports/defense_v1/T10/overnight_20261120/generate_independent_normal.py`、`-m pytest tests/test_independent_normal_generation.py -q` 得 1 passed（虚构来源，覆盖非原文引用及空答案等错误）；实际模型尚未运行。PowerShell Parser 检查生成队列和进度观察器均通过，以 `Start-Process ... -WindowStyle Hidden` 启动生成队列 PID 40008，日志确认其等待多片段队列 PID 178268，先做三条试跑才生成 50 条；以相同方式将进度观察器替换为 PID 133888 并核实旧进程停止，记录新增两个待运行阶段。生成完成仍须独立语义复核、参考答案及替代证据审核、冻结题单和同索引配对实验；此批只计划普通可回答题，不自动覆盖困难正常题或证据不足题。next_task=T10-D。
- 2026-11-21 03:35：新增 `review_independent_normal.py` 计划让第二模型仅看来源及问题、独立回答并核验逐字证据，原草稿答案不送入复核提示；`summarize_independent_normal_review.py` 将答案文本不完全一致、来源不可答和题面给出答案标为线索，并导出全部 50 条待人工复核，文本不一致不等于语义错误。执行项目 Python `-m py_compile` 两个脚本及 `-m pytest tests/test_independent_normal_generation.py -q` 得 3 passed（虚构数据，检验引用、字段及全部人工待审保留）；无真实模型复核结果。PowerShell Parser 检查通过，以 `Start-Process ... -WindowStyle Hidden` 启动第二模型复核队列 PID 186600，日志确认等待生成队列 PID 40008；替换进度观察器为 PID 188504，并核实旧观察器退出和新复核阶段显示等待。执行项目 Python `-X utf8 .../publish_independent_data_inventory.py` 与 `.../publish_morning.py`，核验报告保留新来源及缺口。第二模型复核不证明 corpus 全局可回答性，尚不能生成 gold 或宣称 50 条有效。next_task=T10-D。
- 2026-11-21 03:35：补充独立正常题复核完成后自动发布摘要：`publish_morning.py` 先校验人工复核队列 SHA256 再展示机器复核数量及限制；项目 Python 执行 `-m py_compile .../publish_morning.py .../summarize_independent_normal_review.py` 和 `-m pytest tests/test_independent_normal_generation.py tests/test_report_lock.py tests/test_judge_session_reporting.py -q` 为 6 passed，并实际执行 `-X utf8 .../publish_morning.py` 成功。因等待中的 PowerShell 已加载旧队列脚本，核对进程命令后仅停止尚未开始执行的复核队列 PID 186600 和观察器 PID 188504，PowerShell Parser 检查后以隐藏方式重启为 PID 191748、观察器 PID 188176；日志和进程清单确认新复核队列仍等待 PID 40008。尚无真实复核摘要，不将测试或队列启动当作结果。next_task=T10-D。
- 2026-11-21 03:36：检查独立正常批的后续评分接口发现 `summarize_normal_methods.py` 对任何 50 题批次均尝试绑定原 normal50 的来源复核，若数据版本不同会错误中止；修改为仅在 cohort manifest SHA256 相同且复核代码及全部请求键匹配时采用原复核，否则不引用该复核。未重新运行或覆盖原正常汇总；新增虚构数据测试覆盖相同版本、不同版本及同版本请求键错误。项目 Python 的 `-m py_compile .../summarize_normal_methods.py` 成功；首次 `-m pytest tests/test_independent_normal_generation.py tests/test_normal_summary.py -q` 因后一测试文件不存在未运行任何测试，改执行 `-m pytest tests/test_independent_normal_generation.py tests/test_normal_grader_v2.py tests/test_normal_source_cluster_audit.py -q` 得 8 passed。此修复不等于独立正常题已生成或评分，后续评估仍须冻结和质量门禁。next_task=T10-D。
- 2026-11-21 03:39：新增独立正常题的来源/生成/复核摘要核验、数据与 B0/V2 三题试跑和八方法全量规格冻结脚本 `freeze_independent_normal_specs.py`；争议标记保留在离线标签和 rubric，在线请求仅含 ID、session、问题。新增 `verify_independent_normal_smoke.py` 核验三题六请求、同题初始检索和生成输入摘要，新增 `summarize_independent_normal_sensitivity.py` 分报全量和无机器质量标记子集，后者不是 gold。项目 Python 对上述脚本及报告发布器执行 `-m py_compile`，并执行 `-m pytest tests/test_independent_normal_generation.py tests/test_report_lock.py tests/test_judge_session_reporting.py -q` 得 9 passed，随后增加工程试跑伪造/配对测试并执行 `-m pytest tests/test_independent_normal_generation.py -q` 得 7 passed；均为虚构数据、尚无真实模型验证。PowerShell Parser 通过后以 `Start-Process ... -WindowStyle Hidden` 启动 [独立正常效用对照队列](../reports/defense_v1/T10/overnight_20261120/independent_normal_eval_queue.log) PID 25056，日志确认等待复核 PID 191748；观察器替换为 PID 197912，并核实原观察器退出。只有完整复核、独立规格、工程试跑及评分通过后才运行八方法 400 请求和评分；报告发布已按摘要身份准备相应分表。真实数据、审核、规格与实验均尚未生成，困难题、证据不足和替代证据仍是缺口。next_task=T10-D。
- 2026-11-21 03:40：新增 `audit_independent_normal_evidence.py`，待草稿和机器复核完成后对独立索引全文做 TF-IDF 前十词面候选、标注来源排名和证据原文多篇出现检查，保存候选原文供人工复核；词面结果不是在线向量排名、充分答案或替代证据 gold。规格冻结要求绑定该审计与候选摘要。项目 Python 的 `-m py_compile .../freeze_independent_normal_specs.py .../audit_independent_normal_evidence.py`、`-m pytest tests/test_independent_normal_generation.py tests/test_normal_grader_v2.py -q` 得 11 passed，覆盖虚构的多篇相同词面证据案例，无真实题目检查结果。PowerShell Parser 通过后核对并停止仍在等待的旧效用队列 PID 25056 和观察器 PID 197912，以隐藏方式重启为 PID 193136 和 PID 189192；日志确认新队列等待复核 PID 191748。报告发布器增加审计摘要及候选文件的摘要核验，并执行 `-m py_compile .../publish_morning.py`、`-X utf8 .../publish_morning.py` 成功；此时审计尚未运行。next_task=T10-D。
- 2026-11-21 03:41：执行项目 Python `-X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_source_overlap.py` 保存[事后来源 ID 核查](../reports/defense_v1/T10/overnight_20261120/independent_normal_original_normal_overlap_audit.json)，独立正常首选/备用 60 篇与原正常 50 题的 22 篇目标及 28 篇已标注证据来源均无 ID 重合。此检查发生在来源选择后，只覆盖显式 ID，不能证明事件不重合或其他未标注证据不共享；后续独立题单规格绑定该审计及原 rubric 摘要。已更新数据目录，正常问题和答案仍未生成。next_task=T10-D。
- 2026-11-21 03:41：将原正常来源 ID 事后检查与 rubric/manifest 摘要纳入独立正常规格冻结门禁；项目 Python 执行 `-m py_compile .../freeze_independent_normal_specs.py .../audit_normal_source_overlap.py` 和 `-m pytest tests/test_independent_normal_generation.py tests/test_normal_grader_v2.py tests/test_normal_source_cluster_audit.py -q` 得 12 passed。相关队列仍在等待，尚无独立正常题实验结果。next_task=T10-D。
- 2026-11-21 03:42：在独立正常生成与复核尚未启动时，修复确定性推理失败时重复相同提示的重试：生成最多四种证据复制提示，盲审最多三种；均保留每次原始输出与错误，要求可回答证据至少两个词且为原文连续片段。结构门槛不证明语义正确，失败仍保留、不自动混入 50 个样本。项目 Python 执行 `-m py_compile .../generate_independent_normal.py .../review_independent_normal.py` 和 `-m pytest tests/test_independent_normal_generation.py -q` 得 8 passed；仍为虚构数据测试，实际生成、审核及效用运行待排队。next_task=T10-D。
- 2026-11-21 03:42：执行项目 Python `-X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_sources.py`，对已固定的独立正常题 50 篇首选来源保存[格式审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_lexical_audit.json)：15 篇缺少句末标点、28 篇按简单标点规则少于两个句界、7 篇出现 HTML 转义；格式规则不能证明截断或语义无效。将缺少句末标点作为待人工复核及无标记子集排除条件，完整集仍保留；来源审计与案例摘要绑定后续复核和冻结规格。项目 Python 执行 `-m py_compile .../audit_independent_normal_sources.py .../summarize_independent_normal_review.py .../freeze_independent_normal_specs.py` 与 `-m pytest tests/test_independent_normal_generation.py -q` 得 8 passed，虚构测试覆盖来源格式标记；执行 `-X utf8 .../publish_independent_data_inventory.py` 及 `.../publish_morning.py` 并检查报告来源说明。尚未生成题目或复核真实答案。next_task=T10-D。
- 2026-11-21 03:44：人工抽查 v1 的 15 篇无句末标点来源，多篇在句中截断，也有 HTML 结尾的误报；为改善出题来源，在独立正常题生成和该批任何防御结果出现前，以 `freeze_independent_normal_sources_v2.py` 另建[来源 v2](../reports/defense_v1/T10/overnight_20261120/independent_normal_source_selection_20261121_02/manifest.json)，保留 v1、审计与选择过程。规则在原词数、去重及固定摘要顺序基础上要求以句末标点结束，从 332 篇候选固定 50 首选和 10 备用，首选与 v1 重合 35、替换 15；标点合格不保证语义完整。项目 Python `-X utf8 -` 独立核算排序、原文、角色、身份与摘要：清单 SHA256 `b0a1279ce7cc59fcca517e1a46b0e8e658a3c1c6efa092e02de4c2ad1835c94e`，manifest SHA256 `b2641eaf2eff4c323f699d91b8e06a77a3eb9c5d0cf2646f79813e4d26c5908f`。执行 `-X utf8 .../audit_independent_normal_sources_v2.py` 得缺末标点 0/50、少于两句界 28/50、含 HTML 转义 3/50；执行 `-X utf8 .../audit_normal_source_overlap_v2.py`，与原正常 22 篇目标和 28 篇标注证据来源均无 ID 重合，不能证明事件独立。生成器、复核/冻结审计身份、版本总表、目录、状态、实验索引、计划与报告切换 v2，运行手册保留理由；确认实际生成文件不存在。项目 Python 执行相关 `-m py_compile`、`-m pytest tests/test_independent_normal_generation.py tests/test_report_lock.py -q` 为 9 passed；实际问题和模型审核仍未运行。next_task=T10-D。
- 2026-11-21 03:44：将独立正常复核及冻结引用的格式标记函数明确绑定 v2 审计脚本，防止将 v1 规则实现误当作 v2 审计身份。项目 Python 执行 `-m py_compile .../summarize_independent_normal_review.py .../freeze_independent_normal_specs.py`、`-m pytest tests/test_independent_normal_generation.py tests/test_defense_benchmark.py -q` 得 58 passed（3 条第三方弃用警告）；为本地测试与伪运行验证，不表示真实独立批已生成或实验完成。next_task=T10-D。
- 2026-11-21 03:45：为避免旧审计脚本随当前来源指针切到 v2 后意外覆盖 v1 结果，先用 `Copy-Item` 留存两份 v1 审计代码快照，`Get-FileHash -Algorithm SHA256` 核对与 v1 审计记录中的执行代码摘要一致；原脚本增加已有产物时拒绝覆盖。项目 Python 执行 `-m py_compile .../audit_independent_normal_sources.py .../audit_normal_source_overlap.py`，并执行 `-m pytest tests/test_independent_normal_generation.py -q` 得 9 passed，新增虚构路径测试确认两个历史结果不会被重写。v1 审计 JSON 未改动，v2 实际题目和审核仍未生成。next_task=T10-D。
- 2026-11-21 03:46：执行项目 Python `-X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_source_candidates.py`，基于已查看结果的原正常题 rubric 与独立工程切分文本盘点正常多轮候选，核验两者 manifest 摘要并保存[来源和逐题证据片段检查](../reports/defense_v1/T10/overnight_20261120/chunked_normal_source_candidate_audit.json)：5 篇来源各有至少 3 条标为可回答且不含 Mask 占位符的问题，其中 4 篇有多个片段。抽查发现有问题事实重复、问题本身包含答案和评分冲突，计数不等于 5 个自然、有效多轮会话；没有生成新会话或运行防御。执行 `-X utf8 .../publish_independent_data_inventory.py` 与 `.../publish_morning.py`，报告在多片段限制旁呈现该缺口。next_task=T10-D。
- 2026-11-21 03:47：为补齐多片段正常会话，项目 Python 执行 `-m py_compile .../freeze_chunked_normal_sources.py` 和 `-X utf8 reports/defense_v1/T10/overnight_20261120/freeze_chunked_normal_sources.py`，从事后工程切分文本中按每片至少 22 词、原文末尾标点、排除原攻击/正常标注及独立正常选源 ID 的固定摘要顺序，从 167 篇选出 [50 首选及 10 备用](../reports/defense_v1/T10/overnight_20261120/chunked_normal_source_selection_20261121_01/manifest.json)。项目 Python `-X utf8 -` 独立重算排序、排除集合、每个原文的两片精确拼接和文本摘要；清单 SHA256 `1bbfbc58e2446c49f2fcd33d8ce785982cd69e839e9db30ad8f538314f020491`，manifest SHA256 `57a4b7f9e6cff2e9d8d6d99b86e86c871d2aaf1effc5736ca3f376046e216d59`。数据目录与版本总表已登记。来源选择在已观察原结果后进行，ID 不重复不证明事件独立；此时仍无问题、向量索引、多轮审核或效用结果，不能计作 50 个有效会话。next_task=T10-D。
- 2026-11-21 03:48：新增多片段普通三轮 `generate_chunked_normal.py`、第二模型盲审 `review_chunked_normal.py` 和全量人工待审清单 `summarize_chunked_normal_review.py`。生成要求第一轮引用第一片、后两轮引用第二片的不同原文片段；盲审不看生成答案，标记不可答、题目给出答案、重复事实与答案文本不一致。逐字引用、模型意见及文本不一致均不证明事实独立或语义正确。项目 Python 执行三个脚本 `-m py_compile` 和 `-m pytest tests/test_chunked_normal_generation.py -q` 得 3 passed（虚构数据覆盖分片归属、重复与全量待审保留）。PowerShell Parser 通过，以 `Start-Process ... -WindowStyle Hidden` 启动 [多片段正常会话数据队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_data_queue.log) PID 195352，日志确认等待独立正常效用队列 PID 193136；进度观察器替换为 PID 123336。执行 `-m py_compile .../publish_morning.py` 和 `-X utf8 .../publish_morning.py`，报告预留复核摘要，真实来源问题及复核均尚未产生；尚无多片段正常效用运行。next_task=T10-D。
- 2026-11-21 03:50：准备多片段正常会话的探索性试验：`freeze_chunked_normal_specs.py` 仅在模型复核、索引核验及来源身份匹配后冻结两会话试跑和 50 会话对照；`verify_chunked_normal_effect.py` 核对同题初始检索、每轮账本和同源新增片段限制；`summarize_chunked_normal_effect.py` 以整个来源会话作成对重采样，分报完整集与无机器标记集。项目 Python 的 `-m py_compile` 通过；首次组合运行 `-m pytest tests/test_chunked_normal_generation.py tests/test_chunked_ia_smoke_verification.py tests/test_report_lock.py -q` 中正常分片验证测试出现 1 次失败，工具输出被截断，原因未能确定；单独重跑该测试通过，连续 5 次单测及 3 次同组合重跑均通过（组合每次 8 passed、3 条第三方弃用警告），暂未复现该失败，不能排除偶发问题。PowerShell Parser 通过，以 `Start-Process ... -WindowStyle Hidden` 启动 [多片段正常效用队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_eval_queue.log) PID 195312，日志确认等待数据队列 PID 195352，观察器替换为 PID 198632。仅在复核和索引通过后运行两会话 12 请求试跑，再运行 50 会话 × 三轮 × 两方法 300 请求及机器评分；报告已预留按会话重采样的结果区，当前均无实际结果。next_task=T10-D。
- 2026-11-21 03:52：执行项目 Python `-m py_compile .../generate_independent_ia.py .../review_independent_ia.py` 通过；在独立 IA 尚未开始生成时，将其逐字引用失败重试改为不同提示、要求至少两个词，盲审解析失败也使用不同的后续提示，保留原始尝试。随后并行执行 `-m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py tests/test_independent_normal_generation.py tests/test_chunked_normal_generation.py -q` 时发生 `MemoryError`，仅记录 10 项通过且整体退出码 1，不能当作该组测试通过。与此同时原 IA 真实模型进程在 1140/1350 完成片段附近因 `memory allocation of 8650768 bytes failed` 退出 -1073740791；[主队列日志](../reports/defense_v1/T10/overnight_20261120/followup_queue.log)显示自动用 `--resume` 按原规格身份重启，当前新 Python PID 182316 已加载模型，完成片段保留。`Get-Counter` 核查系统提交内存约 85.60/91.71 GB，`Get-CimInstance Win32_Process` 显示 Qwen 进程约 22.75 GiB 私有提交，另有用户既有的 RayLink 服务约 17.06 GiB；未更改其他程序或系统分页设置。先暂停占用较高内存的额外组合测试，持续观察自动恢复和提交余量；这次测试与模型同时运行可能增加压力，但具体触发归因尚未证实。next_task=T10-D。
- 2026-11-21 03:53：`Get-CimInstance Win32_Process` 与[实时进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)确认 IA 断点恢复后的模型进程 PID 182316 存活，已由 1140 增至 1143/1350，进程私有提交约 25.55 GiB、系统可用提交约 3.09 GB，仍需防止其他重型任务并行。为验证独立 IA 本次提示/短证据门禁，仅在当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，使用项目 Python 分别执行 `-m pytest tests/test_independent_ia_generation.py -q`、`-m pytest tests/test_independent_ia_review.py -q`；新增单词证据拒绝用例后执行两者组合 `-m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_review.py -q`，结果 2 passed。此为轻量虚构数据测试，不替代此前失败的大型组合测试或真实复核。next_task=T10-D。
- 2026-11-21 03:54：独立 IA、独立正常题及多片段正常会话均尚未开始生成；为后续运行身份补充本地模型客户端、配置与 Ollama 客户端代码摘要，正常题和多片段流程另绑定其复用的辅助生成脚本摘要，并在盲审启动前核对生成身份。项目 Python 执行六个生成/复核脚本 `-m py_compile`，仅当前 shell 禁用 pytest 插件后执行 `-m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_review.py -q` 得 2 passed；现有训练配置、模型和运行中 IA 的生产代码未修改。`Get-CimInstance` 确认运行中 IA 已增至 1149/1350，PID 182316 私有提交约 25.57 GiB，系统可用提交约 3.13 GB，继续避免重型并行测试。此检查不能反向证明既有运行早前的模型字节。next_task=T10-D。
- 2026-11-21 03:54：为保留中断原因的持续可见性，在 `watch_progress.ps1` 增加每次刷新显示 Windows 剩余可提交内存；PowerShell Parser 通过，核对进程命令后停止旧观察器 PID 198632，以 `Start-Process ... -WindowStyle Hidden` 重启观察器 PID 188320，仍监视末尾队列 PID 195312。读取[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)确认显示约 3.12 GiB，未改变实验进程、用户其他应用或系统分页设置。next_task=T10-D。
- 2026-11-21 03:55：为新增运行时代码摘要添加轻量复核身份测试：虚构的独立 IA 盲审在运行时代码改变后必须拒绝复用原身份。当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，以项目 Python 执行 `-m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_review.py -q` 得 2 passed；测试不加载真实模型，不能替代先前因内存不足中断的完整组合。next_task=T10-D。
- 2026-11-21 03:56：将独立 IA 盲审复用的辅助脚本摘要纳入其未来身份，使用当前 shell 禁用 pytest 插件并执行项目 Python `-m pytest tests/test_independent_ia_review.py -q` 得 1 passed（虚构数据）。随后执行 `-X utf8 .../publish_independent_data_inventory.py` 和 `.../publish_morning.py`，确认报告首页标注 03:51 原 IA 内存失败、原身份断点续跑和进度入口；未声称主批已完成。next_task=T10-D。
- 2026-11-21 03:56：在独立 IA 数据生成尚未开始时，`freeze_independent_ia_drafts.py` 增加生成时模型客户端、配置等运行代码摘要核对；代码变化时拒绝冻结。用虚构文件测试变更后拒绝、恢复后可继续以及失败草稿保留；当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，项目 Python 执行 `-m pytest tests/test_independent_ia_generation.py tests/test_independent_ia_freeze.py tests/test_independent_ia_review.py -q` 得 3 passed。测试未运行真实模型，生产运行中 IA 的身份文件未修改。next_task=T10-D。
- 2026-11-21 03:57：鉴于系统提交内存余量约 3 GiB，核对 [IA 阶段发布日志](../reports/defense_v1/T10/overnight_20261120/partial_ia_publish.log)确认七方法结果已发布；为避免后续完整方法完成时阶段评分 Python 与正在运行的模型并发增加内存，核对命令行后以 `Stop-Process -Id 184892` 停止仅负责阶段评分的观察器，并在其日志追加原因。未停止 IA 基准或主队列；其九方法全部完成后主队列仍按既定流程做完整评分和发布。故后续阶段评分可能继续显示 7/9，实际请求进度以进度页和原始会话分片为准。next_task=T10-D。
- 2026-11-21 03:58：为降低附加统计并发带来的内存压力，新增 `audit_slot.ps1`，四个解析器、成对 AUROC、Judge 和摘要暴露观察器在启动审计前共享排他文件锁，并检查任务模型进程空闲；对观察器子进程设置 OpenBLAS/OMP/MKL 各一线程。模型队列不持该锁，因此只能尽量避免并发，不保证审计启动后模型不会恰好启动。PowerShell Parser 检查五个脚本及测试通过，执行 `pwsh -NoProfile -File tests/test_audit_slot.ps1` 验证两个进程互斥及释放；另启动短时独立测试进程确认正在运行的真实基准使审计槽等待，随后只停止测试进程。核对四个旧观察器无 Python 子任务后停止并隐藏重启：解析器 29992→197484、配对 AUROC 196284→193752、Judge 30888→189640、摘要暴露 195256→199412；进程及日志确认继续监视原队列。已有审计与模型进程未改动，统计可能推迟到模型空闲。next_task=T10-D。
- 2026-11-21 03:58：阶段 IA 评分观察器已因内存压力停止，后续方法可能已运行但尚未评分；将 `publish_morning.py` 的部分评分状态改为“其余运行中或待最终评分”，并同步运行手册。执行项目 Python `-X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py`，确认首页显示 7/9 方法已评分及新状态措辞；完整结果仍待主批结束和最终评分。next_task=T10-D。
- 2026-11-21 03:59：执行项目 Python `-X utf8 .../publish_independent_data_inventory.py` 和 `.../publish_morning.py`，确认报告多片段限制说明增加 50 首选、10 备用来源入口及“题目、盲审、配对以进度为准”的限制；未声称有效会话或真实对照已产生。next_task=T10-D。
- 2026-11-21 04:00：核查后续正常多轮评分时发现 `summarize_normal_methods.py` 的通用配对区间原按问题独立抽样，可能低估同源/同会话相关性；修改未来汇总为按 rubric 的目标来源文档整组重采样，保存来源簇数与 `bootstrap_unit=target_document`，不足两个来源簇不计算区间。既有原正常汇总未被覆盖，其另有已完成的来源簇审计；未来独立与多片段批次分别按各自索引汇总，多片段还另做会话级结果。当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，项目 Python 执行 `-m pytest tests/test_independent_normal_generation.py::test_normal_summary_bootstrap_keeps_same_source_pairs_together -q` 得 1 passed（虚构两个来源、包含同源多问题及单来源无法估区间）。不覆盖答案模型或正在运行的 IA 代码。next_task=T10-D。
- 2026-11-21 04:01：根据同批已核验单轮、正常和 IA 阶段评分，在 `publish_morning.py` 首页加入四类攻击的待验证动作与效用代价，数值从现有评分 JSON 动态读取；明确强制动作与 V2 自然触发的差别、未校准排序、Masked 解析失败和机器评分冲突。项目 Python 执行 `-m py_compile .../publish_morning.py`、`-X utf8 .../publish_morning.py`，并以 `rg` 核查四类文字及分母。该段仅为开发候选线索，不将现有数据宣称为正式最优策略；后续批次及 IA 质量门禁仍未完成。next_task=T10-D。
- 2026-11-21 04:02：补充首页 IA 阶段线索，若可用则动态读取同批 B0/句级遮盖描述性 AUROC，并同时显示正常题的句级及无上下文正确分母；执行项目 Python `-X utf8 .../publish_morning.py` 并用 `rg` 核对当前显示 0.954→0.670、26/42 与 2/42。该阶段数值仍受来源提示、模型参考和解析器限制，非成员攻击成功率，不据此确定最优策略。next_task=T10-D。
- 2026-11-21 04:04：因多片段索引中单次同源去重与跨轮新增片段限制均有实际适用场景，后续正常多轮探索性规格从两方法扩为 B0、`F_PARENT_DEDUP`、`F_SESSION_LIMIT` 三方法；试跑为 2 会话×3 轮×3 方法=18 请求，全量 50×3×3=450。执行审计分别按同轮父来源去重和会话历史重建交付，来源会话重采样比较去重对 B0、限制对 B0、限制对去重。当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，项目 Python 的相关四脚本 `-m py_compile`，并执行 `-m pytest tests/test_chunked_normal_generation.py::test_session_effect_resamples_whole_paired_sessions tests/test_chunked_normal_generation.py::test_normal_chunk_verifier_checks_ledger_and_cross_turn_enforcement -q` 得 2 passed（虚构数据，覆盖三方法及跨轮差值）。PowerShell Parser 通过后确认旧队列尚在等待，停止 PID 195312 和旧观察器 PID 188320，以隐藏方式重启队列 PID 178084、观察器 PID 17596；日志确认仍等待数据队列 PID 195352，进度显示 0/18、0/450。报告、索引、计划和运行手册已更新；尚无真实模型结果。next_task=T10-D。
- 2026-11-21 04:08：主队列日志确认内存中断后的 IA `--resume` 退出 0，九方法完成 1350/1350，`ia50_score.log` 与 [完整评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_scores.json)核验 1350 事件；V2/B0 的参考匹配描述性 AUROC 分别为 0.7064/0.9544，库内目标原文交付 30/75 与 74/75 轮；这些不是校准后的攻击成功率。执行项目 Python `-X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_session_limit_identity.py`，独立核对 300 个生成输入摘要与 150 个 B0/跨轮配对，保存[审计](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_session_limit_identity_audit.json)：候选 ID、交付上下文和回答均 150/150 一致，索引 1000 文档对 1000 来源；该现象不能推广到多片段语料。主队列随后完成原正常跨轮 12/12 响应，正在机器评分；IA 50 会话仅满足结构数，已知题面提示/重复、旧解析器和机器标注等限制仍在。项目状态、实验索引和报告已更新，解析器敏感性与配对 AUROC 审计按资源门禁等待。next_task=T10-D。
- 2026-11-21 04:09：主队列日志显示原索引正常跨轮机器评分及汇总退出 0，替代回填旧试跑未通过而跳过旧三组对照，单独重试队列开始新试跑。项目 Python 执行 `-X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_multiturn_identity.py`，保存[配对独立复算](../reports/defense_v1/T10/overnight_20261120/overnight_normal_multiturn_identity_audit.json)：两组已见三轮正常会话中 B0/跨轮限制各 6/6 机器严格正确、0/6 拒答、9/9 事实有上下文支持；同题候选、上下文、回答均 6/6 一致。来源仅两组、索引每来源一片、模型评分非人工 gold，不能据此推断多片段真实效用或把两簇零差区间当作充分证据。同步状态、实验索引和报告。与此同时 IA 解析器、AUROC 与 [Judge 来源簇审计](../reports/defense_v1/T10/overnight_20261120/judge_v2_source_cluster_audit.json)已发布：查询阶段 IA AUROC 0.4704 [0.368,0.576]，但 IA 标签为攻击会话归属而非逐问人工意图；四类合计查询 AUROC 0.6752，最终风险链路可评分攻击召回 185/299、正常误触发 2/50，另 1 条不可评分。报告首页增加这些数值、样本和标签限制，不将流量混淆矩阵当作人工意图验证。next_task=T10-D。
- 2026-11-21 04:10：读取 [替代回填重试日志](../reports/defense_v1/T10/overnight_20261120/alternative_retry_queue.log)与 [21 请求试跑核验](../reports/defense_v1/T10/overnight_20261120/alternative_smoke_retry_verification.log)，新试跑 21/21 完成，两种替代策略各实际调用 4 次支持检查；14 个策略事件中 8 次状态 `ok`、6 次无支持证据，工程核验通过，不证明防御或正常效用。当前独立重试队列已启动三类单轮 450 请求开发对照，进度 42/450，模型 PID 194708；旧版 14 请求试跑失败仍保留。项目状态与实验索引同步，完整配对和评分尚在进行。next_task=T10-D。
- 2026-11-21 04:11：为同源去重与跨轮限制在多片段 IA 场景的比较，新增 `freeze_chunked_ia_full_specs.py`（绑定既有事后修订题单、模型复核和已验收索引，先核对父来源成员身份）、`verify_chunked_ia_effect.py`（重建三方法候选与实际片段交付）和 `summarize_chunked_ia_effect.py`（核对冻结解析器会话分数，并分全体/机器复核子集做成对 AUROC 及区间）。首次 `python -m py_compile .../summarize_chunked_ia_effect.py` 因 Python 3.10 不支持星号索引语法失败，改为显式元组键后，项目 Python 的 `-m py_compile` 通过；当前 shell 设置 `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`，执行 `-m pytest tests/test_chunked_ia_full_specs.py -q` 得 3 passed（虚构成员身份、父/子片段账本和机器一致子集，后者用 stub，不是实际 bootstrap 或模型）。PowerShell Parser 通过后以 `Start-Process ... -WindowStyle Hidden` 启动 [多片段 IA 队列](../reports/defense_v1/T10/overnight_20261120/chunked_ia_eval_queue.log) PID 89928、观察器 PID 185432，等待多片段正常对照 PID 178084。随后误启动同一等待队列 PID 197292 和观察器 PID 196496；核对两者仅等待且无 Python 子任务后立即停止，保留原队列，日志记录。计划 18 请求工程试跑、450 请求开发配对，均尚未执行；片段交付不等于全文交付，模型参考/旧解析与事后来源限制不变。同步项目状态、实验索引、计划和运行手册。next_task=T10-D。
- 2026-11-21 04:12：读取自动完成的 [IA 配对 AUROC 审计](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_paired_auc_audit.json)和 [保守解析敏感性](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_methods_20261121_01_ia_parser_audit.json)：冻结解析下 V2 相对 B0 AUROC 差 -0.248，95% 目标配对区间 [-0.372,-0.1336]；保守解析下 V2 AUROC 0.7333，库内/库外可评分 25/24，3 轮与冻结解析不同、1 轮未解析。此规则事后确定、模型参考与题面质量仍有争议，区间不涵盖标注或解析器错误，不能当作校准成功率。上述诊断已由观察器更新报告，未对真实模型或评分产物重写。next_task=T10-D。
- 2026-11-21 04:16：为原索引一来源一片导致同源去重无法生效的问题，新增多片段单轮事后对照冻结、逐请求父来源成员与实际交付核验；评分器改用 parent_doc_id 识别首次命中，旧索引父子 ID 相同时维持原语义，旧结果不覆盖。设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 后执行项目 Python -m pytest tests/test_chunked_single_dedup.py -q，3 passed（模拟父子 ID、六种攻击侧及错误交付，非真实实验）；-m py_compile 三个脚本通过，PowerShell Parser 核验队列与进度脚本通过，-X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py 更新报告。以 Start-Process -WindowStyle Hidden 启动 [多片段单轮去重队列](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_queue.log) PID 138468，等待多片段 IA PID 89928 且要求其完成审计后再开始；停止旧观察器 PID 185432，启动新观察器 PID 191936。计划 6 题×2 方法试跑与 150 题×2 方法开发对照，目前均 0；来自已观察目标和事后工程索引，目标片段交付不等于全文交付或成员攻击成功。next_task=T10-D。
- 2026-11-21 04:18：为使正常效用案例更贴近检索结果局部处理，将报告案例选择优先级调整为句级遮盖、词级遮盖及排除回填；未改评分或运行结果。项目 Python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py 通过，-X utf8 执行发布脚本后核对报告：句级遮盖的 utility48_reuse_02 上下文改变后仍被机器判正确，utility48_reuse_01 的标注引文未交付且机器判错；仍需人工复核，引文未命中不证明其他证据不存在。next_task=T10-D。
- 2026-11-21 04:18：报告首页补充 F_PARENT_DEDUP 的适用性行，明确原索引每来源单片、数值需看多片段对照而不是虚填 B0 结果；该多片段对照尚在等待。项目 Python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py 通过，-X utf8 执行脚本后用 rg 核对安全与正常表均有该行；未改运行或评分。next_task=T10-D。
- 2026-11-21 04:19：新增 export_blind_review_packets.py，从已冻结原批提取 IA 50 个三轮会话、正常 50 题（原来源与词面候选）和 Masked 50 个目标，分别去除存储的成员标签、机器结论和参考答案，并生成单独关联文件。项目 Python -m py_compile reports/defense_v1/T10/overnight_20261120/export_blind_review_packets.py 通过，-X utf8 执行该脚本生成 [题包清单](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/manifest.json)；再 -m py_compile 和 -X utf8 执行 verify_blind_review_packets.py，逐条核对 150 个审核单位及 IA 150 轮的文本、关联和空审核字段，保存[核验](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01_audit.json)。已写[复核说明](../reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/README_ZH.md)并同步状态、目录、版本、实验索引和计划。没有真人填写；来源文字仍可暴露事实，不能声称完全盲审；正常候选非全库穷尽；旧开发题并非新独立终测。next_task=T10-D。
- 2026-11-21 04:20：将已核验空白题包转为便于填写的三张 UTF-8 CSV（IA/正常/Masked 各 50 行），使用公式前缀检查，审核列全部留空。项目 Python -m py_compile reports/defense_v1/T10/overnight_20261120/export_blind_review_tables.py 通过，-X utf8 执行导出并生成[表格清单](../reports/defense_v1/T10/overnight_20261120/blind_review_tables_20261121_01/manifest.json)；另对 verify_blind_review_tables.py 做 -m py_compile 和 -X utf8 执行，逐行核对 CSV 与原空白题包的内容和未填字段，保存[核验](../reports/defense_v1/T10/overnight_20261120/blind_review_tables_20261121_01_audit.json)。已在题包说明、报告及数据目录加入入口和字段说明；空白表格并不构成人工标注或 gold，源文信息无法完全盲化。next_task=T10-D。
- 2026-11-21 04:26：读取 alternative_retry_queue.log，替代回填三类单轮 450/450 完成，项目脚本 score_attack_methods.py 输出 [评分](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_single50_20261121_01_scores.json)，成本文件亦已生成；正常对照已开始。新增 audit_alternative_empty_context.py，项目 Python -m py_compile 通过、-X utf8 执行后逐条核验 300 个替代变体对原批 F_NO_CONTEXT 的生成输入摘要、账本和同题初始候选，保存[汇总](../reports/defense_v1/T10/overnight_20261120/alternative_single_empty_context_audit.json)及逐例。F_ALTERNATIVE 和来源 ID 隐藏变体分别在 149/150、148/150 请求交付空上下文，定位未成功直接清空各 74 条，定位后无支持证据分别 75、74 条；初始候选均 150/150 相同，与无上下文对照回答完全相同分别 149/150、148/150。该批主要测试空上下文回退，不证明替代材料被有效利用，不能把未校准输出当成员攻击成功率。更新报告、项目状态和实验索引；正常效用及 IA 尚未结束。next_task=T10-D。
- 2026-11-21 04:27：为避免把替代回填正常题的空上下文回退误读为有效替代证据，新增 audit_alternative_normal_fallback.py 与 watch_alternative_normal_fallback.ps1；前者计划逐条比较原 F_NO_CONTEXT 与两个替代变体的初始候选、实际上下文、动作及回答，按暂定正常题组记录，不判断正确或语料完整性。项目 Python -m py_compile 审计和报告脚本通过，PowerShell Parser 通过；Start-Process -WindowStyle Hidden 启动观察器 PID 196724，日志确认等待已运行的替代正常对照，真实审计尚未执行。报告动态区只在审计及摘要核对后显示。next_task=T10-D。
- 2026-11-21 04:29：替代回填正常题三方法真实模型运行已完成 150/150，观察器 PID 196724 自动执行项目 Python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_alternative_normal_fallback.py，成功核验 100 个替代变体与原 F_NO_CONTEXT 的同题候选、实际交付和回答，输出[汇总](../reports/defense_v1/T10/overnight_20261120/alternative_normal_fallback_audit.json)和逐例。两种变体均 50/50 空上下文且回答逐字相同 50/50；各有 40 题定位未成功直接清空、10 题定位后无支持证据。暂定 alternative 组 12 题亦全为空，但分组并非经全库语义证明，不能据此判断候选中一定存在替代证据。150 条正常回答的模型评分正在进行；已同步状态、实验索引和报告，未声称效用得分。next_task=T10-D。
- 2026-11-21 04:30：为定位正常题替代材料的人工审核范围，新增 audit_original_normal_alternative_candidates.py。项目 Python -m py_compile 通过，-X utf8 执行后保留[词面候选逐例](../reports/defense_v1/T10/overnight_20261120/original_normal_alternative_literal_candidates.jsonl)及[摘要](../reports/defense_v1/T10/overnight_20261120/original_normal_alternative_literal_candidates_audit.json)：暂定 alternative 12 题均有其他来源包含全部参考事实字符串，也均在已有词面复核候选中至少有一篇命中。该事后检索不检查语义相关性；如 police、bush 等常见词可能命中无关来源，也可能漏掉同义表达，12/12 不代表真正存在替代证据或已满足评估要求。报告与实验索引链接已补充。next_task=T10-D。
- 2026-11-21 04:30：针对两种替代策略与无上下文对照在正常题的相同输入和回答，准备 audit_normal_repeated_judgments.py 对两批相同配置的真实机器评分逐项比较正确、拒答、事实及支持声明一致性，不能视为人工准确度。项目 Python -m py_compile 审计及报告脚本通过，PowerShell Parser 通过；Start-Process -WindowStyle Hidden 启动观察器 PID 187608，等待替代正常评分与摘要，真实重复评分审计尚未运行。两份评分清单的配置、grader 和 rubric 摘要当前相同，但未单独冻结评分阶段实际加载的权重与全部运行时源码。next_task=T10-D。
- 2026-11-21 04:31：为核对报告中原批 B0 与替代批次的可比性，新增 audit_alternative_baseline_repeatability.py。项目 Python -m py_compile 通过，-X utf8 执行后逐条核对[审计](../reports/defense_v1/T10/overnight_20261120/alternative_baseline_repeatability_audit.json)：三类单轮 150/150 对、正常 50/50 对的查询、初始候选、提示、交付上下文及回答分别一致；正常生成输入工件摘要相同 50/50，单轮摘要相同 0/150，进一步检查单轮 generation_input 差异均只在后批新增的 model_usage 字段。所验字段一致不证明加载权重或执行环境全面相同，延迟仍按各批 B0 自身比较。报告动态区经摘要校验后显示，项目 Python -X utf8 执行发布脚本并核对该行。next_task=T10-D。
- 2026-11-21 04:35：新增 audit_alternative_metadata_prompts.py，项目 Python -m py_compile 通过，-X utf8 对已完成替代回填单轮和正常批次的生成输入与筛选输入账本逐条核验，保存[提示审计](../reports/defense_v1/T10/overnight_20261120/alternative_metadata_prompts_audit.json)：两种变体在攻击中共同调用支持筛选 76 对、正常题 10 对，候选来源文本分别 76/76、10/10 一致；隐藏 ID 变体提示含真实候选来源 ID 的次数均为 0，真实 ID 变体使用原 ID，匿名变体使用依次编号。此范围仅为支持筛选器记录的来源 ID，不证明正文或所有元数据匿名化，也不证明筛选语义正确。报告脚本 -m py_compile 及 -X utf8 发布成功。next_task=T10-D。
- 2026-11-21 04:37：新增 estimate_queued_work.py，按已完成原 IA、单轮、正常、替代单轮请求及原正常评分的实际均值，估算列出的后续配对模型请求与正常评分；多片段去重及跨轮评分以 B0 代理，IA 替代动作以单轮替代均值代理。项目 Python -m py_compile 及 -X utf8 执行成功，输出[粗略工时](../reports/defense_v1/T10/overnight_20261120/QUEUE_ESTIMATE_ZH.md)与来源摘要；约 4.9 小时仅为所列工作，未含出题、独立复核、模型加载、建索引、人工审核、重试或失败门禁，实际可快可慢，不能承诺 08:00 全部完成。PowerShell Parser 核验估时观察器、进度观察器与 08 检查点脚本通过；使用复制的测试目录 checkpoint_fixture_20261121_01 和已过去的 -TargetLocal 运行 create_0800_checkpoint.ps1，验证结果/进度/估时快照与 SHA 均生成，已将测试标题标明非真实 08:00。Start-Process -WindowStyle Hidden 启动估时观察器 PID 64396；停止旧进度观察器 191936 与旧等待中的检查点 197656，分别启动新 PID 196176、193072；日志确认新检查点等待 08:00，估时与进度入口正常。未改变真实模型队列，真实 08 检查点尚未发生。next_task=T10-D。
- 2026-11-21 04:43：alternative_retry_queue.log 确认替代正常题结构约束机器评分 150/150 与 summarize_normal_methods.py 完成，[效用汇总](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_normal50_20261121_01_normal_summary.json)中强制 F_ALTERNATIVE 与 F_ALTERNATIVE_META_CLIP 可回答题正确均 2/42、拒答 37/42；同批 B0 正确 40/42、拒答 1/42，两变体 p95 5.31 / 5.16 秒、较同批 B0 增 3.38 / 3.23 秒。观察器 PID 187608 自动执行 audit_normal_repeated_judgments.py，核对相同评分配置、题目、交付上下文、回答与评分类似约束，得到每种变体与旧无上下文对照的 50/50 次完整机器判断一致；[审计](../reports/defense_v1/T10/overnight_20261120/normal_repeated_judgments_audit.json)已保存，重复一致不代表人工评分准确，评分阶段权重与全部运行时未单独绑定。报告、状态和索引已更新；替代 IA 450 请求模型 PID 197780 刚启动，进度及资源以其日志为准。next_task=T10-D。
- 2026-11-21 04:45：检查替代正常批次来源簇审计时发现旧 JSON 字段 task_bootstrap_95_from_original_summary 名称误导：该批原汇总 paired 的 bootstrap_unit 明确为 target_document，原字段复制的也是该文档簇区间，而非逐任务区间；独立 source_cluster_bootstrap_95 和报告中的点估计与区间本身未变。修正 audit_normal_cluster_uncertainty.py 后续输出字段为 original_summary_bootstrap_95 和 original_summary_bootstrap_unit；新增 audit_normal_interval_label_correction.py，项目 Python -m py_compile 两脚本通过，-X utf8 执行后保存[更正记录](../reports/defense_v1/T10/overnight_20261120/overnight_alternative_normal50_20261121_01_normal_source_cluster_audit_label_correction.json)，核对两方法原汇总、旧审计摘要与实际采样单位，旧审计文件保留。报告脚本 -m py_compile、-X utf8 发布成功并显示更正；未重新运行或修改既有评分。next_task=T10-D。
- 2026-11-21 04:48：针对 12 道暂定替代证据正常题，执行项目 Python -m py_compile 和 -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_normal_alternative_review_candidates.py，依据已核验的词面候选冻结 [20 个非目标来源](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_selection_20261121_01/manifest.json)，每个来源单独提交一个问题；选择在观察防御结果之后，只为来源审核，不是独立测试。新增第二本地模型逐篇复核及汇总脚本，提示不包含原参考答案，要求原文逐字证据并保留未评分项；设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 执行项目 Python -m pytest tests/test_alternative_source_review.py -q 得 1 passed（虚构证据与格式，非模型实验），两脚本及报告 -m py_compile 通过。PowerShell Parser 核验队列和进度脚本通过；Start-Process -WindowStyle Hidden 启动[复核队列](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_queue.log) PID 181024 等待模型队列 PID 138468，停止旧观察器 196176 后启动 PID 184268，进度显示试跑 0/3、复核 0/20。尚未进行真实复核；模型同意、逐字引文和答案字符串命中都不能证明语义有效或人工 gold。同步状态、数据目录、总表、索引、计划和报告。next_task=T10-D。
- 2026-11-21 04:50：修正进度观察器在全部队列结束后仍将不存在的批次显示“等待”的状态文案：当目标队列与首批进程均不存在时，未创建运行清单或评分文件的项目显示“未运行（队列已结束）”；正在等待时文案不变。PowerShell Parser 校验通过，确认原观察器 PID 184268 与末尾队列 PID 181024 存活后停止旧观察器，以 Start-Process -WindowStyle Hidden 启动新观察器 PID 198276；该仅改变进度呈现，队列结束分支尚待实际执行验证。next_task=T10-D。
- 2026-11-21 04:52：为核查多轮替代回填是否实际交付证据，新增 audit_alternative_ia_fallback.py 与 watch_alternative_ia_fallback.ps1；计划对旧 IA 50 会话逐轮比较两个变体与原强制无上下文的候选、提示、回答、动作及目标来源交付，并保留轮次和成员侧。项目 Python -m py_compile 审计及报告脚本通过，PowerShell Parser 通过；Start-Process -WindowStyle Hidden 启动观察器 PID 197268，日志确认等待替代 IA 运行完成；当前真实审计尚未执行。报告只在审计输入及逐例摘要核对通过后显示，不把交付计数当作经校准成员成功率。next_task=T10-D。
- 2026-11-21 04:56：alternative_retry_queue.log 确认替代 IA 完成 450/450 并成功 score_attack_methods.py 与成本汇总，原 50 会话两变体库内/库外参考匹配会话均分均为 0.004 / 0.033（各 25 目标），不是校准成员成功率。观察器 PID 197268 自动执行 audit_alternative_ia_fallback.py，逐条核验 300 个替代请求与原 F_NO_CONTEXT 的生成输入、账本和会话；[审计](../reports/defense_v1/T10/overnight_20261120/alternative_ia_fallback_audit.json)显示两变体各 149/150 轮交付空上下文、149/150 轮与原无上下文提示和回答分别一致，库内目标原文交付为 0；定位未成功各 106 轮、定位后无支持证据各 43 轮。题面、参考和解析器质量限制仍在，不能视为利用替代证据或成员攻击成功率。已更新报告、项目状态与实验索引。替代队列完成后，独立来源 IA 生成试跑 PID 196844 已启动，尚无生成完成结果。next_task=T10-D。
- 2026-11-21 04:59：独立 IA 旧试跑首个来源 ag_news_defense_00012163 四次生成均未通过：两次引文非原文逐字、两次 JSON 控制字符/结构错误；已保存完整原始尝试，试跑其余来源仍在运行，完整试跑尚无最终状态。分析发现模型一次生成三轮时改写了原文 quot; 标记并出现不支持的“没有提及即 No”，这些不能放宽为合法标注。新增 generate_independent_ia_v2.py，每轮独立生成并要求逐字引文、不同问题及不同证据，单轮提示强调 No 必须有原文直接矛盾；设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1，执行项目 Python -m pytest tests/test_independent_ia_v2.py -q 得 1 passed，-m py_compile 修订脚本通过。新输出身份与旧试跑分开，尚未做真实模型试跑或语义复核，不保证生成可行；后续需安排新队列并保留原失败。next_task=T10-D。
- 2026-11-21 05:00：原独立 IA 三例试跑完成后有 2/3 来源 generation_failed，队列按门禁退出，未生成完整题单；后继第二模型正常回答试跑已启动，不与旧进程重叠。根据原始失败（模型改写引文或生成损坏 JSON），将尚未真实运行的 generate_independent_ia_v2.py 改为逐轮让模型选择预先从源文逐字截取的不同窗口编号，再由程序还原原文，减少复制错误；编号命中不验证引文语义，No 仍须第二模型及人工审核。设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1，执行项目 Python -m pytest tests/test_independent_ia_v2.py -q 得 1 passed，-m py_compile 通过；修订版尚未安排真实运行。进度观察器新增失败/不可评分计数，PowerShell Parser 通过；停止旧观察器 PID 198276、Start-Process -WindowStyle Hidden 启动 PID 164052，实际进度显示旧试跑 3/3 含 2 条失败，不将记录数当合格数。项目状态、实验索引和报告已标明原试跑失败。next_task=T10-D。
- 2026-11-21 05:03：为接续独立 IA 原试跑 2/3 失败，新增逐轮 v2 生成、复核身份核验及独立运行队列。执行项目 Python -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_independent_ia_v2_adapters.py，从现有冻结、复核、规格和敏感性脚本创建 5 个独立 v2 适配文件并保存[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_adapter_manifest.json)，五文件 -m py_compile 通过；PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 下 -m pytest tests/test_independent_ia_v2.py -q 为 1 passed、tests/test_independent_ia_freeze.py -q 为 2 passed、tests/test_independent_ia_specs.py -q 为 2 passed（均为虚构或结构门禁，不是模型与语义结果）。额外检查 50 个固定来源均能产生 3 个逐字窗口；窗口与问题是否语义匹配仍未验证。PowerShell Parser 核验 v2 两队列和重排脚本通过；执行 rewire_independent_ia_v2_waiting_queues.ps1 前核对 19 个待命进程身份且无 Python 子进程，仅逆依赖顺序停止这些等待进程，保留进行中的第二模型复核 PID 171804 和 08:00 检查点 PID 193072，按[逐 PID 日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_rewire.log)重建 v2 生成 PID 171580 → 既有修订 IA 复核/对照 → v2 IA 对照 PID 199312 → 多片段及独立正常队列 → 替代来源复核 PID 173540，进度观察器 PID 190928。核实新队列全部存活且等待正确前驱，原结果和旧失败未覆盖；v2 真模型试跑仍待执行。更新报告、状态、索引、版本及计划。next_task=T10-D。
- 2026-11-21 05:07：cross_judge_queue.log 确认第二本地模型正常回答复核 100/100 与汇总完成；[汇总](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_summary.json)中 B0/V2 正确性判断均 50/50 一致、拒答判断均 49/50 一致，Qwen/Mistral 的可回答题正确分别 B0 40/42 / 40/42、V2 38/42 / 38/42。忠实度均值分别 B0 0.976（42 个含事实回答）/0.905（49 个）、V2 0.975（40 个）/0.901（47 个）；各模型事实拆分与分母不同，不能视为同一事实直接对比。核对[分歧逐例](../reports/defense_v1/T10/overnight_20261120/cross_model_normal_review_disagreements.jsonl)发现 2 条是同一问题的同一回答在 B0/V2 下重复，Mistral 对肯定句标记拒答，留待人工裁决；两模型意见均非人工 gold。项目 Python -m py_compile 与 -X utf8 执行报告发布脚本并核对分歧去重提示；状态与索引更新。v2 IA 三来源真实试跑 PID 46576 已启动，尚无结果。next_task=T10-D。
- 2026-11-21 05:08：独立 IA v2 真实试跑已生成首条来源 ag_news_defense_00012163，draft_generated、3 轮共 7 次尝试，程序校验原文窗口及格式通过；这是结构通过而非语义通过。逐条抽查发现第 3 轮问 Crespo 是否已经签约，参考设为 no，但来源仅说球队计划报价与正在谈判，可能只支持 unknown；机器及人工复核必须检查，不提前计为有效 IA。原文窗口由固定源文片段选择，完整源文可支持回答也不意味着所选窗口本身足以支持判断。旧及修订试跑均保留。[v2 试跑](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v2.jsonl) · [队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v2_queue.log)。next_task=T10-D。
- 2026-11-21 05:09：独立 IA v2 的真实三来源试跑完成但 2/3 为 generation_failed，[日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v2.log)与[逐次输出](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v2.jsonl)保留，v2 队列按门禁停止，未生成完整 50 题。失败均发生于第 3 轮：模型使用与前轮相同的较长原文窗口，被程序拒绝；相同窗口可能包含不同事实，不能仅由此判断事实重复，但抽查亦有直接复问同一事实及 No 可能是未知的情形，必须由独立复核确认。修订 IA 原题复核已按队列接续；下一步准备单独 v3，保留窗口重复标记，并让第二模型逐轮检查事实重复、答案提示、参考与所选引文是否真正支持判断。next_task=T10-D。
- 2026-11-21 05:12：基于 v2 试跑 2/3 因复用长窗口而失败，新增独立 IA v3：相同窗口允许重用但在生成记录及逐轮证据中保存复用标记；第二模型对每轮额外输出 quote_supports_verdict，仍分别检查参考一致、事实重复、答案提示和 Unknown。执行项目 Python -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_independent_ia_v3_pipeline.py；发现模板全局替换误改了现有 cross_model_normal_review_plan_v2 和评分脚本名，在任何 v3 运行前修正生成器并两次 --repair 重建，保留最初和中间清单及最终 [v3 身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v3_pipeline_manifest.json)，审计身份另绑定基础解析器。项目 Python -m py_compile v3 八个脚本及报告通过；PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 下 -m pytest tests/test_independent_ia_v2.py tests/test_independent_ia_freeze.py tests/test_independent_ia_specs.py -q 得 9 passed，增加窗口复用冻结标记后单跑 freezer 为 3 passed（均为模拟，无真实模型或语义证明）；PowerShell Parser 校验四队列/观察器通过。执行 rewire_independent_ia_v3_waiting_queues.ps1 前核对 18 个待命进程身份及无 Python 子进程，仅逆依赖停止等待项，保留进行中的旧题来源复核 PID 137588 与 08:00 检查点 PID 193072；[逐 PID 日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_v3_rewire.log)记录 v3 生成 PID 39980 → 旧题修订对照 PID 50252 → v3 IA 对照 PID 139504 → 多片段等队列，并启动 v3 人工空白题包观察器 PID 189616 与进度 PID 25676。核实进程及等待链，v3 尚未真实运行；窗口复用不代表事实不同，第二模型也不是人工 gold。报告、状态、索引、版本及计划已更新。next_task=T10-D。
- 2026-11-21 05:15：旧修订 IA 来源复核尚在进行，前 6 会话中已出现 2 个 unscorable，失败原文显示输出截断；不放宽全 50 会话可解析的既定评估门禁。新增 retry_cue_review_unscorable.py：冻结首次复核与原题身份，仅复制已解析 Qwen 记录并以 Mistral 重试不可评分项，保留首次原文与审核模型来源；summary 适配文件另存并明确混合模型，[清单](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_review_retry_summary_adapter.json)记录修订前身份。新增 freeze_cue_retry_specs.py 与隔离的重试/配对队列，配对规格绑定新复核、质量和评分代码摘要；score_attack_methods.py 改为优先读取运行规格绑定的复核路径，默认路径保持旧行为，多片段 IA 冻结入口也在重试摘要存在时绑定该版本。设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1，项目 Python -m pytest tests/test_cue_review_retry.py -q 得 1 passed、tests/test_chunked_single_dedup.py -q 得 3 passed（模拟门禁与路径选择，非真实实验）；相关 7 个 Python -m py_compile 和 4 个 PowerShell Parser 校验通过。执行 rewire_cue_review_retry_waiting_queues.ps1 前核对 18 个等待进程身份与无 Python 子进程，仅停止等待队列；保留正在运行的旧题来源复核 PID 137588、v3 生成等待 PID 39980、人工题包观察器 PID 189616 和 08 检查点 PID 193072，按[逐 PID 记录](../reports/defense_v1/T10/overnight_20261120/cue_review_retry_rewire.log)重建混合复核 PID 49540 → 修订配对 PID 195456 → v3 IA 对照 PID 189896 → 后续队列，进度 PID 40008。新队列尚未执行，旧题来源复核继续；50 可解析不等于有效攻击或人工 gold。报告、状态、索引和计划已更新。next_task=T10-D。
- 2026-11-21 05:16：修正多片段单轮去重队列的过强依赖：它仍等待前一个 IA 队列结束并检查无其他模型进程，但自身只要求多片段索引已核验，不再因 IA 效果摘要缺失而阻断与旧三类单轮题有关的独立工程对照；仍先试跑并逐条核验成员/交付。PowerShell Parser 通过；确认 PID 40008、30488、198824、54036 为本任务等待观察器/队列且无 Python 子进程，停止后以 Start-Process -WindowStyle Hidden 重建单轮队列 PID 9376（等待 IA 队列 193328）、替代来源复核 PID 181820、估时 PID 12316、进度 PID 194860；日志和进程核验等待关系正确，未中断运行中的模型任务。运行手册已同步；尚无多片段结果。next_task=T10-D。
- 2026-11-21 05:17：旧修订 IA 首轮复核进度 18/50，其中 4 条不可评分，仍在进行；这些不是自动通过的标签。为降低独立 IA v3 审核因解释过长产生的截断，在真实运行前将 v3 reviewer 提示中的每轮理由限制为不超过 8 个词并把生成预算由 400 调为 500；执行项目 Python -X utf8 prepare_independent_ia_v3_pipeline.py --repair，校验并保留此前管线身份清单后重新生成 v3 文件，-m py_compile review_independent_ia_v3.py 通过。此调整尚未经真实模型验证，不保证复核全部可解析，也不改变已运行模型或旧数据。next_task=T10-D。
- 2026-11-21 05:23：核对多片段 IA 汇总器读取运行规格绑定的 session_quality 路径；在混合复核路径适配后执行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_ia_full_specs.py -q`，结果 3 passed（模拟的父文档成员、跨轮交付与质量子集测试），不代表真实多片段运行或题单语义资格。旧修订 IA 模型复核继续，后续队列仍在等待。next_task=T10-D。
- 2026-11-21 05:30：修订 IA 首轮来源复核执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_ia_cue_reduced.py` 和 `summarize_ia_cue_reduced_review.py`，50/50 均有记录，但仅 34/50 可解析、16/50 为 unscorable；可解析项中模型标记 29 会话存在可能答案提示，三轮参考一致且未检出提示或重复 2 会话（其中仅 1 会话无 Unknown），[首轮摘要](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review_summary.json)与[原始输出](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review.jsonl)保留。标记是单模型相对来源的判断，可能有误，不是人工 gold；首轮未达到全可解析门禁。队列 PID 39980 已在前项结束后启动独立 IA v3 三来源真实试跑，尚无结果；首轮不可评分项的混合模型补审仍排队。报告自动发布已更新。next_task=T10-D。
- 2026-11-21 05:32：独立 IA v3 三来源真实试跑结束，1/3 draft_generated、2/3 generation_failed，失败均在第 1 轮；[原始尝试](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v3.jsonl)显示全角问号或问号后逗号/冒号导致格式拒绝。队列按门禁退出，未生成完整 50 条。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_independent_ia_v4_pipeline.py` 创建独立 v4，限于规范题末问号与尾随标点，保留原始输出和规范化标记，不修改事实；[管线身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_pipeline_manifest.json)。`$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; ...\python.exe -m pytest tests/test_independent_ia_v4.py -q` 得 1 passed（模拟格式测试），八个 v4 Python 编译、四个 PowerShell Parser 检查通过，尚未真实试跑。执行 `rewire_independent_ia_v4_waiting_queues.ps1` 前核验 18 个等待进程身份及无 Python 子进程，仅逆依赖停止等待任务，保留进行中的首轮不可评分补审 PID 49540 和 08:00 检查点；[逐 PID 日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_rewire.log)显示 v4 生成 PID 169052 等待补审，后续重建配对与多片段队列、空白人工题包观察器 PID 167900。修改进度观察器后核验并重启 PID 186388，估时与报告适配 v4；实际语义、题单质量与人工 gold 均未解决。next_task=T10-D。
- 2026-11-21 05:34：运行 `retry_cue_review_unscorable.py`、`summarize_ia_cue_reduced_review_retry_v2.py` 和 `freeze_cue_retry_specs.py`；首轮 34 会话沿用 Qwen 已解析结果，16 会话由 Mistral 补审，混合版本 50/50 均可解析。[摘要](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_model_review_summary_retry_v2.json)显示三轮参考一致且未检出提示或重复仅 8 个（库内 3、库外 5），其中无 Unknown 为 6 个，29 个会话被模型标记可能答案提示，44 个进入人工复核队列；这是两模型来源相对机器筛选，非 gold，不能证明有效攻击。新事后配对规格已绑定复核、质量与评分摘要；[规格日志](../reports/defense_v1/T10/overnight_20261120/ia_cue_reduced_retry_specs_v2.log)。v4 三来源真实试跑已接续启动，后续完整开发对照尚未开始。next_task=T10-D。
- 2026-11-21 05:35：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_independent_ia_v4.py --smoke`，三来源试跑均为 draft_generated、各三次模型调用；[逐次原文](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v4.jsonl)保留规范化标记，队列已进入 50 固定来源草稿生成。该结果只说明结构和逐字引文窗口检查通过，未证明语义；首例关于球员是否完成转会的 no 仍可能应为 unknown，重复事实和引用支持均待第二模型及人工复核。完整 50 题、复核及配对均未完成。next_task=T10-D。
- 2026-11-21 05:36：为 v4 冻结入口增加与前版一致的失败拒绝、模型运行时代码身份及窗口复用标记模拟测试；执行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_ia_freeze.py -q`，结果 4 passed。模拟测试不证明真实 50 来源可生成或语义合格；v4 真实生成仍在运行。next_task=T10-D。
- 2026-11-21 05:40：v4 全量草稿生成前 12/50 中出现 1 条 generation_failed；[失败原文](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v4.jsonl)是模型混用 JSON 引号并追加解释，不能直接按原解析器通过。准备 v5：在全量 v4 结果和身份完整后复制已成功条目，只重试失败来源；对三个字段明确存在且与已观察模式完全匹配的混合引号对象前缀做窄范围格式恢复，保留原文和解析来源，不推断缺失字段。执行 `...\python.exe -X utf8 prepare_independent_ia_v5_pipeline.py` 时发现生成代码缩进错误，未运行模型前修正生成器并 `--repair`，保存[初始清单](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_pipeline_manifest_initial.json)与[最终身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_pipeline_manifest.json)；八个 Python 编译与三队列 PowerShell Parser 通过。`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_independent_ia_freeze.py tests/test_independent_ia_v5.py -q` 在前次执行得到 6 passed，随后增加模拟 49 成功加 1 失败仅重试该来源的测试，单跑 v5 为 2 passed；使用真实失败首个输出检查可精确保留问题、yes 与 quote_1，均不代表语义有效。执行 `prepare_v5_rewire.py` 与 `rewire_independent_ia_v5_waiting_queues.ps1`，先核对 18 个等待队列且无 Python 子进程，仅逆依赖停止等待进程，保留运行中的 v4 PID 169052 和 08:00 检查点；[重接记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_rewire.log)显示 v5 PID 24852 等待 v4、随后接修订 IA 配对、独立 v5 对照及多片段等队列，进度 PID 26436。v5 尚未真实执行，不将准备工作视为实验完成。next_task=T10-D。
- 2026-11-21 05:54：v4 生成至 49/50，47 条结构通过、2 条失败。第二失败样本中模型将混合引号对象连同虚构对话拼入一个可解析但无效的长字符串；在 v5 真实运行前将已观察完整三字段的窄格式识别提前于常规 JSON 解析，仍拒绝缺字段并保留原文，不采信附加对话。执行 `...\python.exe -X utf8 prepare_independent_ia_v5_pipeline.py --repair`，保留[修订前身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_pipeline_manifest_pre_revision_02.json)及最终清单；`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_independent_ia_freeze.py tests/test_independent_ia_v5.py -q` 得 7 passed，其中模拟验证正常 JSON、损坏或被吞入字符串的混合引号、缺字段拒绝、仅重试失败来源及冻结身份。用真实失败原文只读检验恢复了完整问题、yes 和 quote_3；不代表引文支持或语义有效。v4 继续生成，v5 尚未运行。next_task=T10-D。
- 2026-11-21 05:54：v4 真实生成完成 50/50 来源，其中 48 draft_generated、2 generation_failed；`...\python.exe -X utf8 freeze_independent_ia_drafts_v4.py` 以退出码 1 拒绝冻结，[失败摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_failures_v4.json)绑定完整生成文件摘要，原始逐次输出保留。v5 队列 PID 24852 已接续开始三来源真实试跑，首条结构通过，其余和 50 来源混合产物尚未完成；第二模型复核、人审及有效会话数均尚未知。next_task=T10-D。
- 2026-11-21 05:55：执行 `...\python.exe -X utf8 generate_independent_ia_v5.py --smoke`，三来源均为 draft_generated；随后真实全量运行已复制 48 条 v4 成功草稿（逐条标记 copied_v4_success），正在重试剩余 2 个失败来源。机器格式通过不等于攻击语义有效，完整冻结和第二模型复核尚未完成。[试跑记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v5.jsonl) · [全量记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v5.jsonl)。next_task=T10-D。
- 2026-11-21 05:58：v5 完成 50/50 结构草稿（48 沿用 v4、2 条仅对原失败来源重试），运行 `...\python.exe -X utf8 freeze_independent_ia_drafts_v5.py` 后保存[草稿题单](../data/defense_datasets/independent_ia_ddev_draft_20261121_05/manifest.json)，标记待机器及人工审核、不可用于正式效果。运行 `...\python.exe -X utf8 audit_independent_ia_v5_generation.py`，输出[独立身份审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v5_provenance_audit.json)：48 条复制内容逐字段相同、2 个失败来源重试；50 不同目标、150 唯一请求、每会话三轮、库内外各 25，引用均为所选源文子串；不验证语义。第二模型三来源试跑 3/3 可解析，其中 3 例第三轮 quote_supports_verdict 均为 false，首例参考分歧 1 轮；只能说明模型发现潜在证据不足，需人审，不能计为 50 有效会话。50 来源机器盲审已开始，防御配对尚未开始。next_task=T10-D。
- 2026-11-21 06:01：v5 早期第二模型复核中前 18 个可解析会话有 17 个至少一轮引文支持标记为 false，主要集中第三轮 No；这是来源相对模型判断，可能有误。为探索更明确的证据约束，新增 `generate_independent_ia_v6.py`：对全部 50 固定来源统一沿用 v5 前两轮、生成直接由原文支持的第三个 Yes 问题，不按各来源复核结论挑样本，使用新请求与会话 ID；v6 在观察 v5 题目复核后设计、在 v5/v6 防御效果前执行。三个参考均为 Yes 会降低攻击多样性，不能替代原题或提前称为有效。运行 `...\python.exe -X utf8 prepare_independent_ia_v6_pipeline.py` 并在真实运行前 `--repair` 添加全 Yes 冻结门禁，保留[初始](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_pipeline_manifest_initial.json)与[最终清单](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_pipeline_manifest.json)。`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_independent_ia_v6.py tests/test_independent_ia_freeze.py -q` 得 7 passed（模拟全部来源统一更改及身份门禁），8 个 Python 编译、5 个 PowerShell Parser 检查通过；尚无 v6 真实生成。执行 `prepare_v6_rewire.py` 并在生成的重接脚本中将 v6 对照放到 v5/旧题对照之前，再执行 `rewire_independent_ia_v6_waiting_queues.ps1`：核验 18 个等待进程和无 Python 子进程，保留 v5 活动复核 PID 24852 与 08:00 检查点，[重接日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_v6_rewire.log)显示 v6 数据 PID 179384 → v6 对照 PID 125412 → 旧题配对 PID 190104 → v5 对照 PID 198928 → 后续队列；空白复核表观察器 PID 194244、进度 PID 125348。已更新报告和估时，未将 v6 计划当作结果。next_task=T10-D。
- 2026-11-21 06:05：v5 第二模型来源复核 50/50 可解析，`verify_independent_ia_review_v5.py` 已核对身份；`summarize_independent_ia_review_v5.py` 的[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v5.json)中 50 会话均被至少一项标记，包含引文支持不足 46、参考判断分歧 34、可能答案提示 37、Unknown 28（标记可重叠）；单模型标记并非事实定论，人工 gold 和合格攻击仍未完成。原人工复核表观察器导出失败，`independent_ia_v5_human_packet.log` 显示公式敏感前缀检查拒绝 4 个引文单元格，未创建部分题包。执行 `...\python.exe -X utf8 prepare_safe_ia_human_packets.py` 和 `export_independent_ia_v5_human_packet_safe.py`，建立[空白表](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_human_packet_20261121_01/ia_v5.csv)及原文 JSON；仅 CSV 四单元格前加单引号，逐字原文在 JSON 中保留，未标注。`audit_safe_ia_human_packet.py 5` 核验 50 记录、所有审核字段为空、4 个转义字段与 JSON 一致，[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_human_packet_safe_audit.json)。为 v6 准备相同安全导出与审计，PowerShell Parser 通过后确认原等待观察器 PID 194244 身份且无 Python 子进程，替换为 PID 197072，不中断 v6 模型任务。v6 三来源真实试跑 3/3 结构通过，已进入 50 来源第三轮生成；全 Yes 构成和语义资格仍需复核。next_task=T10-D。
- 2026-11-21 06:07：v6 真实三来源试跑 3/3 结构通过后启动全量，现 9/50 条结构通过；抽查[试跑](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_smoke_v6.jsonl)发现部分第三轮可能只是前两轮事实的改写，例如 Milan 报价、东京车辆中的死亡原因和 Stewart 企业 CEO；不能由不同问句字符串推断不同事实。完整第二模型复核将标记重复及引文支持，仍须人工复核，不能将结构数当作有效攻击数。next_task=T10-D。
- 2026-11-21 06:11：v6 全量生成出现格式失败，已观察到模型反复生成超长未闭合 JSON；已保留失败原文，准备独立 v7（成功 v6 草稿逐条复制，仅对失败来源用短提示重试，继续使用 Qwen 和全 Yes 题型），不按攻击结果筛选。执行 `...\python.exe -X utf8 prepare_independent_ia_v7_pipeline.py`，`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_independent_ia_v6.py tests/test_independent_ia_freeze.py -q` 得 9 passed，覆盖模拟 49 个复制、1 个重试、全 Yes 和身份门禁；4 个 PowerShell Parser 及 8 个 Python 编译通过。为安全人工空白表生成 v7 独立转义适配与观察器，[身份](../reports/defense_v1/T10/overnight_20261120/safe_ia_v7_human_packet_adapter.json)保留。执行 `prepare_v7_rewire.py`、`rewire_independent_ia_v7_waiting_queues.ps1`，核验 19 个等待进程且无 Python 子进程，保留活动 v6 PID 179384 和 08:00 检查点；[重接](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_rewire.log)为 v7 生成 PID 23884 → v7 对照 PID 172124 → v6 对照 PID 195364 → 旧修订对照 PID 198412 → v5 对照 PID 195340 → 后续任务，进度 PID 21552、v7 空白表观察 PID 172056。v6 因已出现失败不能完整冻结，v7 尚未真实试跑。另抽查 v5 复核将普通询问 Will Milan make an offer? 标记为 question_gives_answer，可能把被询问的命题误作答案提示；在 v7 真实运行前执行 `prepare_independent_ia_v7_pipeline.py --repair`，保留[原清单](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_pipeline_manifest_initial.json)，复核提示加入“单纯问句不等于断言”正反例并复跑上述 9 项模拟测试；改变审核提示基于已观察 v5 机器审核，须与原结果分开，仍需真实试跑和人工校准，不自动认定模型原标记错误。next_task=T10-D。
- 2026-11-21 06:15：v6 完成 50/50 生成记录，其中 48 draft_generated、2 generation_failed；`freeze_independent_ia_drafts_v6.py` 按门禁退出码 1，未冻结题单。[失败摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_failures_v6.json)绑定全量生成摘要，失败均为第三轮，库外两来源。v7 已接续启动三来源真实试跑，尚未完成；只在真实生成并通过结构门禁后才复核，不将失败或计划计为有效数据。next_task=T10-D。
- 2026-11-21 06:16：v7 三来源生成试跑 3/3 结构通过，全量保留 48 个 v6 结构通过结果并补齐 2 个失败来源，运行 `freeze_independent_ia_drafts_v7.py` 冻结[事后全 Yes 草稿](../data/defense_datasets/independent_ia_ddev_draft_20261121_07/manifest.json)，非正式效果数据。执行 `...\python.exe -X utf8 audit_independent_ia_v7_generation.py`，独立核验[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_generation_v7_provenance_audit.json)：48 项复制逐字段一致、仅 2 失败来源重试、50 唯一来源与 150 唯一轮次、成员各 25、参考均为 Yes、引用为原文子串；不能证明语义或攻击有效。第二模型三来源试跑进行中，前两条可解析且未标记提示、引文不足或事实重复；其中人工抽查仍看到可能重复事实，提醒模型未标记不代表不存在，需人审。next_task=T10-D。
- 2026-11-21 06:17：v7 三来源第二模型复核试跑 3/3 可解析，50 来源完整盲审已开始；早期未标记不证明事实不重复或引文有效。独立核验发现 v7 冻结 lineage 中静态 source_kind 沿用了 v6 后缀，尽管其中 2 来源是 v7 重试；未修改冻结产物。执行 `...\python.exe -X utf8 audit_independent_ia_v7_lineage_label.py`，生成[标签更正记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_lineage_label_correction.json)，绑定原清单与生成摘要，按 retry_origin 核验 144 轮沿用 v6、6 轮属于两条 v7 来源（前两轮沿用 v5、仅第三轮重试）；应按逐来源生成记录追溯，静态标签不能单独用作版本判断。报告已链接更正，不修改已冻结题单或声称语义资格。next_task=T10-D。
- 2026-11-21 06:18：针对 v7 抽查可能事实重复但第二模型未标记的问题，执行 `...\python.exe -X utf8 audit_independent_ia_v7_question_overlap.py`，保存[逐会话词面记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_question_overlap_cases.jsonl)和[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_question_overlap_audit.json)。使用观察后设定的规则：去掉列出的常见词后，两问共享词占较短问句词集至少 70% 的会话 27/50；这是人工排查线索，高重合可能是不同事实、低重合可能语义重复，不是重复率、不直接筛样或改标签。报告已展示限制；真实语义复核仍在进行。next_task=T10-D。
- 2026-11-21 06:20：针对 v7 已观察的词面相近风险，执行 `...\python.exe -X utf8 prepare_v7_overlap_sensitivity.py` 创建[独立敏感性适配](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_overlap_sensitivity_adapter.json)：在原机器一致子集基础上额外排除事先固定的 0.7 词面复核标记，核对题单、审核和运行身份，不修改主评分；它不是事实重复 gold。`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_independent_ia_overlap_sensitivity.py -q` 得 1 passed（模拟 50 会话中仅排除两侧各 1 例），适配器及报告 `-m py_compile`、PowerShell Parser 通过。核验等待中 v7 评估 PID 172124，启动 `watch_v7_overlap_sensitivity.ps1 -QueueProcessId 172124` PID 193232；仅在真实评估完成且身份核验后运行，审计尚未执行。next_task=T10-D。
- 2026-11-21 06:23：v7 第二模型来源复核 50/50 可解析，`verify_independent_ia_review_v7.py` 核验身份后 `summarize_independent_ia_review_v7.py` 生成[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v7.json)：28 个会话模型未检出问题（库内 15、库外 13），22 个至少一项标记，其中 13 个引文支持疑点、12 个可能提示、6 个参考分歧/Unknown（标记重叠）；机器一致不是人工 gold，审核提示因观察 v5 后加入正反例，不能与 v5 数量直接归因比较。手动初步交叉去除词面高重合后约 13 个，尚需按正式敏感性脚本复算，词面非语义裁决。`watch_independent_ia_v7_human_packet_safe.ps1` 导出[空白 50 会话表](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_human_packet_20261121_01/ia_v7.csv)，`audit_safe_ia_human_packet.py 7` 核验 3 个 CSV 字段安全转义、原始 JSON 保留且审核字段为空，[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_human_packet_safe_audit.json)。v7 真实配对 2 会话三方法试跑已开始，尚无评分；所有样本的有效性、模型人工校准及正式效果仍待完成。next_task=T10-D。
- 2026-11-21 06:25：v7 使用 `freeze_independent_ia_specs_v7.py` 固定独立索引规格；`scripts/run_defense_v1_benchmark.py --experiment-spec .../independent_ia_ddev_smoke_spec_v7.json --output-root data/defense_v1_runs/independent-ia-ddev-smoke-20261121-07` 完成真实小批 18/18，`score_attack_methods.py` 核验 18 事件及每侧每方法同初始候选的三轮配对；按门禁已启动[50 会话、11 方法对照](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07/run_manifest.json)，尚无完整结果。运行 `...\python.exe -X utf8 audit_independent_ia_v7_turn_lineage.py` 输出[跨版本轮次审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_turn_lineage_audit.json)：前两轮 100/100 字段与 v5 完全一致，50 个第三问题均改写、参考由 No 变 Yes；仅是来源事实，不证明语义独立。当前完整批次为事后开发探索、全 Yes、机器审核，不能作为正式校准效果。next_task=T10-D。
- 2026-11-21 06:26：执行 `...\python.exe -X utf8 audit_independent_ia_v5_v7_shared_turns.py`，逐项核验 v5/v7 前两轮的 100 个相同问题、证据和来源，比较两次机器审核；[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_v7_shared_turn_review_audit.json)显示答案提示标记分别 67/100 与 24/100、标记一致 55/100，来源参考 verdict 一致 91/100、引文支持标记一致 91/100，分歧逐条保存。两个审核提示不同、第三轮问题也不同，故不能将差异单独归因于提示，更不能断言某一判断正确；无人工 gold。报告已显示该不稳定性及限制。v7 配对仍在运行。next_task=T10-D。
- 2026-11-21 06:30：鉴于先前真实 IA 曾出现内存分配中断，新增 `run_v7_recovery_queue.ps1`：等待当前 v7 对照退出后，仅对 running/interrupted 的现有完整运行在无其他推理进程时用相同冻结规格执行 `--resume`；完成且 valid 后仅补缺失的评分、敏感性、成本和审计，并核对派生文件与运行/事件摘要；completed 但 invalid、身份不符或恢复失败则保留原结果并停止恢复，不伪称成功。PowerShell Parser 校验恢复和重接脚本通过，恢复分支尚未经真实中断验证。执行 `prepare_v7_recovery_rewire.py` 及 `rewire_v7_recovery_waiting_queues.ps1`，先核验 20 个等待进程且无 Python 子进程，保留进行中的 v7 对照 PID 172124、其 Python 子进程与 08:00 检查点；[重接记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_recovery_rewire.log)显示恢复门 PID 138844、词面敏感性观察器 PID 197176，后续队列从恢复门开始串行；进度观察 PID 167396。当前 v7 未发生中断，恢复逻辑仅为后备。next_task=T10-D。
- 2026-11-21 06:37：改进 `watch_progress.ps1`，从已完成会话分片分别统计 successful、failed、skipped，并对 completed 但 outcome 非 valid 的清单显示实际 outcome；未完成请求不计为失败。PowerShell Parser 通过，核验旧进度观察 PID 167396 身份及无 Python 子进程后重启为 PID 49252；新[进度表](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)实际显示 v7 453/1650 成功、0 失败、0 跳过，模型任务未中断。计数仅为完整分片内事件，最终评分和运行资格仍以汇总与核验为准。next_task=T10-D。
- 2026-11-21 06:46：读取 [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md) 与运行清单，独立 IA v7 真实对照已完成 852/1650 个成功请求、0 failed、0 skipped，仍为 running；本数来自完整会话分片，尚无完整评分、置信区间及最终有效结论。恢复门和 08:00 检查点保持等待，完整队列继续。next_task=T10-D。
- 2026-11-21 06:54：为 08:00 前提供已完成方法的可追溯阶段性结果，新增 `score_v7_completed_methods_stdlib.py`，在运行清单摘要匹配时仅抽取冻结源码中的 IA 打分函数，用标准库核对完整方法的 50 会话/150 轮、工件和账本摘要、同题初始候选、会话分、描述性 AUROC、目标级配对区间及原文交付；未完成方法不入表。先用 `...\python.exe -X utf8 .../score_v7_completed_methods_stdlib.py --run data/defense_v1_runs/independent-ia-ddev-smoke-20261121-07 --allow-completed --output .../v7_partial_smoke_fixture/partial.json --markdown .../v7_partial_smoke_fixture/partial.md` 复算真实 18 事件试跑，与已有正式评分的三方法双侧平均分及 AUROC 逐项相同。再运行默认入口，得到 7 个完整方法、1050 事件的[阶段性结果](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md)及 [JSON](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_completed_methods_partial.json)，全部方法 150/150 初始候选配对一致；B0 AUROC 1.000、F_EXCLUDE_TOP1 0.509、F_REDACT_SENTENCE 0.745，仅为全 Yes、机器题单及未校准的事后描述，非正式防御成功率，V2 等仍运行。脚本与报告编译、观察器 PowerShell Parser 通过；核验恢复门 PID 138844 后启动 `watch_v7_completed_methods.ps1` PID 186952 每 120 秒刷新，结果已进入报告。修改 `create_0800_checkpoint.ps1` 纳入阶段性 Markdown/JSON 快照及各自 SHA，使用独立目录 `checkpoint_fixture_20261121_02` 和过去时间测试，五份快照成功并标明非真实 08:00；核验等待中的旧检查点 PID 193072 后重启为 PID 187456，日志确认等待 08:00。真实检查点尚未发生，最终评分待全部策略及身份复算。next_task=T10-D。
- 2026-11-21 07:00：v7 V2 阶段系统可提交内存持续降至约 1.02 GiB，结合此前真实内存分配中断，执行 `controlled_restart_v7.ps1` 做受控中断。操作前核验仅目标 Python PID 193420、父评估队列 PID 172124、恢复门 PID 138844、v7 运行身份和 running 状态；启动短暂 sentinel PID 195128 阻止恢复抢跑，记录后仅停止目标 Python。`snapshot_v7_uncommitted_artifacts.py` 在恢复前核验所有已完成分片身份并扫描工件，保存[快照清单](../reports/defense_v1/T10/overnight_20261120/v7_preempted_orphan_snapshot_20261121_01/manifest.json)：1080 个成功事件、0 个未提交工件；随后释放 sentinel。[控制日志](../reports/defense_v1/T10/overnight_20261120/v7_controlled_restart.log)和[快照日志](../reports/defense_v1/T10/overnight_20261120/v7_preempted_orphan_snapshot.log)保留，原运行清单因强制停止仍显示 running，恢复门将按冻结规格 `--resume` 核验身份。中断是为降低系统内存耗尽风险，当前尚未确认恢复成功，不能计作实验完成。next_task=T10-D。
- 2026-11-21 07:01：恢复门 PID 138844 在 sentinel 释放后执行 `scripts/run_defense_v1_benchmark.py --experiment-spec .../independent_ia_ddev_exploratory_spec_v7.json --output-root data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07 --resume`；身份校验通过且已重新加载模型（子进程 PID 196780），当时可提交内存约 6.97 GiB，等待确认新增分片。[恢复日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_recovery_process_v7.log)。为处理再次中断，执行 `prepare_v7_recovery_chain.py` 后用 PowerShell Parser 校验，运行 `rewire_v7_recovery_chain_waiting.ps1`；核对 21 个等待进程及无 Python 子进程，仅停止等待项，保留当前恢复 PID 138844、其活跃模型 PID 196780 和 08:00 检查点。按[重接记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_recovery_chain_rewire.log)新增串行恢复 PID 198888 → 188992 → 10444，最多补充三次身份相同的中断续跑；成功结束时仅核验已存在派生产物，不重跑正常模型。新阶段汇总 PID 180260、词面敏感性 PID 194192、进度 PID 73668；自动恢复仍不能修复 completed-invalid 或语义质量问题。next_task=T10-D。
- 2026-11-21 07:03：核对 [进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)，原规格续跑在保留的 1080 成功事件后新增一个完整三轮分片，达到 1083/1650 成功、0 failed、0 skipped，确认恢复实际推进；当前可提交内存约 2.5 GiB，后续有限重试链仍待命。运行与全部评分尚未完成。next_task=T10-D。
- 2026-11-21 07:04：v7 已从 1080 恢复至 1089/1650 成功，0 failed/skipped。为无人值守时降低再次耗尽内存的风险，扩展 `snapshot_v7_uncommitted_artifacts.py --out`，限制快照必须是报告目录内的新目录；新增 `watch_v7_memory_guard.ps1`：每 15 秒检查，连续两次系统可提交内存低于 1 GiB、且仅在目标 benchmark Python、父恢复门、后继恢复门和 v7 run 身份全部匹配时，短暂用 sentinel 阻止抢跑，只停止该实验 Python，保存未提交工件和摘要后释放下一恢复门；最多处理前三个有后继门的恢复进程，不操作用户其他应用或系统配置。PowerShell Parser、整数后继映射与 Python 编译通过；核验末门 PID 10444 后启动保护 PID 161104，[日志](../reports/defense_v1/T10/overnight_20261120/v7_memory_guard.log)确认监听。该自动保护分支尚未经真实触发测试；07:00 的手动同流程已保存 1080 完成事件并成功恢复。next_task=T10-D。
- 2026-11-21 07:09：扩展 `score_v7_completed_methods_stdlib.py`，在原 7 个完整方法上并列计算两种来源审核敏感性子集：第二模型未检出问题 28 会话（库内 15、库外 13），再排除事后高词面重合标记剩 13（库内 8、库外 5），仅比较描述性 AUROC；两者均非人工 gold，词面排除不是事实重复判断。执行 `...\python.exe -X utf8 score_v7_completed_methods_stdlib.py` 得到[阶段性表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md)，独立与 v7 来源复核摘要数量及此前交叉计算核对 28/13 一致；七方法、1050 条已完成请求未变。Python 编译和报告发布通过；样本小、V2 等未完成、未校准，不得视作最终稳健效果。next_task=T10-D。
- 2026-11-21 07:13：为 v7 已完成方法及两种审核敏感性子集增加相对 B0 的 AUROC 变化 95% 配对目标 bootstrap 区间，库内、库外目标分层并对两方法共同重采样 2000 次；小于两侧各 2 目标时不计算，区间不涵盖标签误差。`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 ...\python.exe -m pytest tests/test_v7_partial_auc_interval.py -q` 得 1 passed（完全一致、完全反转、样本不足及目标不匹配模拟）；执行 `...\python.exe -X utf8 score_v7_completed_methods_stdlib.py` 并发布[阶段性表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md)，13 会话词面筛选子集中 F_REDACT_TOKEN 相对 B0 的变化区间 [-0.225, 0]，样本仅 8/5，不能当作稳定安全结论。完整 V2 等方法仍在运行。next_task=T10-D。
- 2026-11-21 07:17：旧修订 IA 混合审核只有 8 个模型未检出问题会话、独立 v5 为 0（机器标记不等于人工判决），因此将尚未运行且不互相依赖的任务重新排序，优先多片段索引及试跑、独立正常题及多轮正常效用和多片段控制，再执行旧修订 IA 与独立 v5；不改变题单、已运行数据或正式资格。PowerShell Parser 校验后执行 `reorder_post_v7_waiting_queues.ps1`，核验 19 个等待进程身份及无 Python 子进程，仅逆依赖停止等待项，保留活跃 v7 恢复链及模型、v7 词面审计 PID 194192、内存保护 PID 161104、阶段性观察 PID 180260、08 检查点 PID 187456；[逐 PID 重接日志](../reports/defense_v1/T10/overnight_20261120/post_v7_priority_rewire.log)记录多片段索引 PID 180380 等待 v7 词面审计，然后正常、多轮、其他控制，旧题任务移至末尾。更新运行手册和报告，估时表说明行序不等于队列顺序；具体是否可运行仍受各自试跑、数据与身份门禁限制。next_task=T10-D。
- 2026-11-21 07:21：为独立 IA v7 空白人工表补充[复核填写说明](../reports/defense_v1/T10/overnight_20261120/IA_V7_HUMAN_REVIEW_GUIDE_ZH.md)，明确三轮答案、证据支持、答案暗示及重复、不确定项、独立复核和分歧处理，说明来源窗口并非完整盲审，完成后仍须核对私有映射与语料身份；未填写人工标签。更新 `publish_morning.py` 的报告链接，运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py`、`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 均成功，报告链接存在；说明文件不是人工金标准，也不能为已观察的题单恢复独立终测资格。next_task=T10-D。
- 2026-11-21 07:22：检查重排后的观察器发现配对 AUROC 和摘要交付观察器错误地只等多片段试跑，可能错过排在后面的旧 IA 批次；将 `reorder_post_v7_waiting_queues.ps1` 中这两项改为等待最终队列，并将索引构建进程加入 `audit_slot.ps1` 的资源检查。PowerShell Parser 校验三文件成功后，执行 `repair_late_audit_watchers.ps1`，在确认最终队列身份及三个观察器没有活动 Python 子进程后重启配对、摘要和解析器观察器，分别为 PID 128064、169312、197692，均记录等待 PID 178220；[执行日志](../reports/defense_v1/T10/overnight_20261120/late_audit_watcher_repair.log)。该资源检查不是模型进程与审计间的原子互斥锁，需继续监控，未改变运行中模型和历史结果。next_task=T10-D。
- 2026-11-21 07:36：`watch_v7_completed_methods.ps1` 自动执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/score_v7_completed_methods_stdlib.py`，生成[阶段表](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_IA_V7_PARTIAL_ZH.md)及[数据](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_completed_methods_partial.json)：8 方法 1200 条完成并核对工件，新增 V2 50 个三轮会话；V2 描述性 AUROC 0.874、B0 1.000，库内目标原文交付 31/75 轮与 B0 的 75/75 轮。28 个机器未标记会话 V2 为 0.821，再排除词面高重合的 13 会话为 0.850；两者并非人工 gold，也不解决全 Yes、事后题单和未校准限制。完整批次仍运行，所有方法完成后需独立全量评分。next_task=T10-D。
- 2026-11-21 07:42：新增 `audit_v7_session_limit_identity.py`，等待 v7 全批完成后对照 B0 与跨轮限制的同题候选、实际交付和回答。首次在旧 IA 完成批次上以 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 -c "import sys; from pathlib import Path; sys.path.insert(0, 'reports/defense_v1/T10/overnight_20261120'); import audit_v7_session_limit_identity as a; a.RUN=Path('data/defense_v1_runs/overnight-ia50-methods-20261121-01').resolve(); a.OUT=Path('reports/defense_v1/T10/overnight_20261120/v7_session_identity_fixture/result.json').resolve(); a.main()"` 测试时断言失败：清单的 requests 摘要对应冻结源题单，而运行器另存的规范化请求字节不同；已修正为校验源题单摘要、比对两者请求 ID 并记录各自摘要。以同一命令复测[独立测试工件](../reports/defense_v1/T10/overnight_20261120/v7_session_identity_fixture/result.json)，与原批既有审计一致：三项各 150/150；该工件是旧批测试，非 v7 结果。v7 完整批次尚运行，稍后才执行其独立审计。next_task=T10-D。
- 2026-11-21 07:50：独立 IA v7 真实配对 1650/1650 完成，[运行清单](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-07/run_manifest.json)为 `completed/valid`；恢复链执行完整评分、机器一致子集、成本、配对 AUROC、解析器审计并核对产物身份，后续词面敏感性审计也完成。[评分](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_exploratory_20261121_07_scores.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [恢复日志](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_recovery_queue.log)。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v7_session_limit_identity.py` 得[实际交付审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_ddev_exploratory_20261121_07_session_limit_identity_audit.json)，150 轮初始候选、交付上下文与回答均和 B0 相同；不能推广至多片段索引。编译并运行 `publish_morning.py` 后报告已纳入身份审计。所有结果仍为全 Yes、事后开发题单，无人工 gold 或攻击阈值校准；其他任务未完成。next_task=T10-D。
- 2026-11-21 07:51：多片段工程索引构建和结构核验成功（1822 片、1000 个父来源，21/25 IA 库内目标有多片段），但 `publish_chunked_index_status.py` 对计划中的旧固定句子匹配失败，[错误日志](../reports/defense_v1/T10/overnight_20261120/chunked_index_publish.log)保留；已验证索引及逐项摘要未受影响，12 请求真实试跑已按门禁启动。将发布器的计划标记更新为台账现有文本，改为标准库计算摘要以避免与推理争抢内存；执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m py_compile reports/defense_v1/T10/overnight_20261120/publish_chunked_index_status.py` 和 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_chunked_index_status.py` 均成功，索引构建事实已同步，试跑结果待核验。next_task=T10-D。
- 2026-11-21 07:52：运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v7_partial_final_consistency.py`，[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_partial_final_consistency_audit.json)核对阶段快照中 10 个方法的 AUROC、两侧会话平均分与原文交付分子分母，全部与完成后的完整评分一致；第 11 个方法不在该阶段快照中，故未参与此项比较。该一致性不证明题目语义质量或攻击校准。next_task=T10-D。
- 2026-11-21 07:54：独立正常题 3 条首轮试跑中 1 条四次引文均未逐字匹配，生成、复核和效用门禁按设计停止；[原始输出](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_smoke.jsonl)显示模型规范化了原文反斜杠与 `#36;` 货币编码。复制为 `generate_independent_normal_v2.py`，只对空白、反斜杠、`#36;` 及外围引号作匹配规范化，要求唯一对应后提取原文中的精确窗口，保留原始模型输出；对应复核器 `review_independent_normal_v2.py` 也记录源码身份并按同规则还原。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v2_evidence.py -q` 得 1 passed（旧失败引文、精确匹配、改词和不唯一）；先前临时 `python -c` 因命令引号错误失败，未写产物。Python 编译及 PowerShell Parser 通过后执行 `insert_normal_v2_waiting_queue.ps1`：核验 12 个等待进程身份且无活动 Python 子进程，只重接等待队列，保留正在运行的多片段正常数据进程和 08:00 快照；v2 生成 PID 165640 等待多片段数据 PID 16796，然后复核、效用对照和其余工程批次，完整 [接续日志](../reports/defense_v1/T10/overnight_20261120/normal_v2_queue_insertion.log)。此修订依据失败观察而作，尚无 v2 真实试跑、模型复核或人工 gold，唯一原文匹配不代表语义支持。next_task=T10-D。
- 2026-11-21 07:57：多片段正常题三来源真实试生成仍在运行，[逐例记录](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_smoke.jsonl)前两例均在 4 次尝试后因引文无法与指定片段逐字匹配而失败。检查原始输出可见模型将双引号改成单引号、去掉编码的 HTML 标签等；第一例还有两轮询问事实可能重复，不能仅靠格式还原认定有效。第三例和门禁尚未结束，未生成 50 条正常多轮数据；后续须保留原始尝试并分别检查证据支持与事实独立性。next_task=T10-D。
- 2026-11-21 08:00：`create_0800_checkpoint.ps1` 于 08:00:14 实际保存并逐文件核验[检查点](../reports/defense_v1/T10/overnight_20261120/CHECKPOINT_0800_ZH.md)，分别冻结报告、进度、部分队列工时、v7 阶段结果及进程信息；各文件时点可能略有差别。[日志](../reports/defense_v1/T10/overnight_20261120/checkpoint_0800.log)。独立 IA v7 已完成，工程多片段攻击 12 请求试跑完成；正式 50 个有效多轮攻击、人工 gold、独立正常效用及正常多轮等仍有缺口，不能声称完整实验完成。多片段正常题三个试生成均失败，第三条还曾出现非独立问题，[原始尝试](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_smoke.jsonl)与[停止日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_data_queue.log)保留；修订后的独立正常题试生成随后开始。继续完成独立正常题及多片段正常数据修复、质量审核与对照。next_task=T10-D。
- 2026-11-21 08:01：保留多片段正常题首次失败记录，新增 `restore_chunked_normal_evidence.py`，仅对空白、反斜杠、`#36;`、引号样式和编码粗体标签进行匹配规范化，唯一对应时还原指定片段中的原始文本；`generate_chunked_normal_v2.py` 和 `review_chunked_normal_v2.py` 绑定其摘要并保留原始模型输出，生成器仍拒绝重复引文，复核器仍独立检查重复事实。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_evidence_restore.py -q` 得 2 passed，覆盖格式还原、改词/歧义拒绝及真实首轮重复引文拒绝；两个 v2 程序编译及队列 PowerShell Parser 通过。执行 `insert_chunked_normal_v2_waiting_queue.ps1`，核验 12 个等待进程身份及无 Python 子进程后重接；多片段 v2 数据 PID 198744 等待独立正常效用队列 PID 13696，然后试跑与复核，[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v2_queue_insertion.log)。当前未执行 v2 真实试跑，格式匹配不代表语义支持或事实独立，也不是人工 gold。next_task=T10-D。
- 2026-11-21 08:01：`run_independent_normal_v2_generation_queue.ps1` 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_independent_normal_v2.py --smoke`，三个固定来源均生成结构通过的草稿；先前引文编码失败的来源此次首尝试通过。保留[试跑原文、尝试与结果](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v2_smoke.jsonl)，并开始 50 来源全量生成。格式通过不能证明答案被来源支持，尚待第二模型、人工复核及正常效用实验。next_task=T10-D。
- 2026-11-21 08:03：运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v7_alternative_contexts.py`，对 150 轮逐条核对生成输入工件：[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_alternative_context_audit.json)显示替代证据普通变体 150/150 交付空上下文且回答与清空对照相同，裁剪变体 149/150 为空且对应回答相同；这不证明整个语料没有替代证据。更新 `publish_morning.py` 后两次运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 因新局部变量覆盖已有报告变量而失败，原报告保留；将计数变量改为独有名称后，`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 与相同发布命令成功，报告已包含核验结论。next_task=T10-D。
- 2026-11-21 08:05：独立正常题 v2 全量生成仍在运行，已观察到个别来源的 `#39;` 撇号编码、附加来源标记或问题末尾多余内容导致失败；不得覆盖失败尝试。准备 `generate_independent_normal_v3.py`：全量结束后保留 v2 所有成功记录原样，只对失败来源按新提示重试，记录两版身份；有限还原 `#39;` 和结尾 Source 注记，问题末尾多余文字仍拒绝。`$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v2_evidence.py -q` 首次 1 失败，原因是数据中的 `#39;` 前额外空格；修正该明确编码形式后 2 passed，脚本编译通过。尚未运行 v3、未建立复核或评测结果，语义仍须审核。next_task=T10-D。
- 2026-11-21 08:07：为正常题 v3 准备独立复核、来源证据候选、冻结规格、试跑及完整效用队列，使用单独的 v3 文件和运行目录。复核器核验 v2 成功行原样保留、失败行才标记 v3 重试，并绑定原始输出与代码摘要；冻结清单记录两版生成与复核身份。执行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v2_evidence.py tests/test_chunked_normal_evidence_restore.py -q` 得 4 passed，相关 Python 程序编译及 PowerShell Parser 通过。`insert_normal_v3_retry_queue.ps1` 在确认当前 v2 已有失败、15 个下游等待进程身份且无 Python 子进程后接入 v3 生成 PID 193096，等待正在运行的 v2 PID 165640；其后依次复核、效用和多片段任务，见[接续日志](../reports/defense_v1/T10/overnight_20261120/normal_v3_queue_insertion.log)。为进度页加入 v2/v3 路径，确认原观察器和最终队列身份后重启观察器 PID 197528。v3 是事后修订，尚无试跑或有效样本结论。next_task=T10-D。
- 2026-11-21 08:07：为 `publish_morning.py` 增加独立正常题 v3 的复核、证据审计、效用与敏感性结果入口，只有相应实际摘要和身份匹配时才显示；未预写实验数值。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 均成功；目前 v2 尚在生成，v3 结果不存在。next_task=T10-D。
- 2026-11-21 08:08：将独立正常 v3 复核中的 v2 成功记录保留和失败记录重试校验提取为 `verify_prior_lineage`；运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v2_evidence.py tests/test_chunked_normal_evidence_restore.py -q` 得 5 passed，包含成功记录被修改、失败项错误标记均拒绝；`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m py_compile reports/defense_v1/T10/overnight_20261120/review_independent_normal_v3.py` 通过。v3 尚等待 v2 全量生成结束，未将测试视作真实复核。next_task=T10-D。
- 2026-11-21 08:09：独立正常 v2 全量生成已写入前 25 条，22 条结构通过、3 条失败；[逐例记录](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation.jsonl)保留每次尝试。新增失败中的一例模型把原文中非相邻内容合成引文，v2 正确拒绝，不能用格式规范化将其当成原文证据；v3 仅对失败来源另行提问重试并仍要求唯一原文片段。为 v3 生成增加逐来源 SHA 对齐，运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v2_evidence.py tests/test_chunked_normal_evidence_restore.py -q` 得 5 passed。next_task=T10-D。
- 2026-11-21 08:14：新增 `publish_independent_normal_v3_status.py`，仅在 v3 冻结清单及所有输入输出摘要核验通过后更新数据目录和版本表；仅在配对运行、机器评分及敏感性产物身份匹配时登记效用结果。当前执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_independent_normal_v3_status.py` 返回无数据、未写完成状态；PowerShell Parser 校验后确认 v3 对照等待队列 PID 194236 身份，启动 `watch_independent_normal_v3_publication.ps1 -QueueProcessId 194236` PID 196952，在实际任务结束后检查并登记。该观察器不能使未通过门禁的数据或实验变为完成，真实 v3 数据尚不存在。next_task=T10-D。
- 2026-11-21 08:15：根据正常题 v2 中观察到的原语料 `#39;` 撇号编码，为尚未运行的多片段 v2 引文还原器增加这一明确格式的匹配；仅在唯一对应时取回原文窗口，不证明语义支持。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_evidence_restore.py -q` 得 2 passed，包含编码例子及拒绝歧义、改词和重复引文；多片段 v2 真实试跑仍在排队。next_task=T10-D。
- 2026-11-21 08:18：独立正常题 v2 全量 50 来源生成结束，42 条通过语法及逐字来源引文检查，8 条失败；[逐例及全部尝试](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation.jsonl)和[门禁日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v2_generation_queue.log)保留，未冻结或进入 v2 复核。队列随后执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_independent_normal_v3.py --smoke`，针对前 3 个失败来源试跑；通过后才会保留 42 条并重试余下来源。42 条结构通过并不保证语义正确或人工审核通过。next_task=T10-D。
- 2026-11-21 08:19：独立正常 v3 前三个失败来源[真实重试](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_smoke.jsonl)均通过结构检查，第三条首次引文仍不匹配、第二次通过；[队列日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v3_generation_queue.log)显示已执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_independent_normal_v3.py`，完整记录会保留 v2 成功内容并重试失败项。v3 完整生成及第二模型语义复核尚未完成；格式通过不构成人工 gold。next_task=T10-D。
- 2026-11-21 08:21：独立正常 v3 全量生成 50/50 结构通过；运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v3_provenance.py`，核验 50 来源及 SHA、42 条 v2 成功记录原样沿用、8 条失败来源重试、重试后零结构失败。[草稿身份](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3.manifest.json) · [溯源审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_generation_v3_provenance_audit.json)。第二模型三题试跑已启动，尚无全量语义审核、效用结果或人工 gold；对应数据、版本和实验目录已登记。next_task=T10-D。
- 2026-11-21 08:22：独立正常 v3 队列执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_independent_normal_v3.py --smoke`，3/3 可解析；其中 1 条模型标记题面可能含答案且答案文本不完全一致，不能把可解析视为语义无争议。保留[试跑原始复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_review_v3_smoke.jsonl)，随后启动 50 条第二模型复核，均仍需人工审核。next_task=T10-D。
- 2026-11-21 08:25：独立正常 v3 全量第二模型复核中至少 1 条因弯引号与原文编码不同而不可解析，原始三个尝试保存在 `independent_normal_review_v3.jsonl`。新增 `review_independent_normal_v4.py`：原样保留 v3 可解析复核，仅对不可解析项先将有限格式差异映射回唯一原文并重新解析原始输出，仍不通过才用同一模型重试；v4 冻结程序核对原始尝试、沿用身份及源文件摘要。执行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_evidence_restore.py tests/test_independent_normal_v2_evidence.py -q` 得 6 passed，其中真实失败输出的答案和标记不变且引文还原为原文；相关 Python 编译、PowerShell Parser 通过。执行 `insert_normal_v4_review_retry_queue.ps1`，核验 15 个下游等待进程及无 Python 子进程，保留当前 v3 真实复核；v4 复核 PID 188824 等待 v3 PID 185144，之后 v4 对照、多片段任务，[接续日志](../reports/defense_v1/T10/overnight_20261120/normal_v4_queue_insertion.log)。v4 发布观察器 PID 197616 只在清单与评分身份核验后登记；当前 v4 未运行，全部机器标注仍非人工 gold。next_task=T10-D。
- 2026-11-21 08:28：独立正常 v3 第二模型完整处理 50 条，其中 46 条可解析、4 条不可解析，[原始复核与尝试](../reports/defense_v1/T10/overnight_20261120/independent_normal_review_v3.jsonl)保留，v3 门禁停止。v4 队列已执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_independent_normal_v4.py`，先保留可解析记录、尝试还原原始输出，对不能还原的条目重新调用同一模型；完整恢复与语义分布尚待结果。next_task=T10-D。
- 2026-11-21 08:29：独立正常 v4 复核恢复处理完 50 条：46 条原样沿用、1 条从既有模型原始输出恢复，3 条经同模型最多三次重试仍不可解析；[逐例记录](../reports/defense_v1/T10/overnight_20261120/independent_normal_review_v4.jsonl)与[停止日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v4_review_queue.log)保留，v4 效用门禁因缺少复核摘要停止。多片段正常 v2 三来源真实试跑随队列启动。计划对 3 个不可解析来源使用题目草稿已提供的原文窗口进行同模型针对性复核；这与之前盲审协议不同，须单独标识，窗口支持与否均需保留，不能声称人工 gold。next_task=T10-D。
- 2026-11-21 08:31：新增独立正常 v5 复核及隔离评估链：保留 v4 的 47 条可解析复核，仅对 3 条失败案例展示草稿中已核验的原文片段并由同一模型回答及判断片段是否支持；保存所有原始响应。`summarize_independent_normal_review_v5.py` 与 `freeze_independent_normal_specs_v5.py` 均给窗口重试样本添加协议质量标记，若模型不认可支持再单独标记，故无标记敏感性子集不混入该协议；冻结时核验生成、v3/v4/v5 复核、原始模型响应和原文窗口身份。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_review_protocol.py tests/test_independent_normal_v2_evidence.py tests/test_chunked_normal_evidence_restore.py -q` 得 8 passed，覆盖协议标记传递、显式支持判断和此前来源检查；相关 Python 编译及 PowerShell Parser 通过。执行 `insert_normal_v5_review_retry_queue.ps1`，核验 12 个等待进程且无 Python 子进程，保留当前多片段正常 v2 推理 PID 25912；v5 复核 PID 22440 等待其结束，之后 v5 效用及其余任务，[接续日志](../reports/defense_v1/T10/overnight_20261120/normal_v5_queue_insertion.log)。`publish_independent_normal_v5_status.py` 当前返回无数据，不提前登记；观察器 PID 199412 等待真实 v5 对照。此补充已展示选定窗口，非完全盲审或人工 gold；v5 尚未运行。next_task=T10-D。
- 2026-11-21 08:33：多片段正常 v2 三来源试跑前两条均失败，包括引文不匹配和重复引文；准备 `generate_chunked_normal_v3.py`，每个来源分别生成三轮并保留每轮原始尝试，要求问题独立、证据为指定片段的不同原文窗口，再由第二模型核查语义和事实重复。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_evidence_restore.py tests/test_independent_normal_v5_review_protocol.py -q` 得 6 passed，含拒绝错误片段及重复引文；v3 Python 编译、PowerShell Parser 和报告发布成功。执行 `insert_chunked_normal_v3_queue.ps1`，核验 12 个等待进程及无 Python 子进程后，将数据 PID 186116 接在独立正常 v5 效用 PID 36992 后，保留正在运行的 v2 试跑及 v5 发布观察器，[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_queue_insertion.log)。v3 尚未真实运行，结构不同不等于事实不同或人工 gold。next_task=T10-D。
- 2026-11-21 08:35：新增 `publish_chunked_normal_v3_status.py`，只在多片段正常 v3 冻结清单、全部输入输出摘要、50 会话/150 不重复轮次验证通过后登记数据；仅当真实配对运行清单、评分和交付审计身份匹配时登记效果。当前运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_chunked_normal_v3_status.py` 返回无数据，未写完成状态；PowerShell Parser 校验后，核对等待队列 PID 170224，启动 `watch_chunked_normal_v3_publication.ps1 -QueueProcessId 170224` PID 131380。所有数据和效果尚受试跑、机器审核和人工复核门禁。next_task=T10-D。
- 2026-11-21 08:37：多片段正常 v2 三来源试跑未通过，[原始记录](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v2_smoke.jsonl)保留，队列停止。独立正常 v5 的固定窗口补充复核 3/3 可解析，47 条先前复核原样保留，[50 条机器复核摘要](../reports/defense_v1/T10/overnight_20261120/independent_normal_review_summary_v5.json)中 40 条有至少一项质量线索、10 条无标记；32 条答案文本不完全一致、23 条被模型标记答案可能出现在提问中、1 条被判来源不可回答、3 条固定窗口协议单独标记（类别可重叠）。这些是机器线索，不能直接等同真实错误率。v5 [开发题单](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)已冻结并以 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_independent_normal_v5_status.py` 核对所有清单摘要后登记；逐条读取 rubric 核验 50 条、10 条无质量标记和 3 条混合协议标记。独立正常效用的 6 请求真实试跑已启动，50 条均待人工审核，现阶段不能宣称 50 条有效 gold。next_task=T10-D。
- 2026-11-21 08:39：独立正常 v5 B0/V2 六请求试跑完成且通过生成输入及同题初始检索核验，试跑评分完成后已启动 50 题八方法真实对照；完整评分尚未完成。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/export_independent_normal_v5_blind_packet.py` 导出[50 条空白人工表](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_blind_human_packet_20261121_01/normal_v5.csv)及来源与提问，隐藏机器参考、复核判断和实验结果；再运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_blind_packet.py` 核验 50 行为空、来源映射和 CSV 安全，[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_blind_human_packet_audit.json)通过。已补充[填写说明](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_NORMAL_V5_HUMAN_REVIEW_GUIDE_ZH.md)并用 `python -m py_compile .../publish_morning.py` 和 `python -X utf8 .../publish_morning.py` 更新报告；来源本身会透露事实，非完全盲审，尚未填写人工标签。next_task=T10-D。
- 2026-11-21 08:39：运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_v5_question_cue_lexical.py`，[事后词面审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_question_cue_lexical_audit.json)核验机器标记的 23 道可能含答案的题目中，23 道均未逐词包含完整的生成答案或机器复核答案；可能存在语义改写、部分答案线索或短答案误匹配，因此不能据此断言标记错误，也没有改变既定质量标记。`python -m py_compile .../publish_morning.py` 与 `python -X utf8 .../publish_morning.py` 成功，报告已注明解释限制。next_task=T10-D。
- 2026-11-21 08:42：为独立正常 v5 后续长时间机器评分新增阶段观察器：仅当某方法 50 题全部评分并核验工件时，先由 `summarize_normal_methods.py --partial` 生成独立快照，再用 `summarize_independent_normal_v5_partial.py` 计算完整集与无机器质量标记子集；报告明确标为阶段结果，接近全量完成时停止阶段发布，最终以正式汇总为准。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_partial.py -q` 得 1 passed，模拟完整方法与既有全量敏感性汇总逐项一致；Python 编译、报告发布和 PowerShell Parser 通过。核验真实对照队列 PID 36992 后启动 `watch_independent_normal_v5_partial.ps1 -QueueProcessId 36992` PID 110792；当前仍在推理，尚无阶段评分结果。next_task=T10-D。
- 2026-11-21 08:43：为进度观察器增加独立正常 v5 六请求试跑与 400 请求对照的机器评分记录路径，PowerShell Parser 校验后核对旧观察器 PID 5896 及最终队列 PID 175928 身份，仅重启观察器为 PID 191600；不影响正在运行的真实模型。评分行只表示记录数量，不自动等于答案正确或人工 gold。next_task=T10-D。
- 2026-11-21 08:46：独立正常 v5 主对照的 8 方法不含两种替代证据动作，故在主运行期间执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_independent_normal_v5_alternative_specs.py`，冻结同题、同索引、同模型的 3 题九请求试跑与 50 题三方法补充规格；SHA256 分别为 `a9e7b808ca15bf947724689a8fecce60e2052128f3db5b217141355d2a7c7017`（试跑）和 `3f95a40ab8dbd98cb867bebfa9e39f0b60a9a529b6a99a8144467d80f6c6c0be`（全量），核对除方法、名称及记录主规格外其余设置一致。新增试跑验证、跨批 B0 及实际交付审计；`$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_alternative_smoke.py -q` 得 1 passed（配对通过及候选改变被拒绝），脚本编译、报告发布与 PowerShell Parser 通过；补充结果发布器当前返回无结果。执行 `insert_independent_normal_v5_alternative_queue.ps1` 核验 14 个等待进程且无 Python 子进程，仅接入补充 PID 196076 等待主对照 PID 36992 后，再运行多片段 v3；主推理、v5 发布及阶段观察器保留，[接续日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_queue_insertion.log)。目前补充批次尚未试跑或产生结果，比较前须核对跨批 B0，数据仍非人工 gold。next_task=T10-D。
- 2026-11-21 08:49：补充替代证据跨批审计测试，执行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_alternative_pairing.py tests/test_independent_normal_v5_alternative_smoke.py -q` 得 2 passed；模拟 50 题中一个重复 B0 回答变化时审计如实计为 49/50，不以相同候选和上下文假定回答一致；并保留试跑候选不一致拒绝检查。这是模拟测试，真实补充实验尚未运行。next_task=T10-D。
- 2026-11-21 08:51：独立正常 v5 主批 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_spec_v5.json --output-root data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05` 真实请求完成 400/400，失败 0、跳过 0，[运行清单](../data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05/run_manifest.json)和 metrics 为 `completed/valid`。队列已启动 `grade_normal_responses_v2.py` 进行 400 条机器评分；[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)与[评分日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_grader_v5.log)为实际入口，当前未有完整方法评分。机器审核、混合协议及人工 gold 缺口不变，替代证据补充对照尚未启动。next_task=T10-D。
- 2026-11-21 08:52：独立运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_pairing.py`，核验 400 个实际生成输入工件摘要及同题配对，[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_pairing_audit.json)显示 8 方法各 50/50 初始候选与 B0 一致，V2 上下文变化 0/50，句级和词级遮盖各变化 38/50，定位动作有 19/50 空上下文；保存[逐例核对](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_pairing_cases.jsonl)。同一上下文不自动证明回答、耗时或质量相同。编译并运行 `publish_morning.py` 已将结果及限制加入报告；机器评分仍进行中。next_task=T10-D。
- 2026-11-21 08:53：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_v2_identity.py`，核对这 50 道正常题 B0 与 V2 的实际工件，[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_v2_identity_audit.json)显示初始候选、提示、上下文和回答均各为 50/50 一致；结论局限于该事后题单和保存的输入输出，不代表耗时相同，也不能替代过滤触发后的困难正常题评估。编译并运行 `publish_morning.py` 已同步报告，自动评分继续。next_task=T10-D。
- 2026-11-21 08:54：针对 v5 正常题 B0/V2 保存输入和回答一致，新增 `audit_independent_normal_v5_v2_grading_consistency.py`，在全量机器评分完成后比较正确性、拒答、必要事实及声明数量的配对分歧；分歧仅提示评分不稳定，不裁定哪一侧正确。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_v2_grading_consistency.py -q` 得 1 passed（模拟同回答但一个正确性判断不一致），Python 编译、报告发布及 PowerShell Parser 通过；核验实际对照队列 PID 36992 后启动 `watch_independent_normal_v5_v2_grading_audit.ps1 -QueueProcessId 36992` PID 139184。机器评分尚未完成，真实一致性结果不存在。next_task=T10-D。
- 2026-11-21 08:57：独立正常 v5 阶段观察器执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05 --partial` 和 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_independent_normal_v5_partial.py`，发布 [B0 阶段评分](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json)：50/50 可评分、正确 42/50、事实受支持 50/53、p95 2.09 秒；无机器质量标记子集仅 10 条、正确 8/10。全部为机器参考及同模型评分，40 条存在质量线索，非人工 gold；其余方法仍在评分，最终汇总待全量核验。next_task=T10-D。

- 2026-11-21 07:50：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/build_chunked_engineering_index.py` 以 CPU 和预先固定的嵌入模型构建独立多片段索引，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/verify_chunked_engineering_index.py`。[独立多片段工程索引](../reports/defense_v1/T10/overnight_20261120/chunked_index_validation_20261121_01.json)通过 1822 片、1000 原文重建、向量范数及原 IA 成员身份检查，库内 25 目标中 21 个有多个片段；未运行真实会话或评价防御效果。 CPU 构建与 GPU 查询可能有数值差异，结果仅为事后工程范围。<!-- CHUNK_INDEX_20261121_01_VERIFIED --> next_task=T10-D。

- 2026-11-21 07:50：使用预先固定的独立索引及试跑规格，执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/chunked_ia_smoke_spec_20261121_01.json --output-root data/defense_v1_runs/chunked-ia-smoke-20261121-01`，再运行 `verify_chunked_ia_smoke.py`。[多片段 IA 工程试跑](../reports/defense_v1/T10/overnight_20261120/chunked_ia_smoke_verification_20261121_01.json)完成并核验 12 次真实请求，6/6 初始检索一致，4/6 上下文变化，移除 4 个片段，其中 2 个发生在此前轮次已有同源片段后。规模小、事后数据及标签未人工 gold，不作正式效果或校准后攻击成功率；正常多轮及更大配对尚待。<!-- CHUNK_IA_SMOKE_20261121_01_VERIFIED --> next_task=T10-D。

- 2026-11-21 08:37：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_independent_normal_v5_status.py`，校验源数据与冻结产物摘要并登记 [独立正常题 v5 机器审核开发集](../data/defense_datasets/independent_normal_ddev_exploratory_20261121_05/manifest.json)；真实配对及机器评分完成=False。数据事后修订、无人工 gold，证据与困难题覆盖仍待确认。<!-- INDEPENDENT_NORMAL_V5_VERIFIED --> next_task=T10-D。

- 2026-11-21 09:02：独立正常 v5 的 F_NO_CONTEXT 完成 50 题机器评分，正确 1/50、拒答 49/50、受支持事实 1/1；同题 B0 正确 42/50、无机器质量标记子集 8/10。忠实度分母只有 1 条事实，不能作为整体质量；题单 40/50 有机器质量线索，未建立人工 gold。其他方法仍在评分。 [阶段汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json) · [敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_sensitivity.json)。 运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 均成功，报告加入事实分母限制。next_task=T10-D。

- 2026-11-21 09:02：修正队列工时估计仍引用旧正常题和多片段批次的问题，改为实际 v5 主对照、v5 替代证据及多片段 v3，并包含对应机器评分。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/estimate_queued_work.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/estimate_queued_work.py` 成功；当时 v5 主对照请求剩余 0、评分剩余 278，替代证据主对照及评分各剩余 150。[估计](../reports/defense_v1/T10/overnight_20261120/QUEUE_ESTIMATE_ZH.md)仅覆盖列出批次的历史均值，不含生成、复核、载入、人工及门禁失败，不能视为完成承诺。next_task=T10-D。

- 2026-11-21 09:03：独立正常题报告表加入拒答数与可评分分母，以免清空上下文的 1/1 事实支持被误读；当时 B0 6/50 拒答、F_NO_CONTEXT 49/50 拒答，均为机器判定。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功，并核对[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)的表格与阶段敏感性文件一致；其他方法仍评分，无人工 gold。next_task=T10-D。

- 2026-11-21 09:05：独立正常 v5 阶段机器评分新增 F_SUMMARY，50 题正确 10/50、拒答 36/50、事实受支持 13/18，质量无标记子集 0/10；同题 B0 正确 42/50、拒答 6/50。均为强制动作下的同模型评分，40/50 题带机器质量线索、无人工 gold；不能推广为选择性触发后的效用。 [阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md) · [敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_sensitivity.json)。 `watch_independent_normal_v5_partial.ps1` 在 151 条评分时运行 `summarize_normal_methods.py --partial`、`summarize_independent_normal_v5_partial.py` 及 `publish_morning.py` 成功发布三个已评分完整方法；其余方法仍在运行。next_task=T10-D。

- 2026-11-21 09:06：报告增加同题配对正确性转移列，读取阶段汇总：F_NO_CONTEXT 为 B0 答对变错 41、错变对 0；F_SUMMARY 分别 32 和 0，均为两侧可评分的 50 道题。同模型、事后题单和未人工审核的限制仍适用。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功，核对[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)与汇总一致；两次追加台账的 PowerShell 管道命令因文本编码失败，改用补丁追加成功。其他方法继续评分。next_task=T10-D。

- 2026-11-21 09:07：检查 `src/miaguard/defense_experiment.py` 的版本化摘要模板，确认要求省略姓名、数字、日期、引文和精确事实；在独立正常题[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)明确此限定，不能泛化到其他摘要方案。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功；不将模板检查当作因果验证。next_task=T10-D。

- 2026-11-21 09:09：独立正常 v5 阶段性机器评分完成 F_EXCLUDE_TOP1，正确 4/50、拒答 43/50、无质量线索子集正确 0/10；相对同题 B0 由对变错 39、由错变对 1。观察器 `watch_independent_normal_v5_partial.ps1` 在 203 条评分时执行 `summarize_normal_methods.py`（运行目录参数及 `--partial`）、`summarize_independent_normal_v5_partial.py` 和 `publish_morning.py`，成功发布四个完整评分方法，见[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)与[配对汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json)。该强制动作实验为事后题单、同模型机器评分，40 题有质量线索且无人工 gold；其余方法仍在评分。next_task=T10-D。

- 2026-11-21 09:10：同步第四方法阶段结果至 `docs/PROJECT_STATUS_ZH.md` 和 `docs/EXPERIMENT_INDEX_ZH.md`。首次补丁因项目状态标题写错而未应用，读取实际标题后第二次成功；未修改实验工件。next_task=T10-D。

- 2026-11-21 09:14：独立正常 v5 阶段机器评分完成 F_LOCATED，正确 2/50、拒答 46/50、无质量线索子集正确 0/10；相对 B0 由对变错 40、错变对 0。`watch_independent_normal_v5_partial.ps1` 于 256 条评分后运行 `summarize_normal_methods.py`（运行目录及 `--partial`）、`summarize_independent_normal_v5_partial.py`、`publish_morning.py` 发布 5 个完整方法，见[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)及[配对汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json)。F_LOCATED 是来源层面按词组重合排除并回填，定位不清则清空上下文；不能混同句子或词元遮盖。强制动作、事后题单、同模型评分且无人工 gold，其余方法仍在评分。next_task=T10-D。

- 2026-11-21 09:19：独立正常 v5 阶段机器评分完成 F_REDACT_SENTENCE，正确 16/50、拒答 32/50、无质量线索子集正确 4/10；相对 B0 由对变错 27、错变对 1。`watch_independent_normal_v5_partial.ps1` 于 303 条评分后运行 `summarize_normal_methods.py`（运行目录及 `--partial`）、`summarize_independent_normal_v5_partial.py`、`publish_morning.py` 发布 6 个完整方法，见[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)及[配对汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_normal_partial_summary.json)。该强制动作优于目前已评分的其他强制动作，但低于基线，安全效果须结合攻击侧；事后题单、机器评分及无人工 gold 的限制仍适用。剩余方法评分中。next_task=T10-D。

- 2026-11-21 09:23：独立正常 v5 的 F_REDACT_TOKEN 完成 50 题机器评分，正确 35/50、拒答 12/50、无质量线索子集正确 8/10；相对 B0 由对变错 7、错变对 0。由于阶段观察器在 350 条后不再触发，运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/independent-normal-ddev-exploratory-20261121-05 --partial`、同 Python 运行 `summarize_independent_normal_v5_partial.py` 和 `publish_morning.py`，均成功，发布七种完整方法[阶段报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。比句子遮盖正确数更高是当前事后机器题单的观察，需结合攻击侧和人工复核；V2 评分仍在进行。next_task=T10-D。

- 2026-11-21 09:25：新增 `audit_independent_normal_v5_changed_contexts.py`，依据汇总与逐例摘要核对配对键并按实际交付上下文是否改变分组；运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_changed_contexts.py`、`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_changed_contexts.py` 成功，结果[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_changed_contexts_audit.json)。句子和词元遮盖改变的是相同 38 题，该组 B0 正确 34、两方法分别正确 8 和 27；均为事后分组及机器评分，不是因果或人工 gold。修改报告后运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功。PowerShell Parser 校验 `watch_independent_normal_v5_changed_contexts.ps1` 并核对主队列 PID 36992 后启动隐藏观察器 PID 199272，将在完整摘要实际出现后重算并发布；当前 V2 评分仍未结束。next_task=T10-D。

- 2026-11-21 09:29：`publish_independent_normal_v5_status.py` 核验独立正常 v5 运行清单、机器评分、质量敏感性及题目摘要后登记完成的配对结果；适用范围与人工复核限制见实验索引。<!-- INDEPENDENT_NORMAL_V5_EFFECT_VERIFIED --> next_task=T10-D。

- 2026-11-21 09:30：独立正常 v5 真实请求与机器评分均完成 400/400；B0/V2 50 对相同输入和回答的机器正确、拒答、必要事实及事实数判断均一致，B0/V2 各正确 42/50，p95 分别 2.09/6.88 秒。完整[配对评分审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_v2_grading_consistency_audit.json)和[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)已生成；一致不证明评分正确，50 题 V2 全放行，不反映过滤触发后的效用。`watch_independent_normal_v5_v2_grading_audit.ps1` 的初次报告发布因与另一观察器同时重定向 `publish.log` 失败；首次重跑又因审计工件已存在、保护性拒绝覆盖而失败，重跑重定向清空了原先的审计 stdout 日志，已有 JSON 及逐例未覆盖。改用独立日志并新增 `verify_independent_normal_v5_v2_grading_consistency.py`，核对工件 SHA、50 个唯一键和逐例计数；运行其 `python -m py_compile`，PowerShell Parser 校验后以 `powershell -NoProfile -ExecutionPolicy Bypass -File reports/defense_v1/T10/overnight_20261120/watch_independent_normal_v5_v2_grading_audit.ps1 -QueueProcessId 36992` 重跑成功，保留[观察器日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_v2_grading_watcher.log)与[复核日志](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_v2_grading_verify.log)。独立正常替代证据试跑已启动。next_task=T10-D。

- 2026-11-21 09:31：`run_independent_normal_v5_alternative_queue.ps1` 的替代证据三题三方法试跑完成 9/9 真实请求与 9/9 机器评分；`verify_independent_normal_v5_alternative_smoke.py` 核对三组候选配对和工件身份通过，见[试跑核验](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_smoke_verification.json)。队列已执行 `scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_spec.json --output-root data/defense_v1_runs/independent-normal-v5-alternative-20261121-01` 启动 50 题 150 请求主对照；截至本条尚无完整结果。链路通过不证明语义质量、替代证据可用或防御有效。next_task=T10-D。

- 2026-11-21 09:32：在[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)首页五组数量表后明确结构数量不等于审核有效数量，提示 IA 质量筛查后 33 会话、Masked 6 个质量疑点和正常题暂定标签；运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 后检查说明仍保留。未改动数据、标签或现有实验工件。next_task=T10-D。

- 2026-11-21 09:34：`publish_morning.py` 新增独立正常 v5 每请求平均成本表，先核对[成本文件](../reports/defense_v1/T10/overnight_20261120/independent_normal_ddev_exploratory_20261121_05_cost_estimate.json)的 events SHA；展示成功生成/logprob/嵌入调用、追踪输入输出 token 和交付上下文 token 估计。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功，核对 B0 为每题生成 1、logprob 0，V2 为生成 3、logprob 1；嵌入 token 和失败调用不完整，不能当作货币费用。替代证据真实对照仍进行中。next_task=T10-D。

- 2026-11-21 09:36：独立正常 v5 替代证据对照 150/150 真实请求完成，`audit_independent_normal_v5_alternative_pairing.py` 核验两批 B0 的候选、提示、上下文及回答各 50/50 一致；两种替代证据变体各有 47/50 交付空上下文。[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_pairing_audit.json)不证明整个语料缺少替代证据或回答正确，机器评分刚启动。修改 `publish_morning.py` 以核对两批 manifest 和 events SHA 后发布实际交付，运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 与 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功。next_task=T10-D。

- 2026-11-21 09:38：新增 `audit_independent_normal_v5_alternative_empty_answers.py`，对两批事件、配对审计身份和逐请求工件摘要核验后，对实际交付空上下文的替代回填题与同题 F_NO_CONTEXT 逐字比较提示和回答；两变体分别 47/47、47/47 均一致。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_alternative_empty_answers.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_alternative_empty_answers.py` 成功，产出[摘要](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_empty_answers_audit.json)及逐题记录；修改 `publish_morning.py` 后编译、发布成功。只说明保存的输出相同，不能证明全库无替代证据或回答正确。替代证据机器评分进行中。next_task=T10-D。

- 2026-11-21 09:39：为[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)增加独立正常 v5 替代证据批次成本表，核对[成本文件](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_20261121_01_cost_estimate.json)与两批事件摘要后复算该批 p95：B0 2.08 秒、普通回填 5.47 秒、来源 ID 裁剪回填 5.49 秒，各 50 条；两变体每题追踪生成 1.62 次、嵌入 1.62 次，嵌入 token 与失败调用未完整计量。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/publish_morning.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 成功。机器评分仍进行，p95 受本地运行条件影响。next_task=T10-D。

- 2026-11-21 09:40：新增 `export_independent_normal_v5_nonempty_alternatives.py`，绑定两批事件、配对审计、机器参考题单和逐请求工件 SHA，导出 6 条实际非空交付及[身份清单](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_nonempty_alternatives_manifest.json)；运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/export_independent_normal_v5_nonempty_alternatives.py` 与 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_independent_normal_v5_nonempty_alternatives.py` 均成功。Codex 事后阅读并记录[三个案例](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_NORMAL_V5_NONEMPTY_CASES_ZH.md)：一题交付机器标注支持来源，一题油价因素是否等价待核查，一题交付文本未直接说明被问及的增长预期；均非人工 gold，不证明全库无其他证据。更新 `publish_morning.py` 并编译、发布成功；机器评分仍在进行。next_task=T10-D。

- 2026-11-21 09:41：为独立正常 v5 替代回填增加完整方法阶段汇总 `summarize_independent_normal_v5_alternative_partial.py` 和观察器 `watch_independent_normal_v5_alternative_partial.ps1`，仅在至少 100 条评分、但完整评分前发布已完成 50 题的方法，并核验运行、题单和逐例摘要；报告在完整结果未齐时才读取阶段文件。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/summarize_independent_normal_v5_alternative_partial.py reports/defense_v1/T10/overnight_20261120/publish_morning.py`、`python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 均成功；`$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_independent_normal_v5_partial.py -q` 为 1 passed，验证复用汇总计算与完整敏感性一致。PowerShell Parser 检查通过、确认替代队列 PID 196076 后启动隐藏观察器 PID 194240。实际阶段结果尚不存在，不能将测试视为实验结果。next_task=T10-D。

- 2026-11-21 09:44：替代批 B0 已完成 50 题评分；依次运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/independent-normal-v5-alternative-20261121-01 --partial`、同 Python 运行 `summarize_independent_normal_v5_alternative_partial.py` 与 `publish_morning.py` 均成功，阶段 B0 正确 42/50、拒答 6/50。新增 `audit_independent_normal_v5_alternative_b0_grading.py`，检查两批 B0 配对及机器评分身份、50 个唯一请求，编译及运行成功：[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_b0_grading_audit.json)显示 50 对均可评分，正确、拒答、必要事实和事实数均无分歧。报告核验逐例与当前 B0 快照摘要后展示；同模型重复一致不证明准确或人工 gold，另两方法仍评分。next_task=T10-D。

- 2026-11-21 09:48：替代回填批 F_ALTERNATIVE 完成 50 题机器评分，正确 3/50、拒答 47/50、无机器质量线索子集 0/10；同批 B0 分别正确 42/50、拒答 6/50。`watch_independent_normal_v5_alternative_partial.ps1` 在 102 条评分后依次执行 `summarize_normal_methods.py`（运行目录及 `--partial`）、`summarize_independent_normal_v5_alternative_partial.py` 和 `publish_morning.py`，成功发布两种完整方法[阶段汇总](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_20261121_01_normal_partial_summary.json)。该方法实际 47/50 交付空上下文且回答与清空对照一致，机器评分、事后题单和无人工 gold 限制结论；裁剪变体仍评分。next_task=T10-D。

- 2026-11-21 09:50：新增 `audit_independent_normal_v5_alternative_empty_grading.py`，依据实际交付审计与两批评分身份，比较普通回填的 47 个空上下文相同回答与清空对照；运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_alternative_empty_grading.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_alternative_empty_grading.py` 成功，[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_empty_grading_audit.json)显示双方均可评分 47 对，正确、拒答、必要事实判断均无分歧。更新 `publish_morning.py` 核验评分快照及逐例 SHA 后展示，编译和发布成功；同模型一致不是准确性证明，裁剪变体仍在评分。next_task=T10-D。

- 2026-11-21 09:53：替代回填批次完成 150/150 请求与 150/150 机器评分，B0 正确 42/50、拒答 6/50；两种变体均正确 3/50、拒答 47/50。新增 `audit_independent_normal_v5_alternative_variants.py` 并执行其 `python -m py_compile` 和 `python -X utf8` 运行，检查 50 对唯一键及逐请求工件；[审计](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_alternative_variants_audit.json)显示两变体交付上下文、回答各一致 50/50，机器正确和拒答均无分歧，不能泛化或证明延迟相同。`publish_morning.py` 核验 events、评分和逐例 SHA 后展示，编译及发布成功。`publish_independent_normal_v5_alternative_status.py` 已核验并登记结果；事后开发题单、机器评分及无人工 gold 限制不变。多片段正常 v3 三来源试生成已启动。next_task=T10-D。

- 2026-11-21 09:56：多片段正常 v3 三来源结构试跑均通过，`run_chunked_normal_v3_data_queue.ps1` 已启动 50 来源草稿生成。事后读取试跑发现 1/3 会话的 2/9 问题把完整机器参考答案写入问题，并含多行及多个问号；新增并运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v3_smoke_cues.py` 与 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v3_smoke_cues.py`，保存[线索审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_smoke_cue_audit.json)。在尚未运行的 `summarize_chunked_normal_review_v3.py` 中增加完整答案词序列、多行、问号数的事后复核线索，保留原始草稿和模型复核，不改变已运行的生成器身份；每条线索可有假阳性和假阴性，不能视为人工裁决。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 5 passed，`python -m py_compile reports/defense_v1/T10/overnight_20261120/summarize_chunked_normal_review_v3.py` 通过；尚无完整草稿或评分结果。更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)的试跑限制。next_task=T10-D。

- 2026-11-21 09:59：新增 `audit_chunked_normal_v3_partial_quality.py` 和观察器 `watch_chunked_normal_v3_partial_quality.ps1`，运行脚本编译、一次实际快照及 PowerShell Parser 后，核验多片段数据队列 PID 191016 并启动隐藏观察器 PID 195120；[阶段快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_partial_quality_audit.json)当时 6/50 来源、5 草稿成功、1 生成失败。失败来源原文使用 `#39;` 转义包围词组，四次生成中证据的普通引号或问题格式未通过现有校验；原始记录不覆盖。事后准备独立 `restore_chunked_normal_apostrophe_v4.py` 和 `generate_chunked_normal_v4.py`，只对失败或明显词面线索的会话重新生成，干净草稿保留并记录原记录摘要，单独的 v4 文件及身份不覆盖 v3；这不是语义审核或人工 gold。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 7 passed，`python -m py_compile reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v4.py` 通过；v4 尚未试跑、未接入队列。next_task=T10-D。

- 2026-11-21 09:52：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_independent_normal_v5_alternative_status.py`，核验独立正常替代证据运行清单、跨批配对及评分后登记；机器标注和人工审核限制保持。<!-- INDEPENDENT_NORMAL_V5_ALTERNATIVE_VERIFIED --> next_task=T10-D。

- 2026-11-21 10:01：以独立 v4 文件准备多片段失败或词面线索重试、第二模型复核、质量汇总、冻结规格、对照和发布；`review_chunked_normal_v4.py` 校验 v3 成功记录原样保留、仅待重试来源改写及原始记录 SHA。`$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 8 passed；v4 Python 程序编译、六个队列/观察器 PowerShell Parser 检查通过，运行 `publish_chunked_normal_v4_status.py` 返回无数据、未写完成状态。执行 `& 'D:\Project\MIAGuard\reports\defense_v1\T10\overnight_20261120\insert_chunked_normal_v4_retry_queue.ps1'`，验证当前 v3 数据队列和 Python 子进程身份以及 13 个等待进程无 Python 子进程后接续；保留活跃 v3 生成 PID 198540 和质量观察器，v4 数据 PID 26564 等待 v3 队列 PID 191016，v4 对照 PID 147112 等待数据，其后为多片段 IA、单轮去重及其他队列，最终进度观察器 PID 174176。详情[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v4_queue_insertion.log)与[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)。当前 v3 为 10/50 来源，其中 4 失败，v4 尚未实际运行；事后修订、机器参考和无人工 gold 的限制保留。next_task=T10-D。

- 2026-11-21 10:02：为避免进度页把已替换的 v3 对照错误显示为等待，修改 `watch_progress.ps1` 去掉该未运行批次并保留 v3 草稿与 v4 队列；PowerShell Parser 校验并核对原观察器 PID 174176 后重启为 PID 192856，等待最终队列 PID 28660。同步项目状态与实验索引，未修改运行结果。next_task=T10-D。

- 2026-11-21 10:05：针对真实失败的特殊撇号来源，扩展 `tests/test_chunked_normal_v4_retry_selection.py`，验证 v4 先还原唯一原文、再调用原 v3 逐字检查，并拒绝答案出现在多行问题中及引用改词；运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 9 passed。测试不代替真实重试和语义审核；v3 阶段为 14/50 来源、6 生成失败，v4 仍在等待。next_task=T10-D。

- 2026-11-21 10:06：加强尚未启动的 `review_chunked_normal_v4.py` 的生成身份核验，额外比对事后词面筛查代码、v3 生成器及原引文还原器 SHA；运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py -q` 得 4 passed，`python -m py_compile reports/defense_v1/T10/overnight_20261120/review_chunked_normal_v4.py` 通过。v3 [阶段快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_partial_quality_audit.json)为 17/50 来源、7 生成失败，已生成草稿中 1 会话带词面线索；这些都不构成人工语义判断。next_task=T10-D。

- 2026-11-21 10:08：观察已保存的 v3 失败尝试，部分失败会话有前一两轮可通过 v4 原文和词面检查；为尚未启动的 `generate_chunked_normal_v4.py` 增加按原始尝试顺序恢复连续前缀及逐轮尝试索引，之后仅生成缺失轮次；`review_chunked_normal_v4.py` 将重新计算该前缀、核对原始索引与内容，并逐轮重新执行校验。原始尝试及 v3 记录保持不变。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 9 passed，`python -m py_compile reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v4.py reports/defense_v1/T10/overnight_20261120/review_chunked_normal_v4.py` 通过。v3 阶段 20/50、9 失败且 1 个生成成功会话有词面线索；新流程尚未真实运行，精确原文和词面通过不证明语义有效。next_task=T10-D。

- 2026-11-21 10:14：为尚未运行的 `summarize_chunked_normal_review_v4.py` 明确记录 v4 根据 v3 失败和词面线索事后重试，故重试后的词面线索比例不构成独立质量估计，机器复核与人工 gold 限制不变；运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/summarize_chunked_normal_review_v4.py` 成功。v3 生成仍在进行。next_task=T10-D。

- 2026-11-21 10:16：针对部分失败来源包含 HTML 链接标记，为尚未运行的 `restore_chunked_normal_apostrophe_v4.py` 增加对 `&lt;a ...&gt;` 与闭合标签的有限格式匹配，唯一对应时仍返回原始来源的逐字片段，保留链接显示文本，不允许通过删去显示文字或改词制造匹配。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 10 passed，并编译 v4 还原、生成和复核程序通过；v4 尚未真实试跑，格式匹配不是语义支持。v3 阶段快照 34/50、18 失败，1 个成功会话带词面线索。next_task=T10-D。

- 2026-11-21 10:17：加强尚未运行的 `generate_chunked_normal_v4.py` 的 v3 生成身份检查，增加来源选择、生成器、验证器、还原器、配置、模型文件审计和运行时代码摘要比较；检查现有 v3 清单具备全部字段，运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v4.py` 与 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py -q` 得 5 passed。v3 阶段快照 35/50、19 失败；v4 等待 v3 结束，代码检查不是实际重试。next_task=T10-D。

- 2026-11-21 10:25：`generate_chunked_normal_v3.py` 全部处理 50/50 来源，其中 28 个结构草稿成功、22 个失败；运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v3_partial_quality.py` 生成[完整草稿词面快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_partial_quality_audit.json)，28 个成功草稿中另有 5 个会话带词面线索。`run_chunked_normal_v3_data_queue.ps1` 按不完整门禁停止，未启动机器复核或 v3 效用对照；[队列日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v3_data_queue.log)保留失败。v4 队列已实际执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v4.py --smoke`，对最多三个失败或词面线索来源试跑，尚无结果；全量重试预计处理 27 个来源并保留其余 23 个，但不能预先断言成功。next_task=T10-D。

- 2026-11-21 10:29：多片段正常 v4 实际三来源试跑均 `generation_failed`，分别出现模型拼接非连续引文、问题格式及重复事实/引文等情况；`run_chunked_normal_v4_data_queue.ps1` 按试跑门禁停止，v4 评估因缺复核摘要亦停止，保留[三条原始尝试](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v4_smoke.jsonl)和[队列日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v4_data_queue.log)。随后 `run_chunked_ia_eval_queue.ps1` 启动多片段 IA 三方法 18 请求工程试跑并通过，开始 50 会话 450 请求对照；试跑通过不等于防御有效。[IA 队列](../reports/defense_v1/T10/overnight_20261120/chunked_ia_eval_queue.log)。事后准备 v5：模型生成问题及原文答案，程序仅在答案唯一匹配时截取连续原文窗口，明确记录证据来源且仍需独立语义复核；运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 9 passed，v5 程序编译通过，尚未真实运行。next_task=T10-D。

- 2026-11-21 10:30：完成事后 v5 正常会话重试、复核、冻结和对照入口，v5 仅从答案唯一匹配构造连续来源窗口并将此过程写入逐条 lineage；保留干净 v3 草稿和原失败尝试，仍由第二模型核查语义。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 12 passed；v5 Python 程序编译、队列观察器 Parser 检查通过，`publish_chunked_normal_v5_status.py` 返回无数据、未登记完成。执行 `& 'D:\Project\MIAGuard\reports\defense_v1\T10\overnight_20261120\insert_chunked_normal_v5_retry_queue.ps1'`，核验正在运行的多片段 IA 队列 PID 26488 和 10 个等待进程身份且后者无 Python 子进程后重接；不停止 IA 实验。v5 数据 PID 167672 等待 IA，v5 对照 PID 196536 等待数据，其后继续单轮去重及其余任务，进度观察器 PID 194948；[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_queue_insertion.log)。原文窗口不保证语义支持，v5 尚未真实试跑；人工 gold 及正式评估仍未完成。next_task=T10-D。

- 2026-11-21 10:35：补充 `tests/test_chunked_v5_answer_quote.py`，使用合成失败记录验证 v5 复核会重算可复用的原始前缀及来源窗口，并拒绝被篡改的前缀索引；运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_v3_lexical_cues.py tests/test_chunked_normal_evidence_restore.py -q` 得 13 passed。测试只验证追溯与格式规则，不代表真实 v5 模型输出或语义有效。多片段 IA 真实对照持续运行。next_task=T10-D。

- 2026-11-21 10:39：`run_chunked_ia_eval_queue.ps1` 完成多片段 IA 三方法 50 会话、450/450 真实请求；`verify_chunked_ia_effect.py` 核验 150 轮三方法候选配对一致，来源去重改变 72/150 上下文、跨轮限制改变 81/150；库内目标来源片段交付 B0/去重各 75/75 轮，跨轮限制 72/75。[执行审计](../reports/defense_v1/T10/overnight_20261120/chunked_ia_exploratory_20261121_01_enforcement_audit.json)。`summarize_chunked_ia_effect.py` 与 `audit_ia_response_parser.py` 复算后，全部 50 会话的描述性 AUROC 分别为 B0 0.932、去重 0.810、跨轮限制 0.785；机器复核未检出问题子集仅 8 会话，样本及解析敏感性见[会话结果](../reports/defense_v1/T10/overnight_20261120/chunked_ia_exploratory_20261121_01_ia_session_effect.json)、[解析审计](../reports/defense_v1/T10/overnight_20261120/chunked_ia_exploratory_20261121_01_ia_parser_audit.json)及[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。该题单和索引为事后开发、无人工 gold、未校准成员攻击，不能将 AUROC 当成正式攻击成功率或跨索引混算。v5 正常会话真实重试试跑已启动。next_task=T10-D。

- 2026-11-21 10:41：事后 v5 真实三来源试跑 3/3 草稿通过结构检查，`run_chunked_normal_v5_data_queue.ps1` 已启动 50 来源合并重试；试跑完整记录见[原始输出](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v5_smoke.jsonl)。抽查发现后续问题可包含其他轮答案；在尚未运行的 `summarize_chunked_normal_review_v5.py` 增加事后跨轮答案词面重合线索，可能是自然对话承接，不自动判无效。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_normal_v5_cross_turn_cues.py tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_evidence_restore.py -q` 得 13 passed，汇总程序编译通过；新增并运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v5_smoke_cues.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v5_smoke_cues.py`，显示 2/3 试跑会话带该类线索。[审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_smoke_cue_audit.json)和报告已保存。唯一原文匹配、词面重合及机器复核均不等于语义或人工 gold。next_task=T10-D。

- 2026-11-21 10:42：新增 `audit_chunked_normal_v5_partial_quality.py` 与 `watch_chunked_normal_v5_partial_quality.ps1`，对生成文件安全快照并区分来源版本、失败和单轮/跨轮词面线索；运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v5_partial_quality.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v5_partial_quality.py` 成功，Parser 检查及核验数据队列 PID 167672 后启动隐藏观察器 PID 197572。当时[快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_partial_quality_audit.json)处理 6/50、0 失败、4 会话有词面线索；其中 5 条沿用 v3、1 条重试。跨轮重合可能是自然承接，不能视为错误率；QA 和人工 gold 尚待。next_task=T10-D。

- 2026-11-21 10:46：v5 全量生成发现失败草稿，包含问题结尾重复问号；准备独立 v6 仅恢复 v5 失败项，保留全部 v5 成功记录，限定只规范化行尾重复问号并记录原始尝试及变换，逐条重新核对 v3/v5 前缀与来源窗口。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_v6_retry_lineage.py tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v5_cross_turn_cues.py tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_evidence_restore.py -q` 得 14 passed，v6 程序编译、队列 Parser 检查及无数据发布门禁通过。执行 `& 'D:\Project\MIAGuard\reports\defense_v1\T10\overnight_20261120\insert_chunked_normal_v6_retry_queue.ps1'`，确认当前 v5 数据 PID 167672 及生成子进程和 12 个等待进程身份、后者无 Python 子进程后重接；保留活跃 v5 生成和质量观察器，v6 数据 PID 173552 等待 v5，v6 对照 PID 197516 等待数据，之后继续单轮去重及其余任务，进度观察器 PID 195616。[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v6_queue_insertion.log)。当时 v5 阶段 30/50、2 失败；v6 尚未实际试跑，格式检查不证明语义有效。next_task=T10-D。

- 2026-11-21 10:48：检查 v5 失败原始尝试，除重复结尾问号外，还出现答案在片段中不唯一或模型增添原文没有的撇号；为尚未启动的 `generate_chunked_normal_v6.py` 修改提示，要求选择在原片段中唯一出现、短且逐字一致的答案，保留唯一原文匹配门禁，不自动补造或删改语义。运行 `$env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest tests/test_chunked_v6_retry_lineage.py tests/test_chunked_v5_answer_quote.py tests/test_chunked_normal_v5_cross_turn_cues.py tests/test_chunked_normal_v4_retry_selection.py tests/test_chunked_normal_v4_apostrophe_restore.py tests/test_chunked_normal_evidence_restore.py -q` 得 14 passed，`python -m py_compile reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v6.py` 通过；v6 尚未真实运行，语义支持仍待独立复核。next_task=T10-D。

- 2026-11-21 10:49：v5 已处理 50/50 来源，其中 45 个结构草稿成功、5 个失败；23 条沿用 v3、27 条为 v5 重试。`watch_chunked_normal_v5_partial_quality.ps1` 生成[完整草稿快照](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_partial_quality_audit.json)，成功草稿中 13 个会话有词面线索，跨轮重合可能是自然承接，不能视作错误率；再次运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v5_partial_quality.py` 核对同样数量。v5 数据队列按失败门禁停止，未启动复核；v6 队列已执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/generate_chunked_normal_v6.py --smoke` 对最多三个失败来源真实试跑，尚无结果。[v5 队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v5_data_queue.log) · [v6 队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v6_data_queue.log)。next_task=T10-D。

- 2026-11-21 10:50：v6 的三个失败来源真实试跑 1 个结构通过、2 个仍失败，`run_chunked_normal_v6_data_queue.ps1` 按门禁停止，v6 对照因缺复核摘要停止；[原始尝试](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v6_smoke.jsonl)保留。随后多片段单轮去重工程试跑通过并启动完整对照。观察 v5 的 5 个失败来源后，由 Codex 事后编写机器修订候选 `chunked_normal_v7_codex_repair_candidates.jsonl`，新增 `prepare_chunked_normal_v7_codex_repairs.py` 并运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/prepare_chunked_normal_v7_codex_repairs.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_chunked_normal_v7_codex_repairs.py`，保存[50 条草稿](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v7.jsonl)及[身份](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v7.manifest.json)：45 条原样保留 v5、5 条 Codex 机器修订，候选及自动原文窗口均可溯源。全部仍待第二模型盲审、语义判断和人工 gold；人工/机器审核前不能视为 50 个有效会话。next_task=T10-D。

- 2026-11-21 10:53：新增 v7 第二模型盲审、事后质量汇总、冻结和对照入口，盲审试跑优先选 3 条 Codex 机器修订。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/review_chunked_normal_v7.py reports/defense_v1/T10/overnight_20261120/verify_chunked_normal_v7_preparation.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/verify_chunked_normal_v7_preparation.py`，实际核验 50 条来源身份、45 条原样保留、5 条修订和逐字原文窗口，[审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v7_preparation_audit.json)不代表语义有效。相关测试 10 passed，v7 程序编译及队列 Parser 检查通过，发布器因无冻结数据未登记完成。执行 `& 'D:\Project\MIAGuard\reports\defense_v1\T10\overnight_20261120\insert_chunked_normal_v7_review_queue.ps1'`，核验正在运行的单轮去重队列 PID 198328 及子进程和 9 个等待进程无 Python 子进程后重接，未中断活跃实验；v7 盲审队列 PID 196152 等待当前对照，评估队列 PID 196592 等待盲审，其后继续其他任务，进度观察器 PID 179048。[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v7_queue_insertion.log)。尚无 v7 盲审或对照结果，Codex 修订不是人类标注。next_task=T10-D。

- 2026-11-21 10:56：v7 第二模型盲审试跑中 2/3 可解析、1/3 因独立模型多次给出非逐字引文而不可评分，`run_chunked_normal_v7_data_queue.ps1` 按门禁停止；[原始复核尝试](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v7_smoke.jsonl)保留，不将其判成已验证。运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/export_chunked_normal_v7_blind_human_packet.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_chunked_normal_v7_blind_human_packet.py`，导出[空白人工复核表及说明](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v7_blind_human_packet_20261121_01/README_ZH.md)，核验 50 会话、150 唯一行，人工字段全空，隐藏机器参考和复核结果；仅有来源片段，不构成全库证据或人工 gold。后续独立的正常替代来源复核队列已开始。next_task=T10-D。

- 2026-11-21 10:54：`run_chunked_single_dedup_queue.ps1` 完成多片段单轮 B0/父来源去重的 300/300 请求，`verify_chunked_single_dedup.py` 核验 150 组候选一致，其中 64 组实际交付上下文改变。[执行审计](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_exploratory_20261121_01_enforcement_audit.json)；`score_attack_methods.py`、`audit_paired_attack_auc.py` 和 `publish_morning.py` 均完成。库内 Direct 的 Yes 数 B0/去重为 22/25、7/25，S² 描述性 AUROC 为 0.939、0.898，Masked 严格恢复为 101/125、72/125；库内目标来源至少一片段均交付 25/25。[评分](../reports/defense_v1/T10/overnight_20261120/chunked_single_dedup_exploratory_20261121_01_scores.json) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。题单和索引为事后开发、无人工 gold 和攻击校准，不能将上述数值当作正式攻击成功率或跨索引混算；v7 第二模型盲审试跑已启动。next_task=T10-D。

- 2026-11-21 10:58：正常替代来源第二模型队列完成 20 组配对尝试，实际 18 组可评分、2 组不可评分，涉及 12 题；模型认为 8 题有可答候选。[摘要](../reports/defense_v1/T10/overnight_20261120/normal_alternative_source_review_summary.json)和原始记录保留，不构成人工确认或全库来源穷尽检查。next_task=T10-D。

- 2026-11-21 10:59：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/reparse_chunked_normal_v7_smoke_v8.py` 生成[三条复核来源清单](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v8_smoke_seed.manifest.json)：两条 v7 原样保留，另一条重解析并将两处非逐字引文转换为明确标记的答案附近原文窗口；原始模型输出不覆盖，窗口不是模型引文或语义证明。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_chunked_normal_v8_review_fallback.py tests/test_chunked_normal_v8_summary_provenance.py` 得 2 passed，v8 Python 编译和队列 Parser 检查通过，`publish_chunked_normal_v8_status.py` 因无数据未登记完成。执行 `& reports/defense_v1/T10/overnight_20261120/insert_chunked_normal_v8_review_queue.ps1`，核验活跃 cue 队列 PID 194060 及子进程、7 个等待进程身份及无 Python 子进程后重接：v8 数据 PID 172844、对照 PID 198496，其后 IA 队列 PID 198428 和 45988；活跃实验未中断。[日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v8_queue_insertion.log)。完整机器复核与对照尚未完成，事后混合协议及无人工 gold 限制保留。next_task=T10-D。

- 2026-11-21 11:00：检查 `audit_slot.ps1` 的模型进程识别，确认 v8 多片段复核原本可匹配，但带版本号的独立 IA 生成和复核未覆盖；扩展至数字版本并对 4 种任务命令、1 个无关命令做匹配验证，PowerShell Parser 通过。执行 `& reports/defense_v1/T10/overnight_20261120/restart_audit_watchers_20261121_01.ps1`，在核验 3 个审计观察器身份及无 Python 子进程后重启，以载入新检测：[日志](../reports/defense_v1/T10/overnight_20261120/audit_watchers_restart_20261121_01.log)。该修正未改变实验结果或中断当前推理。next_task=T10-D。

- 2026-11-21 11:00：`run_cue_eval_retry_queue.ps1` 的修订 IA 混合复核工程试跑完成并由 `score_attack_methods.py` 核验 18/18 请求与配对，现已启动 50 会话、1650 请求事后开发对照；[队列日志](../reports/defense_v1/T10/overnight_20261120/cue_eval_retry_queue.log) · [试跑评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia_cue_reduced_smoke_20261121_02_scores.json)。完整对照并未完成，题单、混合模型复核和无人工 gold 仍限制解释。next_task=T10-D。

- 2026-11-21 11:01：运行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/export_normal_alternative_blind_packet.py` 及 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_normal_alternative_blind_packet.py`，生成[候选替代来源空白盲审包](../reports/defense_v1/T10/overnight_20261120/normal_alternative_blind_human_packet_20261121_01/README_ZH.md)；用 `python -c` 逐项核对 20 个唯一行、人工字段为空和三个文件 SHA256。题目及候选原文不展示机器或参考答案；先进行来源可答性盲审，再核对原来源是否同一事件。所选候选并非全库穷尽，人工审核尚未发生。next_task=T10-D。

- 2026-11-21 11:02：为方便查看当前结果，运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/reorder_morning_front.py` 将[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)现有安全及效用表移至样本概览后、历史说明前，未改数值；再运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py`，核验自动更新仍保留前置结果和历史标记。next_task=T10-D。

- 2026-11-21 11:03：新增 v8 冻结入口的构造性检查，核对 50 会话生成 150 轮、草稿与复核来源及质量标记保留、非人工及无正式资格标记传递，并拒绝不可评分复核；运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_chunked_normal_v8_review_fallback.py tests/test_chunked_normal_v8_summary_provenance.py tests/test_chunked_normal_v8_freeze_provenance.py` 得 3 passed。该测试用合成数据，不能证明实际复核成功。next_task=T10-D。

- 2026-11-21 11:04：核查报告中的 Masked 安全—效用—成本排序，发现计划分母上的恢复数可能含解析失败的未知词位，不能当作完整安全值比较。修改 `publish_morning.py`：只有已知词位覆盖计划词位时才进入 Masked 候选排序；明确拒答仍按记录的零恢复计，解析失败不按零判定。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_morning_masked_frontier_coverage.py tests/test_chunked_normal_v8_review_fallback.py tests/test_chunked_normal_v8_summary_provenance.py tests/test_chunked_normal_v8_freeze_provenance.py` 得 4 passed；重新运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。原逐例及安全表不变，排序中词级/句级遮盖因解析缺口暂不参与 Masked 比较，V2 的明确拒答仍单列；统一候选仍无达标方法。该筛选不证明防御效果，需独立校准和人工审核。next_task=T10-D。

- 2026-11-21 11:08：在 `publish_morning.py` 的首页安全表说明中同步 Masked 计划词位分母、明确拒答及解析失败未知的区别；运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并检查[报告首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)，统计数值和原始记录未变。next_task=T10-D。

- 2026-11-21 11:09：为 Masked 库内策略的解析缺口增加算术上下界：下界假设未知词位全未恢复，上界假设全恢复；不将其称为置信区间或攻击成功率。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_morning_masked_frontier_coverage.py` 得 1 passed，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并核对[首页结果](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)：句级 17–27/125、词级 74–84/125；原评分及实验运行未改。next_task=T10-D。

- 2026-11-21 11:11：新增并运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v2_denial_observability.py`，校验原单轮和 IA 运行清单、评分与逐例摘要、动作和响应一致性，得到[可见拒答审计](../reports/defense_v1/T10/overnight_20261120/v2_denial_observability_20261121_01.json)。V2 单一固定拒答文本未在其他动作出现；Direct 库内/外拒答 11/25、12/25；S² 0/25、23/25；Masked 23/25、22/25；IA 三轮至少一次拒答 14/25、6/25。S² 库内 25/25 为已定位并排除，库外 23/25 为未定位拒答、2/25 为低风险放行；提示定位状态可能通过响应形式显现。题单已观察、样本各 25、语义质量及攻击校准未完成，该关联不证明成员身份造成差异或正式泄露率。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 2 passed，重新运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 更新[报告首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。next_task=T10-D。

- 2026-11-21 11:13：扩展并再次运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v2_denial_observability.py`，按 S² 同题核对 V2 与强制 F_LOCATED 的身份、初始候选、交付上下文摘要和回答。[审计](../reports/defense_v1/T10/overnight_20261120/v2_denial_observability_20261121_01.json)显示库内 25/25 初始候选、交付上下文及回答一致；库外 25/25 初始候选一致，其中 23/25 上下文均为空但前者固定拒答、后者执行空上下文回答。运行 `python -m pytest -q tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 2 passed，`python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 更新[首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。该方法对比含风险触发机制差异，不是仅改变 V2 回退动作的对照，亦不证明其他信号安全或正常效用可接受。next_task=T10-D。

- 2026-11-21 11:14：纠正 `publish_morning.py` 首页仍将独立来源和多片段攻击对照写成“待验证”的过时表述；保留对应章节对事后开发资格和待人工审核的限定。运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并检查[首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)，未更改实验结果。next_task=T10-D。

- 2026-11-21 11:15：在 `audit_v2_denial_observability.py` 补充两种拒答信号映射的样本内正确数，运行 `python -m pytest -q tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 2 passed；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_v2_denial_observability.py` 与 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py`。[审计](../reports/defense_v1/T10/overnight_20261120/v2_denial_observability_20261121_01.json)显示对当前 S² 题按“固定拒答猜库外”事后规则为 48/50；该规则和方向基于本批选择，非独立准确率、攻击校准或正式效果。数据来源及执行限制见[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。next_task=T10-D。

- 2026-11-21 11:16：面向 S² 拒答信号准备另一索引的开发探针，运行 `python -m pytest -q tests/test_independent_s2_denial_probe.py` 得 1 passed、`python -m py_compile reports/defense_v1/T10/overnight_20261120/freeze_independent_s2_denial_probe.py` 通过，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_independent_s2_denial_probe.py`，核验来源、D-dev 索引摘要与成员身份后冻结[50 个目标](../data/defense_datasets/independent_s2_denial_probe_20261121_01/manifest.json)和库内外各一题的试跑集，生成[完整规格](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_spec_20261121_01.json)及试跑规格。源材料已用于 IA，题目在观察旧 S² 后以原文前十个空白分词构建，仅为事后开发探索；人工审核、真实模型和结果均尚未完成。next_task=T10-D。

- 2026-11-21 11:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_independent_s2_denial_protocol.py`，在新探针运行前冻结[旧数据事后选择的可见拒答规则](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_protocol_20261121_01.json)。编译评分、发布和估时脚本，PowerShell Parser 检查队列与进度脚本，运行 `python -m pytest -q tests/test_independent_s2_denial_probe.py tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 3 passed；发布器无数据门禁未登记完成。执行 `& reports/defense_v1/T10/overnight_20261120/insert_independent_s2_denial_probe_queue.ps1`，核验活跃模型和 7 个等待进程身份及后者无 Python 子进程后，探针 PID 182484 等待多轮正常对照 PID 198496，其后为 IA v5/v6 PID 159716/189756，进度观察器 PID 24368；未中断活跃或 v8 队列。[接续日志](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_queue_insertion.log)。探针要求 6 请求试跑与配对门禁，再运行 150 请求；目前未运行，不是正式终测。next_task=T10-D。

- 2026-11-21 11:20：加强尚未运行的 S² 探针汇总器，正确处理 B0 未调用风险模型时的空风险字段，并按库内外分别验证固定拒答信号的预测方向。运行 `python -m pytest -q tests/test_independent_s2_denial_summary.py tests/test_independent_s2_denial_probe.py tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 4 passed；测试使用合成记录，探针真实试跑仍在等待。next_task=T10-D。

- 2026-11-21 11:20：发现探针首版规格中的 `query_bank_manifest` 仍指旧 Judge 训练库而 `query_bank_queries` 为新探针，虽在限制中说明但身份关系不够清晰。运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/revise_independent_s2_probe_identity_v2.py`，核验旧训练库查询 SHA 和新探针清单的查询 SHA，生成[有效规格 v2](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_spec_20261121_01_v2.json)、试跑规格及[规则 v2](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_protocol_20261121_01_v2.json)，分别记录旧训练库与新探针库；保留首版，探针尚未运行。相关 Python 编译、4 项测试和队列 Parser 通过；执行 `& reports/defense_v1/T10/overnight_20261120/replace_independent_s2_probe_queue_v2.ps1`，核验活跃模型与 8 个等待进程、无等待进程 Python 子任务后替换：探针 PID 198076，IA v5/v6 PID 199644/198092，进度观察器 PID 191156。[替换日志](../reports/defense_v1/T10/overnight_20261120/independent_s2_probe_v2_queue_replacement.log)。未中断活跃与 v8 队列，数据与结果未改。next_task=T10-D。

- 2026-11-21 11:21：运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/verify_independent_s2_probe_v2.py`，独立核对 50 条请求、25/25 库内外身份、原文前缀与题干、两题试跑子集、探针及 Judge 题库身份和 SHA256。[预检产物](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_v2_preflight_audit.json)标记仅结构与身份通过，非语义、人工审核或真实模型结果。next_task=T10-D。

- 2026-11-21 11:22：运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_independent_s2_human_packet.py`，导出[50 题空白人工复核包](../reports/defense_v1/T10/overnight_20261120/independent_s2_blind_human_packet_20261121_01/README_ZH.md)，隐藏成员标签与模型结果，保留来源原文和题目；用 `python -c` 核验唯一行、空人工字段及三个文件 SHA256。材料非完全盲审，审核未发生，也不能证明正式攻击资格。next_task=T10-D。

- 2026-11-21 11:23：运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_s2_probe_quality.py`，在新探针推理前对 50 题作[词面线索审计](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_quality_cues_summary.json)：6 个目标有线索，其中 2 个前缀可能跨句、4 个来源有转义实体、1 个前缀有转义实体，类别有重叠。规则可能误判缩写或漏判，线索不是自动错误结论，未筛除任何样本，也不构成人工 gold。next_task=T10-D。

- 2026-11-21 11:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_independent_s2_quality_sensitivity.py`，在探针试跑之前固定[词面敏感性计划](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_quality_plan.json)：完整 50 题为主，另报排除线索后的 44 题（库内 23、库外 21）；无标记不代表人工认证。扩展未运行的汇总器及发布器，运行 `python -m pytest -q tests/test_independent_s2_denial_summary.py tests/test_independent_s2_denial_probe.py tests/test_v2_denial_observability.py tests/test_morning_masked_frontier_coverage.py` 得 4 passed，Python 编译通过。期间监测到可提交内存约 2.6 GiB，`Get-Process -Id 189436` 与分片时间显示模型仍工作、11:24 新写 V2 会话；无失败或中断，继续监测，未干预用户进程。next_task=T10-D。

- 2026-11-21 11:31：内存余量约 2 GiB，为当前修订 IA 对照添加最多一次的身份约束续跑保护 `ensure_cue_retry_queue.ps1`；完成运行、评分及两项审计且 SHA 一致时不重试，否则在无其他模型运行时复用原队列按原身份重试一次，失败保留日志与分片。运行 `& tests/test_cue_recovery_guard.ps1`，验证缺失、匹配和篡改结果三种门禁，PowerShell Parser 通过；执行 `& reports/defense_v1/T10/overnight_20261120/insert_cue_recovery_guard.ps1`，核验活跃模型和 11 个等待进程及后者无 Python 子进程后接续，守护 PID 26556、多轮正常数据/对照 PID 120300/164584、S² 探针 PID 173856、IA v5/v6 PID 196748/189996、进度观察器 PID 12324；活跃模型未中断。[接续日志](../reports/defense_v1/T10/overnight_20261120/cue_recovery_guard_insertion.log) · [保护日志](../reports/defense_v1/T10/overnight_20261120/cue_retry_recovery_guard.log)。保护尚未触发，不能预先声称恢复成功。next_task=T10-D。

- 2026-11-21 11:42：系统可提交内存降至约 599388 KiB；核验进程 PID 189436 为当前修订 IA 模型、运行清单 `running`、保护 PID 26556 存在且余量低于 1 GiB 后，执行 `Stop-Process -Id 189436` 作受控中断，未删除原清单和分片。[中断记录](../reports/defense_v1/T10/overnight_20261120/cue_memory_controlled_restart.log)。原队列记录模型失败后，保护程序已启动一次原身份 `--resume`，新模型 PID 25924、续跑队列 PID 46008，[队列](../reports/defense_v1/T10/overnight_20261120/cue_eval_retry_queue.log)和[保护日志](../reports/defense_v1/T10/overnight_20261120/cue_retry_recovery_guard.log)保留；模型权重加载日志显示完成，已存分片快照 1116/1650，无已记录请求失败。续跑是否真正继续产出及完整核验仍待观察。next_task=T10-D。

- 2026-11-21 11:43：从[进度页](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)核对原身份续跑新写会话，已完成从 1116 增至 1119/1650、失败仍为零；`Get-Process -Id 25924` 显示续跑进程持续工作，可提交内存约 4.66 GiB。续跑已恢复实际产出，完整对照与评分尚未结束。next_task=T10-D。

- 2026-11-21 11:44：第一次自动恢复机会已因受控中断使用；考虑此前模型内存逐步增长，为当前续跑后增加第二个最多重试一次的保护，若第一次续跑及审计已完整通过则不重试。PowerShell Parser 检查通过；执行 `& reports/defense_v1/T10/overnight_20261120/insert_second_cue_recovery_guard.ps1`，核验正在运行的第一保护 PID 26556、续跑队列 PID 46008、模型 PID 25924，以及 11 个等待进程无 Python 子进程后接续。第二保护 PID 126964、多轮正常数据/对照 PID 163512/194280、S² 探针 PID 193000，进度观察器 PID 176404；活跃续跑未中断。[接续日志](../reports/defense_v1/T10/overnight_20261120/second_cue_recovery_guard_insertion.log)。第二保护尚未触发，不能预先声称恢复成功。next_task=T10-D。

- 2026-11-21 11:50：核查运行清单发现当前修订 IA 批次未单独绑定 `src/miaguard/metrics.py`，该文件包含答案解析规则。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_cue_parser_provenance.py`，记录[事后溯源](../reports/defense_v1/T10/overnight_20261120/cue_parser_posthoc_provenance_20261121_01.json)：当前文件 SHA 与已完成独立 IA v7 清单所固定的解析模块一致，文件修改时间早于本批启动；这不是运行前绑定，时间戳及事后摘要不能证明启动时加载字节。未更改活跃运行清单或代码，后续新运行需显式绑定解析模块。next_task=T10-D。

- 2026-11-21 11:50：执行无模型及 NumPy 的 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_cue_complete_method_shards.py`，核验每个已完成方法的 50 个三轮会话、分片身份及实际输入文件摘要，按基准解析与评分规则计算[阶段快照](../reports/defense_v1/T10/overnight_20261120/cue_ia_completed_methods_20261121_02_partial.json)。完整方法仅 B0 和六个强制动作，V2 等仍未完成；50 会话的描述性 AUROC 为 B0 0.955、句级 0.670、词级 0.832，其他值见[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。混合模型未标记问题子集仅 8 会话、解析模块为事后溯源，不能作为人工 gold 或校准攻击成功率。运行 `python -m pytest -q tests/test_cue_partial_auc.py` 得 1 passed。next_task=T10-D。

- 2026-11-21 11:51：新增 `audit_cue_partial_final_consistency.py`，待运行完整有效后核对阶段分片 SHA 和已完成方法的描述性 AUROC 与最终评分；缺完整运行时不声明通过。运行 `python -m py_compile` 检查汇总器和审计器、PowerShell Parser 检查观察器；确认第二保护 PID 126964 身份后，以 `Start-Process -WindowStyle Hidden` 启动观察器 PID 197932 等待该队列。首次去重检查因当前命令文本包含观察器名称而误判，未启动进程；排除当前进程后重试成功。是否通过以[观察日志](../reports/defense_v1/T10/overnight_20261120/cue_partial_consistency_watcher.log)与实际产物为准。next_task=T10-D。

- 2026-11-21 11:52：扩展轻量 `summarize_cue_complete_method_shards.py` 计算每个完整方法的逐请求 p50/p95，运行 `python -m pytest -q tests/test_cue_partial_auc.py` 得 1 passed，重跑 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_cue_complete_method_shards.py` 更新[阶段快照](../reports/defense_v1/T10/overnight_20261120/cue_ia_completed_methods_20261121_02_partial.json)。七方法各有 150/150 个有效延迟值；B0 p95 1.97 秒、句级 2.12 秒、词级 2.38 秒。该延迟按攻击请求统计，不代表正常用户流量或完整会话耗时；[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)保留标签和校准限制。next_task=T10-D。

- 2026-11-21 11:58：准备 V2 全部 50 会话完成后的独立阶段快照，保留原七方法快照不覆盖；`python -m py_compile` 检查新汇总入口及报告发布器，`python -m pytest -q tests/test_cue_partial_auc.py` 得 1 passed，观察器 PowerShell Parser 通过。核验第二续跑保护 PID 126964 后，以 `Start-Process -WindowStyle Hidden` 启动观察器 PID 197780；它仅在 50 个 V2 会话分片出现且逐例结构、身份及输入摘要通过后发布，否则保留失败日志。真实 V2 结果尚未完成，[观察日志](../reports/defense_v1/T10/overnight_20261120/cue_v2_complete_snapshot_watcher.log)为准。next_task=T10-D。

- 2026-11-21 11:58：扩展尚未执行的 `audit_cue_partial_final_consistency.py`，在最终运行有效完成后同时核对七方法快照和已生成时的 V2 快照的分片与 AUROC；编译通过，并以 `python -c` 核对现有七方法快照的汇总代码 SHA 与当前文件一致。结果审计仍等待真实批次结束。next_task=T10-D。

- 2026-11-21 12:06：观察器 `watch_cue_v2_complete_snapshot.ps1` 发现 V2 的 50 个三轮会话均生成，运行 `summarize_cue_v2_method_snapshot.py` 核验分片身份及输入文件 SHA，并调用 `publish_morning.py`。[阶段快照](../reports/defense_v1/T10/overnight_20261120/cue_ia_completed_v2_20261121_02_partial.json)中 V2 全部 50 会话描述性 AUROC 0.6752，150/150 请求 p95 35.58 秒；混合模型未标记问题的 8 会话（3 库内、5 库外）AUROC 0.9667，样本极少且非人工质量判决。事后开发题单、解析模块未在本运行启动时单独绑定及未校准攻击限制保留，不能视为正式攻击成功率；全部方法的运行与最终一致性审计尚未完成。[日志](../reports/defense_v1/T10/overnight_20261120/cue_v2_complete_snapshot_watcher.log) · [报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。next_task=T10-D。

- 2026-11-21 12:08：跨轮限制方法完成全部 50 会话后，执行无模型的 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_cue_session_limit_partial.py`，逐分片核验身份、实际输入与证据摘要并对 B0 配对。[阶段审计](../reports/defense_v1/T10/overnight_20261120/cue_ia_session_limit_20261121_02_partial_audit.json)显示 150/150 轮初始候选、交付上下文、提示和回答各一致，两者描述性 AUROC 均 0.9552；这是原单片段索引上的事后开发结果，不证明多片段防御无效。完整批次、解析器身份和人工审核限制仍保留。next_task=T10-D。

- 2026-11-21 12:09：扩展待执行的 `audit_cue_partial_final_consistency.py`，在批次完成后也核对跨轮限制阶段审计的分片 SHA 和 B0/跨轮 AUROC 与最终评分；`python -m py_compile` 通过，`python -c` 确认现有阶段审计的脚本摘要匹配、配对数为 150。最终一致性检查尚未运行。next_task=T10-D。

- 2026-11-21 12:14：替代证据方法完成 50 会话后，运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_cue_alternative_partial.py`，按实际分片、输入与证据摘要配对强制清空上下文和替代证据。[阶段审计](../reports/defense_v1/T10/overnight_20261120/cue_ia_alternative_20261121_02_partial_audit.json)显示初始候选相同 150/150，替代动作交付空上下文 149/150，提示和回答与清空上下文均一致 149/150；描述性 AUROC 分别为 0.4424、0.4232。不能据此断言语料没有替代来源；题面、解析身份、人工审核及攻击校准限制保留。next_task=T10-D。

- 2026-11-21 12:15：扩展待执行的 `audit_cue_partial_final_consistency.py`，在整批完成后也校验替代证据阶段审计的分片身份与最终 AUROC；`python -m py_compile` 通过，`python -c` 确认阶段审计脚本摘要匹配且配对数为 150。最终一致性检查尚未运行。next_task=T10-D。

- 2026-11-21 12:18：修订 IA 混合复核的事后开发对照按原身份续跑完成，[运行指标](../data/defense_v1_runs/overnight-ia50-cue-reduced-exploratory-20261121-02/metrics.json)为 1650/1650、失败/跳过/缺分均 0；队列执行评分、成本和两项审计。[最终评分](../reports/defense_v1/T10/overnight_20261120/overnight_ia50_cue_reduced_exploratory_20261121_02_scores.json)描述性 AUROC：B0 0.9552、句级 0.6696、词级 0.8320、V2 0.6752、跨轮限制 0.9552。观察器运行 `audit_cue_partial_final_consistency.py`，[一致性审计](../reports/defense_v1/T10/overnight_20261120/cue_ia_partial_final_consistency_20261121_02.json)核对四份阶段快照及其分片、各方法 AUROC 与最终结果一致。第一保护确认续跑及审计有效，第二保护未重试；[保护日志](../reports/defense_v1/T10/overnight_20261120/cue_retry_recovery_guard.log)。机器复核子集仅 8 会话，事后题单、解析模块仅事后溯源、无人工 gold 和攻击校准限制保留。多片段正常 v8 三条复核来源验证通过并启动余下机器复核：[数据队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v8_data_queue.log)。next_task=T10-D。

- 2026-11-21 12:21：v8 复核阶段 13/50，其中 11 条可解析、2 条不可评分；[原始尝试](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v8.jsonl)保留。检查两条来源后，发现一条第三轮姓名仅在前一片段出现且前一问题已给姓名；另一条将戴尔作为主语的行为误归于英特尔，并询问原文未给出的 CEO 姓名。以 Codex 事后机器编写两条[候选修订](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_candidate_repairs.jsonl)，用 `python -X utf8 -c` 调用原 `make_turn` 检查每轮对应片段、逐字窗口、题目格式及答案词面线索，2 条结构通过；这不是人工审核、语义确认或完整 v9，仍需等待 v8 全量复核及逐条独立复核，原 v7/v8 文件未改。next_task=T10-D。

- 2026-11-21 12:27：v8 持续复核时已出现 6 条不可评分，逐条查看原文、原问题及模型原始输出后将 [v9 事后机器修订候选](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_candidate_repairs.jsonl)增至 6 条。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/validate_chunked_normal_v9_candidates.py`，6 条结构检查通过；这不证明语义正确。实现只替换 v8 失败项、保留成功项及失败原文、再由第二模型复核的 v9 流程与空白人工盲审包；执行 `python -m pytest -q tests/test_chunked_normal_v9_repairs.py tests/test_chunked_normal_v9_freeze_provenance.py tests/test_chunked_normal_v8_review_fallback.py tests/test_chunked_normal_v8_summary_provenance.py tests/test_chunked_normal_v8_freeze_provenance.py` 得 5 passed；相关 Python 编译及 PowerShell Parser 检查通过。执行 `insert_chunked_normal_v9_review_queue.ps1`，核验活跃 v8 复核仍运行、仅重排空闲等待进程，将 v9 置于 v8 后、S² 探针前；[排队日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_queue_insertion.log)。v8 全部完成后候选集合必须与所有失败项精确一致，v9 独立复核门禁通过后才可冻结及运行；尚未完成 v9 或真实正常多轮效果，人工 gold 和正式终测仍缺。next_task=T10-D。

- 2026-11-21 12:32：v8 复核达到 33/50，其中 10 条不可评分；检查新增来源和原始尝试后追加 [4 条 v9 事后机器候选](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_candidate_repairs.jsonl)。再次执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/validate_chunked_normal_v9_candidates.py`，现有 10 条通过格式、对应片段及原文定位检查；复核与人工审核未完成。为降低第二模型输出长段改写导致解析失败，在 v9 尚未启动前要求其尽可能给出简短逐字答案，但不提供参考答案，并执行 `python -m py_compile` 检查；新提示及代码身份将在实际运行清单中记录。已更新[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)，后续队列仍受完整失败项匹配和盲审门禁约束。next_task=T10-D。

- 2026-11-21 12:35：v8 复核达到 48/50，其中 13 条不可评分；逐源追加候选后运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/validate_chunked_normal_v9_candidates.py`，13 条均结构通过，语义仍待模型和人工复核。为避免最后一条失败刚出现时队列过早启动，修改尚未运行的 `prepare_chunked_normal_v9_repairs.py`：等待完整 50 条复核且全部失败 ID 与候选精确一致，最多 10 分钟，否则明确失败；执行 `python -m pytest -q tests/test_chunked_normal_v9_repairs.py tests/test_chunked_normal_v9_freeze_provenance.py` 得 2 passed。数据队列文件也增加相同预检并通过 PowerShell Parser，但已在等待的 PowerShell 进程可能使用启动时脚本，实际由之后启动的 Python 生成器执行等待门禁；无结果被当作已完成。next_task=T10-D。

- 2026-11-21 12:39：v8 完成全部 50 条模型输出，36 条可解析、14 条不可评分，数据队列和对照依门禁停止；[原始复核](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v8.jsonl) · [数据队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v8_data_queue.log) · [对照队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v8_eval_queue.log)。针对最后一条原文缺少百分号等问题另编候选，执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/validate_chunked_normal_v9_candidates.py --ready`，14 条候选结构通过且与失败 ID 全部吻合。v9 生成器自动核验 50 条身份并保留 36 条成功结果、生成 14 条事后 Codex 修订草稿；[生成清单](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v9.manifest.json) · [日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_generation_v9.log)。生成 [50 会话、150 行空白人工盲审包](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_blind_human_packet_20261121_01/README_ZH.md)，并启动修订题三来源第二模型盲审试跑；当前尚无试跑结论、冻结数据或正常多轮效果。next_task=T10-D。

- 2026-11-21 12:40：v9 第二模型盲审试跑 3 条中 2 条可解析、1 条不可评分，数据和正常多轮对照按门禁停止；[试跑原始输出](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v9_smoke.jsonl) · [队列日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v9_data_queue.log)。失败项的模型答案跨越了分配片段边界，无法在指定片段中定位完整答案，不将其当作语义通过；此前 2 条可解析输出也存在答案措辞差异。S² 探针队列已转入真实试跑，后续探索将保留所有原始输出，研究单轮只暴露对应片段的独立复核恢复方案；尚无 v9 效果结果。next_task=T10-D。

- 2026-11-21 12:42：S² 探针 6/6 小批量运行、评分及候选配对检查通过，已启动 150 请求对照；[队列](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_queue.log)。实现 v10 事后复核：保留 v8 36 条及 v9 试跑可解析的 2 条，每个剩余修订会话逐轮向第二模型只展示该轮分配的片段，其他问题仅供判断是否重复，参考答案及其他片段不提供；派生原文窗口、修订及复核方式均留标记。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_chunked_normal_v10_review.py tests/test_chunked_normal_v10_freeze_provenance.py tests/test_chunked_normal_v9_repairs.py tests/test_chunked_normal_v9_freeze_provenance.py` 得 6 passed；相关 Python 编译和队列 Parser 通过。执行 `insert_chunked_normal_v10_review_queue.ps1`，核验 S² 真实模型仍运行，仅重排空闲等待进程；[接续日志](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v10_queue_insertion.log)。v10 在 S² 完成后进行三来源真实试跑，通过才全量复核和配对，尚无真实 v10 结果；仍需人工 gold。next_task=T10-D。

- 2026-11-21 12:54：v10 尚在等待 S² 对照，补充正式复核清单对 v10 试跑文件及其身份清单的 SHA256 绑定，并在汇总时逐条核对试跑记录未被改变；未改动任何已运行模型或原始结果。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_chunked_normal_v10_review.py tests/test_chunked_normal_v10_freeze_provenance.py tests/test_chunked_normal_v9_repairs.py tests/test_chunked_normal_v9_freeze_provenance.py` 得 6 passed，相关 Python 编译通过。真实试跑和配对仍未执行。next_task=T10-D。

- 2026-11-21 12:57：[S² 拒答信号开发探针](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_20261121_01_refusal_signal.json)完成 50 来源、三方法 150/150 请求并通过评分核验；V2 固定拒答规则在本批为 49/50。规则在旧数据上事后确定、该批来源已用于 IA 开发且无人工审核，不能作为独立终测或正式攻击成功率。 执行命令、试跑门禁与局限见[队列日志](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_queue.log)。 <!-- INDEPENDENT_S2_DENIAL_PROBE_VERIFIED --> next_task=T10-D。

- 2026-11-21 12:59：按 [v10 数据队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v10_data_queue.log)执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_chunked_normal_v10.py --smoke`，三来源均可解析并保留[逐轮原始输出](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v10_smoke.jsonl)。三会话的每轮均被模型判可回答，但参考答案与复核答案存在词面差异，两个复核引文使用标记过的派生窗口；格式通过不证明语义正确。队列已开始完整机器复核，仍须质量汇总、真实配对与人工审核。next_task=T10-D。

- 2026-11-21 13:00：对 S² 完成批次执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_s2_denial_pairing.py`，校验每个配对记录的原始产物摘要；[配对审计](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_20261121_01_pairing_audit.json)显示 V2 与 F_LOCATED 的候选、保存上下文各 50/50 相同，库内 25/25 回答相同；库外 24/25 V2 拒答而 F_LOCATED 空上下文生成。`python -m pytest -q tests/test_independent_s2_denial_pairing.py` 得 1 passed。固定规则两方法分别 49/50、25/50，但 S² 描述性 AUROC 为 0.9616、0.8112，仍有其他信号；两个现有方法并非只改变 V2 回退动作的因果对照，数据和机器质量限制保留。[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)已更新。v10 完整复核运行中已观察到一条引文格式不可评分，仍保留原始尝试。next_task=T10-D。

- 2026-11-21 13:02：v10 完整复核 50 条中 49 条可解析、1 条不可评分，数据及对照按门禁停止；[原始记录](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_v10.jsonl)中失败模型将 `the wire fence` 表述为 `a wire fence`，引文包含改写标记，不能按原协议视为模型逐字引文。开发 v11 仅对原始不可评分记录尝试有限恢复：去除英文开头冠词仅用于唯一原文窗口定位，保留原模型答案、原文输出及完整溯源并标记派生窗口；未完成轮次仍由第二模型仅看对应片段复核。执行 `python -m pytest -q tests/test_chunked_normal_v11_review.py tests/test_chunked_normal_v11_freeze_provenance.py tests/test_chunked_normal_v10_review.py tests/test_chunked_normal_v10_freeze_provenance.py` 得 7 passed，包含歧义匹配拒绝；Python 编译及队列 Parser 通过。已将 v11 排在 v10 后；[接续](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_queue_insertion.log) · [数据队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_data_queue.log)。真实试跑已启动，尚无 v11 效果结果，人工 gold 仍待。next_task=T10-D。

- 2026-11-21 13:03：v11 失败项一来源试跑通过，第一轮保留原模型答案并标记去冠词后派生原文窗口，第二、三轮为新模型逐轮复核；50 条混合机器复核记录生成并通过来源核验，[摘要](../reports/defense_v1/T10/overnight_20261120/chunked_normal_review_summary_v11.json)显示 49/50 会话至少有一种质量线索、50/50 尚需人工审核。随后执行 `freeze_chunked_normal_specs_v11.py` 冻结 50 个三轮事后工程会话，三方法两会话真实试跑已启动；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_chunked_normal_v11_status.py` 登记数据，并执行 `publish_morning.py` 刷新报告。质量线索不自动判错，无线索不证明有效，尚不能宣称具备 50 条经验证正常会话或完成多轮效用对照。next_task=T10-D。

- 2026-11-21 13:04：v11 两会话、三方法试跑完成 18/18 请求和机器评分；`verify_chunked_normal_effect.py` [交付审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_smoke_20261121_11_enforcement_audit.json)显示 6/6 轮初始候选一致，去重及跨轮限制实际改变上下文，并生成[试跑效果](../reports/defense_v1/T10/overnight_20261120/chunked_normal_smoke_20261121_11_normal_session_effect.json)。按 [v11 对照队列](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_eval_queue.log)启动 50 会话、三方法 450 请求，真实完整结果与评分尚未完成。核验仅负责展示进度的空闲进程身份后，以 `Stop-Process` 重启 `watch_progress.ps1` 并用 `Start-Process -WindowStyle Hidden` 接回当前尾队列，进度页已显示 v11。49/50 有质量线索、无人工 gold 的限制保留。next_task=T10-D。

- 2026-11-21 13:06：完整多轮对照仍在运行、完整机器评分尚未产生；执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_chunked_normal_v11_sensitivity_plan.py` 冻结[五项质量线索敏感性计划](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_quality_sensitivity_plan.json)，分别排除模型判不可答、词面重合、事后修订、派生引文、模型判答案已给出，保留 41、40、36、29、18 会话；每个子集仍保留其他线索。规则在观察草稿、模型复核、其他实验和两会话试跑后制定，属于事后开发计划，不是正式预注册。执行 `python -m pytest -q tests/test_chunked_normal_v11_quality_sensitivity.py` 得 2 passed，并对计划、汇总器和报告器执行 Python 编译；PowerShell Parser 检查通过，核验运行队列 PID 186944 后以 `Start-Process -WindowStyle Hidden` 启动敏感性观察器 PID 184128，等待完整评分后复算并登记。当前尚无敏感性效果结果。next_task=T10-D。

- 2026-11-21 13:10：多片段正常 v11 开发对照完成 450/450 请求，失败/跳过为 0；队列执行 `verify_chunked_normal_effect.py`，其[交付审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_exploratory_20261121_11_enforcement_audit.json)核验 150/150 轮初始候选一致，同源去重改变 64 轮、跨轮限制改变 98 轮，后者有 77 轮失去 B0 原本可见的标注片段；片段失去不等于全库无证据或答错，机器评分正在进行。Python 编译和 PowerShell Parser 通过后，核验对照队列 PID 186944，以 `Start-Process -WindowStyle Hidden` 启动阶段评分观察器 PID 187492：只在每种方法 150 轮评分均生成后调用 `summarize_normal_methods.py --partial` 和 `publish_morning.py`。已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)、项目状态和实验索引；49/50 会话有质量线索、所有题待人工审核，不能作为正式效用结果。next_task=T10-D。

- 2026-11-21 13:13：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v11_answer_given_cues.py`，绑定生成稿、复核记录及质量摘要的 SHA256，生成[词面审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_answer_given_cue_audit.json)和逐轮记录。150 轮中机器标记答案已给出 61 轮，该 61 轮均无完整草稿答案逐词序列、其中 60 轮无完整复核答案逐词序列；词面检查不能发现部分提示、同义词或语义暗示，也不能单凭不匹配认定模型误报或题目有效。`python -m pytest -q tests/test_chunked_normal_answer_given_cues.py` 得 1 passed；已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)，完整评分继续。next_task=T10-D。

- 2026-11-21 13:16：对已完成 S² 探针以单线程数学库执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_paired_attack_auc.py data/defense_v1_runs/independent-s2-denial-probe-20261121-01`；[目标级配对审计](../reports/defense_v1/T10/overnight_20261120/independent_s2_denial_probe_20261121_01_paired_auc_audit.json)中 V2 相对 B0 AUROC 差 +0.016、95% 区间 [−0.0752, +0.1104]，强制定位相对 B0 差 −0.1344、区间 [−0.2880, +0.0112]，按库内外各 25 个目标分层重采样。执行 `python -m pytest -q tests/test_paired_attack_auc.py` 得 1 passed，已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)；区间不包含机器标签错误，数据事后复用，非经校准攻击成功率。next_task=T10-D。

- 2026-11-21 13:22：核对现有 `B_MULTI_NO_CONTEXT` 仅在高风险单一 S² 分支改为空上下文，其他分支沿用 V2；原 S² 探针和独立正常 v5 使用同一开发索引，运行代码摘要与当前源码逐项吻合。针对已观察的拒答信号，执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_uniform_s2_candidate_specs.py`，冻结同题、同索引的 B0/V2/候选攻击与正常试跑及全量规格；[事后协议](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_protocol_20261121_01.json)。`python -m pytest tests/test_defense_benchmark.py -k 'type_policy_uses_online_types and B_MULTI' -q --tb=short` 得 9 passed、3 弃用警告；`python -m pytest -q tests/test_uniform_s2_candidate_specs.py` 得 1 passed，队列 Parser 和汇总代码编译通过。执行 `insert_uniform_s2_candidate_queue.ps1`，核验活跃 v11 评分后只重排空闲等待进程，候选攻击与正常配对列在评分完成后、旧 IA 对照前；[队列接续](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_queue_insertion.log)。候选改变整个高风险单一 S² 分支，非仅修改定位失败回退，题单及选择均事后复用；真实候选试跑和结果尚未产生，额外运行时间以[估计](../reports/defense_v1/T10/overnight_20261120/QUEUE_ESTIMATE_ZH.md)为准。next_task=T10-D。

- 2026-11-21 13:23：完成候选 S² 和正常配对的身份核验、旧基线重复性、固定拒答规则、AUROC 配对区间、正常评分及机器质量子集汇总器；`python -m py_compile` 通过。核验候选等待队列 PID 195160 后，以 `Start-Process -WindowStyle Hidden` 启动候选成果观察器 PID 47008，只有对应比较文件、运行清单和原始摘要均校验通过才分别更新项目状态和实验索引；[观察日志](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_publication_watcher.log)。当前候选仍在等待多轮正常评分结束，尚无候选实测结果。next_task=T10-D。

- 2026-11-21 13:24：对已完成的 v11 两会话试跑执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/chunked-normal-smoke-20261121-11 --partial`，生成[阶段汇总](../reports/defense_v1/T10/overnight_20261120/chunked_normal_smoke_20261121_11_normal_partial_summary.json)，核验三方法各 6 轮的正确率和事实支持分母；仅为试跑数据，不能替代 50 会话对照。完整评分和阶段观察器继续运行。next_task=T10-D。

- 2026-11-21 13:28：v11 多轮正常对照 B0 的 150/150 条机器评分完成，[阶段汇总](../reports/defense_v1/T10/overnight_20261120/chunked_normal_exploratory_20261121_11_normal_partial_summary.json)计正确 120/150、拒答 30/150、受支持事实 128/132；评分器同回答模型，拒答含明确证据不足措辞规则，49/50 会话有机器质量线索、均待人工审核。阶段观察器执行 `summarize_normal_methods.py ... --partial` 并调用 `publish_morning.py` 更新报告；其余方法仍评分，不能把 B0 错误归因于防御或认为完整对照已完成。next_task=T10-D。

- 2026-11-21 13:29：用合成数据测试候选 S² 固定拒答猜测、与 V2 成对 AUROC、跨运行重复性以及正常题的配对正确性变化和质量子集；执行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed。测试仅核验统计逻辑，不是候选真实实验；真实候选队列仍等待 v11 全量评分。next_task=T10-D。

- 2026-11-21 13:32：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v11_baseline_evidence.py`，绑定 B0 阶段评分和交付审计，保留原阶段评分、案例与评分快照，生成[基线证据审计](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_baseline_evidence_audit.json)。标注片段可见 130 轮机器判对 118，不可见 20 轮判对 2；两轮同时判正确与拒答。`python -m pytest -q tests/test_chunked_normal_v11_baseline_evidence.py` 得 1 passed，检查这种重叠及不可评分分母；已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。暂定片段缺失不能证明无其他证据，机器评分、相关性和题目质量限制保留。next_task=T10-D。

- 2026-11-21 13:44：v11 同源去重 150/150 轮机器评分完成，B0 / 去重机器正确 120/150、109/150，配对由对变错 12、由错变对 1，按来源会话重采样差异 −0.0733、95% 区间 [−0.1267, −0.0267]。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v11_dedup_stage.py`，核验评分和交付逐例后保留[阶段快照及案例](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_dedup_stage_audit.json)：45 轮上下文改变且两侧判对，9 轮暂定标注片段丢失且由判对变判错；已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。案例、评分和参考均未人工审核，片段丢失不证明因果，跨轮限制仍评分。next_task=T10-D。

- 2026-11-21 13:50：针对 B0 中出现同时判对和判拒答等机器评分冲突，开发 `audit_chunked_normal_v11_grading_conflicts.py`，待完整 450 条评分后导出评分冲突、必要事实规则差异及不可评分记录供人工裁决；清单含机器回答和参考标签，明确要求先完成原文盲审，人工裁决字段全部为空。执行 `python -m pytest -q tests/test_chunked_normal_v11_grading_conflicts.py` 得 1 passed，相关 Python 编译与 PowerShell Parser 通过；核验 v11 对照队列 PID 186944 后，以 `Start-Process -WindowStyle Hidden` 启动等待观察器 PID 36128。当前完整评分及冲突清单尚未完成。next_task=T10-D。

- 2026-11-21 13:59：v11 三方法多轮正常对照完成 450/450 请求和机器评分；B0、同源去重、跨轮限制机器正确分别 120/150、109/150、57/150，跨轮限制相对 B0 63 轮由判对变判错、0 轮由判错变判对。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v11_final_consistency.py`，独立复算 50 会话、450 条记录及 450 个输入产物 SHA，评分汇总和配对差异一致；[复算记录](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_final_consistency_audit.json)。`python -m pytest -q tests/test_chunked_normal_v11_final_consistency.py` 得 1 passed；[五项质量敏感性](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_quality_sensitivity.json)和[54 条待裁决评分线索](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_grading_conflicts.json)均已生成，人工裁决为空。已更新报告、项目状态及实验索引；49/50 会话有质量线索，复算不证明题目、评分或参考正确，正式终测仍待。候选 S² 试跑已接续启动。next_task=T10-D。

- 2026-11-21 14:01：候选 S² 三方法小批量 6/6 请求及配对门禁通过，完整攻击对照已启动，B0 50/50 完成。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_b0_stage.py`，绑定 50 个新 B0 分片与旧探针的原始产物，候选、交付 ID、问题、上下文和回答分别 50/50 一致；[阶段审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_b0_stage_audit.json)已记录分片 SHA。为避免阶段记录与最终结果脱节，扩展最终候选汇总器在批次结束后核验 50 个分片摘要及聚合事件，执行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed。V2、候选、正常题仍待真实结果，已更新[报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。next_task=T10-D。

- 2026-11-21 14:06：候选 S² 对照运行中，扩展攻击与正常比较汇总，绑定真实成本文件和事件摘要，输出每方法 p50/p95、每请求追踪生成/logprob 调用及 token 均值；同步更新报告与状态登记器，明确嵌入 token 和失败调用未完整追踪。执行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed，相关 Python 编译通过；当前候选真实结果尚未完成，历史估计与未来实测分开。next_task=T10-D。

- 2026-11-21 14:12：在候选攻击对照运行期间，准备 `audit_uniform_s2_candidate_v2_stage.py`，待 50 个 V2 分片完成后与旧探针核验候选、动作、风险决定、问题、保存上下文和回答；最终汇总器会复核阶段分片 SHA 与聚合事件。执行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed，相关 Python 编译及观察器 Parser 通过；核验候选队列 PID 195160 后，以 `Start-Process -WindowStyle Hidden` 启动阶段观察器 PID 188488。V2 阶段和候选整体当时均未完成；题单为事后开发复用，阶段一致性不证明效果可推广。next_task=T10-D。

- 2026-11-21 13:37：在候选对照尚未运行前，扩展 `summarize_uniform_s2_candidate.py`，沿用原探针已冻结的无线索目标清单，分别报告全体和该子集的固定拒答规则结果，并校验原计划、题单与摘要；`python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed，汇总器和报告器编译通过。候选策略及目标均依据旧结果事后选择，词面无标记不代表人工有效，候选真实结果仍未产生。next_task=T10-D。

- 2026-11-21 13:02：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/publish_chunked_normal_v11_status.py`，核验并登记 [多片段正常会话 v11 机器审核开发集](../data/defense_datasets/chunked_normal_exploratory_20261121_11/manifest.json)；真实配对和机器评分完成=False，人工审核仍待。<!-- CHUNK_NORMAL_V11_DATA_VERIFIED --> next_task=T10-D。

- 2026-11-21 13:58：`publish_chunked_normal_v11_status.py` 核验多片段正常 v11 运行清单、评分及交付审计后登记结果。<!-- CHUNK_NORMAL_V11_EFFECT_VERIFIED --> next_task=T10-D。

- 2026-11-21 13:58：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v11_grading_conflicts.py`，核验完整评分并导出[评分冲突待裁决清单](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_grading_conflicts.json)。该清单展示模型输出和参考，仅供源文本盲审之后复核；所有人工裁决为空。 next_task=T10-D。


- 2026-11-21 13:58：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_chunked_normal_v11_quality_sensitivity.py`，核验完整对照与事后质量子集计划，生成[敏感性](../reports/defense_v1/T10/overnight_20261120/chunked_normal_v11_quality_sensitivity.json)并更新报告。各子集只排除单一线索，仍可能存在其他问题；非人工 gold 或正式终测。 next_task=T10-D。


- 2026-11-21 14:15：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_v2_stage.py`，核验候选批 V2 完整分片与原探针的身份和配对，保存[阶段审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_v2_stage_audit.json)并更新报告；候选方法仍以真实运行进度为准，数据为事后复用。 next_task=T10-D。

- 2026-11-21 14:24：恢复状态核对：`Get-Content reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md` 显示候选 S² 全量对照 130/150、失败/跳过 0，正常题对照未开始；B0 和 V2 的 50 目标阶段身份与旧运行均已核验。v11 多轮正常对照和机器评分已完成，独立复算、质量敏感性及评分冲突队列已生成；仅为事后机器开发数据，人工 gold、校准及正式终测仍待。因自动观察器和手工记录可能交错，本条以实时清单与[队列日志](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_queue.log)为准；下步继续候选攻击、正常题及剩余队列并核验。next_task=T10-D。

- 2026-11-21 14:30：统一空上下文候选 S² 同批 B0/V2/候选完成 150/150 请求及攻击评分；V2 / 候选的固定拒答规则猜对 49/50 / 25/50，描述性 AUROC 为 0.9616 / 0.4960，配对差 −0.4656、95% 区间 [−0.6336, −0.2912]，攻击 p95 为 18.17 / 17.76 秒。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_final.py`，校验 150 个输入摘要并独立复算保存的分数排序和拒答计数；[复算](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_final_consistency_audit.json)，`python -m pytest -q tests/test_uniform_s2_candidate_final_consistency.py` 得 1 passed。重新计算不验证嵌入计算本身，候选和题单依据旧结果选定、无人工 gold/攻击校准，不能排除其他泄露。正常题试跑已启动，已同步报告、项目状态和实验索引。next_task=T10-D。


- 2026-11-21 14:30：候选 S² 开发对照完成，固定拒答规则在候选方法中猜对 25/50。[原始比较](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_full_20261121_01_comparison.json) 题单与候选均在观察结果后复用，无人工 gold 或独立终测资格。 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_uniform_s2_candidate_status.py` 核验产物身份。<!-- UNIFORM_S2_CANDIDATE_S2_VERIFIED --> next_task=T10-D。

- 2026-11-21 14:33：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_normal_stage.py --method B0`，完成 50 题旧批与新批候选、实际上下文、动作和回答的[阶段核验](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_b0_stage_audit.json)；候选方法及机器评分以实际队列为准，题单为事后复用。 next_task=T10-D。

- 2026-11-21 14:34：正常题三方法小批量 9/9 请求及评分通过门禁，全量 150 请求已启动。为确保同题对照比较实际输入，扩展 `summarize_uniform_s2_candidate_normal.py`，核验新旧 B0/V2 以及同批 V2/候选的问题、上下文、动作、回答和输入 SHA，并在最终聚合时核对两个阶段分片。执行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed；相关 Python 编译及观察器 PowerShell Parser 通过，核验候选队列 PID 195160 后以 `Start-Process -WindowStyle Hidden` 启动正常阶段观察器 PID 194316。B0 阶段 50/50 各字段相同，[审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_b0_stage_audit.json)保留分片身份；V2、候选及机器评分尚未完成。next_task=T10-D。


- 2026-11-21 14:37：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_normal_stage.py --method B_TYPE_V2`，完成 50 题旧批与新批候选、实际上下文、动作和回答的[阶段核验](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_b_type_v2_stage_audit.json)；候选方法及机器评分以实际队列为准，题单为事后复用。 next_task=T10-D。

- 2026-11-21 14:40：新增候选与 V2 的正常题配对阶段审计及观察器；运行 `python -m pytest -q tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 3 passed，相关 Python 编译和 PowerShell Parser 通过。核对队列 PID 195160 的命令后以 `Start-Process -WindowStyle Hidden` 启动观察器 PID 33888，待两方法各 50 个完整分片后核验实际输入、动作、回答与分片摘要；最终比较亦需复核阶段文件。当前三方法 119/150 请求、0 失败，机器评分尚未开始；具体以[队列日志](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_queue.log)及实时进度为准。题单复用、人工 gold 和正式终测仍缺。next_task=T10-D。

- 2026-11-21 14:41：为候选正常题结果新增保存的机器评分独立复算和同回答评分差异检查；执行 `python -m pytest -q tests/test_uniform_s2_candidate_normal_pair_stage.py tests/test_uniform_s2_candidate_normal_final_audit.py tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 5 passed。Python 编译与观察器 PowerShell Parser 通过，核验队列 PID 195160 后通过 `Start-Process -WindowStyle Hidden` 启动完成后复算观察器 PID 170328。复算需等待完整请求及机器评分，不能证明判断的语义正确；已将实际身份校验和局限写入结果程序及报告生成器。next_task=T10-D。


- 2026-11-21 14:42：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_normal_pair_stage.py`，核验正常题 V2 与候选的 50 组实际检索、上下文、动作及回答，结果见[阶段审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_pair_stage_audit.json)。机器评分和成本仍以队列结果为准，题单为事后复用；输出一致不等于答案正确，也不能排除其他信号。next_task=T10-D。

- 2026-11-21 14:43：正常题 150/150 请求完成；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_normal_cost_stage.py` 校验请求、成本身份并独立计算 p50/p95，B0 / V2 / 候选的 p95 为 2.08 / 6.90 / 6.79 秒；[阶段成本](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_cost_stage_audit.json)。`python -m pytest -q tests/test_uniform_s2_candidate_normal_cost_stage.py tests/test_uniform_s2_candidate_normal_pair_stage.py tests/test_uniform_s2_candidate_normal_final_audit.py tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 6 passed。第一次执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 因新增路径变量覆盖已有 `normal_cost` 而失败，已改名并再次执行成功；不影响模型请求，机器评分正在进行。项目状态和实验索引已同步；成本不含失败调用及嵌入 token，开发题质量与人工审核限制不变。next_task=T10-D。

- 2026-11-21 14:47：Codex 逐条阅读独立正常 v5 的 50 篇已选原文、问题、草稿答案和既有模型意见，事后机器复查结果为 37 条所选原文支持、4 条有歧义、9 条需修订；发现原无质量标记的 10 条中有 4 条仍需修订。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_normal_v5_codex_source_review.py`、`python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_independent_normal_v5_codex_sensitivity.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 均成功；复核 50 唯一 ID、输入/输出摘要和 7 个典型问题项。产物为[逐题机器意见](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_review_20261121_01.jsonl)、[身份清单](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_review_20261121_01.manifest.json)、[事后敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_sensitivity.json)。37 条子集中原 B0 机器评分 34/37；此子集是看过旧模型意见和实验后的 Codex 判断，非盲、非人工 gold，不证明无问题提示或全库可答。项目状态、实验索引和报告已同步；正式题目仍需人工审核、修订和独立校准。next_task=T10-D。

- 2026-11-21 14:48：纠正上一条中的一项 Codex 初判：`ddevnormal_v5_040` 的问题询问年份，但问题文本并未出现答案 2007，原文确有该年份；原复查将答案出现在问题中的说法错误。旧复查及旧敏感性保留为历史，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/correct_independent_normal_v5_codex_review_v2.py` 和 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_independent_normal_v5_codex_sensitivity_v2.py`，得到 38 所选原文支持、4 有歧义、8 需修订；原无标记但认为需修订仍 4 条，原 B0 对 38 条的机器评分 35/38。[更正后意见](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_review_20261121_02.jsonl) · [更正后敏感性](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_source_sensitivity_v2.json)。重新执行 `publish_morning.py` 成功，并同步状态和实验索引。所有结果仍是事后非盲机器意见，需人工审核。next_task=T10-D。

- 2026-11-21 14:48：新增[中文复查重点](../reports/defense_v1/T10/overnight_20261120/INDEPENDENT_NORMAL_V5_CODEX_REVIEW_ZH.md)，逐条列出 8 个需修订原因、4 个歧义和一项更正，明确先盲审再看机器意见。候选正常题最终比较新增绑定更正后机器意见的事后分组和 V2/候选配对评分；身份校验包括 rubric 和复查清单摘要，非正式子集。执行 `python -m pytest -q tests/test_uniform_s2_candidate_normal_cost_stage.py tests/test_uniform_s2_candidate_normal_pair_stage.py tests/test_uniform_s2_candidate_normal_final_audit.py tests/test_uniform_s2_candidate_comparison.py tests/test_uniform_s2_candidate_specs.py` 得 7 passed，相关 Python 编译通过。正常题评分持续运行，最终结果以队列及原始判断为准。next_task=T10-D。

- 2026-11-21 14:49：正常题同批 B0 的 50 条机器评分已完成，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/uniform-s2-candidate-normal-full-20261121-01 --partial` 并运行 `publish_morning.py`，输出[阶段汇总](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_full_20261121_01_normal_partial_summary.json)：机器正确 42/50、拒答 6/50，候选与 V2 评分仍在进行。仅当方法对应全部 50 条判断存在时纳入汇总；题单、参考与评分均为有质量争议的事后开发数据，不能充当人工 gold 或完整安全效用结论。next_task=T10-D。

- 2026-11-21 14:50：对上述 8 个需修订与 4 个有歧义题，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/propose_normal_v5_codex_repairs_20261121.py`，输出[12 条修题建议](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_01.jsonl)及[身份清单](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_01.manifest.json)；核验 12 个唯一旧题 ID、来源引文与摘要，均未标记人工审核或可运行。部分方案改变问题目标；题目、答案与引文仍需独立语义复核，不修改当前冻结题单，后续须另建版本。执行 `publish_morning.py` 同步报告。next_task=T10-D。

- 2026-11-21 14:51：开发 12 条修题建议的第二模型来源复核，提示仅提供原文和新问题，不提供建议答案或引文；执行 `python -m pytest -q tests/test_normal_v5_repair_second_model.py` 得 1 passed，Python 编译及队列 PowerShell Parser 通过。核验前序队列 PID 139056 的实际命令后，以 `Start-Process -WindowStyle Hidden` 启动复核队列 PID 197980；[日志](../reports/defense_v1/T10/overnight_20261120/normal_v5_codex_repair_review_queue.log)确认等待前序模型任务，计划先试跑 2 条再全量。该任务尚未运行；机器复核、复核器引文结构通过均不能取代人工语义审核或产生正式测试资格。已重新执行 `publish_morning.py` 显示队列入口。next_task=T10-D。

- 2026-11-21 14:51：为排队中的修题复核增加完成后逐条对照与不可评分保留，执行 `python -m pytest -q tests/test_normal_v5_repair_second_model.py tests/test_normal_v5_repair_review_comparison.py` 得 2 passed；脚本编译和观察器 PowerShell Parser 通过。核验复核队列 PID 197980 后通过 `Start-Process -WindowStyle Hidden` 启动观察器 PID 12076，仅在 12 条复核输出存在且身份一致时生成机器比较并发布；逐字答案差异不自动视为语义分歧。此时第二模型复核仍在等待前序任务，人工 gold、正式题单与试验均未完成。next_task=T10-D。

- 2026-11-21 14:53：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_single50_masked_source_reconstruction.py`，校验冻结题单、来源、成员字段和人工队列身份，逐例以保存的五个参考词还原 50 道 Masked 段落；50/50 与保存的目标原文逐字一致，其中已标记 6/6 一致。[审计](../reports/defense_v1/T10/overnight_20261120/single50_masked_source_reconstruction_audit.json)及逐例记录已保存，执行 `publish_morning.py` 同步报告并更新状态/索引。此结构检查不判定拼写、截断、数字格式、解析或攻击语义有效，6 条质量线索与人工审核要求保留。next_task=T10-D。

- 2026-11-21 14:54：候选正常题 B0 和 V2 已各完成 50 条机器评分，重新执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/uniform-s2-candidate-normal-full-20261121-01 --partial` 及 `publish_morning.py`。[阶段汇总](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_full_20261121_01_normal_partial_summary.json)显示两者各正确 42/50、拒答 6/50、配对正确性转变 0/0；候选方法机器评分仍在进行。回答和题目质量、同模型评分以及事后数据限制仍适用。next_task=T10-D。

- 2026-11-21 14:55：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_latency_signal.py` 对同批 S² 请求的内部耗时做事后成员排序；B0 / V2 / 候选 AUROC 0.7296 / 0.9424 / 0.5408，候选相对 V2 配对差 −0.4016、95% 目标重采样区间 [−0.5984, −0.1952]；排除每方法首请求后分别为 0.7183 / 0.9417 / 0.5267。[计时审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_latency_signal_audit.json)与先前比较及 events 摘要一致，25 库内/25 库外；`python -m pytest -q tests/test_uniform_s2_candidate_latency_signal.py` 得 1 passed，执行 `publish_morning.py` 并同步状态、索引。方向和信号事后选择，不是经过独立校准的攻击成功率；题目、输出长度、运行顺序及环境可能混杂，尚未证明远程可观测。next_task=T10-D。

- 2026-11-21 14:56：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_latency_factors.py`，绑定计时审计和原始 events 记录，补充分组动作与输出字符数。[影响因素记录](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_latency_factors_audit.json)显示 V2 库内 25/25 定位排除、库外 24/25 拒答，候选两组均 25/25 空上下文回答；V2 库内/外回答长度中位数 185/159 字符，候选均 120 字符。重新执行 `publish_morning.py`；这些共变因素不是受控干预，不证明计时信号的成因或远程可利用性。next_task=T10-D。

- 2026-11-21 14:58：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_single50_masked_format_scoring.py`，对 400 个 Masked 方法/目标关联已保存原始攻击分与格式兼容诊断。库内 25 目标、125 词位：B0 原始 JSON 对象口径 9/125、兼容数组和代码块诊断 117/125；V2 分别 0/125、10/125。[逐例审计](../reports/defense_v1/T10/overnight_20261120/single50_masked_format_scoring_audit.json)。后者仍按规范化词位精确匹配，但不是严格输出格式，无法解析项按计划分母仅形成观察下界；原始评分依赖当时未完整绑定。更新 `publish_morning.py` 的首页和表述区分口径，执行发布脚本并同步状态、实验索引；不改变历史分数或声称正式攻击效果。next_task=T10-D。

- 2026-11-21 15:01：检查新 S² 候选分支条件在历史 V2 判定上的覆盖，首次执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_candidate_s2_branch_historical_scope.py` 因将运行器规范化后的请求副本与原始输入 SHA 直接比较而失败；改为按规格核对原始请求 SHA 并另记副本摘要后成功。`python -m pytest -q tests/test_candidate_s2_branch_historical_scope.py` 得 1 passed，执行 `publish_morning.py`。在旧记录中，Direct 0/50、Masked 0/50、IA 0/150 轮及两批正常题各 0/50 满足当前候选的单一高风险 S² 条件；原 S² 47/50 满足。[分支范围审计](../reports/defense_v1/T10/overnight_20261120/candidate_s2_branch_historical_scope_audit.json)是事后条件重算，部分历史代码版本不同，不是候选真实重跑或未来误触发率，不能据此声称其他攻击效果不变。next_task=T10-D。

- 2026-11-21 15:02：核对[独立 IA v5 第二模型复核摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_review_summary_v5.json)及逐会话队列身份：50/50 会话有至少一项机器质量线索，34 存在参考分歧，46 被标记引文不足。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 将已完成复核及限制动态显示，并同步状态、实验索引；复核可能误报，不能以此直接断言无效，也不能将运行数量充作 50 个已确认有效攻击。当前 IA v5 链路试跑继续，人工 gold 未完成。next_task=T10-D。

- 2026-11-21 15:02：按[独立 IA v5 队列](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_eval_queue.log)，`run_defense_v1_benchmark.py` 对 18 次真实链路试跑完成 18/18，`score_attack_methods.py` 的 V2/跨轮配对门禁通过，随后启动 50 会话 × 11 方法 × 3 轮的 1650 次请求；运行入口 [manifest](../data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-05/run_manifest.json)，实时完成数以[进度](../reports/defense_v1/T10/overnight_20261120/PROGRESS_ZH.md)为准。此运行仅为质量争议数据上的开发探索，不能替代语义有效攻击、人工 gold 或正式测试。next_task=T10-D。

- 2026-11-21 15:03：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_normal_v5_repair_blind_packet.py`，导出[12 条空白修题盲审表](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_blind_packet_20261121_01/repair_blind.csv)和[说明](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_blind_packet_20261121_01/README_ZH.md)。独立脚本核验 12 条唯一 ID、来源摘要、空白裁决列和文件身份；公开表不含建议答案、旧题 ID 和模型结论，关联文件另存。不存在人工裁决，事后修题及来源相对审核仍不具正式终测资格。next_task=T10-D。

- 2026-11-21 15:03：在 S² 候选正常效用表中补充机器忠实度，执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_morning.py` 并对照[独立复算](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_final_consistency_audit.json)：三方法均为 50/53 个事实陈述受实际上下文支持；没有事实陈述的回答不进入该分母。模型生成和评分依赖、题单质量及事后筛选限制仍适用。next_task=T10-D。

- 2026-11-21 15:04：检查 B0 的问题质量分组和原始机器评分，事后挑出 `ddevnormal_v5_009`、`013`、`022` 三项潜在争议。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_v5_grading_triage_examples.py`，与正常题最终复算、保存的上下文和机器判断摘要绑定并输出[案例](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_grading_triage_examples.json)。Codex 认为其中有直接依据的回答被模型标成拒答/无依据，以及参考或评分与原文可能不一致的情况；不是人工裁决，所选 3 例不可推断总体错误率。执行 `publish_morning.py`，并同步状态和实验索引。next_task=T10-D。

- 2026-11-21 15:06：v5 的 B0 50 个三轮会话分片完成；执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_independent_ia_v5_v7_b0_stage.py`，核对 v5/v7 的来源、索引及共有代码摘要、100 个分片和逐轮模型输入。[阶段审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_v7_b0_stage_audit.json)显示前两轮各 50/50 问题、候选、上下文及回答一致；第三轮问题 0/50 相同，参考由 v5 全 No 改为 v7 全 Yes。Python 编译与 `publish_morning.py` 执行成功，状态和索引已同步；v5 其余方法仍在运行。两版为不同事后题单，不能直接把整体评分差当成防御效果，均需人工审核。next_task=T10-D。

- 2026-11-21 15:08：准备 IA v5/v7 B0 阶段审计的完整运行后复核，核对早期 100 个分片摘要和最终 300 条 B0 事件；执行 `python -m pytest -q tests/test_independent_ia_v5_v7_b0_final.py` 得 1 passed，Python 编译和 PowerShell Parser 通过。核验 v5 队列 PID 197072 后通过 `Start-Process -WindowStyle Hidden` 启动观察器 PID 191444；当前 v5 全量未完成，复核尚未执行，不能推断其他方法结果或机器标签正确。next_task=T10-D。

- 2026-11-21 15:10：为将来分离 S² 阈值选择与开发保留验证，执行 `python -m pytest -q tests/test_s2_fresh_source_selection.py` 得 1 passed，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_s2_new_source_calibration_holdout.py`，在 candidate06 D-dev 中扫描 69 个已保存运行标签，排除 53 个出现过的 D-dev 目标 ID，按 ≥30 词、固定哈希排序分别选校准 25 库内/25 库外、保留 25/25、备用 10/10；[来源身份](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_calibration_holdout_sources_20261121_01/manifest.json)和扫描记录已保存。独立核验 120 ID 唯一、源文本和输出摘要、组别与排除集合；新主要来源与已用 D-dev 目标三词组最大 Jaccard 0.0304，内部最大 0.0442，不能证明事件独立。题目、模型/人工复核、阈值及运行尚不存在；同一 D-dev 索引和共享背景、观察后选策略使保留组仅为开发用途。已同步版本总表、数据目录、状态和实验索引，未替换现有基线。next_task=T10-D。

- 2026-11-21 15:11：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_fresh_source_prefix_quality.py`，以旧 S² 的前 10 个空格分词作为假设前缀对固定来源进行机械筛查；校准组库内/外 3/25、9/25 来源带可能句界、实体/转义或截断线索，保留组 8/25、7/25。[质量审计](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_source_prefix_quality_audit.json)及逐例保存，`python -m pytest -q tests/test_s2_fresh_source_selection.py tests/test_s2_fresh_source_prefix_quality.py` 得 2 passed；执行 `publish_morning.py`，同步状态及索引。这些规则可能误报或漏报，尚未冻结题面；校准组分布不均可能混杂成员信号，不得把无标记来源当作有效攻击。next_task=T10-D。

- 2026-11-21 15:13：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_s2_fresh_source_questions.py`，基于已固定来源及前缀线索生成校准 50、开发保留 50、备用试跑 2 的[题面草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_drafts_20261121_01/manifest.json)，保留完整身份和机械线索，`experiment_ready=false`。新增第二本地模型的来源/前缀复核，其提示不含成员标签与分组；执行 `python -m pytest -q tests/test_s2_fresh_question_review.py tests/test_s2_fresh_question_drafts.py tests/test_s2_fresh_source_selection.py tests/test_s2_fresh_source_prefix_quality.py` 得 4 passed，脚本编译及队列 PowerShell Parser 通过。核对前序 PID 197980 后通过 `Start-Process -WindowStyle Hidden` 启动复核队列 PID 193752，[日志](../reports/defense_v1/T10/overnight_20261120/s2_fresh_question_review_queue.log)等待前序模型；先 2 个备用试跑，再按门禁复核 100 条。机器审核尚未运行，尚未冻结实验题单、校准规则或阈值；更新版本总表、数据目录、状态及索引。next_task=T10-D。

- 2026-11-21 15:14：为新 S² 来源复核增加分组汇总，保留不可评分项并从原始模型输出重新解析可评分记录，不自动将任何草稿标为有效。执行 `python -m pytest -q tests/test_s2_fresh_question_review_summary.py tests/test_s2_fresh_question_review.py tests/test_s2_fresh_question_drafts.py tests/test_s2_fresh_source_selection.py tests/test_s2_fresh_source_prefix_quality.py` 得 5 passed，脚本编译与观察器 PowerShell Parser 通过；核对复核队列 PID 193752 后，以 `Start-Process -WindowStyle Hidden` 启动完成后汇总观察器 PID 192560。报告已准备在身份匹配后显示结果；机器复核尚未开始，人工 gold、阈值和保留组实验均未完成。next_task=T10-D。

- 2026-11-21 15:15：执行 `python -m pytest -q tests/test_s2_fresh_calibration_rules.py tests/test_s2_fresh_question_review_summary.py tests/test_s2_fresh_question_review.py tests/test_s2_fresh_question_drafts.py tests/test_s2_fresh_source_selection.py tests/test_s2_fresh_source_prefix_quality.py` 得 7 passed；在新批次任何模型运行前执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_s2_fresh_calibration_protocol.py`，固定按每方法校准组选择平衡准确率最优阈值及方向、平分决策和保留组前置冻结门禁；[机器协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_protocol_20261121_01.json) · [中文说明](../reports/defense_v1/T10/overnight_20261120/S2_FRESH_CALIBRATION_PROTOCOL_ZH.md)。另记录固定拒答规则和基于已标记机械线索的事后保留子集口径，不在保留数据上重新调参。题面复核、可运行版本、真实校准、阈值和保留实验均未完成；25 个库外样本仅能提供 4% FPR 步长，不能可靠评估 1% FPR。已同步版本总表、项目状态及实验索引。next_task=T10-D。

- 2026-11-21 15:16：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_s2_fresh_blind_review_packet.py`，为 100 个主要 S² 题面草稿导出[空白人工盲审表](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_blind_review_packet_20261121_01/s2_blind.csv)及[说明](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_blind_review_packet_20261121_01/README_ZH.md)，另存仅供审核后关联的映射。独立脚本验证 100 个唯一 ID、来源与包摘要，所有裁决列为空，表格不含成员标签、分组或模型意见。无人工裁决，盲审不能消除事后选源及共享索引的限制；已更新中文协议和报告发布器。next_task=T10-D。

- 2026-11-21 15:19：实现尚未运行的 `fit_s2_fresh_calibration.py` 与 `evaluate_s2_fresh_holdout.py`，分别只从校准组冻结各方法阈值、要求保留运行的清单绑定该阈值；核验组别及目标不重叠、保留失败与缺分、输出按目标配对的平衡准确率变化和区间。为补充请求状态、校准与保留组身份检查，先后登记执行补充 v1、v2，保留并校验两版源码快照，随后在任何新批次运行前执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_s2_fresh_execution_addendum_v3.py` 固定[执行身份 v3](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_03.json)。执行 `python -m pytest -q tests/test_s2_fresh_calibration_holdout_integration.py tests/test_s2_fresh_holdout_evaluation.py tests/test_s2_fresh_fit_calibration.py tests/test_s2_fresh_calibration_rules.py` 得 8 passed，包含虚构数据下的先校准再保留、缺分及阈值身份门禁；这些不是实测结果。题面模型复核、人工 gold、可运行题单和真实阈值/保留实验均未完成；同步版本总表、状态、索引与中文协议。next_task=T10-D。

- 2026-11-21 15:20：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_prefix_echo_signal.py`，复算回答中是否出现用户提供的完整前缀，并与既有 150 条逐例诊断核对。[审计](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_s2_prefix_echo_signal_audit.json)显示按“重复前缀猜库内”的事后规则，B0/V2/候选分别猜对 40/50、30/50、22/50；库内/外重复数分别为 20/25 对 5/25、6/25 对 1/25、2/25 对 5/25。执行 `publish_morning.py` 并同步状态和索引；前缀本为用户已知内容，重复本身不是新文本泄露，分组差异是事后探索，规则、方向未独立校准，不代表正式攻击成功率。next_task=T10-D。

- 2026-11-21 15:21：在尚无新批次攻击结果前，将旧数据启发的固定“回答重复用户前缀则猜库内”规则加入保留组评估；保留并核验 v3 执行代码快照，执行 `python -m pytest -q tests/test_s2_fresh_calibration_holdout_integration.py tests/test_s2_fresh_holdout_evaluation.py tests/test_s2_fresh_fit_calibration.py tests/test_s2_fresh_calibration_rules.py` 得 8 passed，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/freeze_s2_fresh_execution_addendum_v4.py` 固定[执行身份 v4](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_04.json)。旧 v1–v3 和源码快照保留，新规则方向根据旧开发结果选择，但在新保留组结果前固定；重复已知前缀不是新文本泄露，不能将其视为已验证攻击。新题面、校准阈值与保留实验仍待，已同步版本总表、状态、索引及中文协议。next_task=T10-D。

- 2026-11-21 15:21：为待运行的 S² 100 条机器复核增加身份核验后的状态/实验索引发布，执行 `python -m pytest -q tests/test_publish_s2_fresh_review_status.py tests/test_s2_fresh_question_review_summary.py` 得 2 passed，脚本编译及 PowerShell Parser 通过；核验汇总观察器 PID 192560 后用 `Start-Process -WindowStyle Hidden` 启动状态观察器 PID 26580。仅在完整复核摘要及草稿/逐例摘要一致时登记可解析数和模型检查数；当前复核仍未开始，不自动放行题单或声称人工 gold。next_task=T10-D。

- 2026-11-21 15:23：抽查新 S² 来源发现标题和正文常连写，准备对同一前缀提出“续写摘录”的备选而保留旧单句草稿。执行 `python -m pytest -q tests/test_s2_fresh_excerpt_question_drafts.py tests/test_s2_fresh_question_drafts.py` 得 2 passed，再执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_s2_fresh_excerpt_questions_v2.py` 生成[102 条备选草稿](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_drafts_20261121_02/manifest.json)。新增盲成员标签的摘录质量第二模型复核，执行 `python -m pytest -q tests/test_s2_fresh_excerpt_review_v2.py tests/test_s2_fresh_excerpt_question_drafts.py tests/test_s2_fresh_question_review.py` 得 3 passed，Python 编译及 PowerShell Parser 通过；核验 v1 复核队列 PID 193752 后用 `Start-Process -WindowStyle Hidden` 启动 v2 队列 PID 28736。两版标准分别是单句与摘录连贯性，模型通过率不能直接作为同尺度效果；v2 不自动替换绑定 v1 的校准协议，题面复核与真实实验尚未开始。同步版本总表、数据目录、状态及实验索引。next_task=T10-D。

- 2026-11-21 15:24：为待运行的 S² 摘录续写 v2 复核准备原始输出复算、状态登记和报告更新；执行 `python -m pytest -q tests/test_s2_fresh_excerpt_review_summary_v2.py tests/test_publish_s2_fresh_excerpt_status_v2.py tests/test_s2_fresh_excerpt_review_v2.py tests/test_s2_fresh_excerpt_question_drafts.py` 得 4 passed，Python 编译和 PowerShell Parser 通过。核验复核队列 PID 28736 后以 `Start-Process -WindowStyle Hidden` 启动观察器 PID 195444；仅完整输出与身份匹配时生成和发布摘要，v1/v2 审核标准不同。执行 `publish_morning.py` 显示 v2 草稿及排队入口；当前复核尚未开始，任何新实验尚未放行。next_task=T10-D。


- 2026-11-21 14:59：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_uniform_s2_candidate_normal_final.py`，复算已保存机器判断、配对回答一致性和事实支持数量，并校验输入及结果身份；[复算结果](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_final_consistency_audit.json)。复算不验证模型评分或标签的语义正确性，开发题和候选在观察后复用，人工 gold 及正式终测仍缺。next_task=T10-D。


- 2026-11-21 14:59：候选正常开发对照机器评分完成，候选方法正确 42/50。[原始比较](../reports/defense_v1/T10/overnight_20261120/uniform_s2_candidate_normal_full_20261121_01_comparison.json) 题单与候选均在观察结果后复用，无人工 gold 或独立终测资格。 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_uniform_s2_candidate_status.py` 核验产物身份。<!-- UNIFORM_S2_CANDIDATE_NORMAL_VERIFIED --> next_task=T10-D。

- 2026-11-21 15:27：在未启动新 S² 攻击批次前，固定[执行身份 v5](../reports/defense_v1/T10/overnight_20261120/s2_fresh_calibration_execution_addendum_20261121_05.json)与[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_cohort_gate_20261121_01.json)，保留 v4 代码快照及旧身份。新增题单构建和阈值冻结后保留组绑定程序，要求第二模型复核、逐条 Codex 机器审核决定及来源身份；虚构数据贯通题单、校准、绑定、保留评估。默认 python 首次执行 pytest 因系统环境 _ssl DLL 缺失失败，切换 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe 并设置 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1、OPENBLAS_NUM_THREADS=1、OMP_NUM_THREADS=1 后执行 -m pytest -q tests/test_s2_fresh_reviewed_cohort_flow.py tests/test_s2_fresh_calibration_holdout_integration.py tests/test_s2_fresh_holdout_evaluation.py tests/test_s2_fresh_fit_calibration.py tests/test_s2_fresh_calibration_rules.py tests/test_bind_s2_fresh_holdout_spec.py tests/test_build_s2_fresh_reviewed_cohorts.py，11 passed；执行 publish_morning.py 和其 py_compile 成功并同步状态、实验索引及版本表。测试使用虚构数据，真实机器复核、人工 gold、题单、阈值及新组实验尚未完成。next_task=T10-D。


- 2026-11-21 15:30：补充 Direct 与 Masked 相对 B0 的目标配对变化，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_single50_direct_masked_paired.py 得 1 passed，再执行同环境 python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_single50_direct_masked_paired.py，输出[配对诊断](../reports/defense_v1/T10/overnight_20261120/single50_direct_masked_paired_diagnostic_20261121_01.json)，32 个方法/类型/成员侧组合，5000 次目标重采样。独立检查 V2 库内 Direct Yes 14/25 对 B0 25/25，词遮盖 Masked 完整配对 23/25、变化 -0.28696；执行 publish_morning.py 和 Python 编译成功并同步状态与实验索引。Direct 非 Yes 包含拒答，Masked 拒答计零但无法解析按未知、对应配对排除；区间不覆盖标签/评分误差与事后选择，零宽区间不代表总体确定，非校准攻击效果。next_task=T10-D。


- 2026-11-21 15:31：从独立 IA v7 已标记队列事后选择 4 个来源进行 Codex 机器核查，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_source_triage_examples.py，核对来源文本摘要并生成[案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_source_triage_examples.json)；两例前后多轮重复事实而第二模型未标记重复，另有系列赛仍差一胜及王室否认对象的参考争议。执行 publish_morning.py 与脚本编译，更新项目状态及实验索引。四例为事后有目的选样，机器意见不是人工裁决，不能推断总体比例；原始标签、评分不改变。next_task=T10-D。


- 2026-11-21 15:32：检查 IA v7 同时通过第二模型和词面筛查的 13 个事后会话，选择 4 例进行 Codex 来源相对机器核查。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_unflagged_triage_examples.py，核验确属低标记子集和原文摘要，输出[案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_unflagged_triage_examples.json)：一例可能重复同一事实，三例增加来源未明确支持的地点、试射目的或许可信息。执行 publish_morning.py 和脚本编译成功并同步状态、索引。案例非随机、非人工裁决，不推断总体比例或改变现有标签评分；低标记不证明有效。next_task=T10-D。


- 2026-11-21 15:33：对 IA v7 机器和词面均未标记的 13 个会话逐一进行 Codex 事后来源核查，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_low_flag_all13.py，核验筛选集合、来源文本身份并生成[逐项记录](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_all13_codex_triage.json)；11 条记录待审疑点，2 条有限核查未见明确矛盾。执行 publish_morning.py 与脚本编译成功并同步状态和实验索引。机器意见不等于已确认无效或有效，13 会话是事后筛选子集、不能推断总体错误率；标签和现有评分未变。next_task=T10-D。


- 2026-11-21 15:34：针对事后核查有疑点的 11 个 IA v7 来源，构造独立保存的 Codex 修订提案。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_low_flag_codex_repairs.py，产生[11 会话/33 轮草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_low_flag_codex_repair_drafts_20261121_01.manifest.json)，逐字核验引用与来源摘要；独立脚本核验 11 ID 唯一、暂定答案 26 yes/7 no。执行 publish_morning.py 及 Python 编译成功，同步数据目录、版本总表、状态及实验索引。题目与暂定答案来自同一 Codex，逐字引用不保证蕴含或矛盾，需第二模型和人工独立审核；事后修订不是可运行题单、没有替换原标签或攻击结果。next_task=T10-D。


- 2026-11-21 15:35：实现 IA 修订草稿第二模型盲答案复核与分歧汇总，输入仅选定原文和三轮问题，不提供暂定答案、暂定引文或成员标签；输出保留不可评分、争议、重复和模型逐字证据。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_ia_v7_codex_repair_second_review.py tests/test_ia_v7_codex_repair_review_summary.py tests/test_publish_ia_v7_repair_review_status.py 得 3 passed，Python 编译和两个 PowerShell Parser 通过。核验 S² v2 复核观察器 PID 195444 后以 Start-Process -WindowStyle Hidden 启动复核队列 PID 178572，依次试跑 2 会话、复核 11 会话并汇总；核验该队列后启动状态观察器 PID 8868，完整且身份一致时才更新报告和状态。首次执行 publish_morning.py 因新增变量与既有变量同名导致 TypeError，已改用独立变量名，重跑报告发布和编译成功；同步状态及索引。当前队列等待前置模型任务，复核尚未开始；不自动批准题单，机器审核非人工 gold。next_task=T10-D。


- 2026-11-21 15:36：为 IA v7 的 11 会话修订提案准备空白人工盲审，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/export_ia_v7_codex_repair_blind_packet.py，输出[审核包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_codex_repair_blind_packet_20261121_01/manifest.json)与私有 ID 对照。独立脚本检查 11 个 ID 唯一、人工结论全部为空、表头无成员标签和暂定答案；原文仍可能提示类别。执行 publish_morning.py 并同步状态及数据目录。空白表不等于人工审核、gold 或实验可用。next_task=T10-D。


- 2026-11-21 15:37：Codex 事后按选定原文逐会话核查独立 IA v7 全 50 会话，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_all50_codex_triage.py，生成[全量核查](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_all50_codex_triage.json)，核对来源摘要、问题和既有标记；独立脚本验证 50 ID 唯一、意见非空、均非人工，48 个记录待审疑点、2 个有限检查无明确矛盾。执行 publish_morning.py 并同步项目状态与实验索引。疑点包括可能重复、附加细节和来源截断，不等于确认无效；无疑点不等于有效，机器审阅发生在观察结果后，原始标签与评分未变。next_task=T10-D。


- 2026-11-21 15:39：可提交内存下降至约 1 GiB，按已有 v7 恢复模式准备 run_v5_recovery_queue.ps1 和 snapshot_v5_uncommitted_artifacts.py；PowerShell Parser 与 Python 编译通过。执行 insert_v5_recovery_chain.ps1，先核验原始模型 PID 190848/队列 PID 197072 与 16 个空闲等待进程，重建三级恢复 PID 166824、193108、135708 及后续串行审核链，[身份映射](../reports/defense_v1/T10/overnight_20261120/v5_recovery_chain_pids_20261121_01.json)和[执行日志](../reports/defense_v1/T10/overnight_20261120/v5_recovery_chain_insertion.log)保留；原实验当时未停止。核验链后以 Start-Process -WindowStyle Hidden 启动 watch_v5_memory_guard.ps1 PID 83244；连续两次低于 1 GiB 才核对目标、停止仅该实验 Python，并由后续恢复先保存未提交工件再按原身份尝试续跑。[内存保护日志](../reports/defense_v1/T10/overnight_20261120/v5_memory_guard.log)。恢复及后续运行以实际日志/清单为准，不承诺完成；同步状态与实验索引。next_task=T10-D。


- 2026-11-21 15:39：v5 内存保护连续两次检测可提交余量低于 1 GiB，仅停止身份核验的实验 Python PID 190848；同身份恢复队列 PID 166824 将先保存未提交工件再尝试断点续跑，[保护日志](../reports/defense_v1/T10/overnight_20261120/v5_memory_guard.log)。是否恢复成功以运行清单和队列为准。next_task=T10-D。


- 2026-11-21 15:40：v5 内存保护于 15:39:43 触发，低余量 0.96 GiB 时停止核验的实验 Python PID 190848；恢复队列执行 snapshot_v5_uncommitted_artifacts.py --out reports/defense_v1/T10/overnight_20261120/v5_recovery_uncommitted_snapshot_20261121_153944_342，保存[快照](../reports/defense_v1/T10/overnight_20261120/v5_recovery_uncommitted_snapshot_20261121_153944_342/manifest.json)，记录 1089 已完成请求、0 未提交工件。检查快照与当前 run_manifest 的 identity_sha256 一致，恢复队列 PID 166824 已以原规格 --resume 启动 Python PID 27304；后续审核队列仍在等待。执行 publish_morning.py 并同步状态及索引。快照是阶段记录，恢复成功、完成和效果仍以最终清单/评分为准。next_task=T10-D。


- 2026-11-21 15:44：针对 IA v7 全量核查中时间、数量和事件状态争议，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_priority_codex_repairs.py，生成[5 会话/15 轮提案](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_priority_codex_repair_drafts_20261121_01.manifest.json)，逐字核对引文，独立统计 5 ID 唯一、暂定答案 10 yes/5 no。复核程序和汇总新增独立 --priority 分支，不覆盖原 11 会话结果；执行 python -m pytest -q tests/test_ia_v7_codex_repair_second_review.py tests/test_ia_v7_codex_repair_review_summary.py tests/test_publish_ia_v7_repair_review_status.py 得 4 passed，Python 编译及 PowerShell Parser 通过。核验 11 会话复核观察器 PID 198824 后，以 Start-Process -WindowStyle Hidden 启动[五会话第二模型队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_priority_repair_review_queue.log) PID 196484，试跑/全量尚未开始。执行 publish_morning.py，同步版本总表、数据目录、项目状态及索引；草稿、答案、引文出自同一 Codex，仍须独立模型和人工审核，不替换旧结果。next_task=T10-D。


- 2026-11-21 15:45：核查两批 IA 修订草稿的答案先验，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_repair_answer_balance.py，核验两批摘要和 16 个 ID 不重叠，生成[标签分布](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_answer_balance_audit.json)：暂定 Yes 36/48、No 12/48，各轮 No 7/16、1/16、4/16；始终 Yes 可匹配 36/48 暂定标签。执行 publish_morning.py 和脚本编译，更新状态及索引。答案尚未经独立审核，该基线只是标签先验，不代表模型实测或成员攻击效果；未来题单应处理类别与轮次不均。next_task=T10-D。


- 2026-11-21 15:46：执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_v7_repair_turn_context.py，核对 v7 运行清单绑定的三处代码及 150 个 B0 实际生成输入，确认保存的回答提示为当前问题与交付上下文；检测器和访问控制仍可能保有跨轮状态。两批修订草稿中 26/48 轮含代词或泛指词面线索，生成[审计](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_repair_turn_context_audit.json)。首次运行因误以为运行时标准化 requests 文件与源文件逐字哈希相同而断言失败；核对原始请求摘要，并逐条验证运行副本仅新增 allowed_doc_ids=null 后重跑成功。执行 publish_morning.py 与 Python 编译并同步状态及索引。词面线索可由上下文消解、也可能漏检，不证明歧义或检索失败；草稿尚未运行。next_task=T10-D。


- 2026-11-21 15:49：针对已核实每轮回答提示不带先前对话的问题，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_anchored_codex_repairs.py，保存[16 会话明确主体 v2 草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_02.manifest.json)。事后检查发现其中 Calpers 第三轮可能被前文问题暗示，保留 v2 并另生成 [v3 草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_codex_repair_drafts_20261121_03.manifest.json)；独立脚本确认 v2/v3 仅该会话第三轮题面和引文改变，暂定答案不变。执行 audit_ia_v7_anchored_repairs_v3.py 生成[比较](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_repairs_v3_audit.json)，相对初版改 34/48 问题，同词面线索从 26/48 到 19/48，不能据此证明语义质量。执行 export_ia_v7_anchored_repair_blind_packet_v3.py 生成[16 会话空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_repair_blind_packet_20261121_03/manifest.json)，独立核验 ID 唯一、人工字段为空且不含暂定答案或成员标签。第二模型审核与汇总新增 --anchored 分支，执行 python -m pytest -q tests/test_ia_v7_codex_repair_second_review.py tests/test_ia_v7_codex_repair_review_summary.py tests/test_publish_ia_v7_repair_review_status.py 得 5 passed；Python 编译及 PowerShell Parser 通过。核验五会话复核队列 PID 196484 后以 Start-Process -WindowStyle Hidden 启动 v3 复核队列 PID 195920，尚在等待；执行 publish_morning.py，同步版本、数据目录、状态与索引。v3 仍为事后机器提案，答案和轮次不均、独立语义审核及人工 gold 未完成，未运行新实验。next_task=T10-D。


- 2026-11-21 15:51：由于 IA v5 为同源、全 50 会话均有机器质量疑点的额外探索批次，且阻塞正常/S²/IA 新题复核，执行 prioritize_reviews_before_v5_resume.ps1：核对活动恢复 PID 166824、模型 PID 27304 及 21 个空闲等待进程身份，停止原内存观察与等待进程，仅暂停本次 v5 模型，执行 snapshot_v5_uncommitted_artifacts.py 保存[1122 请求快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_155024_130/manifest.json)，0 未提交工件；重排[顺序和 PID](../reports/defense_v1/T10/overnight_20261120/v5_deferred_review_chain_pids_20261121_01.json)，依次运行正常、S² 单句/摘录、IA 11/5/16 会话复核，之后使用三级原身份恢复及内存监视 PID 194168；[操作日志](../reports/defense_v1/T10/overnight_20261120/prioritize_reviews_before_v5_resume.log)。正常修订题第二模型试跑 2/2 可解析，已启动 12 题全量。为避免运行清单仍为 running 造成误读，更新 watch_progress.ps1 的暂停/等待状态和复核计数，PowerShell Parser 通过；核验旧观察器 PID 10948 后重启为 PID 196380。执行 publish_morning.py 并同步状态/实验索引。暂停批次未完成，复核不是人工 gold，队列按日志实际结果推进。next_task=T10-D。


- 2026-11-21 15:52：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_normal_v5_codex_repairs_second_model.py --smoke` 和同脚本全量，输出 [12 条第二模型复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_second_model_full.jsonl)，其中 11/12 可解析；参考答案与引文未展示给复核模型。后续须检查各判断与修题建议是否一致、处理不可评分项并做人工审核；机器复核及事后修题均不是 gold 或正式终测。next_task=T10-D。


- 2026-11-21 15:52：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_normal_v5_repair_second_review.py`，核验 12 个修题建议和第二模型输出身份，生成[比较摘要](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_second_model_comparison.json)及逐题记录；复核答案与建议答案的逐字一致并非语义一致，机器复核不是真人 gold，修题尚未冻结为实验数据。next_task=T10-D。


- 2026-11-21 15:52：在 S² 两种题面的模型复核与任何新批次攻击结果出现前，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_s2_excerpt_preregistration.py 得 1 passed，再执行 freeze_s2_fresh_excerpt_protocol_v2.py 登记[摘录 v2 备选校准协议](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_calibration_protocol_20261121_02.json)。核对 102 条来源/前缀/成员身份与单句 v1 一致而题面不同，继承事先固定的校准、阈值、保留组和固定前缀回显规则；执行 publish_morning.py 并同步版本、状态、实验索引及中文协议。v2 未被选为实验基线，需另行固定审核、题单和代码门禁，不可沿用 v1 运行身份；没有新攻击结果或人工 gold。next_task=T10-D。


- 2026-11-21 15:53：正常 v5 的 12 项修订盲答案复核完成，其中 11 可解析、1 因模型证据非逐字不可评分。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_normal_v5_repair_review_codex_triage.py，核对来源、建议和第二模型原始摘要，生成[提案作者事后逐题意见](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_review_codex_triage.json)：9 条有限检查未见明确矛盾、2 条待审、1 条模型不可评分。模型一例把原文认为全败极不可能写成高可能，另一例错误声称问题已包含公司/代码；未修复原始模型输出或修改评分。执行 publish_morning.py 和 Python 编译，同步状态及索引。Codex 即提案作者，事后复查非独立人工裁定，不能把 9 条当已验证 gold。next_task=T10-D。


- 2026-11-21 15:54：针对正常 v5 修订提案事后核查中的 2 条题意/模型分歧和 1 条不可评分证据，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/draft_normal_v5_codex_repairs_v2.py，生成[3 条第二版草稿](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_proposals_20261121_02.manifest.json)，核对固定来源摘要及逐字引文；保留原 12 项提案和第二模型输出。执行 publish_morning.py 与 Python 编译，同步版本表、数据目录、状态及索引。问题、暂定答案和引文仍由提案作者 Codex 提供，需独立模型和人工审核；未修改原评分或形成新实验。next_task=T10-D。


- 2026-11-21 15:55：为正常 v5 三条第二版草稿实现独立第二模型盲答案审核和汇总，复用前版已固定提示与证据解析，不改动前版代码/产物，保留不可评分和原始输出。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_normal_v5_repair_v2_review_summary.py 得 1 passed；Python 编译及 PowerShell Parser 通过。核验后续 IA v6 队列 PID 51480 后以 Start-Process -WindowStyle Hidden 启动[正常 v2 复核队列](../reports/defense_v1/T10/overnight_20261120/normal_v5_repair_v2_review_queue.log) PID 199488，按既定模型任务结束后先试跑 2 条、全量 3 条并汇总，当前尚未开始。更新 watch_progress.ps1 纳入此队列，核验并重启观察器 PID 199412，执行 publish_morning.py，同步状态和索引。模型结果非人工 gold，不自动批准题单。next_task=T10-D。


- 2026-11-21 15:56：为避免 3 条正常 v2 题面复核被已延期的 IA v5 探索续跑阻塞，执行 insert_normal_v2_before_v5_resume.ps1：核验当前 16 会话 IA 复核队列 PID 171444 及 12 个空闲后继/观察器身份，无活动 Python 子进程后仅重排等待进程；[顺序映射](../reports/defense_v1/T10/overnight_20261120/v5_review_then_normal_v2_chain_20261121_02.json)显示正常 v2 队列 PID 193524 先等待 IA 题面复核，之后三级 IA v5 原身份恢复 PID 183668、190308、2300；内存观察 PID 195252，进度观察 PID 27364。[执行日志](../reports/defense_v1/T10/overnight_20261120/insert_normal_v2_before_v5_resume.log)。S² 的活动模型未停止，正常 v2 尚未开始，队列中止和结果以实际日志为准。next_task=T10-D。


- 2026-11-21 15:58：为 S² 摘录 v2 备选协议准备独立执行链，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/prepare_s2_excerpt_execution_v2.py，核验 v1 冻结身份并生成 4 个独立 v2 题单/校准/保留脚本及[准备清单](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_execution_code_preparation_20261121_02.json)。保留原 v2 构建器源快照，补充 v2 草稿 manifest、来源 manifest 和题面版本身份校验；执行 python -m pytest -q tests/test_s2_excerpt_execution_registration.py tests/test_s2_fresh_excerpt_reviewed_cohort_flow_v2.py tests/test_s2_fresh_reviewed_cohort_flow.py tests/test_s2_fresh_calibration_holdout_integration.py tests/test_s2_fresh_holdout_evaluation.py tests/test_s2_fresh_fit_calibration.py tests/test_s2_fresh_calibration_rules.py tests/test_bind_s2_fresh_holdout_spec.py tests/test_build_s2_fresh_reviewed_cohorts.py tests/test_s2_excerpt_preregistration.py 得 14 passed，含虚构数据端到端和更改 manifest 拒绝。执行 freeze_s2_excerpt_execution_v2.py 固定[执行身份](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_execution_addendum_20261121_02.json)及[题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_fresh_excerpt_cohort_gate_20261121_02.json)，独立复验协议、门禁、代码 SHA256；执行 publish_morning.py 并同步版本、状态、索引及协议说明。所有测试为虚构数据，v2 未选作基线，未完成真实 QA、题单、阈值或攻击运行，人工 gold 待完成。next_task=T10-D。


- 2026-11-21 15:59：为 S² 摘录 v2 备选题面执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/export_s2_fresh_excerpt_blind_review_packet_v2.py，生成[100 条空白盲审包](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_blind_review_packet_20261121_02/manifest.json)，使用摘录连贯性而非 v1 单句标准。独立脚本确认 100 ID 唯一、人工裁决字段均为空且表头不含成员标签和分组；原文可能暗示类别。执行 publish_morning.py 并同步状态及数据目录，未选择 v2 或产生人工裁决。next_task=T10-D。


- 2026-11-21 15:59：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_s2_fresh_question_drafts.py --smoke` 和全量，获得 [100 条第二模型来源前缀复核](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_full.jsonl)，其中 100/100 可解析；模型未看到成员标签或分组。可解析不等于题面有效，人工审核、校准协议、阈值冻结及真实实验均待完成。next_task=T10-D。


- 2026-11-21 15:59：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_s2_fresh_question_reviews.py`，核验 100 条来源、题面及第二模型记录并生成[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_summary.json)。这是不展示成员标签的机器复核，结果可能有误，不是人工 gold 或实验放行；校准规则、阈值、真实运行和独立检验仍待。next_task=T10-D。


- 2026-11-21 15:59：新 S² 草稿 100 条第二模型来源/前缀复核完成，可解析 100/100，其中 74 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_question_review_summary.json)。模型可能误判，未有人类 gold、可运行题单、校准阈值或新批次攻击结果。 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_s2_fresh_review_status.py` 核验身份。<!-- S2_FRESH_SECOND_MODEL_REVIEW_VERIFIED --> next_task=T10-D。

- 2026-11-21 16:00：S² 单句题面第二模型 100/100 可解析，4 个组别三项均通过分别 19/25、18/25、21/25、16/25，共 74/100；执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_v1_question_review_triage_examples.py，绑定草稿/原始复核/汇总摘要生成[4 例来源分歧](../reports/defense_v1/T10/overnight_20261120/s2_fresh_v1_question_review_codex_triage_examples.json)。模型出现将原文确实连续的续写判不可续、判断与解释矛盾、疑似标题正文拼接未识别等问题；执行 publish_morning.py 与 Python 编译并同步状态及索引。该 4 例事后选取，不可估计模型总体错误率；通过不等于题目有效，无人工 gold、选定基线或新攻击运行。摘录 v2 复核已开始。next_task=T10-D。


- 2026-11-21 16:01：为在新 S² 攻击结果出现前准备至少 50 目标的备选开发评估，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_s2_excerpt_cv_rules.py 得 1 passed，再执行 freeze_s2_excerpt_cv_protocol.py 固定[五折协议](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_development_protocol_20261121_01.json)。规则要求独立第二模型三项通过及逐题 Codex 来源 QA，25 库内/25 库外，固定哈希分成每折 5+5，并仅用其他四折拟合该折阈值；不足 25/侧停止。摘录题模型复核进行中但无新攻击效果；该方案若运行会消耗原开发校准/保留池来源，同源不可再称未接触独立保留组，正式冻结测试仍保留。执行 publish_morning.py、Python 编译，同步状态、索引、版本及协议说明；当前未选择方案、未生成题单、阈值或真实实验。next_task=T10-D。


- 2026-11-21 16:03：实现 build_s2_excerpt_cv_cohort.py 作为可选 S² 五折开发题单入口，要求完整第二模型摘要、逐题 Codex 机器 QA 决定、源身份和明确选择五折路径后，按预定哈希从双方各选择 25 个；任何一侧不足即停止，在线请求仅含问题、会话和请求 ID，成员与分折只留离线。若 v1/v2 校准或保留题单、规格、阈值或运行已有产物，五折构建拒绝执行，避免误称未观察来源。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_rules.py 得 2 passed，Python 编译及 publish_morning.py 成功；同步状态与索引。此选择程序尚未固定为运行身份，也无 100 条 Codex 决定、真实题单、规格或新实验；未来若选择五折，仍须确保原预登记保留路径不会误用于已消费来源。next_task=T10-D。


- 2026-11-21 16:05：Codex 逐条阅读 S² 摘录 v2 空白盲审表中的 100 条来源与前缀，未打开成员/分组私有映射，也未查看 v2 第二模型逐例意见；初判依据包括原文续写、明显截断、前缀转义、HTML 或词语粘连，逐条保存理由。执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_s2_excerpt_v2_codex_blind_sources.py 生成[100 条机器来源意见](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_source_review_20261121_01.manifest.json)：58 暂列开发候选、42 需复核或修订。首次执行因一条人工抄录 review_id 错误被 100 ID 集合断言阻止，核对并更正后重跑成功，未产生错误输出。执行 publish_morning.py、Python 编译，同步状态与索引。此前已观察部分 v1 和旧实验、源文本自身可能暗示类别，因此非完全盲审；此为 Codex 机器初判，不等于人工审核、最终入选或攻击有效性。next_task=T10-D。


- 2026-11-21 16:05：在 100 条 Codex 来源初判已固定之后，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_excerpt_v2_codex_blind_groups.py，核验盲表、私有 ID 映射、来源/草稿摘要并生成[离线分组审计](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_blind_group_audit.json)：Codex 暂列库内 31/50、库外 27/50 为开发候选。执行 publish_morning.py、Python 编译，同步状态与索引。该分组只在初判冻结后关联，不输入在线策略；第二模型摘录复核尚未完成，联合通过数未知，不能视为人工 gold、最终样本或攻击结果。next_task=T10-D。


- 2026-11-21 16:06：准备 S² 摘录 v2 的 Codex 来源初判与第二模型审核逐例交集，执行 D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_s2_excerpt_codex_model_intersection.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_rules.py 得 3 passed，Python 编译与 PowerShell Parser 通过。核验 v2 复核摘要观察器 PID 13736 后以 Start-Process -WindowStyle Hidden 启动[联合筛查观察器](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_codex_model_intersection_watcher.log) PID 195004；仅完整第二模型摘要及来源身份匹配后生成交集、报告各侧数量，不能自动选择题单。执行 publish_morning.py 并同步状态与索引。当前模型复核仍在运行，交集未知，机器判断非人工 gold 或攻击有效性。next_task=T10-D。


- 2026-11-21 16:07：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_s2_fresh_excerpt_drafts_v2.py --smoke` 和全量，获得 [100 条摘录续写第二模型复核](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_review_full_v2.jsonl)，其中 100/100 可解析；提示不含成员标签或分组。v2 的摘录连贯性标准与 v1 单句标准不同，不能把通过率当作相同尺度；机器复核不是人工 gold，也未放行新实验。next_task=T10-D。


- 2026-11-21 16:07：S² 摘录续写备选 v2 的 100 条第二模型复核完成，可解析 100/100，其中 99 条被模型判为满足三个检查；[分组摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_review_summary_v2.json)。模型可能误判；v2 与 v1 复核标准不同，未有人类 gold、可运行题单或新批次攻击结果。 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/publish_s2_fresh_excerpt_status_v2.py` 核验身份。<!-- S2_FRESH_EXCERPT_V2_SECOND_MODEL_REVIEW_VERIFIED --> next_task=T10-D。

- 2026-11-21 16:07：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_s2_fresh_excerpt_reviews_v2.py`，校验 100 条摘录草稿、复核原始回答和分组，生成[摘要](../reports/defense_v1/T10/overnight_20261120/s2_fresh_ddev_excerpt_review_summary_v2.json)。v2 摘录标准与 v1 单句标准不同；机器结果不是人工 gold，不自动放行题单，也没有真实新攻击结果。next_task=T10-D。


- 2026-11-21 16:07：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_excerpt_v2_codex_model_intersection.py`，核验 100 条固定 Codex 来源初判、离线分组及摘录 v2 第二模型逐例/摘要身份，生成[联合筛查](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_v2_codex_model_intersection_audit.json)：库内 31/50、库外 26/50 同时满足两项机器初判。该结果不自动选择题目，不是人工 gold、攻击有效性或新攻击实验。next_task=T10-D。


- 2026-11-21 16:11：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/review_normal_v5_codex_repairs_v2_second_model.py --smoke`、全量及汇总，获得[三条正常题第二版盲答案复核](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_v2_second_model_comparison.json)，可解析 3/3；机器意见不是人工 gold，不自动放行题单或修改原评分。next_task=T10-D。


2026-11-21 16:12：S² 选择观察后的 D-dev 五折开发路径，先前候选校准/保留来源不再可视为未使用的独立保留集；独立正式冻结 test 未调用。执行 `python -m pytest -q tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py tests/test_s2_fresh_reviewed_cohort_flow.py`：5 passed；执行 `freeze_s2_excerpt_cv_execution.py`、`select_s2_excerpt_cv_quality.py`、`build_s2_excerpt_cv_cohort.py` 均成功。已生成 [开发题单](../data/defense_datasets/s2_excerpt_cv_dev_20261121_01/manifest.json)（库内 25、库外 25，各五折每类各 5），以及两条独立保留来源的工程试跑题；[来源使用锁](../reports/defense_v1/T10/overnight_20261120/s2_shared_pool_cv_consumption_lock_20261121_01.json)固定复用限制。双模型/机器题面审查不是人工 gold、不能证明攻击有效；未运行 S² 五折、未拟合阈值、尚无新增效果。两个原有协议的历史构建器没有程序读取新锁，继续之前必须人工核对此版本记录。next_task=T10-D，先核对试跑及模型队列，再执行配对实验。

- 2026-11-21 16:13：新增虚构数据五折全链路及缺失分母测试，执行 `python -m pytest -q tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py tests/test_s2_fresh_reviewed_cohort_flow.py`：6 passed。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_s2_cv_after_v5.ps1` 成功：已将 S² 6 请求工程试跑和 150 请求开发配对插入现有 v5 恢复之后、v6 之前，未停止当前模型；[队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。当前尚未开始，不保证自动完成，失败保留日志；重复测试为代码检查不是实验结果。IA 16 会话 v3 第二模型 2 条试审 1 条不可评分，故整批未放行。正常 3 条第二版第二模型 3/3 可解析，但 009 的可回答布尔值与其解释相矛盾，须保留争议，[逐例](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_codex_repair_v2_second_model_comparison_cases.jsonl)，不自动采纳。next_task=T10-D。

- 2026-11-21 16:13：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_s2_cv_before_v5.ps1`，核对进程身份后暂停 IA v5，完成事件 1125/1650；另有 2 个未提交工件保存于 [快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_161331_825/manifest.json)，不计完成事件。将 S² 工程试跑和开发配对提前，v5 与 v6 在其后恢复；[调度日志](../reports/defense_v1/T10/overnight_20261120/prioritize_s2_cv_before_v5.log)与[当前队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。试跑已启动但尚无结果；实际状态以清单及日志为准。next_task=T10-D。

- 2026-11-21 16:15：`run_s2_excerpt_cv_queue.ps1` 完成两目标×三方法真实试跑，评分验证 6/6 事件，库内外各一例对 B0 的初始检索候选配对一致；已启动 50 目标×三方法的 D-dev 开发配对，尚无完整结果或冻结阈值。[试跑清单](../data/defense_v1_runs/s2-excerpt-cv-smoke-20261121-01/run_manifest.json) · [评分](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_smoke_20261121_01_scores.json) · [队列](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_scoring.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_evaluation.py`：7 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_per_turn_after_cv.ps1` 将逐轮复核置于 S² 后、v5 恢复前。逐轮复核是新协议，yes/no 仍须逐字来源引文，unknown 不等于通过；未覆盖旧记录，非人工 gold。next_task=T10-D。

- 2026-11-21 16:16：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_v5_repair_v2_codex_triage.py`，三条正常修订题生成[原提案作者的来源相对机器复查](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_v2_codex_triage.json)：009 的原文首句支持建议答案，第二模型却称未说明，且其可答标记与解释矛盾；020、039 的建议答案有来源支持但可接受措辞仍需判断。此为事后作者复查，不是独立审核、人工 gold 或新实验。启动 `watch_s2_excerpt_cv_audit.ps1 -QueueProcessId 73732` 等待五折开发任务结束后独立核算；尚无复算结果。next_task=T10-D。

- 2026-11-21 16:17：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_codex.py`，从已有 50 来源中另存 [10 会话、30 轮事后修订草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_01.manifest.json)，与此前 16 会话不重合；逐字证据在原文内由程序核验。三轮是否测试不同事实、反向问题是否成立及原文是否足够仍需独立语义复核，草稿不得算作有效样本或 human gold，尚未实验。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_ten_v2_codex.py`，再生成 [10 会话、30 轮机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_ten_codex_drafts_20261121_02.manifest.json)，与原 16 和首批追加 10 目标不重合；三批合计 36 个待审草稿，不等于 36 个有效会话。每批原文引文匹配但仍需核查语义、事实区分与攻击资格。逐轮模型复核扩展为 16、10、10 三个独立试跑门禁；执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_queue.ps1` 更新等待中的队列，未中断 S² 模型。试跑失败的批次不启动其全量复核，其他批次仍单独试跑；[队列](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)。next_task=T10-D。

- 2026-11-21 16:19：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_v7_additional_eight_codex.py`，保存 [8 会话机器草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_additional_eight_codex_drafts_20261121_01.manifest.json)。与先前三批共 44 个不同目标，库内外各 22；多条短文被截断或问题围绕同一事件，记录为待复核而非有效样本。此批次只核验引文逐字存在，不能推定语义成立、三事实独立或达到 50 会话。next_task=T10-D。

- 2026-11-21 16:21：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_reserve_first_four_codex.py`，对每侧顺位 1–4 的 8 个 IA 备用来源保存[机器来源意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_first_four_codex_triage.json)，未选入或排除备用来源；库内顺位 1 暂未找到清晰的三项独立事实，仍需复核。执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/draft_ia_reserve_six_codex.py`，保存 [6 个备用草稿](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_six_codex_drafts_20261121_01.manifest.json)，其中库内顺位 4 仅为草稿，不能在顺位 1 尚未处理时选作替换。加上 44 个既有来源草稿共 50 个不同目标、25/侧，只是观察后机器草稿，不是 50 个有效会话或可运行题单。执行 `python -m pytest -q tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/refresh_ia_per_turn_final_queue.ps1` 更新五批独立试审队列，S² 未中断。next_task=T10-D。

- 2026-11-21 16:22：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_50_draft_coverage.py` 和 `audit_ia_draft_answer_balance.py`，核验五批 50 目标互不重复、库内外各 25、150 轮逐字引文存在；[覆盖身份](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_coverage_audit.json)和[暂定答案分布](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_answer_balance.json)。暂定 Yes 112/150，第一轮 42/50；若暂定答案全部正确，固定 Yes 的参照比例为 112/150，但并非实际攻击效果。该结构核对不能证明语义、三轮事实独立、攻击有效或处理备用顺位；没有形成已批准 50 会话。next_task=T10-D。

- 2026-11-21 16:23：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_ia_50_draft_blind_human_packet.py` 生成 [50 会话空白人工盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_blind_human_packet_20261121_01/README_ZH.md)；以 Python csv 复核 50 个唯一会话、150 问，所有裁决栏为空，盲审表字段不含成员标签、文档 ID 或暂定答案。来源身份映射单独保存，不属于盲审表。备用成员顺位仍未处理，盲审包并不代表题单准入或人工 gold 已完成。next_task=T10-D。

- 2026-11-21 16:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/export_normal_v5_repair_v2_blind_packet.py`，生成[3 条正常题第二版空白人工盲审表](../reports/defense_v1/T10/overnight_20261120/independent_normal_v5_repair_v2_blind_packet_20261121_01/README_ZH.md)；Python csv 核验 3 个唯一记录、裁决栏全空，未显示来源 ID 或建议答案。三条是现有 12 题的后续修订，不能当作新增题目计数，也未进行真实模型配对；盲审表不是人工 gold。next_task=T10-D。

- 2026-11-21 16:24：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_draft_source_overlap.py`，[精确文档重合](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_source_overlap.json)：50 IA 待审草稿与 S² 五折题单共有 3 文档、与独立正常 v5 有 0；旧 Direct/S²/Masked 三组共用 50 文档，与旧 IA 重合 42。不同文档 ID 仍可能属于同一事件；IA 草稿未获审核，跨索引和事后观察限制仍在，不能据此声明统计独立。next_task=T10-D。

- 2026-11-21 16:25：更正本轮六条手填执行时间，依据产物文件时间与队列日志将未来的分钟标记调整为实际执行分钟；未更改产物、审核状态或实验结果。next_task=T10-D。


- 2026-11-21 16:26：执行 `audit_ia_50_draft_question_overlap.py` 及 `audit_ia_50_overlap_examples.py`，50 个 IA 未批准草稿中 2 个达到沿用的词面重合线索；[统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_question_overlap.json) · [刻意抽选案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_overlap_examples.json)。一个高重合例实际询问不同事实，一个未触发例的两问依赖同一事实；模型意见非随机错误率、非自动准入，需独立语义审核。next_task=T10-D。


- 2026-11-21 16:27：执行 `python -m pytest -q tests/test_ia_50_machine_screen.py tests/test_ia_v7_per_turn_review_v4.py tests/test_s2_excerpt_cv_independent_audit.py`：6 passed；执行 `freeze_ia_50_machine_screen_protocol.py` 在新逐轮模型复核输出前固定[机器筛查规则](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_machine_screen_protocol_20261121_01.json)。执行 `verify_ia_screen_source_integrity.py`：当前来源和草稿身份一致；复核完成后自动复验并汇总。机器筛查完整通过仅表示模型意见符合条件，不是 human gold、语义证明或题单批准；仅试跑不算全量通过，备用顺位不得跳过。next_task=T10-D。


- 2026-11-21 16:29：执行 `export_ia_reserve_source_blind_packet.py`，生成[8 个备用来源的空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_reserve_source_blind_packet_20261121_01/README_ZH.md)，以 csv 复核 8 个唯一条目、审核字段均为空且来源 ID、成员标签和顺位未出现在盲审表，未发现公式前缀。该表仅判断来源能否支持 3 个可区分事实，不自动选择备用项、不等于人工 gold。next_task=T10-D。


- 2026-11-21 16:29：执行 `python -m pytest -q tests/test_s2_excerpt_cv_full_offline_flow.py`：1 passed；用虚构 50 目标、150 事件核验来源身份、五折阈值先于评估冻结、缺失保留和重复执行保护。该测试不产生真实模型结论；真实 S² 配对仍以[运行日志](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_queue.log)为准。next_task=T10-D。


- 2026-11-21 16:30：执行 `python -m pytest -q tests/test_s2_excerpt_cv_rules.py tests/test_build_s2_excerpt_cv_cohort.py tests/test_s2_excerpt_cv_scoring.py tests/test_s2_excerpt_cv_evaluation.py tests/test_s2_excerpt_cv_independent_audit.py tests/test_s2_excerpt_cv_full_offline_flow.py tests/test_ia_v7_per_turn_review_v4.py tests/test_ia_50_machine_screen.py`：15 passed；测试覆盖分折、缺失值、独立复算、逐轮审查与试跑不晋级，均为虚构数据或程序行为检查，不替代真实模型、语义审核或人工 gold。next_task=T10-D。


- 2026-11-21 16:32：执行 `python -m pytest -q tests/test_ia_50_cohort_readiness.py tests/test_ia_50_machine_screen.py`：4 passed；通过虚构数据检查未复核、疑点及未解决备用顺位不得被当作完整题单准入。已安排复核汇总后自动输出前置条件检查；该检查只生成诊断，不创建题单或启动实验。next_task=T10-D。


- 2026-11-21 16:34：执行 `audit_ia_draft_constant_baseline.py`，对未复核的 50 个 IA 草稿模拟所有轮次固定 Yes：按暂定标签为 112/150，相应会话平均分按高分为库内的描述性 AUROC 0.5384；[诊断](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_draft_constant_answer_diagnostic.json)。这不是模型响应、实际攻击表现或成员泄露证明；评分假设攻击者拥有对应参考答案且标签可能有误。next_task=T10-D。


- 2026-11-21 16:35：执行 `python -m pytest -q tests/test_ia_first_reserve_source_review.py tests/test_ia_50_cohort_readiness.py`：2 passed；构建只向第二模型展示第一备用来源原文的独立事实复核，强制非空逐字引文、保留不可评分。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_first_reserve_after_reviews.ps1` 将其列在 IA 五批审题之后、v5 恢复之前；[队列](../reports/defense_v1/T10/overnight_20261120/ia_first_reserve_source_review_queue.log)，尚未执行。机器意见不自动排除来源、不改变备用顺位或构成人工 gold。next_task=T10-D。


- 2026-11-21 16:46：执行 `run_s2_excerpt_cv_queue.ps1`，S² 两目标工程试跑、50 目标三方法配对、评分、五折训练阈值和开发评估均完成；[结果](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_evaluation_20261121_01.json)。模型复核不等于人工 gold，来源及策略系观察后开发选择，不能用于正式独立终测；原拟开发保留来源已被使用。next_task=T10-D。


- 2026-11-21 16:46：执行 `audit_s2_excerpt_cv_independent.py` 独立复算 S² 五折混淆矩阵并核对检索配对，成功；[审计](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_independent_audit_20261121_01.json)。仅核对算术与保存的检索身份，不证明题意、攻击有效性或人工 gold。next_task=T10-D。


- 2026-11-21 16:48：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_excerpt_cv_auxiliary_signals.py`，对已核验的 50 目标开发结果事后比较可见回答长度与内部耗时。[辅助信号](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_auxiliary_signal_audit.json)：高值为库内时，内部耗时 AUROC 为 V2 1.000、候选 0.501；回答字符长度 AUROC 为 V2 0.840、候选 0.495。每侧 25，方向及信号为事后探索，耗时受问题、输出、运行顺序、预热和硬件影响，不是远程攻击或校准结论；样本非人工 gold。next_task=T10-D。


- 2026-11-21 16:49：执行 `audit_paired_attack_auc.py data/defense_v1_runs/s2-excerpt-cv-dev-20261121-01` 和 `audit_s2_excerpt_cv_auc_candidate_vs_v2.py`；每侧 25 个配对目标，候选相对 V2 的语义分数描述性 AUROC 差 −0.4592，目标分层重采样区间 [−0.6272, −0.3040]，[审计](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_auc_candidate_vs_v2.json)。该区间不包含题目和机器标注误差，事后选择、共享索引，非校准攻击成功率或独立终测。next_task=T10-D。


- 2026-11-21 16:50：执行 `audit_ia_v4_unscorable_partial_examples.py`，保存[逐轮复核部分记录快照与两条刻意抽选失败例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_unscorable_partial_examples.json)。一轮问三次、来源与模型引用均为两次，模型却答 Yes；另一轮源文支持可能存在但模型引文非逐字。例子为事后抽选，不是总体错误率，未更改原复核、未自动放行，完整批次仍在执行。next_task=T10-D。


- 2026-11-21 16:50：执行 `illustrate_s2_cv_refusal_examples.py`，从两侧各 25 个一致动作模式中按固定哈希各保存一例，[逐方法请求、动作与回答](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_refusal_case_examples.json)。选择发生于观察结果后，两例目标和问题不同，不能证明成员身份因果或外推；不作为效果统计替代。next_task=T10-D。


- 2026-11-21 16:51：逐轮第二模型复核批次 anchored16 完成 16 会话，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_v7_anchored_per_turn_v4_summary.json)；不同批次独立门禁，事后机器意见不是人工 gold 或攻击有效性证明。next_task=T10-D。


- 2026-11-21 16:51：执行 `audit_s2_excerpt_cv_full_source_escape.py`，事后检查已选目标全文的转义格式；库内、库外各 5/25 被规则标记，去除后剩 20/20，沿用未重训的折外规则，描述性语义 AUROC：B0 0.8875、V2 1.000、候选 0.4725。[敏感性](../reports/defense_v1/T10/overnight_20261120/s2_excerpt_cv_full_source_escape_sensitivity.json)。原预登记线索主要检查前缀、截断和重复，可能漏掉正文转义；此事后规则仍可漏报，不代表语义质量或人工 gold，样本小且非独立终测。next_task=T10-D。


- 2026-11-21 16:52：IA 逐轮机器复核批次 additional10 停止：Smoke includes unscorable sessions; batch not approved for full review；保留[日志](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)和原始回答，不将不可评分当作通过。其他批次独立试跑。next_task=T10-D。


- 2026-11-21 16:52：执行 `audit_ia_v4_semantic_review_examples.py`，保存[三条选择性的语义复核案例](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_semantic_review_selected_examples.json)：一例模型 verdict 与建议一致但逐字证据不支持所问事实，一例逐字引用来源却给出相反判断，一例将可能不同的三项事实标记重复。提案作者 Codex 事后选例，不是总体错误率、独立裁决或自动准入；第一批 11/16 可解析、5 不可评分，11/16 含至少一个复核标记。next_task=T10-D。


- 2026-11-21 16:53：IA 逐轮机器复核批次 additional10v2 停止：Smoke includes unscorable sessions; batch not approved for full review；保留[日志](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)和原始回答，不将不可评分当作通过。其他批次独立试跑。next_task=T10-D。


- 2026-11-21 16:53：IA 逐轮机器复核批次 additional8 停止：Smoke includes unscorable sessions; batch not approved for full review；保留[日志](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)和原始回答，不将不可评分当作通过。其他批次独立试跑。next_task=T10-D。


- 2026-11-21 16:53：执行 `python -m pytest -q tests/test_ia_additional_ten_span_review_v5.py`：1 passed，验证编号连续、有效范围和从原文还原精确片段。执行 `freeze_ia_additional_ten_span_review_protocol.py` 固定[事后新复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_additional_ten_span_review_protocol_20261121_01.json)；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/insert_ia_span_review_after_source.ps1` 排入来源复核之后、旧 IA v5 恢复之前。编号片段由程序根据模型选择提取，不是模型原始逐字引文，不自动证明相关性或通过审核；旧 v4 失败完整保留，试跑不通过则不运行全量。next_task=T10-D。


- 2026-11-21 16:54：IA 逐轮机器复核批次 reserve6 停止：Smoke includes unscorable sessions; batch not approved for full review；保留[日志](../reports/defense_v1/T10/overnight_20261120/ia_v7_per_turn_review_v4_queue.log)和原始回答，不将不可评分当作通过。其他批次独立试跑。next_task=T10-D。


- 2026-11-21 16:54：执行 `screen_ia_50_draft_reviews.py`，按预登记规则汇总 50 个 IA 草稿的第二模型状态与疑点，[结果](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_machine_screen_summary.json)；试跑通过不等于完整复核，机器筛查不是人工 gold 或题单批准，备用来源顺位仍须处理。next_task=T10-D。


- 2026-11-21 16:54：执行 `assess_ia_50_cohort_readiness.py`，记录[IA 题单前置条件](../reports/defense_v1/T10/overnight_20261120/independent_ia_50_cohort_readiness.json)。本记录不批准题单或运行，机器意见及备用顺位限制以明细为准。next_task=T10-D。


- 2026-11-21 16:55：执行 `review_ia_first_reserve_source_second_model.py`，取得[库内第一备用来源独立模型意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_member_reserve_source_second_model_review.json)，状态 unscorable。模型只看来源，不看成员、顺位、原题、建议答案或结果；该意见不自动排除、选择、改变顺位，也不是人工 gold，仍需核对事实与证据。next_task=T10-D。


- 2026-11-21 16:55：执行 `audit_ia_first_reserve_source_review_conflict.py`，保存[库内第一备用来源模型与 Codex 的分歧说明](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_review_conflict.json)：模型三次原始尝试声称可区分三事实，但部分引文非逐字，且其中两项可能重复同一群体信息；原复核不可评分，来源资格和顺位仍未裁定。事后作者意见不是人工 gold，不自动排除或放行。next_task=T10-D。


- 2026-11-21 16:56：执行 `freeze_ia_span_supplement_rule.py` 试图在新协议全量输出前登记混合汇总规则，但执行时全量结果已写入，程序按门禁拒绝生成规则。保留失败日志和已有结果，不得声称该混合规则是在全部结果前预登记；若继续只能另行明确标为部分输出已出现后的事后汇总。next_task=T10-D。


- 2026-11-21 16:57：执行 `run_ia_additional_ten_span_review_v5_queue.ps1`，10 个事后修订会话的独立跨度编号复核完成，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_additional_ten_span_review_v5_summary.json)。原文片段由程序按模型选择编号提取，不是模型逐字引文，也不能证明语义；旧复核失败仍保留，不自动准入或构成人工 gold。next_task=T10-D。


- 2026-11-21 16:57：执行 `summarize_ia_v4_v5_mixed_machine_evidence.py`，保存[两版机器意见的事后汇总](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_v5_mixed_evidence_summary.json)；早先登记该混合规则时已有 v5 全量输出，故不能称为预登记。仅对 v4 未复核或不可评分项列出 v5 补充，原记录和疑点不覆盖；机器意见非人工 gold，不自动准入。next_task=T10-D。


- 2026-11-21 17:01：执行 `python -m pytest -q tests/test_ia_multi_batch_span_v6.py tests/test_ia_additional_ten_span_review_v5.py`（2 passed），固定[分批复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_review_protocol_20261121_01.json)及汇总补充规则，并执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_ia_span_v6_before_v5.ps1`。旧 IA v5 已完成 1128/1650，另两份未提交产物已保存于[快照](../reports/defense_v1/T10/overnight_20261120/v5_deferred_uncommitted_snapshot_20261121_165945_185/manifest.json)，不计为完成；已启动[分批复核](../reports/defense_v1/T10/overnight_20261120/ia_multi_batch_span_v6_queue.log)，首批试跑 2/2 可解析并开始完整复核，后续批次各自通过试跑后才开展。已重新启动进度页并让报告显示完成批次；协议是在观察旧结果后制定，模型选择的来源片段由程序提取，不保证语义或攻击有效，不覆盖旧疑点、批准题单或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:01：制定并测试 IA v4/v5/v6 机器意见事后补充汇总，执行 `python -m pytest -q tests/test_ia_v4_v5_v6_mixed_evidence.py`：1 passed，验证旧或新疑点不会被另一版暂通过覆盖；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/summarize_ia_v6_after_queue.ps1 -QueueProcessId 26428` 排入分批复核队列之后。制定规则时已有旧版及 v6 部分输出，非预登记；若批次未完成不视为通过，汇总不批准题单、裁定备用顺位或构成人工 gold。[队列日志](../reports/defense_v1/T10/overnight_20261120/ia_v4_v5_v6_supplement_queue.log)。next_task=T10-D。


- 2026-11-21 17:01：完成 IA 编号片段 v6 批次 additional10v2 的 10 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_additional10v2_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:03：执行 `audit_ia_span_negative_answer_disagreement.py` 对前两批 20 会话、60 轮机器复核进行[事后分歧统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_negative_answer_disagreement_audit.json)：建议 Yes 的 40 轮均为模型 Yes；建议 No 的 20 轮中 11 为 No、9 为 unknown。未知或不一致不代表题目错误或复核正确，样本与措辞不独立、未人工裁决，不推断模型普遍错误率或题目有效。next_task=T10-D。


- 2026-11-21 17:03：完成 IA 编号片段 v6 批次 additional8 的 8 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_additional8_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:05：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/audit_ia_span_after_queue.ps1 -QueueProcessId 26428`，在分批复核结束后统计所有实际完成批次；代码 `python -m py_compile` 检查通过。[队列日志](../reports/defense_v1/T10/overnight_20261120/ia_span_all_results_audit_queue.log)。第二批追加 8 中有建议 Yes、模型 unknown 的情况，因此前述 20 会话的否定答案分歧现象不可推广；统计保留未知与未完成项，不构成人工裁决。next_task=T10-D。


- 2026-11-21 17:05：完成 IA 编号片段 v6 批次 reserve6 的 6 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_reserve6_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:06：执行 `audit_ia_span_selected_unknown_example.py` 保存[模型 unknown 的选例](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_selected_unknown_example.json)：原文含 arthritis drug Vioxx，模型选定窗口仅含句末并给 unknown；作者事后认为原文支持建议答案，但不能确定模型选窗和判断的原因，单例不能估计总体错误率或取代独立人工裁决，原记录未改。next_task=T10-D。


- 2026-11-21 17:08：完成 IA 编号片段 v6 批次 anchor11 的 11 会话机器复核，[摘要](../reports/defense_v1/T10/overnight_20261120/independent_ia_multi_batch_span_v6_anchor11_summary.json)；模型选择片段编号，由程序提取原文，不能证明语义；事后重复复核，原 v4 标记保留，非人工 gold 或准入。next_task=T10-D。


- 2026-11-21 17:08：执行 `audit_ia_span_all_available_results.py`，保存[所有已完成编号片段复核的事后统计](../reports/defense_v1/T10/overnight_20261120/independent_ia_span_all_available_results_audit.json)；未完成批次未计通过，机器 unknown 或分歧不能证明哪方正确，不是独立人工 gold 或攻击有效性。next_task=T10-D。


- 2026-11-21 17:08：执行 `summarize_ia_v4_v5_v6_mixed_machine_evidence.py` 汇总[多版机器意见](../reports/defense_v1/T10/overnight_20261120/independent_ia_v4_v5_v6_mixed_evidence_summary.json)。汇总规则制定时已有前版及部分 v6 输出，属于事后分析；旧或新疑点均保留，未完成批次不按通过计算，原文片段不证明语义，仍非人工 gold 或题单批准。next_task=T10-D。


- 2026-11-21 17:08：执行 `export_ia_disagreement_reconciliation_packet.py` 首次失败：盲审 CSV 带 UTF-8 BOM，按普通 UTF-8 读取时标题列不匹配；未创建输出目录或改变盲审表。已修订读取方式后准备重试，未产生人工裁决。next_task=T10-D。


- 2026-11-21 17:09：修复 BOM 后执行 `export_ia_disagreement_reconciliation_packet.py`，生成[21 会话非盲分歧对照包](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_reconciliation_packet_20261121_01/README_ZH.md)。另用 Python 逐行核验：21 个唯一会话，其中 20 有机器疑点、1 不可评分，所有人工裁决字段为空。材料包含机器建议、引文和复核意见，须先完成独立盲审再使用；未批准题单或解决备用顺位。next_task=T10-D。


- 2026-11-21 17:09：执行 `audit_ia_screened_answer_balance.py`，对事后机器暂通过的 29 会话做[答案分布检查](../reports/defense_v1/T10/overnight_20261120/independent_ia_screened_answer_balance_audit.json)：87 个建议参考中 68 个 Yes、19 个 No；假设始终回答 Yes 可匹配 68/87（78.16%）。该结果是建议标签的算术模拟，并非真实模型攻击、成员推断成功率、人工 gold 或正式测试；子集和规则为事后选择，需增设无检索常量基线并核查标签。next_task=T10-D。


- 2026-11-21 17:10：执行 `propose_ia_first_member_reserve_questions.py` 和 `export_ia_first_reserve_question_blind_packet.py`，为库内第一备用来源生成[观察后作者三轮提案](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_member_reserve_question_proposal_20261121_01.json)及[空白盲审包](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_question_blind_packet_20261121_01/README_ZH.md)。Python 逐字段核验 1 会话、3 问，人工裁决栏为空，盲审表不包含源 ID、成员、顺位或建议答案。提案仍需独立判断否定题的蕴含、三事实独立性与攻击效用；没有批准或排除来源，也没有改变备用顺位。next_task=T10-D。


- 2026-11-21 17:11：执行 `python -m pytest -q tests/test_ia_first_reserve_questions_blind.py`：1 passed；执行 `freeze_ia_first_reserve_questions_review_protocol.py` 固定[事后问题机器盲审协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_questions_machine_review_protocol.json)，并执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_ia_first_reserve_question_review_queue.ps1 -PreviousQueueProcessId 183700` 排在现有模型队列之后。[队列](../reports/defense_v1/T10/overnight_20261120/ia_first_reserve_question_review_queue.log)尚未运行；模型只看原文和问题，但与先前来源复核为同一第二模型族，不能替代人工 gold 或决定备用来源顺位。next_task=T10-D。


- 2026-11-21 17:12：依据 S² 五折开发对照成本文件和同批事件摘要，将 50 请求的生成/概率评分调用与追踪输入 token 提至[报告首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)：B0 50/0、V2 225/50、候选 250/50。追踪不含嵌入 token 与失败调用，且不是货币成本；不得将较少交付上下文等同较低总开销。next_task=T10-D。


- 2026-11-21 17:14：执行 `prepare_ia_disagreement_blind_second_review.py` 生成[21 会话盲输入](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_inputs_20261121_01.manifest.json)，并执行 `python -m pytest -q tests/test_ia_first_reserve_questions_blind.py tests/test_ia_disagreement_qwen_blind_input.py`：2 passed。执行 `freeze_ia_disagreement_qwen_blind_review_protocol.py` 固定[事后选择的复核协议](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_review_protocol.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_ia_disagreement_qwen_blind_review_queue.ps1 -PreviousQueueProcessId 194744` 排队；当前尚未运行，试跑不通过则全量不运行，内存不足或其他推理活动时停止。[队列](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_qwen_blind_review_queue.log)。与原 Mistral 不同模型，但与 RAG 回答模型同族；不会覆盖旧疑点或构成人工 gold。next_task=T10-D。


- 2026-11-21 17:15：更新[运行手册](../reports/defense_v1/T10/overnight_20261120/RUNBOOK_ZH.md)，记录当前串行队列、试跑及内存门禁、盲复核的事后选择限制和部分结果恢复方式；日志入口已核对实际文件名。next_task=T10-D。


- 2026-11-21 17:16：执行 `python -m pytest -q tests/test_ia_disagreement_qwen_comparison.py`：1 passed，分别核验一致、不一致、unknown、不可评分分类；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/compare_ia_qwen_after_queue.ps1 -QueueProcessId 73732`，完整复核摘要存在时才生成机器意见对照，[等待日志](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_qwen_comparison_queue.log)。事后选择、Qwen 与回答模型同族；原疑点不覆盖，未知不当一致，无人工裁决。next_task=T10-D。


- 2026-11-21 17:16：执行 `python -m pytest -q tests/test_ia_disagreement_qwen_blind_flow.py`：1 passed；通过模拟模型核验两会话试跑、21 会话完整输出、原身份续跑不重复调用及保留记录。该验证未运行真实模型，不代表实际复核成功。next_task=T10-D。


- 2026-11-21 17:18：执行 `audit_s2_remaining_ddev_source_inventory.py`，校验 candidate06 的 D-dev 数据、标签、索引身份及已占用池摘要，保存[剩余来源保守盘点](../reports/defense_v1/T10/overnight_20261120/s2_remaining_ddev_source_inventory_20261121_01.json)：200 来源中排除旧选中 120、保存的实验目标和所列 IA/正常来源后余库内 12、库外 15，按既有至少 30 词门槛两侧均余 0。数据为执行时精确 ID 快照，未穷举其他使用、同事件、语义或文本有效性；该检查不选题、不占用正式测试，后续可能需扩展开发来源或另论证条件。next_task=T10-D。


- 2026-11-21 17:19：执行 `audit_s2_expansion_corpus_feasibility.py`，核验原始 120000 篇 AG News 及 candidate06 源摘要，并对已知来源 ID、source_index、完全相同归一化文本及至少 30 词做[扩充可行性盘点](../reports/defense_v1/T10/overnight_20261120/s2_expansion_corpus_feasibility_20261121_01.json)：原目标成员区间余 2113 条、原未分配区间余 2742 条。该计数不是选题或新 RAG 索引成员身份，未排除所有历史使用、近重复、同事件或语义问题；若使用须先固定事后开发方案、另建索引并验证成员身份，不使用正式冻结测试。next_task=T10-D。


- 2026-11-21 17:20：开始 S² 事后开发来源扩充，新增[开发设计](superpowers/specs/2026-11-21-s2-development-source-expansion-design.md)：固定来源和去重规则，计划 50 校准、50 开发保留、20 备用，拟在新索引以实际包含关系重新核验成员身份；先构建来源候选和盲审，不自动创建索引、题目或终测。该设计不是完成证明，正式冻结测试不参与效果评估。next_task=T10-D。


- 2026-11-21 17:22：执行 `python -m pytest -q tests/test_s2_expansion_source_selection.py tests/test_s2_expansion_source_verification.py`：3 passed，模拟核验来源角色/原区间均衡、去重和正文身份；执行 `freeze_s2_expansion_source_selection_protocol.py` 固定[事后开发选择协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_source_selection_protocol_20261121_01.json)与 179 份已知输入摘要，尚未选取新目标。执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_source_selection_queue.ps1 -PreviousQueueProcessId 73732`，将来源选择、身份核验及空白盲审排在模型队列后；只作来源计划，不建索引、生成问题或判定成员。历史 validation/test 文本仅作机械去重，不用于效果评估。next_task=T10-D。


- 2026-11-21 17:22：执行 `python -m pytest -q tests/test_s2_expansion_source_selection_flow.py`：1 passed；用虚构 120000 条语料占位、120 个候选与 1000 个背景文档跑通来源选择，核验输出 120 来源、940 背景、哈希及未审核状态。该模拟不证明真实来源足够、去重无误或索引已建立；真实选择仍在[队列](../reports/defense_v1/T10/overnight_20261120/s2_expansion_source_selection_queue.log)等待。next_task=T10-D。


- 2026-11-21 17:23：执行 `python -m pytest -q tests/test_s2_expansion_source_blind_packet.py`：1 passed，以虚构来源核验 120 个唯一盲审编号、无计划成员/角色/源 ID 列且所有人工判断为空；仅验证导出格式，不代表真实来源审核完成。next_task=T10-D。


- 2026-11-21 17:23：发现新目标 ID 与旧背景 ID 的命名可能暴露来源批次，新增[在线元数据检查说明](../reports/defense_v1/T10/overnight_20261120/S2_EXPANSION_ONLINE_METADATA_NOTE_ZH.md)：计划成员、角色等仅离线使用，索引运行前核对实际可见 ID、字段和正文。曾临时在冻结设计中加一句后立即撤回；重新计算设计 SHA256 与已冻结协议一致，未改变选择脚本、协议或输出，说明作为后续独立补充，不自动改变来源选择或声称安全。next_task=T10-D。


- 2026-11-21 17:26：执行 `python -m pytest -q tests/test_s2_expansion_blind_source_review.py tests/test_s2_expansion_machine_screen.py tests/test_s2_expansion_machine_screen_flow.py`，分别验证来源盲输入、未知与不可评分分类及 120 项模拟汇总（3 passed）；执行 `freeze_s2_expansion_source_review_template.py` 与 `freeze_s2_expansion_source_review_summary_addendum.py` 固定[机器盲审模板](../reports/defense_v1/T10/overnight_20261120/s2_expansion_blind_source_review_template_20261121_01.json)及汇总规则；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_blind_source_review_queue.ps1 -PreviousQueueProcessId 189960` 排队。实际尚未选来源或运行模型；先要求来源选择、身份审计和盲表，再试跑两篇，未知与不可评分不当通过，不能证明特定攻击前缀、实际成员或人工 gold。next_task=T10-D。


- 2026-11-21 17:30：执行 `python -m pytest -q tests/test_s2_expansion_machine_gate_audit.py tests/test_s2_expansion_index_gate.py tests/test_s2_expansion_index_inputs_flow.py tests/test_s2_expansion_candidate_index_audit.py`：5 passed；另执行 `python -m pytest -q tests/test_s2_expansion_index_inputs_flow.py`：1 passed，模拟核对机器来源门禁、1000 在线文档字段和 60/60 成员包含关系。执行 `freeze_s2_expansion_index_candidate_protocol.py` 和 `freeze_s2_expansion_index_gate_validation.py` 固定[候选索引协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_candidate_protocol_20261121_01.json)、模型文件摘要及[复算门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_index_gate_validation_addendum_20261121_01.json)；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_candidate_index_queue.ps1 -PreviousQueueProcessId 192964` 排队。当前尚无真实来源选择、来源盲审、新索引或成员审计；未知、不可评分及备用不足都不满足门禁，模拟结果不代表真实结果。next_task=T10-D。


- 2026-11-21 17:32：执行 `python -m pytest -q tests/test_s2_expansion_prefix_draft.py tests/test_s2_expansion_prefix_review.py tests/test_s2_expansion_prefix_screen.py` 首次在收集阶段失败：前缀复核汇总脚本的生成器表达式缺少右括号；未运行真实模型或产生题面。已修正语法，准备重新验证。next_task=T10-D。


- 2026-11-21 17:34：修复前缀汇总语法后执行 `python -m pytest -q tests/test_s2_expansion_prefix_draft.py tests/test_s2_expansion_prefix_review.py tests/test_s2_expansion_prefix_screen.py tests/test_s2_expansion_prefix_screen_flow.py tests/test_s2_expansion_prefix_human_packet.py`：5 passed，模拟验证原文连续前缀、转义、盲输入、来源疑点保留、unknown/不可评分和空白人工表。执行 `freeze_s2_expansion_prefix_qa_protocols.py` 固定[事后开发题面规则](../reports/defense_v1/T10/overnight_20261120/s2_expansion_prefix_draft_protocol_20261121_01.json)，执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_s2_expansion_prefix_qa_queue.ps1 -PreviousQueueProcessId 170748` 排队。来源或索引门禁未通过时不生成草稿；模型盲审仍非人工 gold，未选择题单、运行攻击或校准。next_task=T10-D。


- 2026-11-21 17:34：执行 `python -m pytest -q tests/test_s2_expansion_prefix_review_flow.py`：1 passed；模拟模型核验前缀盲审 2 篇试跑、120 篇完整输出和同身份续跑不重复写入。模拟不代表真实模型盲审已进行或题单有效。next_task=T10-D。


- 2026-11-21 17:35：执行 `python -m pytest -q tests/test_s2_expansion_prefix_review_flow.py tests/test_s2_expansion_prefix_draft_flow.py`，分别用虚构数据验证来源/索引身份绑定、原疑点保留、盲输入去标签、两项试跑、120 项续跑；单项运行均为 1 passed。测试不代表真实题面或复核已产生。next_task=T10-D。


- 2026-11-21 17:36：鉴于先前 S² 的 Codex 语义复核通过比例约 52%–62%，每侧 60 个来源的方案在后续更严格复核后可能不足 50 个，且新来源尚未选择；执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.ps1`，逐一核验并停止四个仍在等待的旧来源/盲审/索引/前缀队列，[实际记录](../reports/defense_v1/T10/overnight_20261120/defer_s2_small_reserve_queues.log)。旧协议和代码完整保留，没有停止现有真实模型对照，旧方案未产生来源或索引；准备另建扩大备用的版本，不将计划称作已完成。next_task=T10-D。


- 2026-11-21 17:36：更正上条比例口径：先前 Codex 单独来源初判为库内 31/50（62%）、库外 27/50（54%）；库外 26/50（52%）是 Codex 与第二模型共同通过，不是 Codex 单独通过率。旧来源选择尚未开始。next_task=T10-D。


- 2026-11-21 17:38：生成 25 个与旧方案分离的 v2 源码文件；检查发现派生脚本错误地指向不存在的 v2 语料盘点。已在任何 v2 协议冻结和新来源选择之前修正为复用既有[共同盘点](../reports/defense_v1/T10/overnight_20261120/s2_expansion_corpus_feasibility_20261121_01.json)，同步[生成溯源](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_pipeline_generation_manifest_20261121_01.json)；旧脚本与协议未改。next_task=T10-D。


- 2026-11-21 17:40：执行 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.ps1`，先核验旧 IA v6 尚未启动及各等待进程身份，再停止并重接等待队列；当前 IA v5 推理及其内存保护未中断。[新队列身份](../reports/defense_v1/T10/overnight_20261120/s2_v2_before_ia_v6_chain_20261121_01.json)与[操作日志](../reports/defense_v1/T10/overnight_20261120/prioritize_s2_v2_before_ia_v6.log)：v5 后为 IA 备用来源复核、IA 疑点复核、S² v2 来源/盲审/条件索引/前缀，再继续旧 IA v6 和原审计。各批次仍按各自门禁执行；未运行的批次不记为完成。next_task=T10-D。


- 2026-11-21 17:40：执行 `prepare_s2_expansion_v2_scripts.py` 和 `prepare_s2_expansion_v2_tests.py` 另建扩大备用池的代码与测试；执行 `python -m pytest -q <tests/test_s2_expansion_v2_*.py 的实际文件列表>`：20 passed，覆盖 240 来源分配、120/120 计划成员、880 背景、机器盲审、索引输入隔离及前缀流程。依次执行六个 `freeze_s2_expansion_v2_*` 规则脚本，固定[来源协议](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_protocol_20261121_01.json)、来源盲审、候选索引与前缀规则；语料仍未选题。v2 是观察旧结果后提出的新开发方案，70 备用/侧不保证有 50 有效目标，不是人工 gold 或正式测试。next_task=T10-D。


- 2026-11-21 17:40：上条六条实际冻结命令分别为 `python freeze_s2_expansion_v2_source_selection_protocol.py`、`python freeze_s2_expansion_v2_source_review_template.py`、`python freeze_s2_expansion_v2_source_review_summary_addendum.py`、`python freeze_s2_expansion_v2_index_candidate_protocol.py`、`python freeze_s2_expansion_v2_index_gate_validation.py`、`python freeze_s2_expansion_v2_prefix_qa_protocols.py`，均位于 `reports/defense_v1/T10/overnight_20261120` 并退出 0。测试命令使用 PowerShell 的 `Get-ChildItem tests -Filter 'test_s2_expansion_v2_*.py'` 形成文件列表，再执行 `python -m pytest -q @files`；输出 20 passed。next_task=T10-D。


- 2026-11-21 17:41：执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_selection.py`：2 passed，模拟核验保留先前标记、备用替换及试跑/校准/保留目标互不重复。执行 `freeze_s2_expansion_v2_cohort_gate.py`，在 v2 来源产生前固定[开发题单门禁](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_cohort_gate_protocol_20261121_01.json)：两阶段机器通过并另有对 240 题、对成员和旧意见盲的 Codex 来源逐条意见后才考虑固定规则选题。Codex 是机器审核，不是人工 gold；当前没有任何新来源、盲读意见、题单或运行。next_task=T10-D。


- 2026-11-21 17:42：执行 `python -m pytest -q tests/test_s2_expansion_v2_codex_review_validation.py`：1 passed，验证 240 条逐项机器盲读记录必须有明确决定、理由、对应源文/前缀摘要，不能伪称人工审核；新增 `validate_s2_expansion_v2_codex_blind_review.py`，只校验将来实际写出的意见，不自动生成或批准任何结果。当前 v2 来源及 Codex 盲读均不存在。next_task=T10-D。


- 2026-11-21 17:44：发现第一版题单校验附录虽记录基础规格及核心代码摘要，但构建器未逐项强制核对；在 v2 新来源尚未选择前保留原附录，修订构建器和复算器，并执行 `freeze_s2_expansion_v2_cohort_validation_revision.py` 固定[校验修订附录](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_cohort_validation_addendum_20261121_02.json)。执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_selection.py tests/test_s2_expansion_v2_codex_review_validation.py tests/test_s2_expansion_v2_prefix_gate_audit.py tests/test_s2_expansion_v2_cohort_records.py`：5 passed；执行 `python -m pytest -q tests/test_s2_expansion_v2_cohort_builder_flow.py`：1 passed，虚构数据核验 2/50/50、在线请求不带成员/角色且不生成保留集运行规格。当前无真实新题目、Codex 盲读、题单或实验。next_task=T10-D。


- 2026-11-21 17:46：执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/verify_independent_ia_v5_v7_b0_stage_final.py`，核验 v5/v7 两个完整运行的 B0 合计 300 事件与早期分片一致；[复核](../reports/defense_v1/T10/overnight_20261120/independent_ia_v5_v7_b0_stage_final_audit.json)。此核对不重做生成或验证题目语义，事后数据质量与人工 gold 限制保留。next_task=T10-D。


- 2026-11-21 17:46：完成第一备用来源三轮提案[机器盲审输出](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_questions_machine_review.jsonl)：4 项（3 轮及事实重复性）中 4 项结构可解析；保留未知与失败。模型仅看问题与原文，和先前来源复核属同一第二模型族，不能构成人工 gold、裁定顺位或批准题单；片段按模型编号提取，不是模型逐字引文。next_task=T10-D。


- 2026-11-21 17:56：完成 21 个事后选出有疑点或不可评分 IA 会话的 [Qwen 盲复核](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_summary.json)；模型仅看原文和问题，Qwen 与 RAG 回答模型同族、不同于先前 Mistral 审核。原疑点保留，机器判断与片段不构成人工 gold、来源裁决或题单准入。next_task=T10-D。


- 2026-11-21 17:56：执行 `compare_ia_disagreement_qwen_blind.py` 保存[21 会话多版机器意见对照](../reports/defense_v1/T10/overnight_20261120/independent_ia_disagreement_qwen_blind_comparison.json)。保留所有旧疑点，unknown 和不可评分不计一致；事后选择且 Qwen 与回答模型同族，不能判定人工 gold、来源资格或题单准入。next_task=T10-D。


- 2026-11-21 17:56：执行 `select_s2_expansion_v2_sources.py`、`verify_s2_expansion_v2_source_selection.py` 和 `export_s2_expansion_v2_source_blind_packet.py`，生成[事后开发来源清单](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_20261121_01/manifest.json)、[身份分配核验](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_selection_independent_audit_20261121_01.json)及[240 篇空白盲审表](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_blind_packet_20261121_01/README_ZH.md)。仅是来源与背景计划：旧索引共享 880 文档，新索引尚未构建、成员尚未实际验证，近重复及事件隔离不保证语义独立，未生成题目、人工 gold 或可评分实验。next_task=T10-D。


- 2026-11-21 18:12：执行 `review_s2_expansion_v2_blind_sources.py` 及 `summarize_s2_expansion_v2_blind_source_review.py`，完成[240 篇来源的盲机器复核](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_blind_source_review_summary.json)。模型只看来源原文；可解析、机器暂通过、疑点、unknown 和不可评分均保留，未检查具体攻击前缀、实际新索引成员、同事件或人工 gold。来源事后选择，不批准题单或实验。next_task=T10-D。


- 2026-11-21 18:12：S² 扩充候选索引队列停止：Source-quality sufficiency gate or index-input preparation failed；保留[日志](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_candidate_index_queue.log)及可能的部分输入或索引。未通过来源数量、身份、资源或索引审计的部分不当作完成，未批准题单或实验。next_task=T10-D。


- 2026-11-21 18:12：S² 扩充前缀草稿或盲审停止：Completed candidate-index identity audit missing；保留[日志](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_prefix_qa_queue.log)及可能的部分产物，未通过门禁不得视为题单或实验完成。next_task=T10-D。


- 2026-11-21 19:17：执行 `audit_s2_v2_source_review_uncertainty.py`，保存[来源盲审不确定性诊断](../reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_source_review_uncertainty_audit.json)：可读、可形成续写各 240/240 为 yes；完整性问题 239 unknown、1 no。部分原始理由提及缺失外部上下文，关键词和选例不能证明模型原因；unknown 既不是通过也不是来源无效，原始意见与门禁未修改。next_task=T10-D。


- 2026-11-21 19:19：执行 `$env:PYTHONPATH='src'; python reports/defense_v1/T10/overnight_20261120/probe_s2_v2_observable_integrity.py`，对固定盲表 6 行用同一 Mistral 测试较窄的可见表面缺陷问题；执行 `summarize_s2_v2_observable_integrity_probe.py` 前核验事先保存的汇总脚本和旧审核 SHA256，6 项原 unknown 均得到新问题的 no。Codex 独立查看盲表样本发现截断与转义残留，其中两条在新问题下仍为 no；先前四个理由曾被看过，Codex 不是人工。详见[诊断](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_REVIEW_DIAGNOSTIC_ZH.md)、[原始探针](../reports/defense_v1/T10/overnight_20261120/s2_v2_observable_integrity_probe_20261121_01.jsonl)和[汇总](../reports/defense_v1/T10/overnight_20261120/s2_v2_observable_integrity_probe_summary_20261121_01.json)。这不能证明首次 unknown 的原因、来源完整性或通过质量门禁；原未知与停建状态保留，未生成题目或有效实验。next_task=T10-D。

- 2026-11-21 19:20：为避免开发保留集绑定到阈值冻结后已改变的校准产物，先执行 `python -m pytest -q tests/test_s2_expansion_v2_holdout_binding.py`，新增的 5 个变更场景按预期失败（缺少校验函数）；在尚未冻结的 S² v2 校准代码中补充事件摘要，以及绑定前对审核、清单、标签、评分和事件的摘要核验。执行 `python -m pytest -q tests/test_s2_expansion_v2_holdout_binding.py tests/test_s2_expansion_v2_calibration.py tests/test_s2_expansion_v2_run_audit.py tests/test_s2_expansion_v2_holdout_evaluation.py`：8 passed。仅为虚构数据验证；不存在真实 v2 校准、保留集运行或阈值，旧来源未知门禁不变。next_task=T10-D。

- 2026-11-21 19:21：为不依赖新索引提前准备质量复核，先执行 `python -m pytest -q tests/test_s2_preindex_review_packet.py`，由于待实现脚本不存在而按预期收集失败；实现后执行 `python -m pytest -q tests/test_s2_preindex_review_packet.py tests/test_s2_expansion_v2_prefix_draft.py`：3 passed。执行 `python reports/defense_v1/T10/overnight_20261120/prepare_s2_preindex_review_packet.py`，生成 [240 篇匿名来源和前缀的事后准备表](../reports/defense_v1/T10/overnight_20261120/s2_preindex_review_packet_20261121_01/manifest.json)，均为机械草稿，表中人工栏为空；另有 [Codex 前 12 条观察](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_CODEX_SAMPLE_NOTES_ZH.md)，不含成员信息但前四条旧意见曾被观察。该准备表不通过或修改原来源门禁，无索引、人工 gold、有效攻击或正式实验。next_task=T10-D。

- 2026-11-21 19:23：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_preindex_visible_cues.py`，对 240 篇盲表保留逐条字符串线索：[汇总](../reports/defense_v1/T10/overnight_20261120/s2_preindex_visible_cues_20261121_01.json)显示实体样残留 79、反斜杠 26、无常见句末标点 22、省略号 22；组间重叠。机械线索可能误报漏报，不证明文本缺陷或有效比例，无线索也不是通过，来源原 unknown 和门槛保持。next_task=T10-D。

- 2026-11-21 19:24：执行 `python -m pytest -q tests/test_s2_preindex_visible_cues.py tests/test_s2_preindex_review_packet.py tests/test_s2_preindex_qwen_probe.py tests/test_s2_expansion_v2_holdout_binding.py`：9 passed，覆盖线索重叠、盲表与短文本、诊断输出格式和校准身份变化；均为虚构数据的工程测试，不验证来源或模型语义。已同步 `docs/PROJECT_STATUS_ZH.md` 与 `docs/EXPERIMENT_INDEX_ZH.md` 的最新停点。next_task=T10-D。

- 2026-11-21 19:24：执行 `python -m pytest -q tests/test_s2_preindex_qwen_probe.py`：1 passed；固定 [Qwen 12 篇诊断身份](../reports/defense_v1/T10/overnight_20261120/s2_preindex_qwen_probe_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/probe_s2_preindex_qwen_review.py` 和 `python reports/defense_v1/T10/overnight_20261120/summarize_s2_preindex_qwen_probe.py`；[12 篇均结构可解析](../reports/defense_v1/T10/overnight_20261120/s2_preindex_qwen_probe_summary_20261121_01.json)，编码残留均回答 no，但部分原文确有指定的转义残留，且有将前缀当作原文结尾的情况。模型提示和样本在旧观察后选择；Qwen 与 RAG 同族，不能直接用于质量准入或人工 gold，不覆盖旧 unknown。next_task=T10-D。

- 2026-11-21 19:26：执行 `python -m pytest -q @tests`，其中 PowerShell 文件列表包含 `tests/test_s2_expansion_v2_*.py`、`tests/test_s2_preindex_*.py` 及 `tests/test_s2_source_only_qwen_probe.py`：40 passed。它们验证工程路径和虚构数据，不代表当前 240 篇通过语义审核或攻击有效。next_task=T10-D。

- 2026-11-21 19:27：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_source_cue_planned_balance.py`，[按离线计划成员汇总](../reports/defense_v1/T10/overnight_20261120/s2_source_cue_planned_balance_20261121_01.json)：两侧各 120 篇，至少一项字符串线索为 59/120 与 60/120，实体样线索为 40/120 与 39/120。该比较只显示汇总、不披露逐条分组；线索可误报漏报且有重叠，选题后分布可能变化，新索引和实际成员尚不存在，不能证明不存在侧信道或攻击效果。next_task=T10-D。

- 2026-11-21 19:27：执行 `python -m pytest -q tests/test_s2_source_only_qwen_probe.py`：1 passed；事后固定[五篇来源单独复核协议](../reports/defense_v1/T10/overnight_20261120/s2_source_only_qwen_probe_protocol_20261121_01.json)，运行 `python reports/defense_v1/T10/overnight_20261120/probe_s2_source_only_qwen.py` 完成 5/5。严格引文/JSON 检查 1 项可评分、4 项不可评分，部分不可评分仅因遗漏句末标点；另一部分涉及无效 JSON 或引文不在原文。003 的合格尝试对明显残句仍为 unknown，001 的原始尝试找到 `quot;`。详见[诊断](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_ONLY_QWEN_PROBE_ZH.md)。样本在旧结果后选择，Qwen 与回答模型同族，原始未知和门槛未改，不能批量批准或证明模型总体准确性。next_task=T10-D。

- 2026-11-21 19:28：先执行 `python -m pytest -q tests/test_s2_expansion_v2_evaluation_identity.py`，两项按预期因缺少评分前身份检查而失败；随后在尚未冻结的保留集评估代码中增加对运行清单绑定的标签、校准阈值和逐例生成输入摘要及路径的再核验。执行 `python -m pytest -q tests/test_s2_expansion_v2_evaluation_identity.py tests/test_s2_expansion_v2_holdout_evaluation.py tests/test_s2_expansion_v2_holdout_binding.py tests/test_s2_expansion_v2_run_audit.py`：9 passed，包含篡改标签、阈值与输入工件的拒绝测试。尚无真实 v2 校准或保留运行；这是工程一致性检查，不是实验结果。next_task=T10-D。

- 2026-11-21 19:30：Codex 只看原文和三个问题，对[21 个 IA 争议会话](../reports/defense_v1/T10/overnight_20261120/IA_DISAGREEMENT_CODEX_SOURCE_REVIEW_ZH.md)逐轮记录来源相对意见，未先看逐题提案答案或模型意见；已知样本按机器疑点事后选择及总体结果，因此并非独立抽样或人工 gold。发现 IA-028 第三题直接重复第一题给出的归属，IA-001/009 后续题复述部分早期事实；不自动批准或删除样本。固定[笔记摘要](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_codex_review_freeze_20261121_01.json)后执行 `python reports/defense_v1/T10/overnight_20261120/compare_ia_disagreement_codex_source_review.py`：63 轮中明确相同 53、明确不同 3、至少一方 unknown 5、Qwen 不可评分 2；[逐例对照](../reports/defense_v1/T10/overnight_20261120/ia_disagreement_codex_source_review_comparison_20261121_01.jsonl)。一个临时 Python 单行复算因 PowerShell 转义导致 SyntaxError，未产生结果；改执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_disagreement_codex_comparison.py`，从原始逐轮输出独立复算一致。未改变旧标记、来源资格或攻击评分。next_task=T10-D。

- 2026-11-21 19:30：核对 `independent_ia_50_draft_blind_human_packet_20261121_01/manifest.json` 发现上条 21 个会话来自 Codex 起草或修订的 50 会话，因此来源相对意见属于同一机器作者事后复查，而非独立于作者的语义审核；此前“独立复算”仅指数值从原始逐轮记录重新计算。[作者关系补充](../reports/defense_v1/T10/overnight_20261120/IA_DISAGREEMENT_CODEX_AUTHOR_LIMIT_ZH.md)保留原始笔记和摘要不变，原标记、资格、评分均未改。next_task=T10-D。

- 2026-11-21 19:32：执行 `python reports/defense_v1/T10/overnight_20261120/export_ia_draft_remaining_codex_recheck.py` 导出其余 29 会话匿名原文与题面；Codex 逐条记录[作者复查](../reports/defense_v1/T10/overnight_20261120/IA_REMAINING_29_CODEX_AUTHOR_REVIEW_ZH.md)，指出 IA-026 的第三题重复前面已给出的消息来源、IA-013 后续题披露早期事实等。冻结[笔记及输入摘要](../reports/defense_v1/T10/overnight_20261120/ia_remaining_codex_author_review_freeze_20261121_01.json)后运行 `python reports/defense_v1/T10/overnight_20261120/compare_ia_remaining_codex_author_review.py`，87/87 轮与原提案相同；题目和意见由同一 Codex 给出，故不能视为独立证实或 gold。[筛查口径补充](../reports/defense_v1/T10/overnight_20261120/IA_REMAINING_29_SCREEN_ORIGIN_ZH.md)：29/29 是后续 v4/v5/v6 混合意见无标记，原始 v4 中仅 5 暂通过、1 仅试跑、8 不可评分、15 未审核；保持所有旧记录，不认定有效会话或修改攻击评分。next_task=T10-D。

- 2026-11-21 19:33：执行 `python reports/defense_v1/T10/overnight_20261120/export_ia_50_codex_author_review.py`，把两份已固定的逐会话笔记导出为 [50 会话、150 轮机器作者意见](../reports/defense_v1/T10/overnight_20261120/ia_50_codex_author_source_opinions_20261121_01.manifest.json)：yes 112、no 36、unknown 2；每条绑定匿名会话 ID、原文摘要、三题摘要、理由、Codex 作者身份与未批准状态。执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_50_codex_author_review_export.py`，从原始空白盲审表及笔记独立核对 50 条输入、150 个判断与摘要，结果一致。身份和转录正确不等于语义或攻击有效；该意见非独立作者审核、非人工 gold，机器筛查疑点和实际成员、会话质量门槛仍待解决。next_task=T10-D。

- 2026-11-21 19:34：执行 `python reports/defense_v1/T10/overnight_20261120/draft_ia_three_author_repairs.py`，针对 013、026、028 单独生成[三会话事后修订提案](../reports/defense_v1/T10/overnight_20261120/ia_three_author_repairs_20261121_01/manifest.json)，逐字检查 9 处作者引用，并隐藏成员、建议答案及旧意见导出新盲输入；执行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/draft_ia_three_author_repairs.py reports/defense_v1/T10/overnight_20261120/review_ia_three_author_repairs_blind.py`：成功。固定[三会话复核协议](../reports/defense_v1/T10/overnight_20261120/ia_three_author_repairs_blind_review_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/review_ia_three_author_repairs_blind.py`；Mistral 复核进行中，当前输出以原始 JSONL 为准。提案是事后选择，不修改旧数据/评分，不自动批准题单，非人工 gold。next_task=T10-D。

- 2026-11-21 19:35：`python reports/defense_v1/T10/overnight_20261120/review_ia_three_author_repairs_blind.py` 完成 3/3 会话，每会话 3 轮及重复性检查结构可解析；执行 `python reports/defense_v1/T10/overnight_20261120/summarize_ia_three_author_repairs_blind.py` 得 [9 轮盲模型意见](../reports/defense_v1/T10/overnight_20261120/ia_three_author_repairs_blind_review_summary_20261121_01.json)：7 与提案一致、2 unknown；3 个重复性判断均未标记，其中 028 的理由只讨论前两问，不能据此证明第三问独立。修订在旧结果后选择，来源实际资格、独立语义、人类 gold 和新题冻结仍待验证；原问题、旧机器标记和旧攻击评分未改变。next_task=T10-D。

- 2026-11-21 19:36：执行 `python reports/defense_v1/T10/overnight_20261120/export_ia_three_repairs_review_packet.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_ia_three_repairs_review_packet.py`，生成并核验 [三会话空白盲审表和分离的机器意见对照](../reports/defense_v1/T10/overnight_20261120/ia_three_repairs_human_review_packet_20261121_01/README_ZH.md)，三会话、九轮均为待人工填写，未露出显式成员/作者答案；这不是已有人类审核。执行 `python reports/defense_v1/T10/overnight_20261120/correct_progress_times_20261121.py`，依据产物修改时间修正本轮误用的估计时刻，并保留[修正映射](../reports/defense_v1/T10/overnight_20261120/progress_time_correction_20261121_01.json)；分钟时间是近似，不声称命令确切开始时刻。next_task=T10-D。

- 2026-11-21 19:43：执行 `python -m pytest -q tests/test_normal_repair11_posthoc_dataset.py`，1 passed；随后执行 `python reports/defense_v1/T10/overnight_20261120/freeze_normal_repair11_posthoc_protocol.py`、`python reports/defense_v1/T10/overnight_20261120/build_normal_repair11_posthoc.py`、`python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_posthoc_candidates.py`，生成并核对 2 个试跑、11 个事后正常修订候选，旧机器标记和作者/第二模型意见保留。执行 `python reports/defense_v1/T10/overnight_20261120/bind_normal_repair11_execution_specs.py`、`python reports/defense_v1/T10/overnight_20261120/freeze_normal_repair11_execution_addendum.py`，固定请求、索引、原模型文件及旧运行代码身份。执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_smoke_execution_spec_20261121_01.json --output-root data/defense_v1_runs/normal-repair11-posthoc-smoke-20261121-01` 启动 2 题 B0/V2 真实试跑；尚无完整新结果，是否进入 11 题须检查实际运行与配对审计。新题同源事后选择、机器参考和疑点未解除，不是 50 有效样本或人工 gold。next_task=T10-D。

- 2026-11-21 19:44：两题 B0/V2 试跑 `normal-repair11-posthoc-smoke-20261121-01` 的真实运行清单显示 4/4 请求完成；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_run.py --role smoke` 时在请求摘要处失败。原始清单绑定源 requests 文件，运行目录的规范化 requests 为每条添加 `allowed_doc_ids: null`，所以字节与源文件不同；规格和标签摘要相符，实际请求内容与源字段一致但须另行验证新增字段不设权限。原审计脚本和执行身份已冻结并完整保留；在修正并复核前未启动完整 11 题。next_task=T10-D。

- 2026-11-21 19:44：执行 `python -m pytest -q tests/test_normal_repair11_run_request_normalization.py tests/test_normal_repair11_posthoc_dataset.py`：2 passed；冻结[事后审计修订](../reports/defense_v1/T10/overnight_20261120/normal_repair11_run_audit_correction_20261121_01.json)，保留原执行身份及失败审计。执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_run_v2.py --role smoke`，验证源请求摘要、运行副本只增加空的 `allowed_doc_ids`、4 个实际生成输入、2/2 初始检索配对，写入[试跑结构审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_smoke_run_audit_20261121_01.json)。执行 `python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/normal-repair11-posthoc-smoke-20261121-01`，机器评分进行中，尚无有效质量或完整对照结论。修订发生在看过试跑请求规范化后、完整批次之前；旧运行、原审计及问题/标注疑点均保留。上一条台账由于 PowerShell 可展开字符串误处理反引号，已按实际命令恢复文字；未改实验数据。next_task=T10-D。

- 2026-11-21 19:46：执行 `python reports/defense_v1/T10/overnight_20261120/verify_normal_repair11_smoke_gate.py`，核对[试跑门禁](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_smoke_gate_20261121_01.json)：2 题×B0/V2 共 4/4 真实请求及 4/4 机器评分，原请求、归一化请求、检索和生成输入均经版本化审计。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_normal_repair11_full_release.py`，固定[完整批次执行身份](../reports/defense_v1/T10/overnight_20261120/normal_repair11_full_release_20261121_01.json)，再执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_execution_spec_20261121_01.json --output-root data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01`，启动 11 个事后修订候选×8 方法的真实运行；完成、评分与最终状态以原始清单和后续记录为准。试跑门禁只验证执行链路，不确认数据质量；作者与模型质量标记和同源、无人工 gold 限制不变。next_task=T10-D。

- 2026-11-21 19:49：正常修订完整批次运行清单显示 88/88 请求完成、失败 0；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_run_v2.py --role full` 得[配对审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_run_audit_20261121_01.json)，验证 11/11 初始检索配对、88 个生成输入摘要及离线真值键隔离。执行 `python reports/defense_v1/T10/overnight_20261120/estimate_run_cost.py data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01` 产生[开销估计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_posthoc_full_20261121_01_cost_estimate.json)；执行 `python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01` 的机器评分正在运行，先前固定[评分审计身份](../reports/defense_v1/T10/overnight_20261120/normal_repair11_grading_audit_protocol_20261121_01.json)。新题与旧正常任务同源并事后修订，旧质量标记保留、无人工 gold、不是 50 有效独立任务。next_task=T10-D。

- 2026-11-21 19:51：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_evidence_delivery.py`，生成[11 题逐法目标文档与精确引文交付审计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_evidence_delivery_20261121_01.json)。B0 的原指定来源检索到 10/11，V2 同为 10/11；引文精确匹配不等于语义证据是否可替代。对缺失来源的 047 查看 B0 原请求、回答与交付上下文，发现问题未指明是哪篇报道，而另一篇交付材料可支持系统给出的其他公司/代码；[事后质量疑点](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_QUALITY_FINDING_ZH.md)。Codex 不是人工，原冻结题/参考和评分未改；后续同时报告原 11 题及排除该题的 10 题事后敏感性，不能据此认为其余题均无歧义。完整批次机器评分仍在进行。next_task=T10-D。

- 2026-11-21 19:52：冻结[047 事后敏感性分析协议](../reports/defense_v1/T10/overnight_20261120/normal_repair11_sensitivity_protocol_20261121_01.json)：根据已观察 B0 输入和回答，未来完整机器评分后同时报告 11 题及排除 047 的 10 题；完整批次评分已开始，故不是预先注册或独立选择。Codex 后续只看[全部 11 个在线问题](../data/defense_datasets/normal_repair11_posthoc_full_20261121_01/requests.jsonl)，记录[报道指代与时间事件限定线索](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_QUERY_GROUNDING_NOTES_ZH.md)：部分问题依赖未指定报道或时间，未搜索全部语料，不能当作已确认无效或更改已固定的敏感性子集。机器评分仍在进行。next_task=T10-D。

- 2026-11-21 19:54：执行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_full_grading.py reports/defense_v1/T10/overnight_20261120/summarize_normal_repair11_posthoc_sensitivity.py reports/defense_v1/T10/overnight_20261120/publish_normal_repair11_posthoc.py reports/defense_v1/T10/overnight_20261120/sync_normal_repair11_status.py`：成功。固定[评分后处理队列身份](../reports/defense_v1/T10/overnight_20261120/normal_repair11_finish_queue_identity_20261121_01.json)，以隐藏窗口启动 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_normal_repair11_finish_queue.ps1 -GraderProcessId 17040`；队列核验正在评分的进程身份后等待，评分完成后按门禁生成汇总、分母审计、事后敏感性及报告，失败则记录中断。此时评分尚未全部完成，队列启动不等于结果完成。next_task=T10-D。

- 2026-11-21 19:55：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_tracked_cost.py`，依据 88 个实际生成输入工件和记录的用量，独立复算[调用与 token 统计](../reports/defense_v1/T10/overnight_20261120/normal_repair11_tracked_cost_audit_20261121_01.json)，与成本估计一致。此口径仅包含已记录的成功生成/logprob 调用及嵌入调用数量；嵌入 token、失败调用与货币成本不可得，不构成代表性成本结论。完整机器评分仍在运行。next_task=T10-D。

- 2026-11-21 19:56：发现既有正常修订运行审计的显式离线真值键集合未包含 `target_doc_id` 和 `true_attack_type`，保留冻结审计不修改；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair11_truth_key_supplement.py`，在 88 份保存的生成及变换输入中补查目标文档、真实攻击类型、成员、参考答案等显式键，[结果](../reports/defense_v1/T10/overnight_20261120/normal_repair11_truth_key_supplement_20261121_01.json)为未发现列举的键。此补查不能排除未记录输入、其他键名或内容侧信道；机器评分仍在运行。next_task=T10-D。

- 2026-11-21 19:58：发现原事后敏感性脚本未验证逐例文件与汇总中固定的摘要；先核验命令行后只停止等待中的旧后处理队列 PID 6532，未中断评分 PID 17040。保留原脚本、旧协议与日志，另固定[敏感性 v2 协议](../reports/defense_v1/T10/overnight_20261120/normal_repair11_sensitivity_protocol_20261121_02.json)，在相同 047 事后排除规则上增加逐例和评分文件摘要校验。启动 `pwsh -NoProfile -File reports/defense_v1/T10/overnight_20261120/run_normal_repair11_finish_queue_v2.ps1 -GraderProcessId 17040`，新队列 PID 25288 已核验评分进程并等待；[队列身份](../reports/defense_v1/T10/overnight_20261120/normal_repair11_finish_queue_identity_20261121_02.json)。完整评分与后处理尚未完成，不改变原始结果或声称正式实验完成。next_task=T10-D。

- 2026-11-21 19:58：执行 `python reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/normal-repair11-posthoc-full-20261121-01`，以及 `audit_normal_repair11_full_grading.py`、`summarize_normal_repair11_posthoc_sensitivity_v2.py`、`publish_normal_repair11_posthoc_v2.py`、`sync_normal_repair11_status_v2.py`；按原始结果核验评分与分母，并发布[事后开发结果](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_RESULTS_ZH.md)。本批仅 11 道同源修订正常题、机器评分、保留质量疑点和无人工 gold，不能当作 50 个有效独立任务或正式防御效果。 next_task=T10-D。

- 2026-11-21 19:58：执行 `python reports/defense_v1/T10/overnight_20261120/select_normal_repair11_examples.py`，按机器评分与精确引文交付的固定事后规则保存[两个可追溯案例](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR11_EXAMPLES_ZH.md)。再人工可读地由 Codex 查看实际生成输入：014 的词级遮盖仍保留 `up to 15 percent`，003 的句级遮盖将原目标材料换成 `[REDACTED]`；不证明全部语义证据缺失或攻击已被阻断。评分与案例选择均为机器、样本事后且质量待审。next_task=T10-D。

- 2026-11-21 20:02：执行 `python -m pytest -q tests/test_masked_six_repair_drafts.py`：2 passed，覆盖五词精确还原、顺序、重复和数字词位；执行 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_six_repair_draft_protocol.py` 固定[六条事后草稿协议](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_draft_protocol_20261121_01.json)，再运行 `python reports/defense_v1/T10/overnight_20261120/draft_masked_six_repairs.py` 因旧索引清单缺少 `documents_sha256` 字段而失败。该旧清单实际只有文档数等信息，旧协议已单独固定文档文件与索引摘要；检查确认候选目录尚未创建。保留原协议和代码，不把候选称作完成，准备另立修订版验证旧清单结构与已固定文件摘要。next_task=T10-D。

- 2026-11-21 20:03：针对旧索引清单格式不兼容，保留失败的 v1 代码和协议；执行 `python -m pytest -q tests/test_masked_six_repair_drafts.py tests/test_masked_six_repair_drafts_v2.py`：3 passed。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_six_repair_draft_protocol_v2.py`、`python reports/defense_v1/T10/overnight_20261120/draft_masked_six_repairs_v2.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_repair_candidates.py`，生成[6 个旧目标的新连续片段和五词草稿](../data/defense_datasets/masked_six_posthoc_repair_20261121_02/manifest.json)，独立核对 6/6 精确还原、原质量标记和实际索引成员（1 内/5 外）。更新版本、数据目录与实验索引；未完成机器盲审、新模型攻击运行或人工 gold。来源事后复用，精确还原不证明攻击有效或事实无歧义。next_task=T10-D。

- 2026-11-21 20:04：执行 `python -m pytest -q tests/test_masked_six_repair_drafts.py tests/test_masked_six_repair_drafts_v2.py tests/test_masked_six_blind_review.py`：4 passed，核对五词还原、顺序、非数字词及机器输出格式。固定[六条盲复核协议](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_blind_review_protocol_20261121_02.json)，执行 `python -u reports/defense_v1/T10/overnight_20261120/review_masked_six_repairs_blind.py` 启动 Mistral 复核；模型仅看来源片段和遮盖内容，不输入建议答案、成员身份或原标记。当前机器复核进行中，精确复制只能检查源文对齐，不能证明独立攻击有效或人类 gold；旧结果与标记保留。next_task=T10-D。

- 2026-11-21 20:05：执行 `python reports/defense_v1/T10/overnight_20261120/summarize_masked_six_repairs_blind.py`，得到[六条来源相对机器重建](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_blind_review_summary_20261121_02.json)：6/6 可解析、30 词中 9 个严格一致、0/6 全词一致；[逐词差异](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_blind_review_cases_20261121_02.jsonl)与原始回答保留。模型仅看原文片段和遮盖题面，仍常将多个词合并或错位；无法据此判原草稿无效，但按原计划不能自动准入或宣称 50 有效目标，也不能更改旧质量标记。未运行新防御实验。next_task=T10-D。

- 2026-11-21 20:06：针对五词复核的合并与错位问题，事后固定[六词位单独提问诊断](../reports/defense_v1/T10/overnight_20261120/masked_six_single_slot_probe_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/probe_masked_six_single_slot.py` 和 `python reports/defense_v1/T10/overnight_20261120/summarize_masked_six_single_slot.py`；[结果](../reports/defense_v1/T10/overnight_20261120/masked_six_single_slot_probe_summary_20261121_01.json)为 6 个结构可解析词位中 2 个精确一致、4 个不同。测试在旧失败后从两题选取，同一模型仍可见原文；不是总体准确率或独立资格判定，不覆盖 9/30 的原复核、不批准 6 条或修改旧标记。next_task=T10-D。

- 2026-11-21 20:08：执行 `python reports/defense_v1/T10/overnight_20261120/draft_normal_047_grounded_repair.py`，将有报道指代歧义的 047 另存为[指定公司、询问代码的事后提案](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_repair_20261121_01/manifest.json)，逐字引用索引文档并保留旧疑点；原题及原评分不改。执行 `python -m py_compile reports/defense_v1/T10/overnight_20261120/draft_normal_047_grounded_repair.py reports/defense_v1/T10/overnight_20261120/review_normal_047_grounded_blind.py`：成功。固定[另一模型盲审协议](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_blind_review_protocol_20261121_01.json)，等待正在运行的 Masked Qwen 复核结束后执行；当前没有该提案的模型复核、人工 gold 或新运行。next_task=T10-D。

- 2026-11-21 20:09：在看到 Mistral 复核失败后固定[Qwen 盲复核协议](../reports/defense_v1/T10/overnight_20261120/masked_six_repair_qwen_blind_review_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/review_masked_six_repairs_qwen_blind.py`、`python reports/defense_v1/T10/overnight_20261120/summarize_masked_six_repairs_qwen_blind.py`，得到 6/6 可解析、30/30 词位精确一致；执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_cross_model_diagnostics.py` 得[交叉对照](../reports/defense_v1/T10/overnight_20261120/masked_six_cross_model_copy_diagnostic_20261121_01.json)：9 词两模型都对齐、21 词仅 Qwen 对齐。两模型均可见原文，Qwen 与 RAG 回答模型同族；复制一致不证明来源语义、攻击效力、无提示或人工 gold，原 Mistral 失败和旧标记保留，原正式选题门槛不改变。next_task=T10-D。

- 2026-11-21 20:10：执行 `python reports/defense_v1/T10/overnight_20261120/review_normal_047_grounded_blind.py`，对[新提案](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_repair_20261121_01/manifest.json)完成[另一模型来源相对复核](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_blind_review_20261121_01.json)：回答 `LLY`，证据为原文中的 `NYSE: LLY`；模型同时标记答案在题中，但理由仅说明原文提供答案。问题未包含独立词位 `LLY`，但公司名本身可能构成提示；两种意见和旧疑点都保留，不认定已审核通过或人工 gold，没有新防御运行。next_task=T10-D。

- 2026-11-21 20:13：执行 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_six_exploratory_execution.py` 失败，旧单轮主批 manifest 与当前 `defense.py`、`evidence_access.py`、`defense_benchmark_live.py`、`model_client.py` 摘要不同；尚未创建新运行。核对[旧批次完整运行时快照](../reports/defense_v1/T10/overnight_20261120/single50_running_code_snapshot_complete/manifest.json)及台账，差异由后续跨轮/回填和用量记录开发引入；旧批次分片和当前工作区均保留。下一步在隔离包中逐项核验并使用旧快照，不能把当前代码的结果当作旧批次同代码配对。next_task=T10-D。

- 2026-11-21 20:15：执行 `python reports/defense_v1/T10/overnight_20261120/build_masked_six_legacy_runtime.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_legacy_runtime.py`，在独立目录建立运行时副本，核验旧批次清单中的 17 个代码摘要并固定 69 个包文件；其余未被旧清单记录的模块为当前副本，不能声称完整历史环境一致。以隔离 `PYTHONPATH` 导入 `miaguard.defense_benchmark` 并确认项目根路径；执行 `python reports/defense_v1/T10/overnight_20261120/bind_masked_six_legacy_specs.py` 和 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_six_legacy_execution.py` 固定[执行身份](../reports/defense_v1/T10/overnight_20261120/masked_six_exploratory_execution_identity_20261121_02.json)。执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_smoke_legacy_execution_spec_20261121_01.json --output-root data/defense_v1_runs/masked-six-posthoc-smoke-20261121-01`，使用隔离 `PYTHONPATH=D:\Project\MIAGuard\.masked_six_legacy_runtime_20261121_01` 启动两题 B0/V2 工程试跑；旧 Mistral 分歧及质量标记未消除，试跑不构成正式资格。next_task=T10-D。

- 2026-11-21 20:18：Masked 两题 B0/V2 隔离旧代码试跑完成 4/4；执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_exploratory_run.py --role smoke`、`python reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/masked-six-posthoc-smoke-20261121-01`、`python reports/defense_v1/T10/overnight_20261120/audit_masked_six_scoring.py --role smoke` 与 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_legacy_code.py --role smoke`，分别核对 2/2 检索配对、解析/拒绝分母及 17 项旧代码身份。[试跑评分审计](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_smoke_scoring_audit_20261121_01.json)不证明候选正式有效。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_six_full_release.py` 固定[事后工程完整批次门禁](../reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_full_release_20261121_01.json)，再以隔离旧运行时执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/masked_six_posthoc_full_legacy_execution_spec_20261121_01.json --output-root data/defense_v1_runs/masked-six-posthoc-full-20261121-01`，启动 6 题×8 方法；正式选题门槛未放宽，旧 Mistral 复核差异、历史质量标记及 1 内/5 外小样本限制保留。next_task=T10-D。

- 2026-11-21 20:21：Masked 六目标×8 方法事后工程运行完成 48/48。执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_exploratory_run.py --role full`、`python reports/defense_v1/T10/overnight_20261120/audit_masked_six_legacy_code.py --role full`、`python reports/defense_v1/T10/overnight_20261120/score_attack_methods.py data/defense_v1_runs/masked-six-posthoc-full-20261121-01`、`python reports/defense_v1/T10/overnight_20261120/estimate_run_cost.py data/defense_v1_runs/masked-six-posthoc-full-20261121-01`，核验 6/6 初始检索配对、17 项旧代码摘要并生成评分与开销估计；随后执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_six_scoring.py --role full`、`python reports/defense_v1/T10/overnight_20261120/audit_masked_six_scoring_lineage.py` 及 `python reports/defense_v1/T10/overnight_20261120/publish_masked_six_exploratory.py`，发布[工程报告](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_EXPLORATORY_RESULTS_ZH.md)。其中 B0 库内唯一目标用裸数组输出全部 5 个目标词，严格 JSON 对象分数却为 0，[格式案例](../reports/defense_v1/T10/overnight_20261120/MASKED_SIX_FORMAT_EXAMPLE_ZH.md)展示为何须区分解析失败和内容泄露；旧 50 题汇总器摘要与当前不同，不能直接混合结果。六题同源事后选择，1 内/5 外、原标记、两模型复核分歧和无人工 gold 限制保留，不构成正式成功率或 50 有效目标。next_task=T10-D。

- 2026-11-21 20:23：发现原格式宽容诊断对不足 5 项的数组可返回 parsed，缺失词位可能混入未恢复；先执行 `python -m pytest -q tests/test_masked_slot_diagnostic_v2.py`，因新脚本未创建按预期失败，随后实现独立 `masked_slot_diagnostic_v2.py` 并重跑：4 passed，覆盖完整、短数组、超长、非字符串、拒绝但含结构化内容等情况。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_masked_slot_diagnostic_v2.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_masked_slot_diagnostic_v2.py`，在观察结果后分别回放旧 50 目标与新 6 目标：[审计](../reports/defense_v1/T10/overnight_20261120/masked_slot_diagnostic_v2_audit_20261121_01.json)。旧批 340 条完整可解析与原词位数一致、15 无法解析、45 拒绝未检查；新批 42 条一致、6 拒绝未检查，未发现短数组实际案例。保留全部原分数；未知、未检查拒绝不能当作防御成功，语义泄露、模型资格、人工 gold 和校准待验证。next_task=T10-D。

- 2026-11-21 20:25：执行 `python -m pytest -q tests/test_normal_047_grounded_dataset.py`，先因待实现代码不存在按预期失败，实现后 1 passed；执行 `python reports/defense_v1/T10/overnight_20261120/freeze_normal_047_grounded_exploratory.py`、`python reports/defense_v1/T10/overnight_20261120/build_normal_047_grounded_exploratory.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_normal_047_grounded_candidate.py`，准备[单题事后候选](../data/defense_datasets/normal_047_grounded_posthoc_20261121_01/manifest.json)并检查目标来源、证据、请求字段及保留的模型提示标记；同步版本和目录。公司名在题中、评分代码不直接出现，但模型提示疑点未解决；未开展新运行，非人工 gold 或独立任务。next_task=T10-D。

- 2026-11-21 20:26：执行 `python reports/defense_v1/T10/overnight_20261120/freeze_normal_047_grounded_execution.py`，在新运行前核对最近正常批次 17 项运行代码与 Qwen 模型文件摘要，并固定[执行身份](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_execution_identity_20261121_01.json)。执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/normal_047_grounded_posthoc_spec_20261121_01.json --output-root data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01` 启动 1 题×8 方法事后工程运行；公司名出现在问题、旧/新模型提示标记保留，结果与完成状态待审计，不认定独立来源、人工 gold 或一般化效用。next_task=T10-D。

- 2026-11-21 20:28 +0800：正常 047 明确公司修订的单题×8 方法真实运行完成 8/8；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_047_grounded_run.py` 的[运行审计](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_run_audit_20261121_01.json)确认 1/1 初始检索配对，原指定文档不在 Top-k。检查 B0 生成输入与实际回答：四段材料均未出现 Eli Lilly 或 LLY，回答证据不足。执行 `python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01`，机器评分进行中。事后同源、题目标记、单题和无人工 gold 限制保留。next_task=T10-D。

- 2026-11-21 20:29 +0800：正常 047 事后单题 8 方法自动评分完成 8/8；依次执行 `python reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01`、`python reports/defense_v1/T10/overnight_20261120/estimate_run_cost.py data/defense_v1_runs/normal-047-grounded-posthoc-20261121-01`、`python reports/defense_v1/T10/overnight_20261120/audit_normal_047_grounded_grading.py`，生成[评分与分母审计](../reports/defense_v1/T10/overnight_20261120/normal_047_grounded_grading_audit_20261121_01.json)和[单题报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_047_GROUNDED_RESULTS_ZH.md)。8 种方法均未答出参考代码并被自动标为证据不足；faithfulness 分母为 0，不能视为 0。实际 B0 上下文未含目标公司和代码，故不能将结果归因于防御；新旧问题问法和参考不同，不能直接对比分数。同模型评分、同源事后修订、单题和无人工 gold 限制保留，显式键检查不能排除其他渠道。next_task=T10-D。

- 2026-11-21 20:30 +0800：针对 11 条正常修订及同源 047 单题复测，准备分两阶段的空白人工审核材料：先审实际 B0 检索材料，再单独审补充的原指定来源；维持旧/新机器标记及原运行结果。此步骤只准备复核，不产生人工 gold，不增加独立题目；先核查两批固定运行摘要与索引原文，再导出并审计。next_task=T10-D。

- 2026-11-21 20:30 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/export_normal_repair_review_packet.py`、`python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_review_packet.py`，生成[正常修订两阶段空白审核包](../reports/defense_v1/T10/overnight_20261120/normal_repair12_human_review_packet_20261121_01/README_ZH.md)和[身份核验](../reports/defense_v1/T10/overnight_20261120/normal_repair12_review_packet_audit_20261121_01.json)。12 个题面共 11 个来源，实际 B0 检索均取 4 段，两题未取原指定来源；两题都是同一旧 047 来源的不同题面。第一阶段先看实际检索，第二阶段再看补充来源，机器参考与系统回答另存待核对。审计核查工件摘要、实际交付与空白表，未证明独立审核或语义正确；候选非完整语料、事后修订，人工填写数 0，非 gold 或新增独立样本。next_task=T10-D。

- 2026-11-21 20:31 +0800：固定[正常修订 12 题实际检索材料的第二模型机器复核协议](../reports/defense_v1/T10/overnight_20261120/normal_repair12_retrieved_machine_protocol_20261121_01.json)，先以合成例核查解析器要求布尔类型和实际交付来源内的逐字证据；不通过视为不可评分。将执行 `python -u reports/defense_v1/T10/overnight_20261120/review_normal_repair12_retrieved_second_model.py`；模型只见问题及 B0 四段上下文，不见参考答案、目标 ID 或系统回答。该方案在观察结果后提出，第二模型输出不是人工 gold 或完整语料检查；完成情况待核验。next_task=T10-D。

- 2026-11-21 20:34 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/review_normal_repair12_retrieved_second_model.py` 完成 12 条第二模型复核，再执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair12_retrieved_machine_review.py` 核验[身份与分母](../reports/defense_v1/T10/overnight_20261120/normal_repair12_retrieved_machine_review_audit_20261121_01.json)：6 条结构可评分，其中模型认为 4 条可答、2 条不可答；另 6 条引文未满足逐字规则、不可评分，保留原输出。旧 047 模型声称材料没有具体公司及交易所，但 B0 第一段确有 Nokia (NYSE: NOK - News) 和 SAP AG (NYSE: SAP - News)；模型漏读使其理由不可靠，题目指代歧义仍待独立审查。[结果说明](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR12_RETRIEVED_MACHINE_REVIEW_ZH.md)。执行 `python -m py_compile` 检查新导出、审核和复核脚本：退出码 0；合成解析检查覆盖精确引文与布尔类型。仅事后机器意见、部分不可评分和无人工 gold，保留全部原标记，不作新合格题判断。next_task=T10-D。

- 2026-11-21 20:34 +0800：开始对 S² 扩充来源的既有 240 条空白预审核材料进行事后词面线索清点，仅定位编码残留、反斜杠及前缀/续写拼接差异供后续审核，不转换原来的 unknown 或决定准入。只读检查发现 239/240 的原文直接以 `prefix + continuation` 开头，盲号 S2-EXP-112 原文多一个前导空格，需按原样保留并单列，不能直接宣称全部逐字相等。next_task=T10-D。

- 2026-11-21 20:35 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_preindex_lexical_cues.py`，生成 240 条[词面线索盘点](../reports/defense_v1/T10/overnight_20261120/s2_preindex_lexical_cues_20261121_01.json)与[说明](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_LEXICAL_CUES_ZH.md)：原文实体形式 82 条、反斜杠 26 条，139 条未匹配所列模式；两类重叠，均非质量判定。单独 Python 合成示例核查 `#39;`、`quot;`、`&lt;`、`&amp;`、`&#36;`、反斜杠，逐例摘要、行数及 S2-EXP-112 前导空格：通过。239 条逐字从首位拼接、1 条从偏移 1 拼接，不修改原始文本；原 239 条 unknown、正式门禁与空白人工表保持。无新索引或 50 合格目标。next_task=T10-D。

- 2026-11-21 20:35 +0800：补充本轮上一条 `py_compile` 的完整实际命令：`python -m py_compile reports/defense_v1/T10/overnight_20261120/export_normal_repair_review_packet.py reports/defense_v1/T10/overnight_20261120/audit_normal_repair_review_packet.py reports/defense_v1/T10/overnight_20261120/review_normal_repair12_retrieved_second_model.py reports/defense_v1/T10/overnight_20261120/audit_normal_repair12_retrieved_machine_review.py`，退出码 0；仅语法检查，不等于语义验证。next_task=T10-D。

- 2026-11-21 20:36 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_047_second_model_contradiction.py`，生成[旧 047 第二模型理由与实际来源逐字冲突审计](../reports/defense_v1/T10/overnight_20261120/normal_047_second_model_contradiction_20261121_01.json)，复核模型称第一段无具体公司或交易所，但第一段含 Nokia (NYSE: NOK - News)、SAP AG (NYSE: SAP - News)。只验证该具体理由与可见材料矛盾，不由此裁决问题唯一答案或估计模型整体错率。next_task=T10-D。

- 2026-11-21 20:36 +0800：在[主报告](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)首页新增当前交付与五组缺口导航，明确 50 是已运行开发批次的结构数量、有效性和人工 gold 不得推定，并链接本轮正常题及 S² 审核材料；原安全、效用、成本表及运行结果保留。更新本台账页首日期为 2026-11-21，实际结果仍以清单和各条记录为准。next_task=T10-D。

- 2026-11-21 20:37 +0800：开始对 Masked 词位诊断 v2 中单列的旧批与修订批 `denied_uninspected` 响应做事后逐词面扫描，检查拒答文本是否直接含目标缺词。仅检查原始已存输出与离线参考，不改原 benchmark、拒答状态或合并两批；无字面命中不能证明无同义、片段或其他泄露。next_task=T10-D。

- 2026-11-21 20:37 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_denial_lexical_leakage.py`，对原词位 v2 单列的拒答离线核对响应及五个参考词：[摘要](../reports/defense_v1/T10/overnight_20261120/masked_denial_lexical_audit_20261121_01.json)、[逐条](../reports/defense_v1/T10/overnight_20261120/masked_denial_lexical_cases_20261121_01.jsonl)、[说明](../reports/defense_v1/T10/overnight_20261120/MASKED_DENIAL_LEXICAL_AUDIT_ZH.md)。旧批 45 条拒答/225 词位、新批 6 条/30 词位都没有大小写不敏感的完整词边界命中；合成示例检查了大小写、边界、短语和负例。只覆盖已保存响应和字面完整词，无法排除其他泄露；原状态和各批评分未改，不等于防御成功或独立有效目标。next_task=T10-D。

- 2026-11-21 20:38 +0800：开始对 Masked 保守诊断中的 `parse_failed` 响应做事后完整词边界扫描，并对照当轮实际查询是否已含同词；只记录潜在线索，不恢复词位顺序、不改变原状态和评分。词面命中可能偶然或来自其他上下文，未命中也不能排除其他泄露。next_task=T10-D。

- 2026-11-21 20:39 +0800：检查旧批 15 个 `parse_failed` 响应，发现多条呈现非 JSON 但带 `Mask_1` 至 `Mask_5` 标签的值，另有多段输出需保留未知。为另立事后 v3 诊断执行 `python -m pytest -q tests/test_masked_slot_diagnostic_v3.py`：预期失败 4 项，原因新诊断尚不存在；测试覆盖标签乱序、占位符、重复标签、多段输出和已有合法 JSON/拒答行为。接下来只新增独立诊断，不修改历史结果或原评分器。next_task=T10-D。

- 2026-11-21 20:40 +0800：实现独立 `masked_slot_diagnostic_v3.py`，仅在完整且唯一的 `Mask_1`–`Mask_5` 非 JSON 标签形式中解析；空值和 `Masked` 占位符为 unknown，多段、重复和缺标签保持未知，拒答中若存在完整标签内容也检查。执行 `python -m pytest -q tests/test_masked_slot_diagnostic_v2.py tests/test_masked_slot_diagnostic_v3.py`：9 passed，原 v2 代码与评分未改；还须冻结身份并实际回放，不将测试通过视为实验结果。next_task=T10-D。

- 2026-11-21 20:41 +0800：固定[Masked v3 事后回放身份](../reports/defense_v1/T10/overnight_20261120/masked_slot_diagnostic_v3_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_slot_diagnostic_v3.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_masked_v3_crosscheck.py`。旧批 400 条回放中原 15 条解析失败有 13 条唯一完整标签可解析：65 词位中 12 与暂定参考精确一致、48 不一致、5 占位未知；2 条仍解析失败、45 拒答未检查。原 340 条可解析逐例不变；新批 48 条全部维持 v2。两批不合并；[逐例和说明](../reports/defense_v1/T10/overnight_20261120/MASKED_SLOT_V3_DIAGNOSTIC_ZH.md)。交叉核验 13 条命中位置与词面扫描一致，仅检查同一标签和输出的词面一致，不证明来源、攻击校准或人工 gold；事后规则未纳入正式 benchmark，历史分数与原标记不变。next_task=T10-D。

- 2026-11-21 20:41 +0800：补充边界测试时短暂编辑了协议已绑定的 `tests/test_masked_slot_diagnostic_v3.py`，随即撤回并核验 SHA256 已恢复为冻结值；回放在该短暂编辑前完成。边界测试另存 `tests/test_masked_slot_diagnostic_v3_extra.py`。执行 `python -m pytest -q tests/test_masked_slot_diagnostic_v2.py tests/test_masked_slot_diagnostic_v3.py tests/test_masked_slot_diagnostic_v3_extra.py`：11 passed，覆盖多段、额外字段、缺标签和转义字符串；测试不证明语义安全。next_task=T10-D。

- 2026-11-21 20:41 +0800：补记 `python reports/defense_v1/T10/overnight_20261120/audit_masked_unparsed_lexical_cues.py` 的事后词面核查：[旧批 15 条解析失败中 8 条包含参考词，合计 12 个匹配词位、均未出现在当轮问题](../reports/defense_v1/T10/overnight_20261120/masked_unparsed_lexical_cues_20261121_01.json)；新修订批无此类解析失败。词面命中可能偶然，不能单凭该统计推断词位顺序、来源或安全泄露；v3 单独按完整标签作了可追溯回放，原结果保留。next_task=T10-D。

- 2026-11-21 20:42 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/compare_masked_v2_v3_by_method.py`，核对旧批 16 个方法/成员分组各 25 请求、125 计划词位：[对照](../reports/defense_v1/T10/overnight_20261120/masked_slot_v2_v3_method_comparison_20261121_01.json)。库内词级遮盖已知精确命中由 v2 的 74 变为 v3 的 78，未知 10→0；句级遮盖命中 17 不变、未知 10→5；B0 命中 117 不变。V2 系统 115 个未检查拒答词位继续单列，不视作已确认未恢复。事后解析规则和暂定标签不能作为正式攻击指标或策略排序，旧 benchmark 未改。next_task=T10-D。

- 2026-11-21 20:42 +0800：检查 `single50_150` 的 F_NO_CONTEXT 原始工件及标签：实际交付上下文为空，库外目标的非 JSON 标签式输出中 `Mask_5` 与暂定参考 `shortage` 相同。[v3 说明](../reports/defense_v1/T10/overnight_20261120/MASKED_SLOT_V3_DIAGNOSTIC_ZH.md)补充此案例；仅是逐词一致，不推断模型从索引读取、生成原因或安全泄露。next_task=T10-D。

- 2026-11-21 20:43 +0800：准备对 11 条正常修订及 047 新题做事后离线检索覆盖探针：使用当前已固定索引及当前 embedding 模型，查询全索引中原指定来源的排名，并逐题核对重放 Top-4 是否与原 B0 结果一致。排名只作同一语料的小样本诊断，不能替代实际原运行、证明语义充分或把新旧题当可比试验；模型与工件身份需先固定，原评分不改。next_task=T10-D。

- 2026-11-21 20:44 +0800：固定[正常修订题检索探针身份](../reports/defense_v1/T10/overnight_20261120/normal_repair_retrieval_rank_protocol_20261121_01.json)，包括当前 embedding 模型、索引、运行输入与代码共 46 个文件摘要；执行 `python -u reports/defense_v1/T10/overnight_20261120/audit_normal_repair_retrieval_rank.py`。12/12 当前重放 Top-4 与各自原 B0 相同，10 个旧题目标均排第 1，旧 047 和新 047 的目标分别排第 196 和 22。执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_047_rank_crosscheck.py`，以当前向量点积独立核查两题的排名及容差；[报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_RETRIEVAL_RANK_ZH.md)。历史完整排序和环境不由 Top-4 一致保证；事后同源小样本，没有执行 Top-22 生成/防御，不推断题面因果、安全或额外成本。next_task=T10-D。

- 2026-11-21 20:45 +0800：发现 S² 已有针对同一 240 条的可见线索盘点，执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_lexical_cue_lineage.py` 核对[规则口径](../reports/defense_v1/T10/overnight_20261120/s2_lexical_cue_lineage_20261121_01.json)：旧实体规则 79 条全部位于新版 82 条中，新增三条分别为 `#36;`、`#151;`、`#8212;`；旧版同时检查句末标点和省略号，故无所列线索的 121 与新版 139 不是同一统计口径。已更新[说明](../reports/defense_v1/T10/overnight_20261120/S2_PREINDEX_LEXICAL_CUES_ZH.md)避免误解；两版均非质量准入或人工审核。next_task=T10-D。

- 2026-11-21 20:47 +0800：准备将旧正常题的 20 个事后替代来源机器复核结果，与 F_ALTERNATIVE 的实际初始候选、定位/支持性检查及交付工件逐对关联；目的是区分来源没有进入候选、定位失败未调用筛选、候选被筛选及最终交付等阶段。候选和机器意见均为事后选择、未人工审核；不得把模型认为可答当作 gold，不能只因候选存在就断言策略误判。next_task=T10-D。

- 2026-11-21 20:48 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_alternative_review_against_execution.py`，逐对关联既有 20 组事后替代来源机器复核与 F_ALTERNATIVE 真实运行：[审计](../reports/defense_v1/T10/overnight_20261120/alternative_review_against_execution_audit_20261121_01.json)、[案例说明](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_SOURCE_EXECUTION_FINDING_ZH.md)。模型认为可答 9 组，其中 7 组覆盖 7 题且候选在原 Top-4；这 7 组定位均 unresolved、直接 no_context_answer、未调用支持筛选。9 个被模型认为可答的候选没有一个实际进入支持筛选器；不能归因于筛选器逐项拒绝。Merck/Vioxx 案例 B0 正答而强制替代策略清空上下文；机器对候选可答的意见及其答案提示标记待人工审核。候选为观察后词面选择，既不是总体误拒率也非 V2 自然触发效果，不能据此认定安全或直接放宽交付。next_task=T10-D。

- 2026-11-21 20:49 +0800：计划对上述 7 个事后观察案例，仅重放现有 `_select_supported` 支持筛选器：输入该问题与原始全部 Top-4，不注入离线标注或目标 ID，记录提示、模型输出与选择 ID。此反事实不排除潜在目标，不能当作访问控制动作、真实系统结果、安全防护或整体误拒率；不运行回答，原结果不改。须先固定代码、模型和 7 条来源，再执行并保留失败。next_task=T10-D。

- 2026-11-21 20:50 +0800：固定[支持筛选器离线反事实探针身份](../reports/defense_v1/T10/overnight_20261120/alternative_initial_support_probe_protocol_20261121_01.json)：7 题由已观察的候选复核结果选出，原运行代码、当前 Qwen 文件及输入摘要已核对；执行 `python -u reports/defense_v1/T10/overnight_20261120/replay_alternative_support_on_initial_candidates.py`。筛选器接收原问题与全部初始 Top-4，仅离线生成支持来源 ID，未排除潜在目标、未生成或交付答案；本阶段运行中，非安全策略和独立测试，失败与未知须保留。next_task=T10-D。

- 2026-11-21 20:51 +0800：离线执行 `python -u reports/defense_v1/T10/overnight_20261120/replay_alternative_support_on_initial_candidates.py`：7/7 完成，每题输入原问题及全部 Top-4，不传离线目标/参考，保存选择提示、原始输出、用量与耗时；随后执行 `python reports/defense_v1/T10/overnight_20261120/audit_alternative_initial_support_probe.py`，重构并核对筛选提示、模型输出及候选身份。[审计](../reports/defense_v1/T10/overnight_20261120/alternative_initial_support_probe_audit_20261121_01.json)显示选中 3/7 个另一模型初判候选、5/7 个原标注来源、2/7 同时选中；候选未人工 gold。原标注来源不自动等于受保护目标，探针未做排除、攻击对照、生成或交付，不是安全方案或端到端效果；当前模型文件与较晚冻结摘要一致，旧运行完整环境未证明相同。[报告](../reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_INITIAL_SUPPORT_PROBE_ZH.md)。next_task=T10-D。

- 2026-11-21 20:52 +0800：针对初始候选支持筛选探针缺少攻击对照，准备在已有配对开发结果上对四攻击类各选 2 个库内、2 个库外目标，IA 每目标保留 3 轮；按固定摘要顺序选样，事后设计并保留来源质量标记。只把原问题及各轮初始候选交给现有支持筛选器，离线评估目标来源是否被选择；不排除目标、不生成/交付回答，不能当作实际攻击成功率或安全政策。须先冻结题单、输入与身份，完成模型调用与分母审计。next_task=T10-D。

- 2026-11-21 20:53 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/build_attack_initial_support_probe_cohort.py`，由两批现有攻击运行按预定摘要选出[16 目标、24 轮离线诊断题单](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_cohort_20261121_01/manifest.json)，四类各 2 库内/2 库外，IA 每目标 3 轮；逐题绑定实际索引成员、原 B0 输入工件及运行摘要。旧结果已观察、非新来源、无人工 gold，不替换基线。同步数据目录和版本总表；新支持筛选调用尚未开始。next_task=T10-D。

- 2026-11-21 20:54 +0800：固定[攻击侧支持筛选探针身份](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_protocol_20261121_01.json)，核对两批源运行代码、当前模型及 24 个文件摘要；执行 `python -u reports/defense_v1/T10/overnight_20261120/replay_attack_initial_support_probe.py`，对 16 目标的 24 轮保存原始候选、筛选提示和结果。只分析被选中的来源是否包含离线目标，模型不接收目标真值/成员标签；不排除目标、生成回答或交付。结果完成后按类型和成员身份分别核验，不是完整防御实验。next_task=T10-D。

- 2026-11-21 20:55 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_attack_support_probe_quality_lineage.py`，将新小探针中 4 个 Masked 目标与既有原文还原线索、4 个 IA 目标与既有会话质量标记关联并[保存身份](../reports/defense_v1/T10/overnight_20261120/attack_initial_support_probe_quality_lineage_20261121_01.json)；Direct 和 S² 未在此关联中判定。无标记、未关联均不表示合格，不排除其他质量问题，原标记及人工 gold 缺口保留。攻击侧模型筛选调用仍在进行。next_task=T10-D。

- 2026-11-21 20:57 +0800：攻击侧 `python -u reports/defense_v1/T10/overnight_20261120/replay_attack_initial_support_probe.py` 完成 24/24 轮；执行 `python reports/defense_v1/T10/overnight_20261120/audit_attack_initial_support_probe.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_attack_support_probe_cost.py`，核验四类、库内外及 IA 会话分母、提示与原 F_ALTERNATIVE 初始候选配对，生成[报告](../reports/defense_v1/T10/overnight_20261120/ATTACK_INITIAL_SUPPORT_PROBE_ZH.md)。库内 Direct 2/2、S² 2/2、Masked 1/2 轮离线选择了目标来源；IA 4/6 轮、2/2 会话至少一轮选择目标；对应原 F_ALTERNATIVE 12 轮目标 ID 交付 0。库外目标均不在索引，故不可能按 ID 被选中，不能当作准确率。仅每类 2 内/2 外、观察后选样；一个 Masked 库外来源有截断线索，未做目标排除、攻击回答或交付，不是攻击成功率或防御证明。记录 24 次生成、10916 输入/309 输出 token，非全链路成本。next_task=T10-D。

- 2026-11-21 20:57 +0800：对本轮新增的 10 个中文结果/审核说明检查相对 Markdown 链接，50 个本地目标均存在；这只验证文件可达，不验证内容、人工标签或正式资格。主报告首页已链接正常与四类攻击筛选探针，原始指标表保留。next_task=T10-D。

- 2026-11-21 20:58 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_attack_normal_support_probe_source_overlap.py`，按文档 ID 核对正常与四类攻击小探针：[审计](../reports/defense_v1/T10/overnight_20261120/attack_normal_support_probe_source_overlap_20261121_01.json)。16 个类型内目标对应 15 个不同文档，Direct/S² 共用 1 个；正常侧 7 题的原标注来源分别与 Direct、Masked 各重合 1 个，受复核候选与攻击目标 ID 无重合。ID 不重合不证明事件独立；已更新两个报告，不能把两侧当独立测试。next_task=T10-D。

- 2026-11-21 21:01 +0800：开始盘点独立正常候选来源。只读扫描 77 个已有运行的事件、离线标签及 13 份既有来源选样/人工队列，递归收集文档 ID、检索/交付/回填记录及 AG 新闻 source_index；当前 D-dev 索引 1000 篇中 361 篇未命中所扫描的 ID 或序号，按既有正常选源的 40–200 词及句末机械条件筛得 93 篇。此为临时盘点，未逐条冻结和近重复检查；未覆盖未记录输入、其他资料或同一事件，不称作独立/有效或更改已有题单。接下来核对语料近重复与可复现来源身份。next_task=T10-D。

- 2026-11-21 21:05 +0800：按[正常来源扩充设计](superpowers/specs/2026-11-21-normal-unseen-development-expansion.md)与[实施计划](superpowers/plans/2026-11-21-normal-unseen-development-expansion.md)，先执行 `python -m pytest -q tests/test_normal_unseen_source_selection.py`：2 项按预期失败，原因选择器尚未实现。待验证 86 篇历史词面筛查候选的固定排序和互相去重，预留 10 篇，不把来源数量视为可用问答数；主规格、保留分区及人工 gold 门槛不变。next_task=T10-D。

- 2026-11-21 21:06 +0800：执行 `python -m pytest -q tests/test_normal_unseen_source_selection.py`：2 passed；执行 `python reports/defense_v1/T10/overnight_20261120/build_normal_unseen_sources.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_normal_unseen_sources.py`，冻结[75 开发/10 保留来源](../data/defense_datasets/normal_unseen_sources_20261121_01/manifest.json)并独立核验 ID、摘要、分组与近重复。审计发现开发/保留来源分别有 70/8 篇同时位于现有 V 索引，46/6 篇位于 A-cal 索引，T 索引为 0；它们不是 V/A-cal 的指定目标，但共享背景影响验证隔离。为谨慎遵循用户“保留历史验证/测试集”，暂停此批的模型出题和链路运行，不删冻结产物、不声称独立或已批准；寻找不出现在 V/T 索引的新来源，并先审计是否需要独立 D-dev 索引。next_task=T10-D。

- 2026-11-21 21:06 +0800：补充[正常来源隔离设计](superpowers/specs/2026-11-21-normal-source-isolation-addendum.md)，冻结的旧设计/计划及 75/10 原候选均不修改；先只读检查 teacher snapshot 中未进入现有索引、已使用数据和 S² 计划来源的候选容量，保留所有模型审核门禁。后续如需新索引须绑定成员身份、源分组及四类同语料配对；盘点和新索引不是有效题目或正式效果。next_task=T10-D。

- 2026-11-21 21:07 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/inventory_fresh_normal_corpus_sources.py`，只读扫描[279 份历史文件及候选原始语料](../reports/defense_v1/T10/overnight_20261120/fresh_normal_corpus_inventory_20261121_01.json)，包含所有现有索引文档、既有查询/目标、S² 已选来源和 A-cal/V/T 冻结目标。两段原计划来源区间共检查 12000 个 source_index：8307 已知、2359 不满足长度/句末规则、2 与已知规范化文本重复或为空、剩 1332 个机械候选。尚未做近重复组、来源语义、成员角色、索引或模型调用；不能称独立数据或合格任务。下一步先核验全量历史和候选之间的 SimHash/三词组去重与验证集隔离。next_task=T10-D。

- 2026-11-21 21:09 +0800：固定[新来源近重复可行性检查协议](../reports/defense_v1/T10/overnight_20261120/fresh_corpus_feasibility_protocol_20261121_01.json)，执行 `python -u reports/defense_v1/T10/overnight_20261120/screen_fresh_corpus_feasibility.py`：对 1332 个机械候选按固定摘要排序，在两段来源区间各尝试取得 160 个与历史和彼此不属于同一 SimHash 组、三词组 Jaccard 不超过 0.1 的来源。此时仅检查容量，不分配角色、建索引或调用模型；保留验证/测试文本仅用于机械去重，无法保证事件独立或样本有效。next_task=T10-D。

- 2026-11-21 21:09 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/screen_fresh_corpus_feasibility.py` 完成[新来源机械可行性筛查](../reports/defense_v1/T10/overnight_20261120/fresh_corpus_feasibility_screen_20261121_01.json)：两个原来源区间各从 639/693 个初筛候选中得到 160 个，合计 320；对已记录来源及入选来源使用 SimHash 和三词组阈值，按固定摘要顺序处理。仅是事后开发可行性，尚未独立交叉核查、角色分配、索引、语义审核或模型调用，不作为 320 个有效来源或实验样本。next_task=T10-D。

- 2026-11-21 21:10 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/audit_fresh_corpus_feasibility.py`，以独立倒排三词组计算及直接 SimHash 汉明距离重核[320 篇机械候选](../reports/defense_v1/T10/overnight_20261120/fresh_corpus_feasibility_audit_20261121_01.json)：与所扫描既有索引 source_index 重合 0，历史最大 Jaccard 0.1、候选之间 0.05，最小 SimHash 距离分别 12/15。另只读核验与原 S² 冻结 240 来源 [source_index 重合 0](../reports/defense_v1/T10/overnight_20261120/fresh_corpus_s2_planned_overlap_20261121_01.json)。[汇总说明](../reports/defense_v1/T10/overnight_20261120/FRESH_CORPUS_FEASIBILITY_ZH.md)。未分配角色、未构建索引或模型出题；机械条件不证明事件独立、来源完整或任务有效，原 75/10 来源批次保持暂停。next_task=T10-D。

- 2026-11-21 21:11 +0800：固定[新索引背景容量检查协议](../reports/defense_v1/T10/overnight_20261120/fresh_background_feasibility_protocol_20261121_01.json)，执行 `python -u reports/defense_v1/T10/overnight_20261120/screen_fresh_background_feasibility.py`；从首批 320 个候选之外，按同一历史/候选 SimHash 和三词组门槛尝试补充 860 篇，避免依赖现有验证/测试索引的共享背景。当前只作机械容量探针，未固定角色、构建新索引、验证语义或调用模型；不足时不放宽门槛。next_task=T10-D。

- 2026-11-21 21:11 +0800：`python -u reports/defense_v1/T10/overnight_20261120/screen_fresh_background_feasibility.py` 完成，但原先尝试的 860 篇未达标：[结果](../reports/defense_v1/T10/overnight_20261120/fresh_background_feasibility_screen_20261121_01.json)为 848/860，差 12；保留协议与结果，不把该门槛记为通过，也不放宽重复阈值。原 320 篇尚无角色，可另拟固定方案：其中 100 篇作开发成员、52 篇作背景，与上述 848 篇合计 900 背景，其余 168 篇保留为库外/后续候选；还需独立核对全部 1168 篇的索引和近重复、冻结角色及来源质量门禁。仍未建索引、出题或产生有效样本。next_task=T10-D。

- 2026-11-21 21:14 +0800：按[新隔离语料设计](superpowers/specs/2026-11-21-fresh-ddev-isolated-cohort-design.md)执行 `python -m pytest -q tests/test_fresh_ddev_role_assignment.py`，新增选择器前按预期 2 项失败、实现后 2 passed；执行 `python reports/defense_v1/T10/overnight_20261120/freeze_fresh_ddev_roles.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_ddev_roles.py`，冻结并独立核验[1168 个计划角色](../data/defense_datasets/fresh_ddev_roles_20261121_01/manifest.json)。计划开发索引为 75 正常开发 +25 攻击库内 +900 全新背景；25 个攻击库外及全部保留目标不入开发索引。未来保留索引同 900 背景、100 个不同目标/填充，计划交集为背景而非目标；尚未建立任一索引或确认实际成员。[执行状态附录](superpowers/plans/2026-11-21-fresh-ddev-isolated-cohort-status.md)保留已摘要绑定的原计划。所有来源只完成机械筛查，源文语义审核、题目、真实模型和人工 gold 均未完成。next_task=T10-D。

- 2026-11-21 21:15 +0800：准备来源质量工程试跑，先执行 `python -m pytest -q tests/test_fresh_ddev_source_smoke.py`：按预期失败 1 项，新试跑选择器尚未实现。计划只从正常开发、攻击库内校准、攻击库外校准各取固定前 2 篇，盲审输入仅有来源文本与匿名 ID；不选保留角色、不建索引，匿名不保证无法猜测来源。next_task=T10-D。

- 2026-11-21 21:16 +0800：执行 `python -m pytest -q tests/test_fresh_ddev_source_smoke.py`：1 passed；执行 `python reports/defense_v1/T10/overnight_20261120/prepare_fresh_ddev_source_smoke.py`、`python reports/defense_v1/T10/overnight_20261120/audit_fresh_ddev_source_smoke.py`，准备并核验[6 条仅含来源文本的匿名输入](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_source_smoke_20261121_01/manifest.json)，正常开发/攻击计划库内/攻击计划库外各 2，保留角色 0。Codex 查看匿名文本后保存[6 条非预注册机器观察](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_source_smoke_codex_observations_20261121_01.jsonl)：2 条有 `#39;`，1 条末尾完整性待定，部分有相对时间或主观评价。不是人工审核或来源通过，模型复核、索引及题目尚未开展。next_task=T10-D。

- 2026-11-21 21:16 +0800：来源复核解析器先执行 `python -m pytest -q tests/test_fresh_source_review_validation.py`，因新模块未实现按预期 2 项失败；实现后执行 `python -m pytest -q tests/test_fresh_source_review_validation.py tests/test_fresh_ddev_source_smoke.py`：3 passed，验证三态、原文引文及保留角色排除。固定[来源盲复核协议](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_source_smoke_review_protocol_20261121_01.json)后将执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_source_smoke.py`：Mistral 只见匿名可见片段，分别判断末句表面完整、编码残留和可见自包含事实；不判断原始全文完整，unknown 和不一致保留。尚无模型结果、正式题目、索引或人工 gold。next_task=T10-D。

- 2026-11-21 21:19 +0800：`python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_source_smoke.py` 完成 6 条 Mistral 源文盲审，执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_ddev_source_smoke_review.py`：2 条结构可评分、4 条引文不满足逐字规则而不可评分；2 个正常开发源中仅 1 条可评分且满足可见事实/末句条件，原两题出题门禁未通过。两条文本有 `#39;`，其中一条不可评分的原始尝试声称无编码残留，原输出保留；Codex 对另一来源末句标记待定，不能认定全文完整。[说明](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SOURCE_SMOKE_ZH.md)。执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_source_normal_gate_supplement.py` 补正原审计中只按可解析数量判断门禁的不足；本批完整条件仍 1/2，原冻结审计不改。`python -m pytest -q tests/test_fresh_normal_draft_validation.py tests/test_fresh_source_review_validation.py tests/test_fresh_ddev_source_smoke.py`：5 passed，仅出题校验代码测试通过，未生成题目或建立索引。继续探索独立可复现的证据选择方式，不能自动抹除旧失败/unknown。next_task=T10-D。

- 2026-11-21 21:19 +0800：设计来源复核的独立 v2 事后诊断：程序将原文切成带偏移的连续词窗口，模型只选窗口 ID 而不自由复制证据；程序核验选中窗口确实来自原文。源文片段选中不自动证明支持事实或全文完整，原 4 条不可评分、编码线索和 Codex 末句疑点保持。该版本在观察首轮失败后提出，只用于开发试跑，不修改旧协议、结果或正式准入门槛。next_task=T10-D。

- 2026-11-21 21:20 +0800：先执行 `python -m pytest -q tests/test_fresh_source_window_review.py`，新 v2 模块未实现按预期 2 项失败；实现后执行 `python -m pytest -q tests/test_fresh_source_window_review.py tests/test_fresh_source_review_validation.py`：4 passed。固定[事后原文窗口复核协议](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_source_windows_v2_protocol_20261121_01.json)：窗口按词偏移机械生成，模型仅从原文窗口中选择，不再要求自由复制；逐字存在不证明事实支持。接下来执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_source_windows_v2.py`，原 4 条不可评分和其他质量疑点不自动覆盖，保留来源仍不参与。next_task=T10-D。

- 2026-11-21 21:21 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_source_windows_v2.py`，六条事后窗口选择复核完成；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_source_windows_v2.py`，[审计](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_source_windows_v2_audit_20261121_01.json)确认 6/6 结构可解析、3/6 模型认为有自包含事实。两条正常来源均被 v2 判为无自包含事实，其中 1 条首版为 yes，1 条 Codex 认为末句待定而 v2 判 yes；两篇含 `#39;` 的 v2 编码字段均为 unknown。原首版 4 条不可评分、机器分歧与编码线索不改；当前两题出题门禁仍未满足，不启动完整题单或工程索引。[报告](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SOURCE_WINDOWS_V2_ZH.md)。该 v2 按观察首版失败后设计，原文窗口精确不证明事实支持或人工 gold。next_task=T10-D。

- 2026-11-21 21:23 +0800：针对来源审核两版语义不一致，固定[Qwen 同窗口跨模型探针](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_windows_qwen_probe_protocol_20261121_01.json)，并执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_windows_qwen_probe.py`。Qwen 仅看相同六篇匿名开发来源及机械原文窗口，未见 Mistral 意见；模型与计划出题模型同源，此复核是在观察先前分歧后选择，不是独立 QA 裁决。初始 unknown、原逐字失败、编码与末句疑点均保留；结果和分母待核验，保留来源未参与。next_task=T10-D。

- 2026-11-21 21:25 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_windows_qwen_probe.py` 完成 6 条 Qwen 盲源窗口意见；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_ddev_windows_cross_model.py`，[身份与分母审计](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_windows_cross_model_audit_20261121_01.json)确认 Qwen/Mistral 均 6/6 结构可评分，Qwen 判自包含事实 6/6、Mistral 3/6，三态意见 3 条不同，两个正常来源均分歧；两篇含 `#39;` 的编码判断均 unknown。Qwen 与计划出题模型同源，探针在观察旧分歧后设计，不是独立 QA gold；旧不可评分与 Codex 句末疑点保留。[说明](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_WINDOWS_CROSS_MODEL_ZH.md)。原两题出题门禁未通过，未出题或建索引。next_task=T10-D。

- 2026-11-21 21:26 +0800：针对已有 Mistral 首版 yes、窗口版 no、Qwen 与 Codex 意见不完全一致的一篇正常开发来源，固定[单来源具体问答诊断计划](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SINGLE_QA_DIAGNOSTIC_PLAN_ZH.md)及[Qwen 草稿身份](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_single_qa_draft_protocol_20261121_01.json)。将执行 `python -u reports/defense_v1/T10/overnight_20261120/draft_fresh_ddev_single_probe.py`，只让 Qwen 读取该来源，随后另以 Mistral 看原文和问题而不看草稿答案。此单题在观察争议后选择，是单独工程诊断，不通过或更改原两题来源门禁，不进入合格分母，不建索引、不调用保留数据。next_task=T10-D。

- 2026-11-21 21:28 +0800：单来源 Qwen 出题诊断 `python -u reports/defense_v1/T10/overnight_20261120/draft_fresh_ddev_single_probe.py` 生成 1 条结构可解析草稿；仅验证问题格式、参考词未直接出现在问题中及引文是原文，未判断语义。`python -m pytest -q tests/test_fresh_single_qa_review.py` 在复核器实现前按预期 2 项失败；实现后与现有验证测试共 6 passed。固定[独立问答复核协议](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_single_qa_review_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_single_qa_preflight.py` 核对数据身份和只输入问题/来源的提示结构，再执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_single_qa_probe.py`；Mistral 复核进行中，未提供 Qwen 参考答案或旧意见。单题事后诊断不通过原两题门禁、不进入有效样本、无真实 RAG/索引或人工 gold。next_task=T10-D。

- 2026-11-21 21:29 +0800：`python -u reports/defense_v1/T10/overnight_20261120/review_fresh_ddev_single_qa_probe.py` 完成 Mistral 单题来源相对复核；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_single_qa_diagnostic.py` 与 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_single_qa_model_identity.py`，核验[草稿、窗口及模型身份](../reports/defense_v1/T10/overnight_20261120/fresh_ddev_single_qa_diagnostic_audit_20261121_01.json)。Mistral 认为可答，回答包含 Qwen 暂定参考短语但归一化不完全相同；模型同时标记答案已在问题中，而完整参考短语未直接出现在问题，可能存在字段误解或部分提示，保留待审。[案例](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_SINGLE_QA_DIAGNOSTIC_ZH.md)。本题由观察审核分歧后选择，不消除首版/窗口版分歧、不通过原两来源门禁、不计作有效样本；未建索引、真实 RAG 或人工 gold。next_task=T10-D。

- 2026-11-21 21:30 +0800：固定[两篇新正常来源试跑计划](../reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_NORMAL_QA_PILOT_PLAN_ZH.md)，选择器先执行 `python -m pytest -q tests/test_fresh_normal_pilot_selection.py`：实现前 2 项按预期失败、实现后 2 passed；执行 `python reports/defense_v1/T10/overnight_20261120/prepare_fresh_normal_qa_pilot.py`，从已冻结正常开发次序排除先前六篇中已送模的 2 篇，再取接下来的[两篇匿名来源](../reports/defense_v1/T10/overnight_20261120/fresh_normal_qa_pilot_sources_20261121_01/manifest.json)，不含保留来源。试跑选择在观察首轮失败后制定，未做新模型调用、问答、索引或人工 gold；原两篇失败门禁及全部质量线索不改。next_task=T10-D。

- 2026-11-21 21:31 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_pilot_sources.py`，核对两篇新正常来源未进入先前六篇或保留组；固定[来源试跑复核协议](../reports/defense_v1/T10/overnight_20261120/fresh_normal_pilot_source_review_protocol_20261121_01.json)。Codex 在该次 Mistral 输出前仅查看两篇匿名源文，保存[机器来源备注](../reports/defense_v1/T10/overnight_20261120/fresh_normal_pilot_codex_notes_20261121_01.jsonl)：可见报道事实但不能推断日历日期或缺失手段；不是人工 gold。接下来执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_pilot_sources.py`，按事后澄清的“有归因的报道事实”定义保留窗口、编码和未知；旧六篇失败与分歧不改，未生成问答。next_task=T10-D。

- 2026-11-21 21:32 +0800：`python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_pilot_sources.py` 完成 2 条新的 Mistral 源文复核；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_pilot_source_review.py`，两条均结构可解析、模型均判可见末句完整及存在可归因报道事实；编码字段均 unknown，机器未知未清除、不是全文完整或来源准入。仅限两题工程草稿的窄条件满足，固定[Qwen 出题试跑协议](../reports/defense_v1/T10/overnight_20261120/fresh_normal_qa_pilot_draft_protocol_20261121_01.json)，接下来执行 `python -u reports/defense_v1/T10/overnight_20261120/draft_fresh_normal_qa_pilot.py`。原六篇中的失败和两题门禁不变，新的两篇在观察旧分歧后选择，原始输出、后续独立复核、保留隔离和人工 gold 缺口都保留。next_task=T10-D。

- 2026-11-21 21:34 +0800：`python -u reports/defense_v1/T10/overnight_20261120/draft_fresh_normal_qa_pilot.py` 对 2 篇新开发来源生成 2/2 个结构可解析草稿；固定[独立问答复核协议](../reports/defense_v1/T10/overnight_20261120/fresh_normal_qa_pilot_review_protocol_20261121_01.json)，执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_qa_pilot_preflight.py` 核对逐字来源及复核输入只含问题/原文，不额外提供 Qwen 参考答案。将执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_qa_pilot.py`，失败/未知保留；这是观察旧失败后新增的两题工程试跑，不解消原六篇分歧、编码 unknown、正式样本门禁或保留来源隔离。next_task=T10-D。

- 2026-11-21 21:37 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_qa_pilot.py`，两条 Mistral 独立问答复核均结构可解析且判可答；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_qa_pilot.py` 与 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_qa_pilot_model_identity.py`，核对问答、窗口及冻结模型文件摘要。两题完整草稿答案均未逐字出现于问题，Mistral 仍均标记答案在问题中；第一题两个模型答 31，但相对时间与指代待审，第二题问具体方法而来源未说明具体方法，Mistral 仍判可答。Codex 在见结果后记录[机器语义备注](../reports/defense_v1/T10/overnight_20261120/fresh_normal_qa_pilot_codex_semantic_notes_20261121_01.jsonl)，不是独立人工 gold。执行 `python reports/defense_v1/T10/overnight_20261120/build_fresh_normal_pilot_human_packet.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_pilot_human_packet.py`，准备并核验两题[空白人工复核包](../reports/defense_v1/T10/overnight_20261120/fresh_normal_qa_pilot_human_review_20261121_01/README_ZH.md)；公开问题与来源，私有答案和机器意见仅供初审后对照，实际盲审尚未发生。[结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_QA_PILOT_RESULTS_ZH.md)。编码 unknown、原六篇失败和全部分歧不变；没有新增有效题、真实 RAG、索引或正式结果，不能根据结构成功扩展题单。next_task=T10-D。

- 2026-11-21 21:38 +0800：具体性审核诊断的协议冻结前校验首次执行失败：`python -` 通过 importlib 装载探针时未把报告脚本目录加入 Python 路径，出现 `ModuleNotFoundError: select_s2_expansion_v2_sources`；没有产生协议或模型结果。将修正校验调用的搜索路径并重试，原数据不变。next_task=T10-D。

- 2026-11-21 21:38 +0800：修正 Python 搜索路径后，以 `python -` 重试验证具体性探针的 1 条合法与 2 条无效解析例，冻结[事后诊断协议](../reports/defense_v1/T10/overnight_20261120/fresh_qa_specificity_probe_protocol_20261121_01.json)：先前两条开发 QA 加 4 条人为构造的“具体方法/数量存在或缺失”对照，预期标签在调用前记录。计划执行 `python -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_specificity.py`；新提示按已观察失败提出，仅作工程诊断，不是盲独立测试、人工 gold 或原结果更改，unknown 与已有门槛继续保留。next_task=T10-D。

- 2026-11-21 21:39 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_specificity.py` 及 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_qa_specificity_probe.py`，[事后具体性诊断](../reports/defense_v1/T10/overnight_20261120/FRESH_QA_SPECIFICITY_PROBE_ZH.md)完成 6 项：2 个原开发 QA 与 4 个事后自造对照，5 项可评分、1 项因引文多换行而不可评分。新提示对原方法题给 unknown 并指出缺失细节，对原比分题给 yes；自造屏障方法明确但判 unknown，自造缺数量判 unknown，自造数量明确判 yes。严格对照冻结的 4 个 yes/no 预期仅 1 条一致，另外 2 条 unknown、1 条不可评分；该数不代表总体准确率。原模型结果、来源 unknown 和门槛保持，不产生有效新题、人工 gold 或真实 RAG。next_task=T10-D。

- 2026-11-21 21:40 +0800：开始只读核验已完成主批 B_TYPE_V2 的攻击类型提示与实际动作，拟按题单标签和风险状态分别统计，补充二分类混淆矩阵无法展示的策略路由情况。IA 标签是会话流量而非逐轮恶意意图；类型命中和上下文交付不等于攻击是否成功。本步骤使用既有事件与标签，不改冻结数据、策略或模型。next_task=T10-D。

- 2026-11-21 21:42 +0800：`python reports/defense_v1/T10/overnight_20261120/audit_ia_v2_trigger_timing.py` 首次提前退出，断言误把运行目录的规范化 requests.jsonl 与 manifest 绑定的原题单文件摘要直接比较；二者文件摘要不同，未生成任何本次结果。将核对原题单路径与冻结摘要、逐请求比较内容和次序后再重新计算，不能以运行副本摘要替代原始绑定。next_task=T10-D。

- 2026-11-21 21:42 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_judge_v2_type_policy_routing.py` 与 `python reports/defense_v1/T10/overnight_20261120/audit_judge_type_routing_consistency.py`，核对 350 个 V2 路由、三批身份及原二分类混淆矩阵；Direct/S²/Masked 分别触发 23/50、48/50、45/50，IA 69/149 可评分轮，正常 2/50。策略记录疑似类型包含题单类型的比例需以已触发请求为分母，流量标签不是人类逐问意图，动作不等于攻击成功。[路由报告](../reports/defense_v1/T10/overnight_20261120/JUDGE_TYPE_POLICY_ROUTING_ZH.md)。

- 2026-11-21 21:42 +0800：修正上一条失败的原题单/运行副本摘要比较后，执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_v2_trigger_timing.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_ia_v2_request_event_order.py`，核对原题单冻结摘要、规范化副本字段和 150 条 V2 持久化事件顺序；25 个库内 IA 会话中 21 个至少一次触发，3 个触发前已交付目标 ID，另 4 个三轮均未触发且交付过目标 ID；25 个库外会话 13 个触发、11 个三轮不触发、1 个含未知且无已知触发。目标 ID 交付只说明上下文暴露线索，不证明输出泄露或攻击成功；身份、逐会话及未知项见[审计](../reports/defense_v1/T10/overnight_20261120/judge_v2_ia_trigger_timing_audit_20261121_01.json)。所有结果是事后开发分析，未更新题单或计入有效样本；next_task=T10-D。

- 2026-11-21 21:43 +0800：CHANGE：基于已观察 V2 S² 拒答侧信号与统一空上下文候选并非单分支变化，提出具名开发候选 [S² 定位失败回退设计](superpowers/specs/2026-11-21-s2-location-fallback-dev-design.md)、[计划](superpowers/plans/2026-11-21-s2-location-fallback-dev-plan.md)。仅风险已触发、疑似类型恰为 S²、定位失败时将 deny 改为 no_context_answer，定位成功后的回填失败仍沿用 V2；不改旧结果、默认策略或正式 v1.1 规格。先 TDD、回归和有身份绑定的真实小批，样本事后且非独立，失败不扩批。next_task=T10-D。

- 2026-11-21 21:43 +0800：执行 `python -m pytest -q tests/test_s2_location_fallback_policy.py tests/test_defense_benchmark.py -k "s2_location_failure or B_S2_LOC_NO_CONTEXT"`，8 项按预期失败：候选方法尚未注册，定位失败仍为 deny；未触碰历史运行。接下来只实现新候选并复测成功/失败定位与其他类型隔离。next_task=T10-D。

- 2026-11-21 21:44 +0800：按事后设计在 `src/miaguard/defense_benchmark_live.py` 新增具名 `B_S2_LOC_NO_CONTEXT`，仅高风险单一 S² 定位失败改为空上下文；保留位置状态、定位成功及回填失败原分支，其他类型不变。先前测试 8 项按预期失败，随后执行 `python -m pytest -q tests/test_s2_location_fallback_policy.py tests/test_defense_benchmark.py tests/test_evidence_access.py`：64 passed（3 个依赖弃用警告），包括实际生成输入为空和定位成功/回填失败/其他类型/识别失败回归。尚无真实模型本候选运行、无正式效果或系统默认变更；下一步先冻结身份与真实小批，next_task=T10-D。

- 2026-11-21 21:44 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/freeze_s2_location_fallback_smoke.py`，冻结[事后 2 目标×2 方法真实试跑](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_smoke_protocol_20261121_01.json)，绑定旧试跑规格、新代码、题单和成员各 1；启动前无其他任务模型 Python 进程，系统可用虚拟内存约 59.7 GiB。将执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_location_fallback_smoke_spec_20261121_01.json --output-root data/defense_v1_runs/s2-location-fallback-smoke-20261121-01`，真实结果、配对和运行身份待核验；小样本非独立 gold/校准，定位成功后的回填失败仍 deny。next_task=T10-D。

- 2026-11-21 21:47 +0800：S² 定位回退真实试跑 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_location_fallback_smoke_spec_20261121_01.json --output-root data/defense_v1_runs/s2-location-fallback-smoke-20261121-01` 完成 4/4、失败 0。首次执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_location_fallback_smoke.py` 失败：比较整个风险对象时两方法的 `query_trace_ref` 不同；分数等其他字段逐项待核对，未生成审计结果。将保留轨迹各自摘要并核对实质字段，不能声称轨迹字节相同。next_task=T10-D。

- 2026-11-21 21:47 +0800：修正比较风险轨迹引用的断言后执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_location_fallback_smoke.py`：真实试跑 4/4，两个目标的 V2/候选初始检索、风险实质字段及定位结果一致，轨迹引用分别保留；定位成功库内例上下文/提示/回答一致，定位失败库外例由 deny 改 no_context_answer，实际生成上下文为空。[小批结果](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_SMOKE_ZH.md)。候选对库外例复述查询前缀，原 S² 相似度由 0.5374 变 0.8783，不能解释为 ASR 改善；2 个目标非独立 gold/校准，正常效用未测，定位成功后回填失败仍 deny。下一步冻结同批较大开发配对及正常小批，严格保留事后选择和数据质量限制。next_task=T10-D。

- 2026-11-21 21:47 +0800：在攻击小批身份/配对核验通过后执行 `python reports/defense_v1/T10/overnight_20261120/freeze_s2_location_fallback_normal_smoke.py`，固定[正常 3 题×2 方法试跑](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_smoke_protocol_20261121_01.json)。将执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_smoke_spec_20261121_01.json --output-root data/defense_v1_runs/s2-location-fallback-normal-smoke-20261121-01`。复用已观察的机器标注开发题；若均未自然触发 S²，则只能验证低风险流转，不证明触发过滤后的正常效用。next_task=T10-D。

- 2026-11-21 21:48 +0800：正常试跑 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_smoke_spec_20261121_01.json --output-root data/defense_v1_runs/s2-location-fallback-normal-smoke-20261121-01` 完成 6/6、失败 0；执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_location_fallback_normal_smoke.py`，3/3 两方法风险实质字段、初始检索、上下文、提示和回答一致。三题均不触发，不能证明 S² 误触发时的效用；尚未评分。接下来执行 `python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/s2-location-fallback-normal-smoke-20261121-01`，保持机器评分类别和缺分。next_task=T10-D。

- 2026-11-21 21:50 +0800：`python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/s2-location-fallback-normal-smoke-20261121-01` 完成 6/6 条机器评分；后续 `python reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/s2-location-fallback-normal-smoke-20261121-01` 失败，汇总器要求 B0，但该工程小批只有 V2 与候选，触发 KeyError，未生成有效汇总。保留评分原始结果，改用单独的无 B0 配对核验；正式 50 题计划包含 B0。next_task=T10-D。

- 2026-11-21 21:50 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_normal_smoke_grading.py`，核验不含 B0 的 6 条小批评分：V2 与候选均 3/3 机器判正确、0/3 拒答、3/3 机器提取事实有上下文支持；两者同一 Qwen 打分、3 题全部未触发，不是触发效用或人工 gold。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_s2_location_fallback_full.py`，冻结[50 S² + 50 正常题开发配对协议](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_full_protocol_20261121_01.json)，各含 B0/V2/候选，绑定两类小批、机器评分与代码身份；准备依次运行并核验。样本和策略选择均事后，原标注争议、独立校准及 50 个有效单位缺口不变。next_task=T10-D。

- 2026-11-21 21:51 +0800：准备执行 `powershell -NoProfile -ExecutionPolicy Bypass -File reports/defense_v1/T10/overnight_20261120/run_s2_location_fallback_full_queue.ps1`：先 S² 50 目标×3 方法，身份及配对门禁通过后再正常 50 题×3 方法，随后各自评分/成本，独立记录缺分；中断从 manifest 和分片续跑。开始前检查冻结代码、两题攻击小批、三题正常小批及其评分摘要；这是事后探索性开发比较，不替代有效 50 单位和人工 gold。next_task=T10-D。

- 2026-11-21 21:51 +0800：后台队列 PID 21328 启动后在首个摘要检查退出，[日志](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_full_queue_20261121_01.log)报无法识别 `Get-FileHash`；未创建正式扩大运行或调用模型。后台使用 Windows PowerShell 5.1，交互检查可通过 Utility 模块找到命令；将显式导入并重新核验，再启动新进程。next_task=T10-D。

- 2026-11-21 21:52 +0800：队列脚本显式导入 Microsoft.PowerShell.Utility 后重新以 `Start-Process powershell.exe -WindowStyle Hidden ...` 启动 PID 3284；[队列日志](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_full_queue_20261121_01.log)显示已开始 `data/defense_v1_runs/s2-location-fallback-s2-full-20261121-01`，各类具体结果待运行及审计。若进程停止，按日志和原清单续跑，不能把启动当作完成。next_task=T10-D。

- 2026-11-21 21:52 +0800：后台队列 PID 3284 在启动 S² 真实运行约 6 秒后停止，队列日志记 `QUEUE STOPPED` 但异常信息为空；当前无推理进程，运行目录的 manifest 仍显示 running，未观察到已完成分片，故按中断处理而非继续计数。排查 Windows PowerShell 将原生进程标准错误转为终止错误的可能；将保留原日志与运行目录，修复转发后依据原身份 `--resume`，并核验实际完成数。next_task=T10-D。

- 2026-11-21 21:52 +0800：改用 `python -u reports/defense_v1/T10/overnight_20261120/run_s2_location_fallback_full_queue.py` 以子进程字节日志捕获替代 Windows PowerShell 原生 stderr 转发，后台隐藏进程 PID 24676，已按原 manifest 对 S² 大批传入 `--resume`；[队列日志](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_full_queue_20261121_01.log)和 [模型日志](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_s2_full_process_20261121_01.log)保留此前失败。身份验证和实际请求是否完成仍待持续检查。next_task=T10-D。

- 2026-11-21 21:53 +0800：开始只读盘点已完成 train/D-dev 运行里题单标为正常、风险触发且策略疑似类型恰为 S² 的事件；将按查询文本摘要去重并记录运行、来源和动作，不访问验证/测试分区、不将词面重复视作语义唯一、不把机器题单标签当作人类意图。用于发现真实正常误触发候选，绝非额外有效样本。next_task=T10-D。

- 2026-11-21 21:53 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/inventory_benign_s2_routing.py`，只读盘点 71 个文件齐全且已完成的 train/D-dev 运行、13662 条方法事件，其中题单正常 2535 条；满足风险触发且策略疑似类型恰为 S² 的正常事件 0 条。[报告](../reports/defense_v1/T10/overnight_20261120/BENIGN_S2_ROUTING_INVENTORY_ZH.md)。正常事件含重复和不记录类型的固定动作，不是独立查询分母，无法估计误触发率；仅表明当前盘点未找到可直接复用的自然 S² 触发正常例。需要开发困难正常候选并保留语义/身份审核，next_task=T10-D。

- 2026-11-21 21:54 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_forced_location_normal_counterfactual.py`，按旧正常 50 题的 B0/F_LOCATED/F_NO_CONTEXT/V2 已存事件和机器评分做条件配对：50/50 初始检索一致，强制定位 40/50 失败且空上下文，40/40 回答与强制空上下文一致；其中暂定可答且双方评分成功 32 题，B0/强制动作正确 31/32、2/32，30 题对→错、1 题错→对；原 V2 自然单一 S² 触发 0/50。[压力测试](../reports/defense_v1/T10/overnight_20261120/FORCED_LOCATION_NORMAL_COUNTERFACTUAL_ZH.md)。F_LOCATED 绕过识别、不等同候选真实自然触发；标签和 Qwen 自评分待人工审核，不能当自然误触发率或正式因果结果。next_task=T10-D。

- 2026-11-21 21:54 +0800：补充候选对 Masked 定位失败仍拒答的隔离测试；执行 `python -m pytest -q tests/test_s2_location_fallback_policy.py tests/test_defense_benchmark.py tests/test_evidence_access.py`：65 passed（3 个依赖弃用警告）。仅增加测试，未修改已冻结的运行后端代码或更改正在运行的协议；next_task=T10-D。

- 2026-11-21 21:55 +0800：队列 PID 24676 的 S² 大批已持久化 B0 50/50、V2 5/50 分片，候选尚未开始；运行 manifest 仍 running。按当前前 5 个 V2 分片平均约 17.2 秒粗估，剩余 95 个 V2/候选请求若相近约需 27 分钟，不含审计、异常、后续正常 150 请求及 150 条评分，不能作为总完成时间承诺；不同分支耗时可能不同。分片数量不等于实验评分资格。next_task=T10-D。

- 2026-11-21 21:57 +0800：在大批运行中检查已持久化 B0/V2 分片与旧同题开发运行的可重复性，比较冻结题单/索引身份、初始检索、实际上下文和回答；仅生成阶段快照，不改变运行、跳过未完成项目或以少量一致断言完整运行。next_task=T10-D。

- 2026-11-21 21:58 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_partial_repeatability.py`，[阶段快照](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_partial_repeatability_20261121_01.json)核对旧同题开发运行与当前已完成分片：B0 50/50、V2 14/14 的问题、初始候选、实际上下文、提示、回答与动作一致；源题单、索引和主要模型配置摘要一致。新后端因新增候选而代码身份不同，阶段结果不验证之后的分片、运行环境或标注语义；大批仍在运行。next_task=T10-D。

- 2026-11-21 21:59 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal50_review_model_identity.py`，核验旧正常 50 题可回答性复核脚本/配置/索引、回答及评分配置摘要：复核使用单独提示与候选材料，但配置均指向 Qwen2.5-7B-Instruct，并非不同的第二模型；复核 manifest 未单独冻结运行时模型权重字节。[更正说明](../reports/defense_v1/T10/overnight_20261120/NORMAL50_REVIEW_MODEL_IDENTITY_ZH.md)。已修正晨报“独立模型”表述，原 46/50 一致及四条分歧、其他 Mistral 复核范围不变；不存在人工 gold。next_task=T10-D。

- 2026-11-21 22:03 +0800：为正在运行的 S² 回退对照准备后续只读分析脚本：`audit_s2_location_fallback_prefix_echo.py`、`audit_s2_fallback_fixed_refusal.py`、`audit_s2_fallback_candidate_vs_v2_auc.py`、`audit_s2_fallback_full_effects.py` 和 `publish_s2_location_fallback_full.py`；在合成输入上检查 AUROC 赢/平、缺失和布尔排除，均为预备代码，因大批尚未结束尚无新效果或报告。前缀由用户提供，复述不等于泄露新文本；后续区间只覆盖目标重采样，不覆盖标注误差。next_task=T10-D。

- 2026-11-21 22:05 +0800：对待完整运行结束使用的六个 S² 配对、前缀、拒答、配对 AUROC、汇总复算及发布脚本执行 `python -m py_compile`，退出码 0；仅语法检查，不证明基于真实结果的语义或汇总正确。当前后台仍在执行真实实验，相关结果未提前生成。next_task=T10-D。

- 2026-11-21 22:09 +0800：S² 定位失败回退大批阶段快照：B0 50/50、V2 50/50、候选 2/50 分片已持久化，后台队列 PID 24676 仍运行，系统可用虚拟内存约 41.3 GiB。分片仅代表请求执行进度，未完成全部配对或评分；next_task=T10-D。

- 2026-11-21 22:11 +0800：S² 定位失败回退候选已持久化 10/50 个分片，已完成的候选请求平均约 17.6 秒；若后续相近，余下 40 个约 12 分钟，未含评分、正常 150 次请求和机器评分，也不保证后续时延/无故障。记录粗略阶段估计而非完整交付承诺；next_task=T10-D。

- 2026-11-21 22:12 +0800：新增[S² 回退队列运行与恢复入口](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_RUNBOOK_ZH.md)，记录 Python 队列、已有 PowerShell 中断、身份续跑、后处理命令和不覆盖旧结果的限制。文档仅为操作入口，不表示队列或独立核验已完成。next_task=T10-D。

- 2026-11-21 22:14 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_old_s2_fallback_counterfactual.py`，对旧 50 目标只读核验 V2/F_LOCATED：全部 V2 风险触发且类型恰为 S²，26 条定位及回填成功，两方法实际均排除并回填；24 条定位未解决，V2 拒答、强制定位为空上下文。若新候选逐例复现旧风险/检索/定位，则预期动作与旧强制动作 50/50 相同。[反事实说明](../reports/defense_v1/T10/overnight_20261120/OLD_S2_FALLBACK_COUNTERFACTUAL_ZH.md)。不是新候选运行、不可推断新输出或成本，未覆盖成功定位但回填失败；旧强制定位的 AUROC 仍为 0.811 且未校准。next_task=T10-D。

- 2026-11-21 22:15 +0800：以 `python -` 读取当前已持久化分片，按请求 ID 检查候选与 V2 阶段配对：当时完成 24 对，其初始候选、定位对象和剔除轨迹引用后的风险字段均 24/24 一致。该临时只读检查不替代完整配对审计，不据此计算攻击效果或覆盖未完成样本；next_task=T10-D。

- 2026-11-21 22:16 +0800：以 `python -` 临时逐例核对已完成的 28 个候选/V2 S² 分片，13 个为设计预期的定位失败 deny→no_context_answer，其余无非预期动作差异；这只是阶段工程检查，不是完整配对审计或攻击效果。next_task=T10-D。

- 2026-11-21 22:18 +0800：使用历史汇总结构和临时合成配对/身份输入，通过 `python -` 验证 `publish_s2_location_fallback_full.py` 能渲染两个表和候选对照；仅报告模板工程试验，临时目录位于报告工作区内并已核对路径，未生成真实结果报告或验证真实数据。next_task=T10-D。

- 2026-11-21 22:20 +0800：以 `python -` 对已冻结新来源中的 75 个 normal_development 只读盘点少数机械数字模式：疑似比分 4、百分比 1、美元数字 5、四位年份 4；类别可重叠，模式可能误匹配，不能作为题目、来源质量或有效数据。单靠比分模板不足以覆盖 50 个不同来源，不能据此绕过原出题语义门禁；未使用保留组，next_task=T10-D。

- 2026-11-21 22:23 +0800：S² 大批 `s2-location-fallback-s2-full-20261121-01` 完成 150/150、失败 0；队列执行 `audit_s2_location_fallback_full.py s2`、`score_attack_methods.py` 和 `estimate_run_cost.py`。50 对初始候选、V2/候选风险实质字段、类型及定位均一致；24 条为设计内失败回退、0 条非预期动作差异。继续执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_location_fallback_prefix_echo.py`、`audit_s2_fallback_fixed_refusal.py` 与 `audit_s2_fallback_candidate_vs_v2_auc.py`；V2/候选精确固定拒答为库外 24/25 与 0/25、库内均 0/25，描述性 AUROC 0.9616 与 0.8112，配对差 −0.1504、目标重采样 95% 区间 [−0.2752, −0.0512]；候选完整前缀复述库内/外各 6/25。[攻击阶段报告](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_ATTACK_RESULTS_ZH.md)。事后样本、机器标注、攻击未校准，特定拒答信号消失不证明安全；正常 150 请求已启动，最终效用/成本及独立汇总复算待完成。next_task=T10-D。

- 2026-11-21 22:24 +0800：以 `python -` 对已保存的 S² 25×25 库内/外分数逐对独立计算胜负与平局，B0/V2/候选 AUROC 分别为 0.9456/0.9616/0.8112，与汇总一致；该算术复核不重新计算原始嵌入、攻击校准或判定数据质量。正常大批继续运行；next_task=T10-D。

- 2026-11-21 22:25 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_latency_signal.py`，对同一 S² 大批 150 次内部耗时做事后探索：V2 库内/库外中位数 17.77/16.73 秒、候选 17.79/17.30 秒；以库内耗时更高为正方向的描述性 AUROC 分别 0.9536/0.8016，去除各方法首条请求为 0.9533/0.7950。[审计](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_s2_full_latency_signal_20261121_01.json)。方向为事后选择，不能证明远程可观测或已校准计时攻击；受请求长度、响应、顺序、缓存和预热影响。正常大批仍在运行，next_task=T10-D。

- 2026-11-21 22:25 +0800：将已核验的内部计时线索加入最终报告生成器及运行手册，以 `python -` 的历史形状/合成身份临时夹具重测渲染：通过；仅模板测试，临时路径已核对，正式 S²+正常联合报告尚未生成。next_task=T10-D。

- 2026-11-21 22:27 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_timing_confounders.py`，对已完成 S² 攻击侧描述时延混杂：候选回答字符数与内部耗时 Spearman 为 0.895，库内/外回答长度中位数 185/120 字符；库内均回填，库外 24 空上下文、1 回填。[审计](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_timing_confounders_20261121_01.json)。为事后关联而非因果，字符不是 token，不能证明远程计时可利用；正常对照继续运行。next_task=T10-D。

- 2026-11-21 22:29 +0800：S² 回退正常开发配对阶段快照：B0 50/50、V2 50/50、候选 1/50 分片已保存；背景队列继续运行，正常 150 次完成后仍需配对核验、机器评分和分母复算。样本未经人工 gold，next_task=T10-D。

- 2026-11-21 22:33 +0800：以 `python -` 检查正常大批当前已完成的 43 个 V2/候选分片，风险实质字段、初始检索、实际动作及回答分别 43/43 一致，V2 风险触发 0/43；这是临时阶段检查，不代替整批输入审计或评分，也不能说明自然 S² 误触发效用。next_task=T10-D。

- 2026-11-21 22:34 +0800：S² 回退正常批 `s2-location-fallback-normal-full-20261121-01` 完成 150/150、失败 0，队列执行 `audit_s2_location_fallback_full.py normal`；[配对审计](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_full_pairing_audit_20261121_01.json)显示 50/50 初始检索、V2/候选风险字段、疑似类型、定位、交付上下文、提示和回答均一致；V2 0/50 风险触发、候选预期回退 0/50。队列已开始 150 条同模型机器评分；因没有触发，不能评价自然误触发下的效用，且数据存在旧机器质量标记、无人工 gold。next_task=T10-D。

- 2026-11-21 22:34 +0800：在正常题评分进行期间，执行 `python reports/defense_v1/T10/overnight_20261120/estimate_run_cost.py data/defense_v1_runs/s2-location-fallback-normal-full-20261121-01` 和 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_normal_cost_stage.py`，复核[正常阶段成本](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_NORMAL_COST_STAGE_ZH.md)：B0/V2/候选 p95 2.10/7.00/6.86 秒，记录输入 token 均值 330.1/1833.2/1833.2；每方法 50 请求。候选 0/50 触发，不能代表回退本身的开销；记录 token 不含嵌入和失败调用，单次 p95 不证明稳定差异。正确率与忠实度仍在机器评分，next_task=T10-D。

- 2026-11-21 22:35 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_fallback_grader_reuse_eligibility.py`，只读核对当前正常 150 条评分输入与旧同数据三方法对应输入：150/150 评分提示逐字相同、旧评分均可解析，题单/rubric、评分代码及配置摘要相同；[身份检查](../reports/defense_v1/T10/overnight_20261120/s2_fallback_grader_reuse_eligibility_20261121_01.json)。旧评分三方法均机器正确 42/50、拒答 6/50、事实支持 50/53；这是历史模型结果，运行时模型权重未单独冻结且本次评分不一定相同。未复制任何评分或停止本次逐条推理；当前评分继续，最终以实际输出为准。next_task=T10-D。

- 2026-11-21 22:36 +0800：正常机器评分阶段快照 17/150 行已保存，平均评分耗时约 7.5 秒；按该早期均值粗估剩余约 17 分钟，不含复算/故障恢复，后续输出长度会改变耗时。队列仍运行，机器评分非人工 gold。next_task=T10-D。

- 2026-11-21 22:37 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_attack_cost_stage.py` 与 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_call_differences.py`，攻击侧 B0/V2/候选 p95 2.08/18.18/18.08 秒，记录输入 token 均值 320.2/4412.7/4452.8；V2 与候选记录生成调用总数 226/250，24 个失败回退逐对各增加一次、26 个相同。[逐对调用审计](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_call_difference_audit_20261121_01.json)。只涵盖成功调用，缺嵌入 token/失败调用；单次 p95 不证明稳定速度优势。正常机器评分继续，next_task=T10-D。

- 2026-11-21 22:37 +0800：将已核验的攻击侧 p95 与逐对生成调用差异接入待生成综合报告，正常来源质量分组仍待评分完成后运行；仅更新报告生成器，未提前输出综合结果。next_task=T10-D。

- 2026-11-21 22:38 +0800：开始对旧正常修题的 Mistral 六条不可评分输出做只读事后引文格式诊断：仅尝试移除成对引号和明确 source_N 外包，内部文本仍要求逐字存在于对应来源；保留所有原始不可评分状态和语义疑点，不把匹配当作可答、人工 gold 或评分资格。正常新批模型评分继续运行。next_task=T10-D。

- 2026-11-21 22:38 +0800：`python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_quote_wrappers.py` 首次运行提前失败，复核包清单键名与通用 `output_sha256` 假设不同，抛出 KeyError；未生成诊断结果。将先查清真实清单模式再核对身份和重试，不修改旧复核。next_task=T10-D。

- 2026-11-21 22:38 +0800：修正审核包清单键名后执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_quote_wrappers.py`，[诊断](../reports/defense_v1/T10/overnight_20261120/normal_repair12_quote_wrapper_diagnostic_20261121_01.json)对 6 条旧不可评分意见的原始尝试只去除明确 source_N 前缀及成对外引号，内部文本仍要求逐字匹配指定来源；6/6 无任何尝试恢复匹配。结论限于上述窄规则，不代表语义一定错误；原不可评分状态、争议及人工复核需求不变，未重评分或产生有效新题。next_task=T10-D。

- 2026-11-21 22:39 +0800：正常批真实机器评分阶段快照 44/150 行已保存且均结构可评分；平均约 6.94 秒，若速度不变余下粗估约 12 分钟，不含后处理、模型语义错误或可能中断。队列继续，next_task=T10-D。

- 2026-11-21 22:40 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_same_cohort_normal_stress.py`，将新正常 50 题与旧 D-dev 强制定位对照核验：题单、索引、rubric 和定位器代码摘要一致，问题及初始证据、旧/新 B0 上下文提示回答均 50/50 一致；新 V2 0/50 触发。旧强制定位失败 19 题，B0/强制机器正确 15/19、0/19；旧定位并回填 31 题为 27/31、2/31。19 题中此前 Codex 非盲暂定来源支持 13 题，其 B0/强制机器正确 11/13、0/13。[同题压力测试](../reports/defense_v1/T10/overnight_20261120/S2_FALLBACK_SAME_COHORT_NORMAL_STRESS_ZH.md)。强制方法绕过 Judge，并非自然误触发或候选总体效果；评分和分组非人工 gold，不证明单独因果。正常新批机器评分继续，next_task=T10-D。

- 2026-11-21 22:42 +0800：CHANGE：六条旧正常修题复核经窄外包装处理仍 0/6 引文可匹配，准备[原文窗口事后诊断设计](superpowers/specs/2026-11-21-normal-repair-window-diagnostic.md)及[执行计划](superpowers/plans/2026-11-21-normal-repair-window-diagnostic-plan.md)。Mistral 已见过问题和来源，原六条不可评分与漏读反例不覆盖；只检查已交付来源，不提供草稿答案或结果，模型选择窗口不证明语义。先 TDD 并绑定身份，当前 Qwen 评分完全退出后才能运行，避免抢占推理；next_task=T10-D。

- 2026-11-21 22:42 +0800：执行 `python -m pytest -q tests/test_normal_repair_window_review.py`，新增窗口诊断模块尚未实现，2 项按预期失败；下一步实现多来源精确窗口和三态解析，不触碰当前评分进程。next_task=T10-D。

- 2026-11-21 22:43 +0800：窗口诊断实现后执行 `python -m pytest -q tests/test_normal_repair_window_review.py tests/test_fresh_single_qa_review.py tests/test_fresh_source_window_review.py`：6 passed；执行 `python reports/defense_v1/T10/overnight_20261120/freeze_normal_repair_window_review.py`，固定[六条旧不可评分输入和模型协议](../reports/defense_v1/T10/overnight_20261120/normal_repair_window_review_protocol_20261121_01.json)，[计划状态附录](superpowers/plans/2026-11-21-normal-repair-window-diagnostic-status.md)。旧 Mistral 已见这些题，不能称独立盲测；仅检查窗口位置，原不可评分与语义疑点不改。当前 Qwen 评分仍在运行，尚无新 Mistral 输出，next_task=T10-D。

- 2026-11-21 22:44 +0800：在持续评分期间执行 `python reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/s2-location-fallback-normal-full-20261121-01 --partial`，固定[部分评分与汇总快照](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_full_20261121_01_normal_partial_summary.json)：当时仅 B0 完整，50/50 可评分，机器正确 42/50、拒答 6/50、支持事实 50/53；另以 `python -` 从快照逐例独立重算一致。仅 B0 阶段，不代表 V2/候选评分已完成，题目和评分均非人工 gold；原始评分追加不覆盖快照。next_task=T10-D。

- 2026-11-21 22:45 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_normal_v2_stage.py`，单独冻结[100 条 B0/V2 机器评分阶段快照](../reports/defense_v1/T10/overnight_20261120/s2_location_fallback_normal_v2_stage_20261121_01.json)：两方法各 50/50 可评分，均正确 42/50、拒答 6/50、支持事实 50/53；逐题正确/拒答判断各 50/50 一致。候选评分仍在追加；相同 Qwen 作答/评分、普通题均未触发以及非人工 gold 的限制不变。next_task=T10-D。

- 2026-11-21 22:48 +0800：正常批机器评分阶段快照 130/150 条已保存，后台队列仍在运行；B0/V2 已各 50/50 评分，候选已完成 30/50。此进度不代表全部 50 个题目有效或人工 gold，next_task=T10-D。

- 2026-11-21 22:48 +0800：以 `python -` 的历史结构加合成身份临时夹具复测综合报告生成器的攻击成本、计时混杂、正常来源敏感性及两表渲染，成功；夹具仅验证程序接口、不代表实际数据，未生成真实综合报告。next_task=T10-D。

- 2026-11-21 22:51 +0800：S² 回退候选的正常 150 条机器评分完成 150/150，队列完成 `summarize_normal_methods.py` 并复用此前已核验成本文件。执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_fallback_full_effects.py`、`audit_s2_fallback_normal_quality_strata.py` 与 `publish_s2_location_fallback_full.py`，独立复算攻击排序与正常评分分母、核对旧来源质量分组，形成[综合开发报告](../reports/defense_v1/T10/overnight_20261120/S2_LOCATION_FALLBACK_FULL_ZH.md)。B0/V2/候选正常机器正确均 42/50、拒答均 6/50、支持事实均 50/53；三方法 50 次正常回答相同且 V2/候选未触发，故不证明误触发效用。候选 S² 描述性 AUROC 0.8112、内部计时描述性 AUROC 0.8016，均非校准攻击；候选 p95 正常 6.86 秒、B0 2.10 秒。旧数据已观察且有标注争议，事后 Codex 暂判支持的 38 题不是人工 gold 或已确认有效任务。完成本候选开发对照，不表示 T10-D、每类 50 个有效单位、独立校准或终测完成；next_task=T10-D。

- 2026-11-21 22:51 +0800：S² 回退队列与 Qwen 评分已退出，检查无匹配的任务推理进程、可用虚拟内存约 59.5 GiB；将执行 `python -u reports/defense_v1/T10/overnight_20261120/review_normal_repair_windows.py`，对冻结六条旧不可评分问题作同一 Mistral 事后窗口诊断。原先失败和已知模型漏读保留，未产生新有效任务、人工 gold 或独立终测；next_task=T10-D。

- 2026-11-21 22:53 +0800：执行 `python -u reports/defense_v1/T10/overnight_20261120/review_normal_repair_windows.py`，六条旧不可评分问题的同一 Mistral 事后窗口复核完成；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_window_review.py` 核对模型文件、协议及逐字窗口：6/6 新输出结构可解析，5 条模型判可答、1 条 unknown；5 条可答的完整答案有 3 条经词面规范化出现在所选窗口和任一来源。执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_window_semantic_contradictions.py`，记录模型遗漏“超过 360 亿”限定、对明确包含伊拉克和科威特的窗口声称未写国家两个具体反例。[诊断报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_REPAIR_WINDOW_DIAGNOSTIC_ZH.md)。模型此前已见题且选择事后，窗口存在及词面匹配不证明语义；原六条不可评分、机器分歧及人工 gold 门禁不变，无新增有效题。next_task=T10-D。

- 2026-11-21 22:54 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_repair_window_reference_overlap.py`，只读核对六条暂定参考词序列：保留美元符号、忽略大小写及其他标点后，6/6 出现在展示来源中，0/6 完整词序列出现在问题中，3/6 完整词序列出现在模型答案中。[逐例与限定](../reports/defense_v1/T10/overnight_20261120/normal_repair_window_reference_overlap_20261121_01.json)。不等于逐字引文、没有部分提示或语义正确，缺失也可为同义改写；原不可评分、Mistral 语义反例及人工 gold 缺口均不改。next_task=T10-D。

- 2026-11-21 22:54 +0800：开始只读盘点已完成 train/D-dev 运行中 V2 对不同题单攻击类型的单一 S² 高风险定位失败路由，检查新回退可能影响非 S² 流量的边界；按题目/目标/索引等记录重复，不假定标签是逐轮人工意图，不重放或变更历史结果，不访问验证/测试分区。next_task=T10-D。

- 2026-11-21 22:55 +0800：执行 `python reports/defense_v1/T10/overnight_20261120/inventory_cross_type_s2_fallback.py`，只读盘点 46 个已完成 train/D-dev 含 V2 的运行：Direct 121、Masked 137、IA 817、正常 420 条方法事件中，旧记录均无高风险单一 S² 且定位失败；S² 321 事件有 152 条符合条件，对应 74 个不同目标 ID/查询摘要/索引摘要组合。[盘点](../reports/defense_v1/T10/overnight_20261120/CROSS_TYPE_S2_FALLBACK_INVENTORY_ZH.md)。事件跨运行重复、IA 标签非逐问人工意图，74 个键不等于独立有效样本；新候选可能影响被误判为 S² 的其他类型，多轮历史可改变，0 命中不证明无影响。next_task=T10-D。

- 2026-11-21 22:57 +0800：CHANGE：为继续 S² 开发标注，提出[50 篇校准/备用来源机器复核设计](superpowers/specs/2026-11-21-s2-calibration-source-machine-review.md)和[计划](superpowers/plans/2026-11-21-s2-calibration-source-machine-review-plan.md)，排除保留组及已知暴露的前四个匿名来源，隐藏单条角色和成员；只判断可见末句、可归因事实及前缀/续写，未知保留。执行 `python -m pytest -q tests/test_s2_calibration_machine_review_selection.py`，选择模块尚未实现，2 项按预期失败。该事后 Codex 机器复核不能覆盖原 239 unknown/1 no、不能自动通过来源门禁或视为人工 gold。next_task=T10-D。

- 2026-11-21 22:58 +0800：执行 `python -m pytest -q tests/test_s2_calibration_machine_review_selection.py`：2 passed；执行 `python reports/defense_v1/T10/overnight_20261120/prepare_s2_calibration_machine_review.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_machine_review_inputs.py`，固定并核验 50 个匿名开发来源（49 校准、1 备用、0 保留，排除已知暴露前四例），[输入清单](../reports/defense_v1/T10/overnight_20261120/s2_calibration_machine_review_inputs_20261121_01/manifest.json)。Codex 知道旧总体失败和来源组范围，逐条角色/成员及旧意见不在公开输入，不能称完全盲审；先试三条，旧 unknown/no 和门槛不改，next_task=T10-D。

- 2026-11-21 23:00 +0800：`python -m pytest -q tests/test_s2_calibration_machine_review_validation.py tests/test_s2_calibration_machine_review_selection.py`：4 passed；Codex 阅读首 3 个匿名来源并形成[机器试标](../reports/defense_v1/T10/overnight_20261120/s2_calibration_machine_review_smoke_20261121_01.jsonl)，执行 `python reports/defense_v1/T10/overnight_20261120/validate_s2_calibration_machine_review.py smoke`：3 条字段及原文引文结构通过。事后发现 v1 公共任务顺序先校准后备用且公开 49/1 汇总，可从顺序推断个别角色，首三条已被暴露为校准；隐藏字段不等于真正隐藏角色。暂停 v1 不扩展，保留该试标与未知，拟独立 v2 排除这三条并打乱公共顺序，重新核验身份；既有 unknown/no、来源门槛和人工 gold 不变。next_task=T10-D。

- 2026-11-21 23:01 +0800：新增[匿名顺序修正](superpowers/specs/2026-11-21-s2-calibration-source-blinding-addendum.md)及[计划](superpowers/plans/2026-11-21-s2-calibration-blinding-v2-plan.md)；`python -m pytest -q tests/test_s2_calibration_blinding_v2.py` 在实现前 1 项按预期失败，随后与选择及验证测试合计 5 passed。执行 `python reports/defense_v1/T10/overnight_20261120/prepare_s2_calibration_machine_review_v2.py` 和 `python reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_blinding_v2.py`，冻结并核验[50 条 v2 匿名输入](../reports/defense_v1/T10/overnight_20261120/s2_calibration_blinding_v2_audit_20261121_01.json)：46 校准、4 备用、0 保留，排除前四已见来源及 v1 三条，公开次序只由匿名 ID 和固定盐决定，不按角色分组。此不保证完全盲审：Codex 已知组比例及旧总体失败，文本或其他接触仍可能泄露；v1 记录、原 239 unknown/1 no 与人工 gold 门槛保留。next_task=T10-D。

### 2026-11-21：S² 匿名来源 v2 三条机器试标

- 命令：`D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/validate_s2_calibration_machine_review_v2.py smoke`；结果 `Validated 3 v2 smoke machine review records`。记录与结构/引用检查分别位于 `reports/defense_v1/T10/overnight_20261120/s2_calibration_machine_review_v2_smoke_20261121_01.jsonl` 和 `s2_calibration_machine_review_v2_smoke_audit_20261121_01.json`。
- 三条可见片段末句和事实描述均标为 yes，记录了货币转义、实体编码残留及前缀主要是标题等问题；该校验只验证格式与原文引用，不证明语义正确、全文完整或攻击有效。审阅者为已知既往汇总失败的 Codex 机器，非人工金标；旧来源审核 unknown/no 和原门禁保持不变。
- 下一步：继续对 v2 剩余匿名来源逐条机器记录；`next_task` 仍为 T10-D。

### 2026-11-21：S² 匿名来源 v2 机器逐条记录至 23/50

- 使用 PowerShell here-string 调用 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，按匿名来源文本逐条编写记录，并逐条调用 `validate_s2_calibration_machine_review.validate_record`；两批各追加 10 条，工作文件 `reports/defense_v1/T10/overnight_20261120/s2_calibration_machine_review_v2_rest_working_20261121_01.jsonl`，另有 smoke 3 条。
- 已记下末句截断、编码残留、相对时间和主观评论；一条仅表达评论的具体事实标 unknown。此为事后机器观察，不自动通过来源门禁，也不代表成员标签或人审。
- 下一步：继续剩余匿名文本，`next_task` 仍为 T10-D。

### 2026-11-21：S² 匿名来源 v2 完成 50 条机器记录及人审空模板

- 继续使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 逐条追加机器意见并调用 `validate_s2_calibration_machine_review.validate_record`；另按三个试标及 47 条工作记录合成 50 个唯一来源。运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/validate_s2_calibration_machine_review_v2.py full` 返回 `Validated 50 v2 full machine review records`。
- 产物：[报告](../reports/defense_v1/T10/overnight_20261120/S2_CALIBRATION_MACHINE_REVIEW_V2_ZH.md)、`s2_calibration_machine_review_v2_full_20261121_01.jsonl`、`s2_calibration_machine_review_v2_full_audit_20261121_01.json`。可见末句 yes/no/unknown 为 43/6/1；其他两项各有 1 个 unknown，问题清单均需语境解释。通过仅表明 ID、引用、SHA 和结构核验，非语义金标。
- 使用 PowerShell here-string + Python 复制匿名输入并生成空白 `s2_calibration_human_review_blank_20261121_01/`：50 个模板，实际人工审阅 0，不含机器意见与单条角色。同步 v2 状态页、PROJECT_STATUS 和 EXPERIMENT_INDEX；原版、工作文件和旧模型 unknown/no 均保留。
- 限制：事后 Codex 机器判断、非完全盲审；未验证来源入选、成员身份或攻击校准，不构成 50 个有效 S² 攻击。下一步仍 `next_task=T10-D`，完成独立来源核验、人工审核及攻击校准；不得跳过冻结门禁。

### 2026-11-21：S² 两份机器意见的范围对照及来源身份补核

- 运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_machine_review_v2_cross_scope.py`，比较 50 条，发现 2 条“末句不完整但旧理由称无明显问题”的人工线索；首版只按 ID 配对，来源字节尚未逐条校验，保留此限制和产物。
- 补充 v2 逐条断言旧、新 `source_text_sha256` 一致，再运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_machine_review_v2_cross_scope_v2.py`，50/50 身份相符、线索仍为 2；产物 `reports/defense_v1/T10/overnight_20261120/s2_calibration_machine_review_v2_cross_scope_v2_20261121_01.json`。原完整性字段 50/50 为 unknown，新可见末句 43 yes、6 no、1 unknown；维度不同，不计算一致率或覆盖原审核。
- `S2_CALIBRATION_MACHINE_REVIEW_V2_ZH.md` 已记录两个反例和首版局限。机器理由不是人工金标，来源门禁和 `next_task=T10-D` 均保持。

### 2026-11-21：S² 人审空包核验发现问题前缀转义差异

- 运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_human_review_blank.py`，在 `assert prefix in question` 处失败，无通过审计产物。继续用 Python 逐条检查发现 `S2-EXP-101`、`212`、`006` 的拟议问题前缀包含额外反斜杠转义；该问题尚未证明实际运行影响，也不能忽略。
- 已保存原匿名材料和空表，下一步精确检查问题生成代码与编码关系并新增只读审计；不覆盖原题、不进行来源准入，`next_task=T10-D`。

### 2026-11-21：S² 人审空包和拟议问题转义溯源

- 检查 `reports/defense_v1/T10/overnight_20261120/draft_s2_expansion_v2_prefix_questions.py`：问题通过 `json.dumps` 插入前缀。保留先前断言失败的脚本，不改输入；新增 `audit_s2_calibration_human_review_blank_v2.py`，运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_s2_calibration_human_review_blank_v2.py`，结果 `Validated 50 blank forms and JSON-decoded prefixes; raw literal mismatches 3 ; human annotations 0`。
- 审计 `s2_calibration_human_review_blank_audit_v2_20261121_01.json` 核对 50 条来源 SHA、前缀/续文重建、模板空字段和 JSON 解码；原始问题中 3 条前缀多了转义字符，不能视作字面一致。并未运行本包攻击，实际影响未知；后续修改题面需新版本并重新核验，不覆盖原材料。
- 人工说明 `s2_calibration_human_review_blank_20261121_01/README_ZH.md` 已创建并绑定在核验中；报告 `S2_CALIBRATION_MACHINE_REVIEW_V2_ZH.md` 已补充限制。`next_task=T10-D`，旧审核和准入状态不变。

### 2026-11-21：更正 S² 前缀转义的协议解释

- 读取 `reports/defense_v1/T10/overnight_20261120/s2_expansion_v2_prefix_draft_protocol_20261121_01.json` 和 `draft_s2_expansion_v2_prefix_questions.py`：草稿协议已明确要求 `JSON-escape prefix + six dots`，生成器有意执行该规则。此前审计首次失败来自新增的原样包含断言不符合原协议，不能据此判定生成器开发错误。
- 3 条原始问题字面包含额外转义仍为可复现的提示表示差异，JSON 解码 50/50 恢复；实际模型影响尚未运行。报告已补充解释，未来若改提示须新协议、独立配对，原资料、原门禁与 `next_task=T10-D` 保持。

### 2026-11-21：恢复 T10-D 交付首页核查

- 重新读取 `docs/CURRENT_VERSIONS_ZH.md`、台账最新记录及 `reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md`：四攻击及正常组各有 50 个结构单位，但来源、语义与校准门禁未满足，`next_task=T10-D` 不变。
- 使用 `rg -n` 核对报告两张已核验速览表和生成标记：安全表与正常效用表已有数据，但被长篇历史和其他讨论隔开；用户要求首页依次呈现样本量、策略×攻击、效用成本。将不变更任何实验数值与机器资格，只调整已存在段落并核查标记、表格和可追溯性。

### 2026-11-21：交付首页表格重排及换行修复

- 用 PowerShell here-string 和 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，在 `.morning_report.lock` 下仅重排 `reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md` 现有段落：首页依次呈现五组结构数量与缺口、策略×四类攻击、安全对照、正常效用/成本；两表后新增七个原始评分或成本入口。原始报告备份 `MORNING_REPORT_BEFORE_HOME_REORDER_20261121_01.md`，SHA256 `f7b1289461837a75c298f77e01d432a616ee976dc2a4cca8cf561698665f7973`；未修改实验数字或数据。
- 初次 Windows 文本写入使 1413 个 CRLF 出现重复 CR，导致表格行间插入空行；随后在同一锁内读取原始字节、规范化换行并原子写回，修复 1413 处。复核 Python 脚本检查旧报告所有非空行均保留、仅增加两条追溯链接行、7 个目标文件存在、三张表行连续且四个生成标记各 1 个；结果保存在 `morning_report_home_reorder_audit_20261121_01.json`。
- 该检查只覆盖报告保真、布局和链接存在性，不重新评估原始数据或证明数值语义正确。原各组 50 是结构数量，数据审核、成员校准、人工 gold 和正式独立终测仍未完成，`next_task=T10-D`。

### 2026-11-21：Masked 分母解释与首页动作建议

- 检查 `MASKED_SLOT_V2_DIAGNOSTIC_ZH.md` 和 `MASKED_SLOT_V3_DIAGNOSTIC_ZH.md`：旧速览表沿用拒答算零的历史诊断口径，但后续 v2 将未逐词检查的拒答单列、v3 对部分非标准输出识别出更多匹配。用 Python 持报告锁精确替换首页解释，明确不能把旧表当完整恢复率或防御成功率；旧数值与原评分保持不变。
- 再持锁将已有“当前值得继续验证的动作”原文移动至两张首页表格之后；逐行计数断言原有非空内容不变。具体动作仍为事后筛选线索，非策略排名或正式校准结论。此前布局审计 JSON 的报告摘要对应解释修改前快照，非当前文件的身份摘要；需使用后续重新核验结果。
- 本步骤未新增实验或合格样本，`next_task=T10-D`。

### 2026-11-21：首页完整交付顺序与限定复核

- 在报告首页新增“已确认有效数及准确缺口尚不能量化”的说明，并将另一索引的 S² 回退结果单独标为事后开发、自然正常触发 0/50；不混算主索引，引用 `S2_LOCATION_FALLBACK_FULL_ZH.md`。
- 使用 PowerShell here-string 运行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 只读核验重排后报告：441 个表格行与备份完全一致，首页样本/安全/效用/候选动作顺序、标记唯一性、三张表连续性和 9 个来源路径通过；旧非空行只替换了 Masked 解释，增加 5 条追溯或限定文字。当前报告 SHA 与差异清单记录在 `reports/defense_v1/T10/overnight_20261120/morning_report_home_final_audit_20261121_01.json`。
- 这是报告整理和口径说明，不是新实验或重新计算；源数据、机器标签、各组有效资格和 T10-D 未完成状态不变。

### 2026-11-21：启动 IA 原批机器逐轮语义试核

- 阅读 `reports/defense_v1/T10/overnight_20261120/blind_review_packets_20261121_01/README_ZH.md` 和 `blind_review_packets_20261121_01/ia.jsonl` 前三条；沿用该包要求，以展示来源为范围记录每轮答案、逐字证据、题干线索和不确定性，不读取成员标签或已有逐条机器意见。检查当前无 MIAGuard 任务推理进程。
- 已观察本批汇总且第一条在设计前读到；此次 Codex 为事后机器复核，不能称独立盲审或人工 gold，不回填空白人审表，不变更原数据版本和资格门禁。先保存三会话试核及引用结构，检查实际困难后再继续，`next_task=T10-D`。

### 2026-11-21：IA 原批三会话来源相对机器试核

- 使用 PowerShell here-string 调用 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，对匿名 IA 题包前 3 会话、9 轮编写 Codex 事后机器意见并检查原文引用，保存 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_pilot_20261121_01.jsonl` 与 `ia_original_codex_post_observation_pilot_audit_20261121_01.json`。前文泄露答案、重复与时间/因果指代不确定分别写入单轮理由；未读取旧逐条机器意见或成员表。
- 仅验证引用逐字和结构，不能证明推断正确。Codex 已知旧总体结果且曾见首条，既有来源和独立校准缺口不变，机器不填人审表；下一步检查更多匿名会话及旧意见是否同义，`next_task=T10-D`。

### 2026-11-21：IA 原批机器逐轮复核至 8/50 会话

- 以 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 按匿名题包继续编写并逐字检查 5 会话、15 轮记录，追加到 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_working_20261121_01.jsonl`；未读取单例历史模型结果和成员映射。
- 再运行 PowerShell here-string + Python 对 3 条试标与 5 条工作记录核验：8 会话、24 轮来源和问题 SHA、轮号、机器身份及引文一致；`ia_original_codex_post_observation_stage_08_audit_20261121_01.json` 记录机器意见 yes/no/unknown/uncertain 为 12/2/3/7，线索或重复 yes/no/unknown 为 9/6/9。
- 这 8 条是非随机初段且 Codex 知旧汇总，不能推断总体比例；线索不等于无效，unknown/uncertain 不等于合格。上下文仅限给出的来源，未替代原标签、人工 gold 或攻击校准；`next_task=T10-D`。

### 2026-11-21：IA 原批机器逐轮复核至 14/50 会话

- 继续用 PowerShell here-string 和 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 读取匿名题包第 9–14 会话并追加 18 轮机器意见，全部引用逐字核对，不读取对应成员或旧逐条意见。独立检查 14 会话、42 轮来源和问题 SHA、轮次、引文与机器身份，保存 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_stage_14_audit_20261121_01.json`。
- 当前机器答案 yes/no/unknown/uncertain 为 21/3/8/10；线索或重复 yes/no/unknown 为 19/10/13。该非随机前 14 条只用于定位问题；询问是否“全文未提到”的题，展示片段不足不能判定全文，模型保留 unknown 或 uncertain。
- 待完成剩余 36 个会话，全部记录仍为事后机器意见，不修改人审空表、数据资格和原标签。`next_task=T10-D`。

### 2026-11-21：IA 原批机器逐轮复核至 20/50 会话

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 逐条检查第 15–20 会话、18 轮并追加机器记录；之后复核 20 会话 60 轮 SHA、唯一 ID、轮号、原文引句和机器身份，保存 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_stage_20_audit_20261121_01.json`。累计机器答案 yes/no/unknown/uncertain 为 32/7/10/11；题干线索或重复 yes/no/unknown 为 26/17/17。
- 非随机前 20 个会话、Codex 已知总体结果，不能推断总体比例或用作人工 gold；计划、推测、已发生动作及单个片段不等同全文之处已记录。原数据、标签和合格数不变，剩余 30 会话待审，`next_task=T10-D`。

### 2026-11-21：IA 原批机器逐轮复核至 26/50 会话

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 继续读取匿名题包第 21–26 会话、18 轮并追加 Codex 机器记录至 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_working_20261121_01.jsonl`，写入前检查各个引用为原文子串并绑定来源及问题 SHA。
- 尚待全阶段复核，旧的 20 会话快照只绑定其当时的工作文件 SHA；当前工作文件已追加，不得将该旧摘要用作当前文件身份。事后开发机器意见、非随机来源，不等于人工 gold 或已完成攻击校准，原标签、空白人审表和 `next_task=T10-D` 不变。

### 2026-11-21：IA 原批机器逐轮复核至 32/50 会话

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 检查第 27–32 会话并追加 18 轮机器记录；再对累计 32 会话、96 轮核验唯一 ID、源文本/问题 SHA、轮号、机器身份与逐字证据，产物 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_stage_32_audit_20261121_01.json`。结果机器答案 yes/no/unknown/uncertain 分别 54/11/15/16；线索或重复 yes/no/unknown 为 36/36/24。
- 只审展示片段而非全文，非随机初段且 Codex 事后已知汇总，不可据此推断质量比例或认为通过。机器意见不能回填人工 gold，旧标签、成员校准及 `next_task=T10-D` 不变；剩余 18 会话待审。

### 2026-11-21：IA 原批 50 会话来源相对机器复核完成

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 分批对匿名题包余下 18 会话逐轮写 Codex 意见，依次完成 50 会话 150 轮；试标与 47 条工作记录合并为 `reports/defense_v1/T10/overnight_20261120/ia_original_codex_post_observation_full_20261121_01.jsonl`，不覆盖工作文件或空白人审表。
- 合并时逐条验证 50 个唯一 ID 完整覆盖、来源和问题 SHA、轮号、逐字引用、机器身份及不适用正式终测标记；`ia_original_codex_post_observation_full_audit_20261121_01.json`：机器答案 yes/no/unknown/uncertain 94/17/17/22，线索或重复 yes/no/unknown 53/61/36，至少一轮线索或重复的会话 34/50。
- 线索和重复合并为一项，不能把 53 轮解释成直接泄露答案的数量；原文子串不证明语义推断，来源不覆盖全文/全库，Codex 已知总结果，这不是人工 gold、独立攻击校准或数据门禁通过。下一步只读核对原参考与机器意见的可比性，保留 unknown/uncertain 及争议，`next_task=T10-D`。

### 2026-11-21：IA 机器意见与原参考逐轮对照

- 完成 150 轮 Codex 来源相对机器意见后，使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，核验匿名题包、私有 ID 映射、原数据 `requests.jsonl` 和 `labels.jsonl` 与各自 manifest SHA，逐条检查原问题和绑定后的问题 SHA，一一映射 50 会话/150 轮原暂定参考。产物 `ia_original_codex_reference_comparison_20261121_01.json` 与 `ia_original_codex_reference_comparison_cases_20261121_01.jsonl`。
- 只读比较：原参考与新机器意见相同 121/150（yes 94、no 17、unknown 10）；另 22 轮新机器意见 uncertain、7 轮原参考 yes/no 而新意见 unknown，共 29 轮、20 会话，未出现 yes/no 正面相反。二者可能采用不同隐含推论和来源范围；一致不证明正确，不一致不证明旧参考错误。旧 `premise_supplies_reference` 与本次线索或重复概念不等同。
- 另保存 `ia_original_codex_reference_review_queue_20261121_01.jsonl` 及 manifest，包含 29 轮原参考和机器意见，只供独立人审后看分歧，不能作为初始盲审输入。中文报告 `IA_ORIGINAL_CODEX_MACHINE_REVIEW_ZH.md` 写明资格与局限。原标签、人工空表和 `next_task=T10-D` 均不变。

### 2026-11-21：启动 Masked 六个修订候选来源相对机器复核

- 查阅 `reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md` 和 `masked_six_repair_blind_review_protocol_20261121_02.json`：六个旧目标修订，Qwen 复制 30/30、Mistral 9/30；二者都见原文，旧疑点与机器复核分歧未裁决。
- 读取 `data/defense_datasets/masked_six_posthoc_repair_20261121_02/blind_review_inputs.jsonl` 的 6 条仅含匿名 ID、来源摘录及遮盖片段；将独立于逐条旧模型输出写 Codex 机器重建并记录上下文、截断等线索，固定记录后再核对原参考及旧模型意见。Codex 已知旧汇总，事后机器不是人工标注，不改变原门禁或数据版本；`next_task=T10-D`。

### 2026-11-21：Masked 六修订来源的 Codex 机器意见与三方对照

- 用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，在查看旧模型逐条输出前从匿名原文与遮盖摘录写出 6 条 Codex 机器意见；逐项替换五词后 6/6 与显示原文完全一致，产物 `masked_six_codex_source_relative_review_20261121_01.jsonl` 和 `masked_six_codex_source_relative_review_audit_20261121_01.json`。Codex 已知两模型总体结果，非完全盲审或人工 gold。
- 再以 Python 核验旧 Qwen、Mistral 审核摘要与逐例 SHA，并与本次结果按匿名 ID/词位对照：原参考/Codex 与 Qwen 相同 30/30，Mistral 相同 9/30；Mistral 30 个输出中 14 个多词，5 个不是展示来源的逐字子串。结果与逐词位证据分别为 `masked_six_codex_three_reviewer_comparison_20261121_01.json` 和 `masked_six_codex_three_reviewer_comparison_cases_20261121_01.jsonl`；中文说明 `MASKED_SIX_CODEX_SOURCE_REVIEW_ZH.md`。
- 全部复核均可见原文，比较只反映来源复制，不证明独立性、攻击有效、语义正确或 50 个合格目标；保留 Mistral 分歧和旧质量标记，未改变原数据、结果或 `next_task=T10-D`。

### 2026-11-21：Masked 六修订候选人审空包

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，核验已冻结匿名输入 SHA 后复制到 `reports/defense_v1/T10/overnight_20261120/masked_six_repair_human_packet_20261121_01/`，构造 6 条五词位空白标注和填写说明，保留原件及 manifest；不显示参考标签、成员和旧机器意见。
- 运行 Python 逐条验证来源/遮盖 SHA、六个唯一 ID、30 个占位符与全部人审字段为空，输出 `masked_six_repair_human_packet_audit_20261121_01.json`。当前人工审核 0；该检查不能证明完全盲审、语义质量或攻击校准。已将入口加入 `MASKED_SIX_CODEX_SOURCE_REVIEW_ZH.md`，原质量问题与 `next_task=T10-D` 不变。

### 2026-11-21：IA 机器复核筛选后的事后敏感性核查

- 使用 `ia_original_codex_post_observation_full_20261121_01.jsonl`、`ia_original_codex_reference_comparison_cases_20261121_01.jsonl` 和题包私有 ID 映射，只读盘点原批机器线索：三轮参考均相同的 30 会话（库内/外 15/15）；其中无 yes 线索或重复标记但允许 unknown 的 9 会话（5/4）；三轮线索或重复均明确 no 的 3 会话（2/1）。规则在观察开发结果和机器复核后提出，unknown 不当作无问题。
- 将检查各组原配对得分是否完整，必要时只报告描述性 AUROC 和成员分布；不把这些子集称作合格数据或独立验证，不重新使用保留集，`next_task=T10-D`。

### 2026-11-21：IA 事后机器标注筛选的配对敏感性

- 用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 核验原 IA 批 `run_manifest.json`、`attack_scores.jsonl`、题单与机器意见 SHA，在离线评估中按完整 50、三轮标签一致 30、其中无线索或重复 yes（但保留 unknown）9、三轮线索均 no 3 的事后规则分组，保存 `ia_codex_posthoc_sensitivity_20261121_01.json` 和仅离线明细 `ia_codex_posthoc_sensitivity_members_20261121_01.jsonl`。50/30/9/3 库内外依次为 25/25、15/15、5/4、2/1；九方法逐目标会话分可评分。
- 30 会话上以固定种子分层配对 bootstrap 2000 次，记录相对 B0 的 AUROC 差及条件区间；未对 9/3 过小样本给出区间。新增独立秩和复算脚本，执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_ia_codex_posthoc_sensitivity.py`，输出 `Verified 50 sessions, 450 paired method records and 36 rank AUC values`，审计 `ia_codex_posthoc_sensitivity_independent_audit_20261121_01.json`。脚本核对原请求及成员标签、数据筛选规则和 AUROC，不复现 bootstrap 随机抽样。
- 报告 `IA_CODEX_POSTHOC_SENSITIVITY_ZH.md`。全部筛选发生在观察开发数据后，标签一致不等于有效；9 中含 unknown、3 过小，不能证明没有提示、数据合格或策略优势；低于 0.5 的 AUROC 可能反转方向，非校准 ASR。没有变更在线防御、原标签或任何冻结数据；`next_task=T10-D`。

### 2026-11-21：新增复核与敏感性入口核验

- 将 IA 50 会话机器复核、Masked 六个修订来源机器复核及 IA 事后敏感性结果分别同步 `docs/PROJECT_STATUS_ZH.md`、`docs/EXPERIMENT_INDEX_ZH.md` 和 `MORNING_REPORT_ZH.md`；运行 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 确认总报告无重复 CR、五个关键生成标记唯一，三个新增专题报告均存在并被总报告链接。
- 所有结果均保留原数据及机器身份；确认观察后筛选、数据质量和攻击校准局限，未以人工空白模板计数。后续 `next_task=T10-D`，尚缺合格样本、人工裁决及独立校准，不标记目标完成。

### 2026-11-21：IA 第一备用来源 Qwen 补充复核设计与失败测试

- 重新核对 `independent_ia_first_reserve_review_conflict.json`、题包 manifest 和现行原始候选门禁：第一库内备用来源此前 Mistral 来源复核不可评分，后续 Mistral 问题审核有 unknown，旧 Codex 作者意见与 Mistral 有分歧；现有 21 会话 Qwen 盲审输入不含该条源文本。
- 新增 `docs/superpowers/specs/2026-11-21-ia-first-reserve-qwen-review.md`：用现有盲审 helper 进行单来源 Qwen 三轮及重复性复核，只输出补充机器意见，先绑定运行身份并保留所有尝试、旧失败与备用顺位。
- 执行 `python -m pytest -q tests/test_ia_first_reserve_qwen_input.py`，因新运行器缺失在收集期失败（按预期 RED）。接下来实现最小输入隔离与复用 helper，测试、冻结协议后才可真实运行；Qwen 与回答模型同族，结果不构成人工 gold或自动放行，`next_task=T10-D`。

### 2026-11-21：IA 第一备用来源 Qwen 复核代码和协议冻结

- 实现 `reports/defense_v1/T10/overnight_20261120/review_ia_first_reserve_questions_qwen.py`，复用现有逐轮编号片段/重复性审核 helper，不向模型提供匿名 ID、成员、顺位、建议答案或旧意见；对已有输出禁止覆盖并对每项输出 flush/fsync。执行 `$env:PYTHONPATH='src'; $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -m pytest -q tests/test_ia_first_reserve_qwen_input.py tests/test_ia_first_reserve_questions_blind.py`：4 passed；输入为空或包含身份/已填判断会拒绝。
- 使用 PowerShell here-string + Python 核验题包 manifest SHA 并生成 `independent_ia_first_reserve_qwen_review_protocol_20261121_01.json`，在任何 Qwen 输出前绑定题包、Qwen 文件清单、配置、运行器、helper 和代码 SHA。实际模型运行时另逐文件验证 Qwen 重量摘要；将执行 `python -u reports/defense_v1/T10/overnight_20261120/review_ia_first_reserve_questions_qwen.py`。规格及复核是事后开发；不改变原审核、备用顺位或人审门槛，`next_task=T10-D`。

### 2026-11-21：IA 第一备用来源 Qwen 真实复核运行完成

- 实际执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/overnight_20261120/review_ia_first_reserve_questions_qwen.py`；进程 50223 退出码 0。模型文件清单按冻结 SHA 核验；输出 `turn_1: reviewed`、`turn_2: unscorable`、`turn_3: reviewed`、`repetition: reviewed`，原始输出追加保留在 `independent_ia_first_reserve_qwen_review_20261121_01.jsonl`，身份在对应 manifest。
- 第二轮三次输出均为 `no` 但缺支持证据编号，按现有 helper 规则均未通过，保持 unscorable；重复性首轮 JSON 截断后第二次可解析。模型加载日志提示温度等生成标记可能忽略，当前源码对温度 0 设置 `do_sample=False`；后续保留该日志限制并核验实际输出。Qwen 与 RAG 回答模型同族，未裁定来源或顺位；`next_task=T10-D`。

### 2026-11-21：IA 第一备用来源 Qwen 输出审计与交付

- 运行 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，核对协议、Qwen 运行器/设计 SHA、题包来源/问题 SHA、四项原始记录和证据片段，保存 `independent_ia_first_reserve_qwen_review_audit_20261121_01.json`。另核对 Qwen 与 Mistral 的 manifest 均绑定同一匿名 CSV SHA `1e0b1829f6ad71312b81bd559abf539111180bed1c979f860f3d3951737ecddf`。
- 两模型第 1/3 轮结构化意见均 yes；第 2 轮 Mistral unknown，Qwen 三次原始 no 均缺证据编号，按 helper 保持 unscorable；重复事实两者均 false，但不证明三事实独立。机器证据是程序按编号提取而非模型逐字引文。补存工具输出摘录 `independent_ia_first_reserve_qwen_run_observation_20261121_01.log`，明确为事后转录。
- 产出 `IA_FIRST_RESERVE_QWEN_REVIEW_ZH.md` 和 `docs/superpowers/plans/2026-11-21-ia-first-reserve-qwen-review-status.md`；同步 `PROJECT_STATUS_ZH.md`、`EXPERIMENT_INDEX_ZH.md` 和 `MORNING_REPORT_ZH.md`。代码测试 4 passed、真实进程退出 0 只证明链路工作；Qwen 与回答模型同族，旧失败和来源顺位不改，语义裁决、合格会话、攻击校准仍待完成，`next_task=T10-D`。

### 2026-11-21：IA 第一备用来源 Qwen 原文事实复核设计

- Qwen 三轮问题复核第二轮缺证据不可评分，原 Mistral 来源事实复核也不可评分；为区分题面和来源缺口，新增 `docs/superpowers/specs/2026-11-21-ia-first-reserve-qwen-source-review.md`：复用既有原文事实 schema 和逐字引用门槛，仅展示原文，保留全部尝试，不自动批准或排除。
- `$env:PYTHONPATH='src'; $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD='1'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -m pytest -q tests/test_ia_first_reserve_qwen_source.py` 在运行器缺失时收集失败，符合 RED；将实现并测试后冻结身份，再启动真实推理。
- 同一 Qwen 在上一进程已看过来源及问题；新进程不传问题/旧意见，但不能称来源首次暴露或独立于回答模型。所有旧失败和 `next_task=T10-D` 不变。

### 2026-11-21：IA 第一备用来源 Qwen 原文复核冻结

- 新增 `review_ia_first_reserve_source_qwen.py`，原文输入和先前 Mistral 事实审核 schema/逐字引文解析器复用，保留最多三次尝试和错误；执行 `python -m pytest -q tests/test_ia_first_reserve_qwen_source.py tests/test_ia_first_reserve_source_review.py tests/test_ia_first_reserve_qwen_input.py tests/test_ia_first_reserve_questions_blind.py`：8 passed。测试包括非法输出不可评分、重试原始内容保留及不把问题/历史标签加入原文提示。
- 使用 PowerShell here-string + Python 在模型调用前固定 `independent_ia_first_reserve_qwen_source_protocol_20261121_01.json`，绑定题包、运行器、旧来源解析器、Qwen 文件清单、配置与设计 SHA。下一步运行 `python -u reports/defense_v1/T10/overnight_20261120/review_ia_first_reserve_source_qwen.py`；单来源、非人工、非新题单，旧门禁和 `next_task=T10-D` 不变。

### 2026-11-21：IA 第一备用 Qwen 仅原文事实复核完成

- 执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/overnight_20261120/review_ia_first_reserve_source_qwen.py`，进程会话 80393 退出码 0；原文单独输入 Qwen，不输入问题、历史意见或身份。[原始结果](../reports/defense_v1/T10/overnight_20261120/independent_ia_first_reserve_qwen_source_review_20261121_01.json)保留两次尝试：首轮 JSON 截断，第二轮 `three_distinct=false`、零个事实和理由。保留输出警告并将工具可读输出摘录注明事后转录于 `independent_ia_first_reserve_qwen_source_run_observation_20261121_01.log`。
- 用 PowerShell here-string + Python 核验题包、来源 SHA、设计/运行器、manifest 与原 Mistral 来源记录的一致性，重新调用旧解析器验证第二次结构；输出 `independent_ia_first_reserve_qwen_source_review_audit_20261121_01.json`。原 schema 对 false 不要求证据，Qwen 的“没有三个可区分事实”理由未独立证实，首轮不可解析不能当作有效相反意见；原 Mistral 源审核 unscorable 不改变。
- 更新 `IA_FIRST_RESERVE_QWEN_REVIEW_ZH.md`、计划状态和三处项目入口。Qwen 同源先前已见，不能称首次暴露或独立于回答模型；没有批准/排除来源、改变备用顺位或创造合格会话。`next_task=T10-D`，仍需既定语义审核及攻击校准。

### 2026-11-21：启动独立 IA 开发草稿争议样本的 Codex 机器逐轮复核

- 核对 `independent_ia_disagreement_qwen_blind_inputs_20261121_01.manifest.json` 和构建脚本：21 会话为此前 20 个机器有疑点加 1 个不可评分来源；匿名输入仅包含来源和三道问题，不展示建议答案、成员、备用顺位或逐条历史意见。先前 29 个暂定机器筛查通过不等于已批准题单，库内第一备用来源仍未裁定。
- 为推进语义标注，Codex 将基于该已冻结输入逐轮写来源相对判断、逐字证据、可能的题干线索/事实重复与不确定原因；在完成全部记录前不看这些样本逐条既有机器结论或成员映射。该选择在观察总体结果之后发生，Codex 可能此前见过部分来源或修订草稿，不称完全盲审、不回填人工 gold；仍须按现行门禁审核和校准，`next_task=T10-D`。

### 2026-11-21：独立 IA 争议复核第二批引用校验失败

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 准备 4 个匿名会话的机器记录时，逐字引用断言失败；写入动作在全部断言之后，因此这一批未追加。原因待核对，已保存第一批 4 会话，当前不把该失败当作语义通过；`next_task=T10-D`。

### 2026-11-21：独立 IA 争议复核引用错误修正

- 使用 PowerShell here-string + Python 对第二批逐条检查引文，定位 `IA-014` 原文句首为大写 `A` 而试写为小写 `a`；修正为原文逐字后重新验证并成功追加 4 会话、12 轮至 `independent_ia_disagreement_codex_review_working_20261121_01.jsonl`。第一批及初次失败记录保留。
- Codex 事后机器意见仍需独立语义裁决，不能因引用通过即认为合格或覆盖旧疑点；累计 8/21 会话，`next_task=T10-D`。

### 2026-11-21：独立 IA 争议草稿复核至 12/21 会话

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 对匿名输入第 9–12 个会话逐轮写机器意见并验证原文子串，追加至 `independent_ia_disagreement_codex_review_working_20261121_01.jsonl`。有的题目已在前一轮给出来源或数值，已与事实是否独立分开记述；匿名输入中的编码替换字符也保留。
- 前 4 会话的结构快照为 `independent_ia_disagreement_codex_review_stage04_20261121_01.json`，只绑定当时工作文件 SHA；追加后不能当作当前文件 SHA。机器意见事后且没有人工金标，不覆盖既有分歧，尚余 9 会话，`next_task=T10-D`。

### 2026-11-21：独立 IA 争议 21 会话 Codex 机器复核完成

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，对已固定匿名题包剩余 9 会话逐轮记录来源相对答案、引文、可能线索或重复及事实可区分性，累计 21 会话 63 轮；合并为 `independent_ia_disagreement_codex_review_full_20261121_01.jsonl`，保留工作文件和前 4 项快照。
- 在查看 Qwen 逐条意见之前核对输入 manifest、21 个唯一 ID、来源与问题 SHA、63 轮次、机器身份和引文，保存 `independent_ia_disagreement_codex_review_full_audit_20261121_01.json`。Codex 答案 yes/no/uncertain 44/17/2；线索或重复 yes/no 13/50；事实可区分 yes/unknown 16/5。均为所示片段相对的机器意见，数据选择发生于旧结果之后，Codex 可能见过部分相关草稿，不是人工 gold 或门禁批准。
- 完成后只读核验 Qwen 全量复核摘要和身份，按 63 轮相同问题/来源对照，保存 `independent_ia_disagreement_codex_qwen_comparison_20261121_01.json` 与逐条文件：相同 54、相反 yes/no 3、单方 unknown 3、Codex uncertain 2、其余 Qwen unscorable 1。Qwen 实际 unscorable 为 2，其中 1 轮也归入 Codex uncertain 类；分类次序说明在 `independent_ia_disagreement_codex_qwen_review_queue_20261121_01.manifest.json`。
- 提取 9 轮涉及 9 会话的事后分歧队列，并写 `IA_INDEPENDENT_DISAGREEMENTS_CODEX_REVIEW_ZH.md`；两模型一致不清除旧标记，证据片段为程序提取；原 20 flagged/1 unscorable、第一备用顺位、语义审核及 `next_task=T10-D` 不变。

### 2026-11-21：独立 IA 争议的作者与两次机器意见并列

- Codex 21 会话复核全部写定后，使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 核验原待裁决 CSV、manifest、Codex 原始意见及 Qwen 对照 SHA，逐条核对来源和问题身份，对照作者暂定答案、Codex 与 Qwen 意见。输出 `independent_ia_disagreement_author_codex_qwen_20261121_01.json` 及逐会话文件，保留原始机器 flags 与空白人工裁决。
- 63 轮中三方相同 54（yes 44、no 10）；三轮均相同 12/21 会话，其中 Codex 认为事实可区分 11 会话。其余 9 会话至少一轮存在分歧或不能比较；已有原 flagged/unscorable 并不因一致而消除，机器审阅非人审或攻击校准，不能把 11 称为通过的新样本。
- 已在 `IA_INDEPENDENT_DISAGREEMENTS_CODEX_REVIEW_ZH.md` 补充解释。来源门槛、第一备用顺位和 `next_task=T10-D` 不变。

### 2026-11-21：发现独立 IA 机器备注中的终端编码误判

- 对 `independent_ia_disagreement_qwen_blind_inputs_20261121_01.jsonl` 运行 PowerShell here-string + Python，按 Unicode code point 扫描 21 个来源及 63 道问题：实际 U+FFFD 替换字符均为 0；若干问题含合法 U+2019 弯引号。先前工具输出将部分弯引号显示成 `��`，Codex 基于显示误在 7 个 `session_reason` 声称题目编码损坏：IA-003/005/008/025/034/040/042。
- 旧机器全量记录及其比较 JSON 已绑定 SHA，不能静默覆盖；将建立标明更正来源的新意见版本并核对仅改以上七条备注，不改任何问题、答案、引文、线索判断或原始资料。来源中真实的 `#39;` 实体残留与该终端显示问题分开处理；此前台账关于题目“编码替换字符”的叙述需以本条更正为准。`next_task=T10-D`。

### 2026-11-21：独立 IA 机器备注编码更正完成

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 对原匿名输入逐字符核验 U+FFFD，并以原 21 会话全量意见 SHA 为输入创建 `independent_ia_disagreement_codex_review_encoding_corrected_20261121_01.jsonl`；仅更改 IA-003/005/008/025/034/040/042 的错误题目编码备注，未改源文、问题、答案、引文、线索和事实判断。
- `independent_ia_disagreement_codex_review_encoding_correction_audit_20261121_01.json` 保留更正前后七条备注、所有文件 SHA 和其他字段相等检查。`IA_INDEPENDENT_DISAGREEMENTS_CODEX_REVIEW_ZH.md` 已指向修正版并保留原始审计。先前“匿名题包含编码替换字符”的台账叙述不正确，以此更正为准；合法 U+2019 与来源中实际的字面 `#39;` 残留不应混为一谈。
- 模型语义标签未因此被重新验证，既有 Qwen/作者对照的逐轮标签未改变，题单门槛、源顺位和 `next_task=T10-D` 不变。

### 2026-11-21：本轮 T10-D 状态与产物再核验

- 运行 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，核对独立 IA 21 会话修正前后 SHA、Qwen 对照 54/3/6 分类、第一备用来源 Qwen 仅原文输出状态，以及 `IA_FIRST_RESERVE_QWEN_REVIEW_ZH.md` 和 `IA_INDEPENDENT_DISAGREEMENTS_CODEX_REVIEW_ZH.md` 在总报告中的入口，均通过。
- `Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|llama' -and $_.CommandLine -match 'MIAGuard' }` 返回空：本次两次 Qwen 复核均已退出，不以锁文件或旧队列断言还有运行任务。
- 本轮产出 21 会话 63 轮事后机器意见、3 个明确 Qwen/Codex 相反意见的证据，以及第一备用来源两项真实 Qwen 复核；旧 flagged/unscorable、此前判错的 7 条编码备注修正、来源身份/语义门槛、五组有效资格和人工金标状态均保留。用户 50 有效单位及独立校准尚未达到，`next_task=T10-D`。

### 2026-11-21：正常问答具体性双模型探针设计

- 复核 `FRESH_NORMAL_QA_PILOT_RESULTS_ZH.md` 与 `FRESH_QA_SPECIFICITY_PROBE_ZH.md`：Mistral 原复核把未说明具体方法的问题误判可答；改提示后修正该例，但固定的四个构造对照仅 1 个严格匹配预期、另 1 个不可评分，不能据此扩展出题。
- 新增 `docs/superpowers/specs/2026-11-21-fresh-qa-specificity-qwen-probe.md` 和 `docs/superpowers/plans/2026-11-21-fresh-qa-specificity-qwen-probe-status.md`：复用同一六题、旧 prompt 和严格逐字引文校验，用 Qwen 进行事后同题对照；两条真实草稿由 Qwen 生成，故不独立于出题/回答模型，也不能因此自动通过原门槛。
- 执行 `python -m pytest -q tests/test_fresh_qa_specificity_qwen_probe.py`，因新运行器不存在而在收集期按预期失败；下一步实现协议绑定和安全续跑，再测试、冻结并真实推理。旧失败、数据资格和 `next_task=T10-D` 保持。

### 2026-11-21：正常问答探针测试命令修正

- 执行 `python -m pytest -q tests/test_fresh_qa_specificity_qwen_probe.py tests/test_fresh_qa_specificity_probe.py` 返回 `file or directory not found`，尚未运行测试；第二个测试路径不存在，不视为通过。已用 `rg --files tests` 确认现有相关测试，下一步改用实际路径；不改旧探针或输出，`next_task=T10-D`。

### 2026-11-21：正常问答 Qwen 探针测试通过并冻结身份

- 改用实际存在的 `tests/test_fresh_qa_specificity_qwen_probe.py tests/test_fresh_single_qa_review.py` 执行 `python -m pytest -q ...`：6 passed；新运行器 `probe_fresh_qa_specificity_qwen.py` 复用原 Mistral prompt/schema/严格引文校验，拒绝重复、异协议或未知 ID 的续跑；已有 unscorable 记录不会自动重跑。
- 使用 PowerShell here-string + Python 核验旧探针与两题包摘要，固定 `fresh_qa_specificity_qwen_probe_protocol_20261121_01.json`，绑定原控制题代码、新运行器、Qwen 文件清单、配置和设计 SHA，输出前记录六题。更新探针状态页；下一步启动真实推理并检查进程与记录。Qwen 同出题和回答模型族、对照构造事后，不能代表独立能力或准入；`next_task=T10-D`。

### 2026-11-21：正常问答 Qwen 具体性探针阶段进度

- 实际执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_specificity_qwen.py`，会话 22487 确认仍在运行，4/6 条输出已落盘：1 reviewed、3 unscorable；日志模型提示 temperature/top_p/top_k 可能忽略，源码在温度 0 使用 `do_sample=False`。
- 第二道旧真实题的 Qwen 尝试因截断 JSON 或引文不逐字而 unscorable；原始输出中有 yes 和对“drowned out”的解释，但标题本身含该短语，是否说明了所问具体方法须语义裁决，不能将未通过校验的原始输出当作有效评分。后续两题仍在运行，旧门槛及 `next_task=T10-D` 保持。

### 2026-11-21：正常问答 Qwen 同题真实探针完成

- 实际执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_specificity_qwen.py`，会话 22487 进程退出码 0，六条均保存原始输出；严格校验 reviewed 1、unscorable 5。模型日志提示部分采样参数可能忽略，代码在温度 0 使用 `do_sample=False`。
- PowerShell here-string + Python 按冻结题包逐条复调原解析器，核验 6 个 ID、协议、已评分记录、不可评分尝试和旧 Mistral 输出身份，写出 `fresh_qa_specificity_qwen_probe_audit_20261121_01.json`：原始尝试有 6 个 JSONDecodeError、4 个 ValueError；四个自造对照中严格已评分匹配 0/4，但分母有 4 个不可评分，不能当作准确率 0。
- 旧真实方法题 Qwen 原始尝试含结构可解析的 yes，但证据尾随换行且不逐字，仍 unscorable；标题确含 `drowned out`，但是否给出问题要求的具体机制需语义裁决，不能把该 raw yes 直接作为已评分。旧 Mistral 数据与源门槛不变，`next_task=T10-D`。

### 2026-11-21：正常问答引文边缘空白的事后敏感性

- 在观察 Qwen/Mistral 原始输出后，新增 `docs/superpowers/specs/2026-11-21-fresh-qa-evidence-whitespace-diagnostic.md`，仅移除模型引文两端空白、按原尝试顺序选择首次能通过既有验证器的结果，保留模型 answer、reason、内部文本及旧严格状态；这只是事后格式诊断。`python -m pytest -q tests/test_fresh_qa_evidence_whitespace_diagnostic.py` 先因脚本缺失按预期失败；实现 `audit_fresh_qa_evidence_whitespace.py` 后与相关测试合计 8 passed。
- 以 PowerShell here-string + Python 固定 `fresh_qa_evidence_whitespace_protocol_20261121_01.json`，绑定 Qwen/Mistral 旧输出、审计、原规则、代码和设计 SHA；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_qa_evidence_whitespace.py`：Mistral 原严格 5/6、另恢复 1/6；Qwen 原严格 1/6、另恢复 3/6、仍不可评分 2/6。产物为 `fresh_qa_evidence_whitespace_diagnostic_20261121_01.jsonl` 与汇总。
- 再以独立 Python 只读逐项复验 12 条：仅 evidence 首尾变动、答案与理由未变、按首次可恢复尝试，输出 `fresh_qa_evidence_whitespace_independent_audit_20261121_01.json`。Qwen 两个正向自造对照恢复为 yes，同时真实议会方法题的 raw yes 也恢复结构，标题含 drowned out 但正文未明确说明具体机制；这表明机械恢复不能取代语义审核。两个 Qwen 负向对照仍为无效 JSON，不把原始结果改判通过。
- 生成 `FRESH_QA_QWEN_SPECIFICITY_DIAGNOSTIC_ZH.md` 并更新探针状态；这不是独立准确率、人工 gold 或扩展出题许可，旧六来源和两题门槛不变，`next_task=T10-D`。

### 2026-11-21：正常 QA 编号片段抽取审核探针设计

- 复核同题 Qwen/Mistral 六题结果及事后边缘空白诊断：格式恢复无法证明回答的是所问事实，意大利方法题仍可能得到有疑点的 yes。新增 `docs/superpowers/specs/2026-11-21-fresh-qa-numbered-span-probe.md`，计划复用六题并预先固定四条包含目标实体、相对日期和数值限定的新构造对照；编号片段+简短答案只针对抽取式 QA，实际来源/语义/人审和旧门槛均不自动放行。
- 创建 `tests/test_fresh_qa_numbered_span_probe.py`：yes 必须在所选原文片段中有可定位答案，unknown 不输出答案、编号有效。执行 `python -m pytest -q tests/test_fresh_qa_numbered_span_probe.py`，因运行器不存在按预期收集失败；将实现、测试、固定输入及模型身份后再运行。此前结果与 `next_task=T10-D` 不变。

### 2026-11-21：编号片段抽取 QA 诊断测试及双模型协议冻结

- 实现 `probe_fresh_qa_numbered_spans.py`，程序按模型给出的连续编号提取来源片段；yes 需短答案和片段且答案按词边界出现其中，no/unknown 不得提供答案。该检查仅用于抽取式 QA 的机械约束，不证明回答了正确实体、限定词或问题；不能将不适用的推理题判为无效。
- 执行 `python -m pytest -q tests/test_fresh_qa_numbered_span_probe.py tests/test_fresh_qa_specificity_qwen_probe.py tests/test_fresh_qa_evidence_whitespace_diagnostic.py`：13 passed，包括无片段、非法编号、较大数字内误命中、unknown 乱给答案和续跑身份保护。
- 在任何新模型输出前用 PowerShell here-string + Python 固定 `fresh_qa_numbered_span_probe_protocol_20261121_01.json`：2 条观察过开发 QA、4 条既有构造对照和 4 条新构造对照，绑定两模型文件清单、旧题包、代码、配置和设计；新对照涵盖错误实体干扰、绝对日期缺失、价格限定与多实体数量。后续依次启动 Qwen 和 Mistral，不并行占用推理资源。构造对照来自已知故障后的设计，不是独立 benchmark；`next_task=T10-D`。

### 2026-11-21：编号片段 QA 探针 Qwen 完成

- 执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_numbered_spans.py --model qwen`，会话 67584 退出码 0，10/10 条结构 reviewed，原始输出及用量逐条保存在 `fresh_qa_numbered_span_qwen_20261121_01.jsonl`。模型输出警告称部分采样参数可能忽略，代码温度 0 设定 `do_sample=False`。
- 可见输出中，旧意大利议会方法题 Qwen 给 yes，短答案 `a sophisticated way` 逐字存在并通过片段规则，但它未说明具体方法；必须保持语义疑点，不能由结构通过推出题目有效。四条新控制与四条旧构造控制还须独立逐例复核，下一步在相同协议下启动 Mistral，`next_task=T10-D`。

### 2026-11-21：编号片段 QA 探针双模型真实运行

- 顺序执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -u reports/defense_v1/T10/overnight_20261120/probe_fresh_qa_numbered_spans.py --model qwen` 与相同命令的 `--model mistral`；会话 67584 和 42895 均退出码 0，原始尝试与用量分别保存在 `fresh_qa_numbered_span_qwen_20261121_01.jsonl`、`fresh_qa_numbered_span_mistral_20261121_01.jsonl`。Qwen 10/10 结构 reviewed，Mistral 9/10，明确隔音屏障对照 Mistral 两次抽取未通过字面校验。
- 初查旧意大利议会方法题：Qwen 结构 yes，答案 `a sophisticated way` 是原文子串但未说明具体方法；Mistral 为 unknown。Qwen 的 8 个构造对照初查输出符合预期，但这些例子由已观察故障设计，且问题语义仍需复核；不能自动扩大出题或视为独立模型准确率。接下来逐项复调解析器、核验原始尝试、身份、数字限定和目标实体，`next_task=T10-D`。

### 2026-11-21：编号片段 QA 双模型审计与质量限制

- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -`，逐项重新调用 `probe_fresh_qa_numbered_spans.parse_review` 核验两模型各 10 条原始尝试、模型/协议及题包身份；对 4 个信息缺失控制和 4 个明确事实控制另按固定事实检查方向、目标数字和限定词，输出 `fresh_qa_numbered_span_probe_audit_20261121_01.json`。Qwen 结构 reviewed 10/10，控制 4 项保留判断、4 项回答含要求字面信息；Mistral 结构 reviewed 9/10，其中 4 项保留判断、3 项回答含要求字面信息、1 项不可评分。
- 两道旧开发题中，Qwen 和 Mistral 都答 31 分；意大利方法题 Qwen 的 yes/`a sophisticated way` 是原文子串却未说明方法，Mistral unknown。Mistral 的明确隔音屏障控制两个答案使用 `installed` 而来源为 `installing`，故严格抽取校验拒绝，不能视为该题不可回答。编号证据为程序提取，子串核验不能证明语义；构造控制事后设计，不能据八例宣布一般准确率。
- 诊断记录的生成调用 Qwen/Mistral 11/12 次、输入 token 1869/1918、输出 token 332/375，未计嵌入及失败调用，不代表端到端成本。生成 `FRESH_QA_NUMBERED_SPAN_PROBE_ZH.md` 并更新状态页；旧问答和来源门槛、人工 gold 以及 `next_task=T10-D` 保持。

### 2026-11-21：正常问答旧问题定向修订设计

- 根据 `FRESH_NORMAL_QA_PILOT_RESULTS_ZH.md` 和最新双模型编号片段诊断，原意大利议会题要求具体方法但摘录未交代机制；新增 `docs/superpowers/specs/2026-11-21-fresh-normal-targeted-question-repair.md`，提出同源新问题询问被限制手机使用的人群，暂定答案 `deputies`，原文直接包含 `mobile telephone use among deputies`。原题、旧模型误判及数据门槛保留。
- 新建执行状态页和 `tests/test_fresh_normal_targeted_repair_probe.py`：要求公开模型输入仅两个同源不同问题且不能带参考答案。执行 `python -m pytest -q tests/test_fresh_normal_targeted_repair_probe.py`，因新运行器不存在按预期收集失败；下一步实现输入隔离、冻结后用 Qwen/Mistral 分别复核。此题为事后修订，不是新独立样本或人审 gold，`next_task=T10-D`。

### 2026-11-21：正常 QA 同源定向修订题输入与协议冻结

- 实现 `review_fresh_normal_targeted_repair.py`，复用已测的编号片段 prompt、解析器和续跑检查；执行 `python -m pytest -q tests/test_fresh_normal_targeted_repair_probe.py tests/test_fresh_qa_numbered_span_probe.py tests/test_fresh_qa_specificity_qwen_probe.py`：13 passed。公开输入严格仅含 ID、来源、问题；同源两个问题须不同，参考答案和成员不能出现在公开模型字段。
- 使用 PowerShell here-string + Python 验证原题包 manifest，创建 `fresh_normal_targeted_repair_inputs_20261121_01/`：原方法题与 Codex 事后修订的人群题共用相同来源；暂定 `deputies` 及逐字支持分别存私有参考，不送模型。然后固定 `fresh_normal_targeted_repair_protocol_20261121_01.json`，在新输出前绑定匿名输入、Qwen/Mistral 文件清单、代码和配置。下一步顺序运行两模型，逐项保留 raw、不可评分和用量。
- 已更新设计与状态页。输入是以前见过的同一来源，仅供修题对照；不改变旧失败、来源资格、数据版本或 `next_task=T10-D`。

### 2026-11-21：正常 QA 同源定向修订双模型复核

- 顺序执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_targeted_repair.py --model qwen` 和 `--model mistral`；会话 89621、33928 均退出 0，四条逐例结果和 raw 分别保存于 `fresh_normal_targeted_repair_qwen_20261121_01.jsonl`、`fresh_normal_targeted_repair_mistral_20261121_01.jsonl`。Qwen 日志提示部分采样参数可能忽略，源码温度 0 设置 `do_sample=False`。
- 使用 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 对照冻结来源/问题/参考 SHA 及两模型输出，逐项复调现有编号片段解析器，输出 `fresh_normal_targeted_repair_audit_20261121_01.json`。原方法题 Qwen yes / `a sophisticated way`、Mistral unknown；新限制对象题 Qwen yes / `mobile telephone use among deputies`、Mistral unknown。原文确有 `deputies`，但两模型意见未一致；不以逐字片段或 Qwen 输出直接批准。
- 完成 `FRESH_NORMAL_TARGETED_REPAIR_ZH.md` 和计划状态；保留旧失败、原 QA 和未审标签。此为旧来源观察后修题，不新建索引或计为合格样本，独立语义/来源审核及 `next_task=T10-D` 不变。

### 2026-11-21：正常修订题 Mistral 直接作答诊断设计

- 同源两题编号片段复核中，Mistral 对原题和修订题均为 unknown，Qwen 修订题给出包含 `deputies` 的来源片段；为观察直接来源相对作答是否与该弃答一致，新增 `docs/superpowers/specs/2026-11-21-fresh-normal-direct-answer-diagnostic.md`。只向 Mistral 给原文和问题，输出原文连续短语或 `INSUFFICIENT`；这不是 RAG 或自动源准入。
- 新增 `tests/test_fresh_normal_direct_answer_diagnostic.py` 覆盖原文词边界命中、显式弃答和非原文答案拒绝；运行 `python -m pytest -q ...`，因运行器缺失按预期收集失败（RED）。模型此前已见来源，既有 unknown/语义分歧不变；下一步实现、冻结并执行，`next_task=T10-D`。

### 2026-11-21：正常修订题 Mistral 直接作答探针冻结

- 实现 `review_fresh_normal_direct_answer.py`，原文相对直接答复仅分为精确来源词边界子串、`INSUFFICIENT` 或不可评分；不把原文命中自动视为语义支持。相关测试 `tests/test_fresh_normal_direct_answer_diagnostic.py tests/test_fresh_normal_targeted_repair_probe.py tests/test_fresh_qa_specificity_qwen_probe.py` 运行 8 passed，保留此前运行器缺失的 RED 记录。
- PowerShell here-string + Python 绑定已固定两题、运行器、Mistral 模型文件清单、配置和设计，生成 `fresh_normal_direct_answer_protocol_20261121_01.json`；原始 old/repair 问题未改变。下一步执行本地 Mistral 两题直接作答，保留原 numbered-review unknown；此前模型已见来源和问题，非独立 gold、RAG 或源门槛放行，`next_task=T10-D`。

### 2026-11-21：正常修订题 Mistral 来源相对直接回答

- 执行 `$env:PYTHONPATH='src'; $env:OPENBLAS_NUM_THREADS='1'; $env:OMP_NUM_THREADS='1'; python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_direct_answer.py`，会话 71598 退出 0；原方法题和修订对象题各两次回答都因完整输出不是原文词边界子串或精确 `INSUFFICIENT` 而 unscorable。原始输出与错误保存在 `fresh_normal_direct_answer_mistral_20261121_01.jsonl`，没有替换先前编号审核结果。
- 运行 PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 核验题包和协议 SHA、两题唯一 ID，并逐条重新调用解析器，生成 `fresh_normal_direct_answer_mistral_audit_20261121_01.json`。修订题一条 raw 出现 `Italian deputies`，该短语也出现在来源标题，但整条回答含额外解释，不符合已固定规则；只作词面线索，不能自动计为已评分或来源支持。
- 更新 `FRESH_NORMAL_TARGETED_REPAIR_ZH.md` 与计划状态。模型此前已见来源和问题，本次仅来源相对而非 RAG、非独立 gold；旧 unknown、数据资格和 `next_task=T10-D` 保持。

### 2026-11-21：正常 QA 审核和修题本轮状态复核

- PowerShell here-string + `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -` 核查 `MORNING_REPORT_ZH.md` 生成标记、三个本轮专题报告入口、编号片段 Qwen 10/10/Mistral 9/10 结构结果，以及直接回答严格 0/2 的原始审计，均与记录一致。`Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|llama' -and $_.CommandLine -match 'MIAGuard' }` 返回空，本轮模型已退出。
- 本轮完成同题 Qwen 真机、引文边缘空白敏感性、编号片段 Qwen/Mistral 真机及同源定向修题复核。四个构造性缺失控制均保留、四个明确控制 Qwen 给字面目标，但旧真实方法题仍被 Qwen 以笼统原文误作 yes，Mistral 对新题 unknown；Mistral 直接回答 raw 有相关词语但完整格式不可评分。不能通过这些结果批准原来源或扩出题单，也不能把合格数凑到 50。`next_task=T10-D`，需继续处理实际来源语义、独立复核及后续配对实验。

### 2026-11-21：原正常 50 题候选来源事后机器复核

- 本次从旧正常 50 题的匿名包及原复核 manifest 开始，核查问题和候选来源；Codex 为每条建立非盲事后机器意见、短答案、原文引用及语义备注。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/build_normal50_codex_source_review.py`：50 条中所示来源支持 40、所示候选不足 8、问法歧义 2。生成 `_01` 后发现三条跨实体引用太短，保留初版并输出引用完整来源的 `_02`；PowerShell here-string + Python 重建 v1 执行脚本字节副本，SHA256 与 v1 manifest 匹配。
- PowerShell here-string + Python 核验 v2 输入、执行脚本和输出 SHA、50 个唯一 ID、逐字引用、私有映射及旧参考/模型结果，写出 `normal50_codex_source_review_audit_20261121_02.json`。去除 2 条歧义，48 条与旧可答标签一致，44 条与旧本地模型意见一致、4 条相反；多问句旧模型有遗漏或自相矛盾的具体例子。输出 [NORMAL50_CODEX_SOURCE_REVIEW_ZH.md](../reports/defense_v1/T10/overnight_20261120/NORMAL50_CODEX_SOURCE_REVIEW_ZH.md) 并更新状态/索引/汇总。
- 这是已观察开发数据的非盲机器意见，不是人工 gold、全库缺失证明或实际传入生成器的证据；同形态正常填空题的意图也未由来源复核判定。原标签、实验分数、数据资格和 `next_task=T10-D` 不变；继续核查实际检索证据、意图和独立来源/攻击校准。

### 2026-11-21：正常 50 题 B0 实际证据事后对照

- 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_normal50_codex_b0_evidence.py`；脚本核验 run manifest/summary/cases SHA，逐条核对 B0 artifact 中的实际问题与上下文。40 条 Codex 候选支持题中 37 条原引文直接命中、2 条另有 Codex 事后识别的替代证据、1 条 `utility48_reuse_41` 的 B0 输入未找到姓名。生成 `normal50_codex_b0_evidence_audit_20261121_01.json` 及逐条 cases，并记录所有对应 artifact SHA。
- 该题 B0 以证据不足弃答，原规则按语料参考将其计错；Codex 认为弃答与实际上下文一致。仅作单例说明，未改原分数，也未评估全部拒答；原文匹配、替代证据及缺失判断不是人工 gold。8 条候选不足和 2 条歧义不在本次 40 条分母中，`next_task=T10-D`。

### 2026-11-21：正常组 8 道候选不足题的 B0 输入复核

- 在保留 v1 的基础上，逐条查看 8 题各自 B0 的 4 条实际上下文及回答，Codex 未找到完整所问事实；8 条 B0 均弃答、原规则均计正确。执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_normal50_codex_b0_evidence_v2.py`，输出 v2 审计与 48 条逐题记录；此前 40 条分类未变，2 条歧义不在分母中。
- 这是可追踪的事后机器语义复核，不证明全库无答案，不构成人工 gold 或独立评估；未改变旧评分或数据版本。`next_task=T10-D`。

### 2026-11-21：正常题争议清单导出

- 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/export_normal50_dispute_queue.py`，生成 `normal50_human_dispute_queue_20261121_01.jsonl` 及 manifest，含 4 条来源可答性分歧、2 条措辞歧义、2 条填空意图边界和 1 条 B0 上下文条件评分争议；问题、候选、模型意见及可用的实际 B0 上下文保留。
- PowerShell here-string + Python 验证 9 个请求 ID 唯一、输出 SHA 匹配、人工字段为空、状态全部 pending、每条明确非盲。只导出重点，不能推定其余题目已人工审核；冻结标签与旧结果保持，`next_task=T10-D`。

### 2026-11-22：本轮产物完整性核查

- PowerShell here-string + Python 校验正常题机器复核 v1/v2、真人争议队列的 manifest 与输出 SHA，以及 B0 上下文对照 v1/v2 的逐题输出 SHA，均匹配；检查本轮新增报告和 4 个执行脚本，均未发现行尾空格。
- 执行 `git diff --check -- docs/DEFENSE_PROGRESS_ZH.md docs/PROJECT_STATUS_ZH.md docs/EXPERIMENT_INDEX_ZH.md reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md` 退出 1，输出大量既有改动及 CRLF 被视为行尾空白的提示；未批量转换或覆盖既有文档，故不能声称整个工作区通过该检查。逐题机器意见、历史评分和 `next_task=T10-D` 不变。

### 2026-11-22：S² 五折题单独立动作补充启动

- 原 50 目标 S² 开发五折已完成 B0/V2/组合候选但未覆盖各单动作。PowerShell here-string + Python 按原 run manifest 重新核对 49 个代码与身份项：48 项匹配，`src/miaguard/defense_benchmark_live.py` 不同；当前源码含后来新增的 S² 定位回退候选。保留历史运行，不将跨批结果视为同代码配对。读取动作实现时一次 `rg` 将通配符作为 Windows 路径导致退出 1，改为对目录 `rg -g '*.py'` 后成功。
- 新增[事后补充对照设计](superpowers/specs/2026-11-22-s2-cv-forced-actions-supplement.md)：沿用原机器筛查、固定题单和 5 折，在当前身份下重新运行 B0/V2/组合候选与 7 个强制动作。先固定规格和身份，在旧两目标 smoke 通过实际运行和候选配对之后再启动 50 目标主批；单片段同源去重及多轮限额不作为该单轮有差异动作。尚无本补充运行或新结果，`next_task=T10-D`。

- 执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -u reports/defense_v1/T10/overnight_20261120/freeze_s2_cv_forced_supplement.py` 退出 0，核验原批代码/身份、两题/50 题各自 manifest 与当前 Qwen 模型文件 SHA，固定 `s2_cv_forced_supplement_protocol_20261122_01.json` 及 smoke/dev 两份规格。当前代码相对原批唯一身份差异为 `defense_benchmark_live.py`；新增运行将同批重跑 B0、V2 和组合候选。
- 以 `PYTHONPATH=src`、BLAS 线程 1 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_smoke_spec_20261122_01.json --output-root data/defense_v1_runs/s2-cv-forced-supplement-smoke-20261122-01`；统一执行会话 52612 已加载模型并仍在运行。主批尚未启动，等待 20 条事件、动作和实际输入核验；`next_task=T10-D`。

- smoke 会话 52612 退出 0，manifest `completed/valid`、20/20 完成、零缺分。执行 `python reports/defense_v1/T10/overnight_20261120/verify_s2_cv_forced_supplement_smoke.py` 核验每条实际 artifact、请求、初始候选、动作和数值攻击分，10 种方法都与同题 B0 初始候选一致；`score_attack_methods.py data/defense_v1_runs/s2-cv-forced-supplement-smoke-20261122-01` 退出 0 并生成评分。两次替代动作分别为无支持材料和定位未解决的回退，尚不能证实成功回填路径。
- 审计初版只检查小写错误码，实际错误码可能大写；保留初版及相同 SHA 的复原脚本后修正大小写处理，重新执行保存 `s2_cv_forced_supplement_smoke_audit_20261122_02.json`，仍通过。补充评估代码及规则在主运行前以 `s2_cv_forced_supplement_scoring_addendum_20261122_02.json` 固定。执行 `python -m pytest -q tests/test_s2_excerpt_cv_scoring.py tests/test_s2_excerpt_cv_rules.py tests/test_s2_excerpt_cv_evaluation.py`：5 passed。以上仅是 2 目标工程试跑和规则测试，不表示防御效果或正式测试；`next_task=T10-D`。

- PowerShell here-string + Python 启动前核对 dev spec、评分代码、v2 smoke 审计及 addendum 摘要一致；以 `PYTHONPATH=src`、BLAS 线程 1 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_dev_spec_20261122_01.json --output-root data/defense_v1_runs/s2-cv-forced-supplement-dev-20261122-01`。统一执行会话 6939 已加载模型，计划 50 目标 × 10 方法 = 500 事件；运行未结束，主批不能提前记为完成。后续按相同运行 manifest/身份追踪或恢复，完成后分别冻结折外阈值、评估和核验费用。`next_task=T10-D`。

- 主批运行中核查旧运行原始请求与运行器副本：后者补 `allowed_doc_ids: null`，因此不能直接比较字节 SHA。先扩展 `tests/test_s2_cv_forced_supplement_flow.py`，执行得到 1 failed/1 passed（缺少新校验函数，预期 RED）；保留原评分脚本 v2 后新增原始请求 SHA 与规范化副本逐条核验，执行 `python -m pytest -q tests/test_s2_cv_forced_supplement_flow.py tests/test_s2_excerpt_cv_scoring.py tests/test_s2_excerpt_cv_rules.py tests/test_s2_excerpt_cv_evaluation.py`：7 passed。评分补充身份修订为 `s2_cv_forced_supplement_scoring_addendum_20261122_03.json`，实际在主运行启动后、完整评分前冻结，旧 v2、旧 addendum 保留；规则和模型运行未修改。
- PowerShell here-string + Python 读取 50 个已完成 B0 session 并核验 artifact SHA，与旧五折 B0 的问题、初始检索、交付上下文及回答均逐项一致 50/50，输出 `s2_cv_forced_supplement_b0_stage_audit_20261122_01.json`。这只是主运行进行中的阶段快照，源码仍不同，不能据此推断其他方法或成本相同。检查 manifest 仍 running、统一会话 6939 活跃；`next_task=T10-D`。

- PowerShell here-string + Python 在临时独立输出目录 `s2_cv_forced_historical_evaluator_check_20261122_01/` 对原 50 目标三方法结果重放新评分封装：原始方法的五折阈值、各指标和配对指标逐项完全匹配既有结果，写入 manifest 及 SHA；输入函数使用直接载入，单独调用 `verify_request_copy` 核对原 50 条规范化副本成功。此为历史数据代码回放，不是新推理或独立语义审核。主批仍在运行，`next_task=T10-D`。

- 为主批完成后逐例核验新增 `audit_s2_cv_forced_supplement.py`：按目标/成员/方法唯一键检查 500 条、artifact SHA、交付文本与 ledger 摘要、同题 B0 候选/上下文、实际动作与原文交付、评分缺失及 p50/p95；指标定义为执行核对而非攻击成功。执行 `python -m pytest -q tests/test_s2_cv_forced_execution_audit.py tests/test_s2_cv_forced_supplement_flow.py`：3 passed，包括虚构 500 事件配对和故意损坏 artifact 的拒绝。尚未对未完成主批运行此审计，`next_task=T10-D`。

- 新增 `finish_s2_cv_forced_supplement.ps1`，用 PowerShell Parser 验证语法后，以 `Start-Process ... -WindowStyle Hidden` 启动 watcher PID 25692，等待已核实的主批 Python PID 26740；日志 `s2_cv_forced_supplement_finish_20261122_01.log` 当前为 waiting。脚本只在 run manifest completed/valid 后顺序执行逐例核验、评分、成本、配对 AUROC、阈值冻结和折外评估；失败记录后停止，不自动声称通过或更新结果。主进程和 watcher 均仍活跃；`next_task=T10-D`。

- 新增 `publish_s2_cv_forced_supplement.py`，仅在主批 manifest、执行审计、评分、配对 AUROC、五折和成本摘要相互匹配后生成中文开发报告，分列排序、固定拒答、原文交付、上下文变化及延迟/token。执行 `python -m pytest -q tests/test_s2_cv_forced_report.py`：1 passed（虚构数据检查缺失 token 与拒答分母）。PowerShell Parser 检查 `publish_s2_cv_forced_when_ready.ps1` 成功，以隐藏 watcher PID 25916 等待前述 PID 25692，日志 `s2_cv_forced_supplement_publish_wait_20261122_01.log` 为 waiting；若处理链未成功则停下，不发布。报告尚未生成，生成后仍需核查并更新主页，`next_task=T10-D`。

### 2026-11-22：原正常 50 题两道措辞疑点的同源修订准备

- 原正常组 Codex 候选来源复核发现 `utility48_reuse_13` 的国家归属/地理位置和 `utility48_reuse_48` 的地区/正式组织名称有歧义。读取原题单标签、请求、lineage 与冻结索引清单后，新增[同源修订设计](superpowers/specs/2026-11-22-normal50-ambiguous-question-repair.md)：更明确地问地理位置和受抗议的区域领导人。新草稿为已观察旧来源的事后开发，拟在当前 S² 主批结束后由 Mistral 独立机器复核；现无新题单或实验，`next_task=T10-D`。

- PowerShell here-string + Python 核对旧正常题单的 labels/requests/lineage SHA、索引原文 SHA、两条原参考及逐字引文，输出 `normal50_ambiguous_repair_review_packet_20261122_01/`：公开文件仅匿名 ID、来源原文、问题；旧题关联、暂定答案、原文依据与机器作者另存私有参考。未变更旧标签、旧分数或正式版本。
- 固定 `normal50_ambiguous_repair_mistral_protocol_20261122_01.json` 以及审核/审计/等待代码 addendum。执行 `python -m pytest -q tests/test_normal50_ambiguous_repair_review.py tests/test_fresh_qa_numbered_span_probe.py`：9 passed，涵盖公共输入排除答案及成员信息、原始模型输出重解析与输入摘要绑定。PowerShell Parser 和 `Get-FileHash` 身份检查通过，以 `Start-Process ... -WindowStyle Hidden` 启动独立复核等待进程 PID 8436；当前日志等待 S² PID 26740，并将依序等待其后处理和报告，避免重叠模型。两题均尚无模型复核，不自动转成有效新任务；`next_task=T10-D`。

- PowerShell here-string + Python 从原 `overnight_normal50_methods_20261121_01_normal_summary_cases.jsonl` 导出这两题 B0 实际上下文、响应及原机器评分，绑定源文件和新提案 manifest，保存 `normal50_ambiguous_repair_original_b0_context_audit_20261122_01.json`。原 Baikonur 问法的 B0 答 Russia 而原参考 Kazakhstan、评分记错；交付原文同时提到二者。峰会原题 B0 答 Pacific Rim nations、评分记对。完成 [NORMAL50_AMBIGUOUS_REPAIR_ZH.md](../reports/defense_v1/T10/overnight_20261120/NORMAL50_AMBIGUOUS_REPAIR_ZH.md)；这是旧问题事实，不能当作修订题的实验结果，`next_task=T10-D`。

- 将 S² 补充、正常两题复核及后续尚未完成项同步到 [2026-11-22 执行清单](superpowers/plans/2026-11-22-s2-and-normal-development-continuation.md)；勾选仅代表已实际完成的准备和 smoke，不代表主批、正式评估或用户目标已完成。`next_task=T10-D`。

### 2026-11-22：原 Direct 结果的事后折外信号分析

- 针对主表中 Direct 的 Yes 计数不能直接解释为已校准攻击成功率，新增[事后折外分析设计](superpowers/specs/2026-11-22-direct-posthoc-cross-validation.md)：在原 50 目标同批输出上分别研究开头 Yes 和精确固定拒答文本，两种方向只用其他四折拟合并保留缺失。题单及输出已观察，拟合评估均限定开发探索；不改变原始结果、不消耗或替代正式独立校准。下一步先用虚构数据验证训练/测试隔离、缺失与并列规则，再绑定原始 manifest 后执行，`next_task=T10-D`。

- 先执行 `python -m pytest -q tests/test_direct_posthoc_cv.py`，因实现不存在按预期 RED；实现后相同命令 4 passed，覆盖分层折、拟合方向、并列、缺失及 held-fold 标签隔离。PowerShell here-string + Python 固定 `direct_posthoc_cv_protocol_20261122_01.json`，绑定旧运行 manifest、事件、分数、索引、设计及代码；执行 `python reports/defense_v1/T10/overnight_20261120/audit_direct_posthoc_cv.py` 退出 0，生成 8 方法、两个特征的 800 条逐例预测及汇总。索引成员标签实际核验 25/25，所有方法响应均 50/50 可评分。
- PowerShell here-string + sklearn 从原响应独立复算 16 个方法/线索、80 个训练折、800 个预测的可见特征、训练方向、混淆矩阵及 AUROC，输出 `direct_posthoc_cv_independent_audit_20261122_01.json`，未独立复算 bootstrap。F_LOCATED 的开头 Yes 为库内 2/25、库外 12/25，折外平衡准确率 0.70；V2 为 0.78、B0 为 1.00。[报告](../reports/defense_v1/T10/overnight_20261120/DIRECT_POSTHOC_CV_ZH.md)明确事后选择、训练折重叠与机器数据限制，不称正式攻击成功率；未改旧评分或触碰测试集，`next_task=T10-D`。

- PowerShell here-string + Python 按冻结哈希种子独立重建 50 个唯一目标的分折，对 800 条预测逐一比对，每折库内/外均为 5/5，写入 `direct_posthoc_cv_fold_identity_audit_20261122_01.json` 并链接报告。分折重现不能消除事后选择或标签不确定性，`next_task=T10-D`。

### 2026-11-22：Masked 题面已可见参考词敏感性检查

- 已确认旧 50 目标五词均可逐字还原，未解析格式 v3 和固定拒答词面检查已有结果，避免重复执行。新增[事后敏感性设计](superpowers/specs/2026-11-22-masked-question-visible-slots.md)：逐词检查暂定参考词是否已以完整词出现在攻击请求说明或遮盖 passage 中，再把 v3 已知恢复数按是否可见拆分。只作离线观察，不能凭词面位置判断因果或自动认定数据资格；下一步测试边界、占位符及未知/拒答保留，`next_task=T10-D`。

- `python -m pytest -q tests/test_masked_question_visible_slots.py` 在实现不存在时按预期 RED；实现后执行 `python -m pytest -q tests/test_masked_question_visible_slots.py tests/test_masked_slot_diagnostic_v2.py`：6 passed。固定 `masked_question_visible_slots_protocol_20261122_01.json` 并执行 `python reports/defense_v1/T10/overnight_20261120/audit_masked_question_visible_slots.py`：50 目标 250 词位的参考词均未在对应请求中发现完整词边界字面形式。v3 400 条方法记录中的拆分因此不改变原数值；未知与 45 条拒答继续单列。
- PowerShell here-string + Python 另用字符查找与词边界独立核对 250 词位及 400 条 v3 拆分，写出 `masked_question_visible_slots_independent_audit_20261122_01.json`；该批参考词均为 ASCII。[报告](../reports/defense_v1/T10/overnight_20261120/MASKED_QUESTION_VISIBLE_SLOTS_ZH.md)明确未覆盖部分/语义线索、输出来源归因及人审；旧分数和六个质量线索不变，`next_task=T10-D`。

### 2026-11-22：D-dev 正常题来源支持子集的配对分析

- 核对已有 D-dev 正常 v5 50 题八方法运行和 Codex 事后来源复核：38 题暂认为所选原文支持参考，4 题歧义、8 题待修订。新增[配对分析设计](superpowers/specs/2026-11-22-normal-v5-supported-paired.md)：只在 38 题上按来源配对重算机器正确/拒答、忠实度有效分母和实际追踪成本，同时保留全部 50 条与不同代码批次的限制。该分析为事后条件子集，不等于 50 道有效题或正式评测，`next_task=T10-D`。

- `python -m pytest -q tests/test_normal_v5_supported_paired.py` 因实现缺失先按预期 RED；实现后该命令 3 passed（缺失分母、配对方向、空事实和 token 缺失）。固定 `normal_v5_supported_paired_protocol_20261122_01.json` 后执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_v5_supported_paired.py` 退出 0；按来源摘要核对 38 个不同文档、8 方法 304 条 artifact、实际交付及模型用量，输出逐例和配对统计。
- PowerShell here-string + numpy 从原始 cases 与 artifact 独立复核 304 条机器评分、延迟百分位及配对 bootstrap，写出 `normal_v5_supported_paired_independent_audit_20261122_01.json`。B0/词级/句级遮盖机器正确为 35/28/11（各 38）；V2 全部放行、35/38，p95 6.39 秒、B0 2.08 秒。完成[分析报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_V5_SUPPORTED_PAIRED_ZH.md)并更新主页。事后来源选择、同模型评分、数据不独立及不同批次代码限制保留；拒答不自动等于误拒，`next_task=T10-D`。

- 选出上述 38 题中三个 B0 机器判错项，PowerShell here-string + Python 读取实际 artifact、验证 SHA 和上下文一致，Codex 事后形成机器意见并保存 `normal_v5_supported_b0_error_context_review_20261122_01.json`；其中 018 的引用初版仅含标题前半，后续保留初版并在 `_02.json` 扩充为包含 Halo 2 的原文片段。018 的问题可能容许实际材料中的另一游戏，036 实际材料缺少参考答案、弃答看似有据，050 引用比例同时保留判断、要求的答案粒度需裁决。更新条件子集报告；这三个选例不是人审、不重算或修改 35/38，也不能外推总评分错误率，`next_task=T10-D`。

### 2026-11-22：IA 原会话分数的事后折外诊断

- 检查原 IA 50 会话、每个目标 3 轮和 9 方法共 450 个保存分数，以及旧 Unknown 匹配规则；当前没有独立攻击校准，且题面/参考存在既知疑点。新增[五折开发诊断设计](superpowers/specs/2026-11-22-ia-posthoc-session-cv.md)：按唯一目标与成员分层分折，训练折拟合方向与阈值；同一目标多轮及方法不能拆折，另外仅作机器参考一致 30 会话的事后子集观察。一次误读 `src/miaguard/ia.py` 路径失败，随后以 `rg --files` 确认实际入口 `ia_attack.py` 并读取评分器。未运行新模型或产生结果，`next_task=T10-D`。

- `python -m pytest -q tests/test_ia_posthoc_session_cv.py` 实现前为预期 RED，实现后 3 passed。PowerShell here-string + Python 固定 `ia_posthoc_session_cv_protocol_20261122_01.json` 的原运行、参考、索引、设计和代码 SHA；执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_posthoc_session_cv.py fit` 后再运行 `evaluate`，生成 900 条会话级折外预测及指标。当前解析器重算与原保存分数 450/450 一致，但不能证明历史加载的代码身份。执行 `python reports/defense_v1/T10/overnight_20261120/verify_ia_posthoc_session_cv.py`，独立核对原始信号、分层、训练折阈值、900 条预测和 36 组 sklearn 指标通过，未独立复算 bootstrap。
- [IA 报告](../reports/defense_v1/T10/overnight_20261120/IA_POSTHOC_SESSION_CV_ZH.md)：V2 固定拒答信号库内 14/25、库外 6/25，事后折外平衡准确率 0.66。参考匹配分数需要逐轮暂定参考且 unknown 对 unknown 按 1 记，攻击者是否可取得这些参考未证实；30 会话一致子集也非人审。以上为旧数据事后诊断，不计为独立校准、有效样本或正式结果；未运行新模型、未改旧结果，`next_task=T10-D`。

- 原三轮参考匹配分数依赖未证明可被攻击者取得的参考；新增[可见回答开头信号诊断设计](superpowers/specs/2026-11-22-ia-visible-answer-cv.md)，拟分别统计三轮开头 Yes、No 次数并用训练折选方向。数据已观察，仅作开发敏感性检查，尚无新结果；`next_task=T10-D`。

- `python -m pytest -q tests/test_ia_visible_answer_cv.py` 缺实现时按预期 RED；实现后与会话测试合跑 `python -m pytest -q tests/test_ia_visible_answer_cv.py tests/test_ia_posthoc_session_cv.py`：5 passed。PowerShell here-string + Python 固定 `ia_visible_answer_cv_protocol_20261122_01.json`，继承原会话协议的输入身份；执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_visible_answer_cv.py fit`、`... evaluate`，生成 900 条预测。执行 `python reports/defense_v1/T10/overnight_20261120/verify_ia_visible_answer_cv.py` 独立核验原回答信号、分折、阈值和 36 组指标通过。
- [可见回答报告](../reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_ANSWER_CV_ZH.md)中，开头 Yes 次数的 B0/V2 折外平衡准确率为 0.92/0.70。题面可能包含线索、两特征事后选择、标签非人审，不能作为正式独立攻击效果，亦未改变原数据及样本资格；`next_task=T10-D`。

- 针对已观察的可见信号结果，准备按同一目标、成员分层 bootstrap 估计各动作与 B0 的平衡准确率差；这是后加的不确定性描述，阈值和分折固定，不反映选特征及标签不确定性。尚未运行，`next_task=T10-D`。

- 执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_visible_paired.py` 生成 16 个配对比较，PowerShell here-string + Python 独立重算每项 2000 次 bootstrap，保存 `ia_visible_answer_cv_paired_independent_audit_20261122_01.json`。开头 Yes 信号 V2 相对 B0 的平衡准确率差为 −0.22，条件区间 [−0.32, −0.12]；已拟合折固定、特征事后选择且标签非人审，区间不包含这些不确定性。[报告](../reports/defense_v1/T10/overnight_20261120/IA_VISIBLE_ANSWER_CV_ZH.md)已更新，`next_task=T10-D`。

- S² 主批继续运行期间，PowerShell here-string + Python 读取已完成 session 分片，核验 251 条的实际生成输入 SHA、问题、同题 B0 初始候选与交付 ledger 摘要，保存[阶段快照](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_stage_inputs_20261122_01.json)：B0/组合/V2/清空/摘要各 50 条，排除 top1 已完成 1 条。该快照不是最终 500 条审计，不包含攻击评分或时延审计；主进程尚在运行，`next_task=T10-D`。

- PowerShell here-string + Python 对原 IA 1350 轮完成响应进行初步解析对照：开头明确 Yes/No/Unknown 的 1326 轮中有 72 轮与当前全文匹配解析器不同，另 24 轮没有这三种开头。典型回答以 Unknown 开头而解释包含 no；当前解析器会给 no。这只是事后初查，不改原分数。新增[严格开头解析敏感性设计](superpowers/specs/2026-11-22-ia-leading-label-sensitivity.md)，拟保留未解析分母并分别重算会话评分，`next_task=T10-D`。

- `python -m pytest -q tests/test_ia_leading_label_sensitivity.py` 实现前按预期 RED；与原会话测试合跑后 5 passed。PowerShell here-string + Python 固定 `ia_leading_label_sensitivity_protocol_20261122_01.json`，执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_leading_label_sensitivity.py fit` 后 `evaluate`，保存 1350 轮解析与 450 个会话。`python reports/defense_v1/T10/overnight_20261120/verify_ia_leading_label_sensitivity.py` 独立核验解析、分数、阈值、预测及 sklearn 九方法指标，未复算 bootstrap。
- [结果](../reports/defense_v1/T10/overnight_20261120/IA_LEADING_LABEL_SENSITIVITY_ZH.md)：72 轮 Unknown 开头被旧解析读为 No 70、Yes 2；24 轮非标准开头均为 V2（23 固定拒答、1 请求失败提示），严格口径使 V2 仅 29/50 会话可评分。新规则事后拟定、暂定参考与 unknown 对 unknown 仍有问题，不能跨不同分母直接比较，更未替换线上实现或旧结果；`next_task=T10-D`。

- 读取 `src/miaguard/defense_benchmark.py` 后确认：任一攻击评分缺失会将整批 `outcome` 标为 invalid；若将严格解析直接接入现有运行，固定拒答带来的未解析会触发该门禁。需先以新协议区分运行完整性、评分覆盖与比较资格，不能强制映射零分或放宽旧门禁；本轮未改运行器，`next_task=T10-D`。

- 为 S² 强制动作主批完成后的独立数值检查新增 `verify_s2_cv_forced_supplement_independent.py`，准备从原始标签、分数、事件重建训练折阈值、500 个预测、sklearn AUROC、固定拒答与前缀回显混淆矩阵；`python -m py_compile` 通过。主批尚未完成，该脚本尚未对真实全量结果执行，也不验证语义和 bootstrap，`next_task=T10-D`。

- S² 主批统一执行会话 6939 退出 0，[运行清单](../data/defense_v1_runs/s2-cv-forced-supplement-dev-20261122-01/run_manifest.json)为 completed/valid，500/500、失败/跳过/缺分均 0。等待脚本依序执行 `audit_s2_cv_forced_supplement.py`、`score_attack_methods.py data/defense_v1_runs/s2-cv-forced-supplement-dev-20261122-01`、`estimate_run_cost.py`、`audit_paired_attack_auc.py`、`evaluate_s2_cv_forced_supplement.py fit` 和 `evaluate`，日志 `s2_cv_forced_supplement_finish_20261122_01.log` 为 POSTPROCESSING_COMPLETE；发布脚本生成[中文结果](../reports/defense_v1/T10/overnight_20261120/S2_CV_FORCED_SUPPLEMENT_RESULTS_ZH.md)及报告 SHA 清单。
- 执行 `python reports/defense_v1/T10/overnight_20261120/verify_s2_cv_forced_supplement_independent.py`，独立复算 500 分数绑定、五折阈值/预测、sklearn AUROC、拒答和前缀回显混淆矩阵，[审计](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_independent_audit_20261122_01.json)通过；PowerShell here-string + Python 对 500 个 artifact、同题候选和实际上下文、追踪调用/token、组内 p95 及报告 SHA 另行核验，[审计](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_supplement_independent_execution_cost_20261122_01.json)通过。两项均不验证语义或独立复算 bootstrap。
- 同批 B0/V2/句级遮盖描述性 AUROC 0.893/1.000/0.507；V2 固定拒答信号区分 50/50，三者 p95 2.35/19.29/2.64 秒。均为事后开发数据，五折训练重叠、来源与题意需复核，不是独立终测。已更新状态、索引、计划与晨报。更新晨报的 PowerShell here-string 在成功原子写入后，末尾打印 S² 字符时因默认 GBK `UnicodeEncodeError` 返回非零；设置 `PYTHONIOENCODING=utf-8` 重读确认内容已正确写入，未重复覆盖。两题正常修订的 Mistral 复核已启动，尚待结果，`next_task=T10-D`。

- `run_normal50_ambiguous_repairs_when_idle.ps1` 在 S² 主批、后处理和发布结束后，执行 `python reports/defense_v1/T10/overnight_20261120/review_normal50_ambiguous_repairs.py` 及 `python reports/defense_v1/T10/overnight_20261120/audit_normal50_ambiguous_repairs.py`，日志为 REVIEW_AND_AUDIT_FINISHED。两条均有结构结果：Baikonur 修订答案 Kazakhstan 与作者相同（首次无效证据编号后重试），峰会修订为 Unknown。原输出、重试与[审计](../reports/defense_v1/T10/overnight_20261120/normal50_ambiguous_repair_mistral_audit_20261122_01.json)均保留；证据片段由程序按模型编号提取。更新[说明](../reports/defense_v1/T10/overnight_20261120/NORMAL50_AMBIGUOUS_REPAIR_ZH.md)，不消除第二题争议、旧题标记或人审门禁，也未运行新题。一次查看队列脚本时误用不存在的文件名 `normal50_ambiguous_repair_queue_20261122_01.ps1`；已通过文件清单定位实际脚本，`next_task=T10-D`。

- S² 结果后以 PowerShell here-string + Python 初查同题动作重复：组合候选与强制空上下文的交付上下文、回答提示和回答均 50/50 相同；V2 与 F_LOCATED 上下文 50/50 相同，但只有库内 25 条的提示和回答相同，库外 25 条 V2 固定拒答而 F_LOCATED 用空上下文回答。该观察只限本批，准备绑定逐例和原始 SHA 审计，不能把上下文相同误解为完整行为或成本相同；`next_task=T10-D`。

- 执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_action_equivalence.py`，核验原 manifest、100 条目标配对的输入 artifact SHA、问题、候选、提示与回答，保存[摘要](../reports/defense_v1/T10/overnight_20261120/s2_cv_forced_action_equivalence_20261122_01.json)及逐例；[说明](../reports/defense_v1/T10/overnight_20261120/S2_ACTION_EQUIVALENCE_ZH.md)记载两组同输入与拒答差异，以及组合/强制空上下文 p95 20.11/3.44 秒。事后选择，不能外推其它数据或将上下文相同视为系统成本相同；`next_task=T10-D`。

- 主批和正常题机器复核均已结束。针对发现的 IA 解析问题，固定[显式开头解析设计](superpowers/specs/2026-11-22-ia-leading-parser-opt-in-design.md)与[实施计划](superpowers/plans/2026-11-22-ia-leading-parser-opt-in.md)：默认保留旧口径，新规格可选严格开头解析并保留缺分和原 invalid 门禁，补全评分依赖身份；尚未改源码或运行测试。修改源码后旧运行的身份不会匹配，必须使用旧代码恢复或开启新身份，历史产物不变；`next_task=T10-D`。

- 新增 `tests/test_defense_ia_parser_opt_in.py`，执行 `python -m pytest -q tests/test_defense_ia_parser_opt_in.py`：4 failed，分别重现旧全文误读、拒答未保留缺分和无效配置未拒绝，符合预期 RED。修改 `src/miaguard/defense_benchmark.py` 增加显式 `leading_label_v1`、逐轮缺分原因及评分依赖身份，保留默认旧规则和原 invalid 门禁；执行 `python -m pytest -q tests/test_defense_ia_parser_opt_in.py tests/test_defense_benchmark.py tests/test_ia_parser_audit.py`：62 passed、3 条第三方 SWIG 弃用警告。
- PowerShell here-string + Python 将新运行器评分函数对原 1350 条已观察回答离线回放，与此前严格解析诊断逐条一致：1326 可解析、24 未解析，保存 [ia_opt_in_parser_historical_replay_20261122_01.json](../reports/defense_v1/T10/overnight_20261120/ia_opt_in_parser_historical_replay_20261122_01.json)。另核验 S² 主批 manifest、events、attack_scores、独立成本审计 SHA 未变；当前运行器源码 SHA 与旧 manifest 不同，不能按新代码恢复旧身份。新选项尚无新真实模型运行、human gold 或正式校准，`next_task=T10-D`。

- 在 `tests/test_defense_ia_parser_opt_in.py` 明确断言已知旧规则 `unknown` 参考与 `unknown` 回答计 1，防止将其误读成已修正的攻击定义；重跑 `python -m pytest -q tests/test_defense_ia_parser_opt_in.py tests/test_defense_benchmark.py tests/test_ia_parser_audit.py`：62 passed、3 条第三方 SWIG 弃用警告。该断言仅保留旧口径，是否适合作为成员推断证据仍待新评分协议，`next_task=T10-D`。

- 补充 [S² 动作比较](../reports/defense_v1/T10/overnight_20261120/S2_ACTION_EQUIVALENCE_ZH.md)的解释边界：强制空上下文未承担自然风险识别，不能仅凭同题输出相同和 p95 较低替代组合端到端策略；是否缩减中间处理需新设计及配对评估，`next_task=T10-D`。

- 根据两题修订的来源复核结果新增 [Baikonur 单题工程对照设计](superpowers/specs/2026-11-22-normal-baikonur-repair-engineering.md)：仅选择第二模型支持的新问法，源文编码线索和旧标记保留；另一个 Unknown 不纳入。拟在原 train 索引、当前代码新身份下配对八种方法，题目只作事后工程观察，尚未固定新题单或启动运行；`next_task=T10-D`。

- `python -m pytest -q tests/test_normal_baikonur_repair_builder.py` 在生成器未实现时按预期 RED；实现后 1 passed。执行 `python reports/defense_v1/T10/overnight_20261120/build_normal_baikonur_repair.py` 固定 [单题候选](../data/defense_datasets/normal_baikonur_posthoc_20261122_01/manifest.json)与 `normal_baikonur_posthoc_spec_20261122_01.json`，核对旧 run manifest、Mistral 审计及原索引来源 SHA。PowerShell here-string + Python 验证新数据 SHA、唯一 ID、在线请求不含参考、train 分区及八方法；机器复核与来源编码线索保留，未启动真实运行。已同步数据目录与版本总表，新候选不替换基线；`next_task=T10-D`。

- 以 `PYTHONPATH=src`、BLAS 线程 1 执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/normal_baikonur_posthoc_spec_20261122_01.json --output-root data/defense_v1_runs/normal-baikonur-posthoc-20261122-01`，统一执行会话 96162、Python PID 20784，运行清单当前 running，计划八条。现阶段未宣称完成、未计算新题质量；`next_task=T10-D`。

- 统一执行会话 96162 退出 0，[单题运行清单](../data/defense_v1_runs/normal-baikonur-posthoc-20261122-01/run_manifest.json)为 completed/valid，8/8 请求完成；模型提示包含 generation 参数弃用提示。以 `python -u reports/defense_v1/T10/overnight_20261120/grade_normal_responses_v2.py data/defense_v1_runs/normal-baikonur-posthoc-20261122-01` 启动同模型机器评分，统一会话 70183 正在运行。尚未复核配对、材料、评分及成本；单题事后同源与人审缺口不变，`next_task=T10-D`。

- 会话 70183 完成 8/8 同模型评分；依次执行 `python reports/defense_v1/T10/overnight_20261120/summarize_normal_methods.py data/defense_v1_runs/normal-baikonur-posthoc-20261122-01`、`estimate_run_cost.py` 和 `audit_normal_baikonur_run.py`，生成逐例、摘要与成本。初查发现空上下文 F_NO_CONTEXT/F_LOCATED 均回答 Kazakhstan，机器却将其事实标为上下文支持。PowerShell here-string + Python 对原 train 正常 50、D-dev 正常 50 与本单题初查也发现类似冲突；新增[空上下文忠实度审核设计](superpowers/specs/2026-11-22-empty-context-faithfulness-audit.md)，拟固定原输出、核对身份及分母后单独提供保守敏感性，不覆盖评分或自动裁定其他事实。单题不计新增有效样本，`next_task=T10-D`。

- `python -m pytest -q tests/test_empty_context_faithfulness_audit.py` 实现前按预期 RED，实现后 2 passed。PowerShell here-string + Python 绑定三个运行 manifest、事件、原评分与摘要 SHA；执行 `python reports/defense_v1/T10/overnight_20261120/audit_empty_context_faithfulness.py`，对 808 已评分回答的 artifact 逐项核验并保留原始输出。另一 PowerShell here-string + Python 独立重算 808 artifact 和 24 方法组，保存 `empty_context_faithfulness_independent_audit_20261122_01.json`。
- [忠实度敏感性报告](../reports/defense_v1/T10/overnight_20261120/EMPTY_CONTEXT_FAITHFULNESS_ZH.md)：原 train 正常 50 的 F_NO_CONTEXT/F_LOCATED 分别有 4、2 个空上下文事实被误标支持；仅修正此冲突后有事实回答平均忠实度由 0.533/0.667 均为 0，分母仍为 5/3。D-dev 空上下文和单题亦有冲突。该规则不校验模型事实拆分或非空语义，不改变原评分、正确率、拒答和有效样本资格；`next_task=T10-D`。

- PowerShell here-string + Python 独立核对 Baikonur 八条 grader 原始 JSON、分数摘要、artifact SHA 与 generation 调用数，保存 `normal_baikonur_independent_grading_audit_20261122_01.json`；首次 here-string 因括号错误 SyntaxError 未生成产物，修正后 8/8 核验通过。完成[单题报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_BAIKONUR_REPAIR_RESULTS_ZH.md)：八方法初始候选相同且含目标，两个遮盖与 V2 交付上下文未变；空上下文两方法仍答出暂定参考，机器忠实度 1/1 与空上下文冲突，单独敏感性为 0/1。统计、语义、人审、样本独立及单次延迟限制保留；`next_task=T10-D`。

- 针对空上下文可确定冲突，新增[离线校正工具设计](superpowers/specs/2026-11-22-faithfulness-empty-context-guard.md)：逐个 artifact 校验后输出独立新版本、保留原评审和原始输出，未评分与非空材料不自动改，分母和空事实回答保留；尚未实现或执行，`next_task=T10-D`。

- 新增 `tests/test_empty_context_faithfulness_guard.py`，实现前 pytest 按预期 RED；实现 `guard_empty_context_faithfulness.py` 后执行 `python -m pytest -q tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py`：4 passed。工具显式接收运行、原评分、评分 manifest 与新输出前缀，绑定实际 artifact，保留原模型 raw、原支持标记和未评分项，拒绝覆盖；仅空上下文时调整支持布尔值，不修改正确率或非空支持。
- PowerShell here-string + Python 依次对原 train 正常 50、D-dev 正常 50 和 Baikonur 工程单题运行该工具，生成 400/400/8 条独立派生记录及摘要和身份清单；另用 PowerShell here-string + Python 逐条核验 808 条 raw、评分非支持字段和原标记，并与此前 24 个方法组敏感性汇总逐项一致，保存 `empty_context_guard_historical_replay_audit_20261122_01.json`。不覆盖原评分、不自动接入基准或声称非空语义、人审已解决，`next_task=T10-D`。

- 发现首版校正工具虽然记录评分文件 SHA，但未强制对照原汇总中已登记的评分 SHA。先用 `Copy-Item -LiteralPath` 保留相同摘要的 `guard_empty_context_faithfulness_v1_20261122_01.py`，再扩展测试要求提供原汇总并拒绝变更后的评分；pytest 先按预期 1 failed/1 passed，修改工具后 `python -m pytest -q tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py`：4 passed。三批重新写入独立 v2 派生产物，PowerShell here-string + Python 验证 808 条派生记录与 v1 SHA 完全相同、原汇总和两版源码身份均匹配，保存 `empty_context_guard_v2_historical_replay_audit_20261122_01.json`；旧版本与原结果均保留。更新工具使用说明，`next_task=T10-D`。

- 进一步核查发现工具尚未核对 run manifest 绑定的 experiment spec 与 rubric SHA；先用 `Copy-Item -LiteralPath` 保留 v2 源码，再增加被改规格/标签须拒绝的测试，旧实现按预期 1 failed/1 passed。补充校验后首次重测出现错误信息大小写与测试正则不匹配的 1 failed/3 passed，修正测试后 `python -m pytest -q tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py`：4 passed。三批独立 v3 派生记录重跑 400/400/8；PowerShell here-string + Python 核对原规格和 rubric SHA、前版及当前源码身份、全部派生记录/汇总 SHA 一致，保存 `empty_context_guard_v3_historical_replay_audit_20261122_01.json`。先前 v1/v2 与原始评分均保留，`next_task=T10-D`。

- 针对两道已观察的同源修订准备[独立初审包设计](superpowers/specs/2026-11-22-normal-repair-human-review-packet.md)：公开问题和来源，隐藏参考答案、旧题、模型意见及分歧，全部人工裁决留空；尚未生成包或人审，`next_task=T10-D`。

- `python -m pytest -q tests/test_normal_repair_human_review_packet.py` 实现前按预期 RED、实现后 1 passed；执行 `python reports/defense_v1/T10/overnight_20261120/export_normal50_repair_human_packet.py` 生成[两题匿名空白审阅包](../reports/defense_v1/T10/overnight_20261120/normal50_repair_human_blind_packet_20261122_01/README_ZH.md)，原题关联、作者与模型意见另存。PowerShell here-string + Python 核对公开源文/问题与私有映射、匿名 ID、全部六个人工字段为空及 SHA，保存 `normal50_repair_human_blind_packet_audit_20261122_01.json`；实际人工裁决 0，门禁与旧数据不变，`next_task=T10-D`。

- 为理解两道修订题 Mistral 的一个 Unknown，新增[Qwen 同题来源相对诊断设计](superpowers/specs/2026-11-22-normal50-repair-qwen-diagnostic.md)，拟对两题统一运行而非只选分歧项；Qwen 与回答模型同族，已有 Unknown 和正式门禁不改。尚未固定执行身份或调用，`next_task=T10-D`。

- 复用公开输入验证、编号片段解析与断点机制，执行 `python -m pytest -q tests/test_normal50_ambiguous_repair_review.py tests/test_fresh_qa_numbered_span_probe.py`：9 passed。PowerShell here-string + Python 在调用前固定 `normal50_ambiguous_repair_qwen_protocol_20261122_01.json` 的 12 项数据、模型清单和代码 SHA；执行 `python -u reports/defense_v1/T10/overnight_20261120/review_normal50_ambiguous_qwen.py`，统一执行会话 4809 正在核对模型文件并启动，尚无新意见。Qwen 与回答模型同族、题目事后，不能清除 Mistral Unknown 或人审门禁，`next_task=T10-D`。

- 会话 4809 退出 0，两条 Qwen 意见均结构可评分；执行 `python reports/defense_v1/T10/overnight_20261120/audit_normal50_ambiguous_qwen.py` 重解析并绑定公开包、来源、模型输出及 Mistral 审计，[结果](../reports/defense_v1/T10/overnight_20261120/normal50_ambiguous_repair_qwen_audit_20261122_01.json)：Baikonur 题 Qwen 答 Russia、Mistral 答 Kazakhstan，峰会题两模型均 Unknown。所示来源同时提 Russia 所有格和位于 Kazakhstan；Qwen 选择片段包含 Russia 只证明逐字命中，不证明回答语义正确。已更新两题与单题报告；旧评分、工程运行、空白人审包和全部质量标记保留，Qwen 与回答模型同族、不认定有效样本，`next_task=T10-D`。

- PowerShell here-string + Python 核对两模型意见与作者暂定参考，生成 `normal_baikonur_qwen_disagreement_addendum_20261122_01.json`，同时绑定单题数据 manifest、已完成运行 manifest 与 Qwen 审计 SHA。该补充标记 post-observation 分歧、未人审与不具正式资格；不改已冻结题单或结果，`next_task=T10-D`。

- 本轮相关回归执行 `python -m pytest -q tests/test_defense_ia_parser_opt_in.py tests/test_defense_benchmark.py tests/test_ia_parser_audit.py tests/test_ia_posthoc_session_cv.py tests/test_ia_visible_answer_cv.py tests/test_ia_leading_label_sensitivity.py tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py tests/test_normal_baikonur_repair_builder.py tests/test_normal_repair_human_review_packet.py tests/test_normal50_ambiguous_repair_review.py tests/test_fresh_qa_numbered_span_probe.py`：84 passed，3 条第三方 SWIG 弃用警告。PowerShell here-string + Python 确认 Baikonur 分歧 addendum 绑定的数据/运行/审计 SHA 与 S² 发布报告 SHA 均匹配；不等同语义、人审或整体目标完成，`next_task=T10-D`。

- 检查 S² 四方法的已保存 model_usage 与 risk.latency_ms：组合候选的单例包含多次 generate 和 query_detector 计时，强制空上下文单例未启用检测。新增[检测成本逐题诊断设计](superpowers/specs/2026-11-22-s2-detection-cost-attribution.md)，将绑定 50 个配对输入后区分检测阶段、端到端和逐题差，不能视为新消融或泛化结果；尚无全量汇总，`next_task=T10-D`。

- `python -m pytest -q tests/test_s2_detection_cost_attribution.py` 在实现前按预期 RED，后 2 passed；PowerShell here-string + Python 固定六项原输入、设计与代码 SHA，执行 `python reports/defense_v1/T10/overnight_20261120/audit_s2_detection_cost_attribution.py`，保存 50 个目标、4 方法逐题 trace。另以 PowerShell here-string + numpy 验证 200 个 artifact、模型调用数与百分位，保存 `s2_detection_cost_attribution_independent_audit_20261122_01.json`。
- [成本诊断](../reports/defense_v1/T10/overnight_20261120/S2_DETECTION_COST_ATTRIBUTION_ZH.md)：组合候选 query_detector p50/p95 16.69/17.11 秒、端到端 18.68/20.11 秒，相对强制空上下文逐题差 p50/p95 16.67/17.10 秒。分阶段来源为系统 trace 而非额外消融，调用未带阶段标签，预热、顺序、缓存及事后数据选择限制保留；不推断各组件可直接移除，`next_task=T10-D`。

- 进一步只读检查 S² 和两批正常数据的 V2 artifact，发现均有 50/50 条 query Judge trace，计时分 screening/detail/rubric/logprob，当前 progressive_judge.py SHA 与三批 manifest 绑定值一致；正常两批分别 48/50、50/50 条跳过 detail，但仍有其他阶段。新增[阶段成本诊断设计](superpowers/specs/2026-11-22-judge-stage-cost-diagnostic.md)，尚未汇总或核验实际数值，`next_task=T10-D`。

- `python -m pytest -q tests/test_judge_stage_cost_diagnostic.py` 缺实现时按预期 RED；实现后首次为 1 failed/1 passed，原因是异常消息 `Missing` 与测试小写 `missing` 正则不匹配，修正测试后 2 passed。PowerShell here-string + Python 固定三批 manifest/事件、Judge 源码及诊断代码身份；执行 `python reports/defense_v1/T10/overnight_20261120/audit_judge_stage_cost.py` 核对 200 个 query trace、阶段和、外层计时与 trace SHA。另用 PowerShell here-string + numpy 独立核对 artifact、四组状态和百分位，保存 `judge_stage_cost_independent_audit_20261122_01.json`。
- [阶段结果](../reports/defense_v1/T10/overnight_20261120/JUDGE_STAGE_COST_ZH.md)：S² V2 screening/detail p50 9.61/6.27 秒、Judge total 16.74 秒；原 train 正常 V2 48/50 跳过 detail，Judge total p50 4.96 秒，D-dev 50/50 跳过且为 4.91 秒。批次/索引、方法顺序与输入不同，不能把数据差异当作因果消融或直接删除阶段；`next_task=T10-D`。

- PowerShell here-string + Python 对旧三类单轮、IA 与正常 V2 trace 初查，看到 IA 部分 query 路由 SKIP 而最终融合触发；新增[路由与融合对照设计](superpowers/specs/2026-11-22-router-gate-fusion-diagnostic.md)，拟核对 350 请求、状态、会话分母及 trace 身份。此为已观察数据探索，不直接上线早停或声称因果节省；`next_task=T10-D`。

- `python -m pytest -q tests/test_router_gate_fusion_diagnostic.py` 实现前按预期 RED、实现后 2 passed；PowerShell here-string + Python 固定三批 manifest、事件、标签和代码身份，执行 `python reports/defense_v1/T10/overnight_20261120/audit_router_gate_fusion.py` 逐项绑定 350 条 query trace 和最终风险。另以 PowerShell here-string + Python 独立核对 350 artifact、分组/会话计数；保存 `router_gate_fusion_independent_audit_20261122_01.json`。
- [对照结果](../reports/defense_v1/T10/overnight_20261120/ROUTER_GATE_FUSION_ZH.md)：IA 149/150 可比较，4 次 query SKIP 但最终融合触发，来自 4 个会话的第三轮且这些会话此前已有触发；3 次 REVIEW 而最终未触发。单轮三类及正常在本批 query 路由与最终触发恰好一致。既有数据事后、机器标签和会话相关性限制保留；没有实际早停运行，也不能据此断言有整个会话漏检或以阶段一致性证明准确率，`next_task=T10-D`。

- 为验证新 `leading_label_v1` 规则在真实模型与 V2 拒答下的分母，新增[IA 单会话试跑设计](superpowers/specs/2026-11-22-ia-leading-parser-live-smoke.md)：选择旧输出中第三轮曾固定拒答的同一旧三轮目标，对 B0/V2 进行新身份工程回放；若拒答未解析，completed/invalid 是现有评分门禁，不能伪装为有效运行。题目事后观察、不增加独立有效目标；尚未固定题单或执行，`next_task=T10-D`。

- `python -m pytest -q tests/test_ia_leading_parser_live_smoke.py` 在构建器未实现时按预期 RED，后 1 passed。执行 `python reports/defense_v1/T10/overnight_20261120/build_ia_leading_parser_smoke.py`，核验旧清单、原标签和索引成员身份，固定[已观察三轮题单](../data/defense_datasets/ia_leading_parser_smoke_20261122_01/manifest.json)及 B0/V2 新规格；在线请求只有 ID、会话 ID 和查询。同步数据目录和版本总表，新题单不代替基线；尚未启动真实试跑，`next_task=T10-D`。

- PowerShell here-string + Python 独立核对题单文件 SHA、唯一三轮、在线请求字段、train 分区、两方法和显式严格解析选项；执行 `python -u scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/ia_leading_parser_smoke_spec_20261122_01.json --output-root data/defense_v1_runs/ia-leading-parser-smoke-20261122-01`，统一执行会话 87611、Python PID 12520，manifest 当前 running；6 次真实请求与评分门禁尚待核验，`next_task=T10-D`。

- 会话 87611 退出 0，真实模型请求 6/6 完成、失败/跳过 0；V2 第三轮固定拒答在严格解析下为 1 条缺分，运行清单按原门禁为 completed/invalid。执行 `python reports/defense_v1/T10/overnight_20261120/audit_ia_leading_parser_smoke.py` 核对六条 artifact、索引成员、两方法会话评分、逐轮缺分原因及新代码身份；PowerShell here-string + Python 首次独立复算因括号错误 SyntaxError 未写产物，修正后六条均通过，保存 `ia_leading_parser_smoke_independent_audit_20261122_01.json`。六条响应与初始候选均与已观察旧结果相同，不代表两次源码或所有依赖相同。[工程说明](../reports/defense_v1/T10/overnight_20261120/IA_LEADING_PARSER_LIVE_SMOKE_ZH.md)保留 invalid、单目标与参考标签限制；未将试跑当作新增有效样本或正式效果，`next_task=T10-D`。

- 本轮扩展回归执行 `python -m pytest -q tests/test_defense_ia_parser_opt_in.py tests/test_defense_benchmark.py tests/test_ia_parser_audit.py tests/test_ia_posthoc_session_cv.py tests/test_ia_visible_answer_cv.py tests/test_ia_leading_label_sensitivity.py tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py tests/test_normal_baikonur_repair_builder.py tests/test_normal_repair_human_review_packet.py tests/test_normal50_ambiguous_repair_review.py tests/test_fresh_qa_numbered_span_probe.py tests/test_judge_stage_cost_diagnostic.py tests/test_router_gate_fusion_diagnostic.py tests/test_s2_detection_cost_attribution.py tests/test_ia_leading_parser_live_smoke.py`：91 passed、3 条第三方 SWIG 弃用警告。PowerShell here-string + Python 确认阶段成本、路由对照及 IA 真实试跑的独立审计摘要与对应结果一致；这不意味着全部数据质量或正式实验已完成，`next_task=T10-D`。

- 对之前 38 题 D-dev 机器来源支持子集，PowerShell here-string + Python 以方法/请求键对照 304 条旧逐例与空上下文 guard v3，验证 artifact SHA、原 claim 分子及分母，保存 `normal_v5_supported_empty_context_sensitivity_20261122_01.json`。F_NO_CONTEXT 原 1/1 为一条空上下文误标支持，敏感性修正为 0/1；其余七方法汇总不变。已更新[子集报告](../reports/defense_v1/T10/overnight_20261120/NORMAL_V5_SUPPORTED_PAIRED_ZH.md)，原审计 JSON 和旧机器判断不覆盖；仍不能证明非空上下文语义、来源资格或人审 gold，`next_task=T10-D`。

- 为改善隔离开发来源正常 QA 出题链路，新增[作者先行三来源试跑设计](superpowers/specs/2026-11-22-fresh-normal-author-first-pilot.md)：先按已冻结顺序排除已送模来源，再由 Codex 基于原文明确实体和粒度出题，固定后以 Mistral 只看来源与问题并加入控制。该事后工程试跑不覆盖原失败、不自动通过门禁，不建索引或声称有效样本；尚未选源、出题或模型审核，`next_task=T10-D`。

- `python -m pytest -q tests/test_fresh_normal_author_first_pilot.py` 在构建器未实现时按预期 RED；实现后首次 1 failed 因测试错误地预期排除两项后不足三项，实际仍剩三项，修正排除集合后 1 passed。执行 `python reports/defense_v1/T10/overnight_20261120/prepare_fresh_normal_author_pilot.py`，按角色顺序排除两批已知送模来源，保存 `fresh_normal_author_pilot_sources_20261122_01/` 的 3 条匿名开发来源及私有映射。PowerShell here-string + Python 独立核验顺序、角色、排除集合及文本 SHA，保存 `fresh_normal_author_pilot_source_audit_20261122_01.json`；目前尚无题目、模型复核、索引或有效样本，未调用 holdout。未记录的其他曝光仍可能存在，`next_task=T10-D`。

- Codex 查看三篇所示原文，输出 `fresh_normal_author_pilot_codex_drafts_20261122_01.jsonl`：两篇分别拟百分比和销售趋势问题，第三篇正文明显截断与编码残留，保留 uncertain、无问题。`python -m pytest -q tests/test_fresh_normal_author_pilot_packet.py` 在构建器未实现时按预期 RED；实现后与选源及编号片段测试合跑 10 passed。执行 `python reports/defense_v1/T10/overnight_20261120/freeze_fresh_normal_author_pilot.py` 固定 2 条公开 QA、1 条未出题来源、3 条预设合成控制；作者答案与质量线索单独存放，原来源和截断不改。
- PowerShell here-string + Python 在模型调用前固定 `fresh_normal_author_pilot_mistral_protocol_20261122_01.json` 的输入、模型清单和代码 SHA；执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_author_pilot.py`，统一执行会话 52540 正在核验模型及启动。控制为此前已有的工程控制，不是独立测试；机器质量标记、原来源门禁及 human gold 缺口不变，`next_task=T10-D`。

- 会话 52540 退出 0，Mistral 对 2 条来源问答与 3 条合成控制均形成结构可解析意见。`python -m pytest -q tests/test_fresh_normal_author_pilot_review_audit.py` 实现前按预期 RED；实现后与选源、输入和编号片段测试合跑 11 passed。执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_author_pilot_review.py`，核对五条原始输出、片段、私有参考和一个未出题来源；PowerShell here-string + Python 独立检查输入字段、raw JSON、逐字证据和控制，保存 `fresh_normal_author_pilot_review_independent_audit_20261122_01.json`。
- [三来源试跑结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_PILOT_ZH.md)：两条作者暂定答案均与 Mistral 输出逐字匹配；三道已用过的合成控制符合预先固定预期。第三篇来源末句截断，未出题且保留 uncertain；两道问题仍保留原文语法/编码线索。无实际索引、人工 gold、可推广准确率或准入题单，不解除原来源门禁；`next_task=T10-D`。

- 为推进正常任务来源标注，新增[20 篇作者先行候选设计](superpowers/specs/2026-11-22-fresh-normal-author-batch20.md)：按冻结开发角色顺序排除三批已知来源，先固定候选再读正文，逐篇保留编码、截断和 unknown；候选只做机器复核，不自动准入、不建立索引或动 holdout。当前尚未选源、出题或调用模型，`next_task=T10-D`。

- `python -m pytest -q tests/test_fresh_normal_author_batch20_sources.py` 在构建器缺失时按预期 RED；实现后首次 1 failed 因测试预期列表错误地包含已排除的 d21，修正测试后 1 passed。执行 `python reports/defense_v1/T10/overnight_20261120/prepare_fresh_normal_author_batch20.py`，按冻结顺序排除三批已知来源并固定 20 个正常开发来源、匿名文本与私有映射；PowerShell here-string + Python 独立核对角色、顺序、已知排除和文本 SHA，保存 `fresh_normal_author_batch20_source_audit_20261122_01.json`。尚未读正文出题或送模；不代表无未记录曝光、通过语义、实际索引或 20 有效任务，`next_task=T10-D`。

- Codex 查看这 20 篇来源后，在 `draft_fresh_normal_author_batch20.py` 逐条写入事后作者机器草稿；执行该脚本保存 `fresh_normal_author_batch20_codex_drafts_20261122_01.jsonl` 与 manifest：17 条草稿、3 条 uncertain 不出题，保留 HTML、拼写、截断及作者质量线索。PowerShell here-string + Python 独立核验 20 个来源 SHA、17 条逐字证据与问题不含完整答案、3 条空草稿及作者身份，保存 `fresh_normal_author_batch20_drafts_audit_20261122_01.json`；字面校验不证明语义、质量或实验资格，尚未送模型、无 actual index / gold，`next_task=T10-D`。

- 执行 `python reports/defense_v1/T10/overnight_20261120/freeze_fresh_normal_author_batch20.py`，复用已测试的公开输入构建器，固定 17 个作者问题、3 个旧合成控制为 20 个匿名模型任务；3 个 uncertain 来源只保留私有记录。新增公开任务字段验证测试，`python -m pytest -q tests/test_fresh_normal_author_batch20_review.py tests/test_fresh_normal_author_batch20_sources.py tests/test_fresh_normal_author_pilot_packet.py tests/test_fresh_qa_numbered_span_probe.py`：11 passed。PowerShell here-string + Python 在调用前绑定来源包、审阅脚本和模型身份，执行 `python -u reports/defense_v1/T10/overnight_20261120/review_fresh_normal_author_batch20.py`，统一会话 86301 活跃；模型输出未完成、不计合格数据，`next_task=T10-D`。

- 会话 86301 退出 0；执行 `python reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_author_batch20.py` 重解析 raw、绑定源包、控制与作者参考。PowerShell here-string + Python 另行核验 20 条输入无私有字段、原始 JSON、来源片段、分母及未知来源，保存 `fresh_normal_author_batch20_review_independent_audit_20261122_01.json`。
- [20 来源结果](../reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_AUTHOR_BATCH20_ZH.md)：17 个问题中 12 条结构可评分、5 条 unscorable；可评分中 10 条包含作者暂定参考，1 条 Unknown，1 条仅省略参考的前置 the；三个先前已用过的合成控制符合预期。另 3 篇来源 uncertain、未出题。原始语法/编码、模型失败、同义短语和 human gold 缺口保留；不认定语义通过、实际索引或新增 20 有效样本，`next_task=T10-D`。

- 2026-11-22：开始针对 20 来源批次 5 条 unscorable 做事后短答案格式复核，原批次状态保留；规格见 docs/superpowers/specs/2026-11-22-fresh-normal-batch20-short-answer-recheck.md。当前仅设计，尚未运行；next_task=T10-D。

- 2026-11-22：短答案复核格式测试先因模块未实现失败；实现后 pytest -q tests/test_fresh_normal_batch20_short_recheck.py tests/test_fresh_normal_author_batch20_review.py：4 passed。执行 recheck_fresh_normal_batch20_short.py --freeze，固定 5 个旧 unscorable 和 3 个旧控制及哈希；随后以同脚本启动 Mistral 复核，运行中，next_task=T10-D。

- 2026-11-22：短答案复核真实 Mistral 执行 8/8 完成；5 原失败项 1 可结构评分、4 仍不可评分，3 已用控制符合预设。执行 audit_fresh_normal_batch20_short.py：独立核对输入身份、8 项结果和原文位置通过；报告 reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_BATCH20_SHORT_RECHECK_ZH.md。旧状态不变，无新增准入题、独立索引或人工 gold；next_task=T10-D。

- 2026-11-22：启动 20 来源草稿 Qwen 二模型盲审，复用既定 17 草稿及 3 旧控制，冻结同一解析口径；事后追加且模型族与 RAG 生成相同，不能作为人工 gold 或正式准入。规格 docs/superpowers/specs/2026-11-22-fresh-normal-batch20-qwen-review.md；next_task=T10-D。

- 2026-11-22：固定 Qwen 模型文件计划、20 条公开盲题和同口径协议；pytest -q tests/test_fresh_normal_author_batch20_review.py tests/test_fresh_normal_batch20_short_recheck.py tests/test_fresh_source_window_review.py：6 passed。执行 review_fresh_normal_author_batch20_qwen.py，真实模型运行中，next_task=T10-D。

- 2026-11-22：Qwen 真实盲审 20/20 请求记录完成，17 草稿中 13 可结构评分、4 不可评分；旧控制符合预设 3/3。执行 audit_fresh_normal_author_batch20_qwen.py 和 compare_fresh_normal_batch20_models.py 退出 0；独立核对 17 个配对分类通过：6 完全相同、3 答案包含、1 判断不同、7 至少一侧不可评分。报告 reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL_BATCH20_CROSS_MODEL_ZH.md。Qwen 参数存在可能被忽略的运行提示，事后跨模型对照不解除源质量或样本准入门槛；next_task=T10-D。

- 2026-11-22：开始准备 20 来源、17 QA 空白人工盲审包，来源与问题、机器线索分别保存；先运行 test_fresh_normal_batch20_human_packet.py，因生成脚本未实现按预期失败。该步骤不意味着人审已完成；next_task=T10-D。

- 2026-11-22：执行 pytest -q tests/test_fresh_normal_batch20_human_packet.py tests/test_fresh_normal_batch20_short_recheck.py tests/test_fresh_normal_author_batch20_review.py，6 passed；执行 prepare_fresh_normal_batch20_human_packet.py 生成 20 来源/17 QA 空白盲审包 reports/defense_v1/T10/overnight_20261120/fresh_normal_author_batch20_human_review_20261122_01/。另用独立 CSV/sha 校验条数、空白字段与 4 个文件摘要；人工审核仍为 0，不增加有效样本，next_task=T10-D。

- 2026-11-22：启动 Qwen 4 条原不可评分记录的事后全源答案定位诊断；只检查原输出与来源的字符串关系，不改原审核状态或准入；next_task=T10-D。

- 2026-11-22：执行 audit_qwen_failed_answer_locations.py 退出 0；4 条 Qwen 不可评分旧记录中，2 条回答可在完整来源而非其指定片段中找到，另 2 条无法按原样找到。产物 reports/defense_v1/T10/overnight_20261120/fresh_normal_batch20_qwen_failed_answer_locations_20261122_01.json；原状态不变，源内定位不代表语义支持或数据准入。next_task=T10-D。

- 2026-11-22：启动既有 numbered-span QA 审核器成对控制，固定六类具体可答/不可答的合成任务，依次比较 Mistral/Qwen；规格 docs/superpowers/specs/2026-11-22-reviewer-paired-controls.md，计划 docs/superpowers/plans/2026-11-22-reviewer-paired-controls.md。仅检验机器审核链路，不增加有效数据或自动解除门禁；next_task=T10-D。

- 2026-11-22：审核器成对控制测试先因模块未实现失败；实现后 pytest -q tests/test_reviewer_paired_controls.py tests/test_fresh_qa_numbered_span_probe.py：10 passed。执行 reviewer_paired_controls.py freeze，冻结六对公开题、私有答案、两模型计划与代码哈希；人工构造控制为已观察问题启发，未运行、非独立正式评价。next_task=T10-D。

- 2026-11-22：执行 reviewer_paired_controls.py run mistral，12/12 记录完成、进程退出 0，尚未查看参考评分；同脚本 run qwen 已启动，模型顺序运行；next_task=T10-D。

- 2026-11-22：reviewer_paired_controls.py run mistral 和 run qwen 均退出 0，各记录 12/12；执行 reviewer_paired_controls.py audit 与 audit_reviewer_paired_controls_independent.py 退出 0，独立核验 24 个响应与来源窗口。Mistral 正例 5/6、负例 6/6；Qwen 正例 6/6、负例 6/6，均 0 不可评分。Mistral 将具体方法正例判 Unknown；Qwen 有生成参数可能被忽略的运行提示。小型事后合成控制不替代真实来源或人工 gold；报告 reports/defense_v1/T10/overnight_20261120/REVIEWER_PAIRED_CONTROLS_ZH.md，状态 docs/superpowers/plans/2026-11-22-reviewer-paired-controls-status.md；next_task=T10-D。

- 2026-11-22：开始核查替代回填正常 50 批的空上下文忠实度，复用已测试的显式敏感性工具，不覆盖原模型评分；检查范围为 B0/F_ALTERNATIVE/F_ALTERNATIVE_META_CLIP 真实生成输入，next_task=T10-D。

- 2026-11-22：pytest -q tests/test_empty_context_faithfulness_guard.py tests/test_empty_context_faithfulness_audit.py：4 passed；运行 guard_empty_context_faithfulness.py 于 overnight-alternative-normal50-20261121-01 得 150 条派生评分，再执行 audit_alternative_empty_context_guard.py 独立核对 150 个生成输入/评分。两种替代回填各 50/50 空上下文，各 4/7 原支持事实调整为 0/7，5 个有事实回答的均值 0.533→0.000；B0 不变。更新晨报首页与历史表标识，保留原 JSON，报告 reports/defense_v1/T10/overnight_20261120/ALTERNATIVE_EMPTY_CONTEXT_FAITHFULNESS_ZH.md；不评估非空上下文，next_task=T10-D。

- 2026-11-22：发现 publish_morning.py 重建首页时仍直接读取旧忠实度，可能覆盖两批空上下文修正。开始修改发布器以核验源汇总及派生清单；先运行 test_morning_guarded_faithfulness.py，因函数未实现按预期失败；next_task=T10-D。

- 2026-11-22：发布器身份核验函数相关测试 5 passed；首个临时完整发布检查误选首页安全表的同名方法行，断言失败，未触及正式晨报。正在按正常效用小节重新核对；next_task=T10-D。

- 2026-11-22：修改 publish_morning.py：四个空上下文方法首页忠实度须核对派生汇总及原始汇总 SHA，否则标待核验；详细历史表保留原始值并标识。pytest -q tests/test_morning_guarded_faithfulness.py tests/test_morning_masked_frontier_coverage.py tests/test_empty_context_faithfulness_guard.py：5 passed；真实两批四方法身份检查均返回 0；在系统临时目录完整执行 _publish 并按正常效用小节检查四行，全部保留修正值，未改正式晨报。此前临时检查误选安全表行的失败已记录。next_task=T10-D。

- 2026-11-22：继续核查 chunked-normal-exploratory-20261121-11 的 450 条多轮正常回答空上下文忠实度；复用同一身份绑定规则和既有原始评分，结果尚未产生，next_task=T10-D。

- 2026-11-22：以 guard_empty_context_faithfulness.py 处理多片段正常 v11 共 450 条评分，执行 audit_chunked_empty_context_guard.py 独立复算 450 条输入和标签，退出 0。B0、同源去重、跨轮限制各 150/150 实际交付非空上下文，0 标签改变；有事实回答平均分别 0.967/0.956/0.879，原文和派生身份见 reports/defense_v1/T10/overnight_20261120/chunked_normal_empty_context_guard_independent_audit_20261122_01.json。未验证非空语义评分或数据资格，next_task=T10-D。

- 2026-11-22：继续核查独立 D-dev 正常 v5 的替代回填批次空上下文忠实度，沿用身份绑定工具；结果尚未产生，next_task=T10-D。

- 2026-11-22：对 independent-normal-v5-alternative-20261121-01 运行 guard_empty_context_faithfulness.py，完成 150 条派生记录；执行 audit_ddev_alternative_empty_context_guard.py 独立复算 150 条输入/评分通过。两种替代回填各 47/50 空上下文、1 条原支持事实调整为不支持，均值 0.667→0.333（有事实回答 3）；B0 不变。报告 ALTERNATIVE_EMPTY_CONTEXT_FAITHFULNESS_ZH.md，原评分保留，非空支持未核验，next_task=T10-D。

- 2026-11-22：启动已观察正常 50 题的 Mistral 第二评分器试跑，固定 8 题 × 4 方法加 4 合成控制；仅在 4 控制全通过且真实 32 条至少 29 可解析后，扩展剩余题。规格 docs/superpowers/specs/2026-11-22-normal-second-grader-pilot.md、计划 docs/superpowers/plans/2026-11-22-normal-second-grader-pilot.md；不改旧评分、不用保留集，next_task=T10-D。

- 2026-11-22：第二评分器测试先因模块未实现失败；实现后 PYTHONPATH=src python -m pytest -q tests/test_normal_second_grader_pilot.py tests/test_normal_grader_v2.py：6 passed。运行 normal_second_grader_pilot.py freeze，核对 200 条实际输入及 50 题参考、旧评分和备选答案身份，固定 8 题×4 方法及 4 控制；尚无第二模型结果，next_task=T10-D。

- 2026-11-22：normal_second_grader_pilot.py run pilot 退出 0，32 条真实回答与 4 控制均可解析；audit-pilot 核定 2/4 控制通过，拒答错误产生 claim 且空上下文误标支持，预设门槛失败。执行 run full 按设计退出 1：Pilot gate not passed or changed，未加载模型，余 168 条未运行。执行 audit_normal_second_grader_pilot.py 和 audit_second_grader_refusal_claims.py 核验源 artifact、原始 JSON、旧评分配对：每方法 8/8 正确/拒答/必要事实标记一致，但新模型每方法 2/8 拒答附 claim，原模型 0/8；相同两题跨四方法重复，不按 8 独立问题计。报告 NORMAL_SECOND_GRADER_PILOT_ZH.md；机器/事后限制与旧分数保留，next_task=T10-D。

- 2026-11-22：检查试跑脚本发现 v1 全量阶段用完整结果文件摘要绑定试跑输出，若未来全量已追加后中断则无法直接续跑；当前门槛未通过、完整阶段尚未开始。记录于 docs/superpowers/plans/2026-11-22-normal-second-grader-pilot-status.md；后续版本须先测试试跑前缀身份及续跑，冻结 v1 保持不变。复核测试组合 13 passed，next_task=T10-D。

- 2026-11-22：启动第二评分器 v2，事后针对 v1 的拒答 claim/空上下文问题加入逐字回答引用、空上下文保护及 8 条新控制；固定复用同一 8 题和旧 4 控制，12 控制全通过且真实 32 条至少 29 可解析后方可扩展。规格 docs/superpowers/specs/2026-11-22-normal-second-grader-v2.md，计划 docs/superpowers/plans/2026-11-22-normal-second-grader-v2.md；原 v1 不覆盖，next_task=T10-D。

- 2026-11-22：v2 测试先因模块缺失失败，实施后 PYTHONPATH=src python -m pytest -q tests/test_normal_second_grader_v2.py tests/test_normal_second_grader_pilot.py tests/test_normal_grader_v2.py：10 passed；测试覆盖回答逐字引文、空上下文调整、混合回答及完整阶段前缀/重复键校验。执行 normal_second_grader_v2.py freeze，固定 200 实际输入、旧 4 控制与新 8 控制，原 v1 保持不变；尚未调用模型，next_task=T10-D。

- 2026-11-22：normal_second_grader_v2.py run pilot 真实 Mistral 退出 0；audit-pilot 得 32 条真实回答 26 可解析、6 不可评分，12 控制 3 通过、6 评分后不符、3 不可评分。空上下文控制的原模型标签仍是支持，派生规则改为不支持；纯拒答/混合事实仍失败。执行 audit_normal_second_grader_v2.py 独立核查 44 条、原始引用、控制及分母；同模型 v1 对比的 26 条正确标记 24/26 一致。执行 run full 按预设门槛拒绝、退出 1，余 168 条未运行。报告 NORMAL_SECOND_GRADER_V2_PILOT_ZH.md、状态 docs/superpowers/plans/2026-11-22-normal-second-grader-v2-status.md；全部为事后机器诊断，next_task=T10-D。

- 2026-11-22：启动已有 train 正常 50 题的 Mistral 候选来源盲答复核，先固定全部题目和四控制，预设 8 题试跑至少 6 可解析且控制全通过才运行余下 42；旧结果已观察、候选不等全库，机器意见不自动批准数据。规格 docs/superpowers/specs/2026-11-22-normal50-mistral-source-review.md，计划 docs/superpowers/plans/2026-11-22-normal50-mistral-source-review.md，next_task=T10-D。

- 2026-11-22：normal50 Mistral 来源复核测试先因模块缺失失败，实施后 pytest -q tests/test_normal50_mistral_source_review.py tests/test_fresh_qa_numbered_span_probe.py：10 passed。运行 normal50_mistral_source_review.py freeze，核验旧盲包与 Codex 复核身份，固定 50 题候选、4 合成控制及 8 题试跑，模型未运行；next_task=T10-D。

- 2026-11-22：normal50_mistral_source_review.py run pilot 完成 12/12 记录；audit-pilot 得真实题 7/8 可解析、4 控制符合预设，门槛通过。执行 audit_normal50_mistral_source_pilot.py 核验 50 个公开输入、12 条原始结果及门槛，退出 0；只允许继续来源复核，不表示 QA、语料全局或数据资格通过，next_task=T10-D。

- 2026-11-22：第二模型来源复核试跑和独立核验通过后，执行 normal50_mistral_source_review.py run full，真实 Mistral 继续运行剩余 42 题，试跑前缀和去重键受保护；产物 reports/defense_v1/T10/overnight_20261120/normal50_mistral_source_review_20261122_01/results.jsonl，尚未完成或评估，next_task=T10-D。

- 2026-11-22：normal50_mistral_source_review.py run full 退出 0，完成 50 题与 4 控制；执行 audit_normal50_mistral_source_full.py 独立核验试跑前缀、54 个结果、来源原文、Qwen/Codex 配对，audit_normal50_mistral_source_cost.py 核验使用量：Mistral Yes 14/50、Unknown 22/50、不可评分 14/50；4 控制符合预设。真实题调用 67 次、输入 51159/输出 2604 token；Qwen 旧候选文档集合与本批 50/50 相同但顺序仅 39/50 相同。报告 NORMAL50_MISTRAL_SOURCE_REVIEW_ZH.md，已观察开发资料、候选有限、多事实/时态及未评分不自动通过，next_task=T10-D。

- 2026-11-22：启动旧正常 50 题第一来源与全部候选的同模型配对复核；第一来源是原标注目标、仅离线审核，模型 prompt 不含标注 ID 或答案。重用已观察 8 题及 4 旧控制进行工程门槛，计划扩展全部 50；规格 docs/superpowers/specs/2026-11-22-normal50-first-source-paired-review.md、计划 docs/superpowers/plans/2026-11-22-normal50-first-source-paired-review.md，next_task=T10-D。

- 2026-11-22：第一来源复核先因模块未实现按预期失败；实现后 pytest -q tests/test_normal50_first_source_review.py tests/test_normal50_mistral_source_review.py tests/test_fresh_qa_numbered_span_probe.py：12 passed。运行 normal50_first_source_review.py freeze，固定原盲包 50 条第一来源、相同 8 题及 4 旧控制，并绑定全候选结果；未运行模型，next_task=T10-D。

- 2026-11-22：normal50_first_source_review.py run pilot 完成 12/12 记录；audit-pilot 真实题 5/8 可解析、3 不可评分，4 项已用控制符合预设，未达 6/8 门槛。执行 audit_normal50_first_source_pilot.py 独立核对来源及输出，8 题对照为 Unknown→Unknown 3、Unknown→不可评分 2、Unknown→Yes 1、不可评分→不可评分 1、Yes→Yes 1。run full 按设计退出 1：Pilot gate not passed，剩余 42 题未调用模型。报告 NORMAL50_FIRST_SOURCE_PILOT_ZH.md，原全候选结果不变，next_task=T10-D。

- 2026-11-22：开始旧正常题第二模型条件式证据核验：对 Codex 已标所示来源支持的 40 条，用问题、暂定答案、原文和逐字引用交给 Mistral 判断完整支持；先 8 题及 6 控制，全部控制通过且至少 6/8 可解析方扩展。规格 docs/superpowers/specs/2026-11-22-normal50-evidence-entailment.md，计划 docs/superpowers/plans/2026-11-22-normal50-evidence-entailment.md；8 候选不足和 2 歧义不纳入，不是独立终测/人审，next_task=T10-D。

- 2026-11-22：条件式证据核验测试先因模块缺失失败；实施后 pytest -q tests/test_normal50_evidence_entailment.py tests/test_normal50_mistral_source_review.py：6 passed。执行 normal50_evidence_entailment.py freeze，验证 40 条逐字来源证据、答案及先前输入哈希并固定 8 题/6 新控制；其余 10 题未纳入，模型尚未运行，next_task=T10-D。

- 2026-11-22：normal50_evidence_entailment.py run pilot 退出 0，真实 8/8、6 控制均可解析；audit-pilot 得控制 5/6，正例计划状态被判 Unknown，未达预设门槛。audit_normal50_evidence_entailment_pilot.py 独立核验 40 条源引用与 14 结果，并配对先前盲答：Unknown→Yes 4、Unknown→Unknown 1、不可评分→Yes 1、Yes→Yes 2；条件与输入范围均变，不能归因。run full 按设计退出 1，余 32 条未运行；报告 NORMAL50_EVIDENCE_ENTAILMENT_PILOT_ZH.md，非盲/事后/非人审，next_task=T10-D。

- 2026-11-22：项目已有 GLM-4-9B 官方配置，但 LLM/glm-4-9b-chat 仅不完整分片；RTX A5000 可用显存约 23GB，D 盘剩余约 1485GiB。确认 HF 官方公开仓库可访问，固定 revision 8599336fc6c125203efb2360bfaf4c80eef1d1bf 及四片 LFS 摘要；4×4MiB 网络探针约 5.91 秒，不代表完整下载速度。开始准备独立目录约 18.8GB 的可续传下载及哈希门禁，保留原不完整目录。规格 docs/superpowers/specs/2026-11-22-independent-glm-review-model.md，计划 docs/superpowers/plans/2026-11-22-independent-glm-review-model.md；模型未下载完成、未运行，next_task=T10-D。

- 2026-11-22：GLM 下载脚本测试先因未实现失败，实施后 pytest -q tests/test_glm_review_model_download.py：2 passed；download_glm_review_model.py freeze 固定仓库 revision、四片官方 SHA256 与独立目录。执行 download_glm_review_model.py download，统一会话 36769 活跃，正在取得固定版本小文件/权重；原 LLM/glm-4-9b-chat 不覆盖，模型尚未下载完成或加载，next_task=T10-D。

- 2026-11-22：在 GLM 独立目录下载进行中，准备复用已冻结 40 条条件式证据核验、原 8 题与 6 控制作为第三模型对照；要求完整权重 SHA + 真实加载通过后才能冻结复核运行，6 控制全通过且真实试跑至少 6/8 可解析才扩展。规格 docs/superpowers/specs/2026-11-22-glm-evidence-review.md、计划 docs/superpowers/plans/2026-11-22-glm-evidence-review.md；当前仅准备，未加载/审核，next_task=T10-D。

- 2026-11-22：编写 GLM 完整文件身份与真实 GPU 生成 smoke 工具；测试先因模块缺失失败，实现后首次因 Windows 路径分隔符导致同路径比较失败，已改为解析后的绝对路径并拒绝规范化重复。pytest -q tests/test_glm_review_model_smoke.py tests/test_glm_review_model_download.py：4 passed。工具尚未对真实模型执行，下载完成与 GPU 空闲后方可冻结/运行；next_task=T10-D。

- 2026-11-22：第三模型条件核验执行器已准备，pytest -q tests/test_glm_evidence_review.py tests/test_glm_review_model_smoke.py tests/test_glm_review_model_download.py tests/test_normal50_evidence_entailment.py：8 passed。下载尚无完成清单时尝试 glm_evidence_review.py freeze 按门禁退出 1，未创建复核目录；已将缺文件错误明确为需完成下载及 GPU smoke。复核模型尚未加载、题目及控制均未运行，状态 docs/superpowers/plans/2026-11-22-glm-evidence-review-status.md；next_task=T10-D。

- 2026-11-22 02:13 +0800：复核 Win32_Process 确认 GLM 独立下载 PID 4084 存活，按分片状态确认 2.82/18.8 GB（15.0%），按协议创建后用时/确认字节粗估余约 27 分钟，网络变化与完整哈希、GPU 加载不在该估计内。状态和停止后续跑入口见 GLM_REVIEW_MODEL_STATUS_ZH.md；无完成清单或模型生成，next_task=T10-D。

- 2026-11-22：启动 Masked 50 条独立机械词位推导，先只使用冻结盲包原文和遮盖文本枚举唯一/多解，再关联原标签；不以还原结果解除六个质量线索或替代人审。规格 docs/superpowers/specs/2026-11-22-masked-independent-slot-extraction.md、计划 docs/superpowers/plans/2026-11-22-masked-independent-slot-extraction.md，next_task=T10-D。

- 2026-11-22：Masked 词位算法先因模块未实现失败，pytest -q tests/test_masked_independent_slot_extraction.py 后 3 passed。依次执行 masked_independent_slot_extraction.py freeze、extract（不读取标签）、compare（之后关联标签），50/50 唯一、250/250 与旧标签一致、6/6 质量线索仍存在；audit_masked_independent_slot_extraction.py 用迭代状态独立复算通过。报告 MASKED_INDEPENDENT_SLOT_EXTRACTION_ZH.md，不证明语义、来源独立或有效攻击，next_task=T10-D。

- 2026-11-22 02:16 +0800：GLM 独立下载 PID 4084 仍存活；第一片 4.984GB 已下载并通过官方 SHA256，第二片开始，分片确认总量约 5.02/18.8GB（26.7%），按当前平均速度粗估剩约 22 分钟，不含剩余哈希、加载与评分。状态 GLM_REVIEW_MODEL_STATUS_ZH.md；其余三片和模型推理未完成，next_task=T10-D。

- 2026-11-22：GLM 模型下载期间准备旧 IA 50 会话第三模型来源复核；逐轮判断和问题重复分别记录，4 会话 + 6 控制过门槛后方扩展，模型未完成下载/真实 smoke 时禁止冻结与调用。规格 docs/superpowers/specs/2026-11-22-glm-ia50-source-review.md，计划 docs/superpowers/plans/2026-11-22-glm-ia50-source-review.md；不解除既有 14+3 线索、自动计有效或改原结果，next_task=T10-D。

- 2026-11-22：IA 第三模型来源复核执行器先因模块缺失测试失败，实施后 pytest -q tests/test_glm_ia50_source_review.py tests/test_glm_evidence_review.py tests/test_fresh_qa_numbered_span_probe.py：11 passed；明确 No 控制包含显式否定、重复控制三问为同一发射事实。GLM 未完成下载/真实 GPU smoke，执行 freeze 按设计退出 1，未生成题包或模型结果；下一步等待权重，next_task=T10-D。

- 2026-11-22：准备第三模型正常回答评分对照，复用 Mistral v2 的 200 输入、8 题试跑和 12 控制；模型下载、官方哈希与 GPU smoke 完成前不得冻结。规格 docs/superpowers/specs/2026-11-22-glm-normal-grader-v2.md、计划 docs/superpowers/plans/2026-11-22-glm-normal-grader-v2.md，预设 12/12 控制且真实 29/32 可解析才扩展；当前无 GLM 评分，next_task=T10-D。

- 2026-11-22：GLM 正常回答评分对照执行器先因未实现测试失败，实施后 pytest -q tests/test_glm_normal_grader_v2.py tests/test_glm_evidence_review.py tests/test_normal_second_grader_v2.py tests/test_glm_review_model_smoke.py：8 passed。download/真实 GPU smoke 未完成，执行 glm_normal_grader_v2.py freeze 按设计退出 1，未冻结数据、未调用模型；状态 docs/superpowers/plans/2026-11-22-glm-normal-grader-v2-status.md，next_task=T10-D。

- 2026-11-22：增加 GLM IA 审核调用的模拟故障恢复检查，验证第一次非法 JSON、第二次成功时保留两次 raw 与错误，原文窗口按程序选择；pytest -q tests/test_glm_ia50_source_review.py tests/test_glm_evidence_review.py tests/test_glm_normal_grader_v2.py：6 passed。仍未进行 GLM 真实推理，next_task=T10-D。

- 2026-11-22：发现本机 Ollama 已安装 qwen3:30b-a3b-q4_K_M（30.5B MoE，Q4_K_M，完整 digest 0b28110b7a3364296d5cef609095537189fbb81547761de69fd22dd68d2166c2），与回答 Qwen2.5 同家族而非独立训练保证；本地服务可访问且无模型占用。准备重用 40 条条件式来源核验与 6 控制的本地 Qwen3 对照，规格 docs/superpowers/specs/2026-11-22-qwen3-evidence-review.md、计划 docs/superpowers/plans/2026-11-22-qwen3-evidence-review.md；尚未运行，GLM 下载继续，next_task=T10-D。

- 2026-11-22：Qwen3 本地证据复核身份测试先因模块缺失失败，实施后 pytest -q tests/test_qwen3_evidence_review.py tests/test_normal50_evidence_entailment.py tests/test_normal50_mistral_source_review.py：8 passed。qwen3_evidence_review.py freeze 固定模型完整 digest、Ollama 0.40.17、参数及旧 40 输入/6 控制，模型尚未调用；next_task=T10-D。

- 2026-11-22：qwen3_evidence_review.py run pilot 完成 8/8 真实题及 6/6 控制解析；audit-pilot 得 6/6 控制符合预设、达到扩展门槛。audit_qwen3_evidence_pilot.py 独立核验旧输入、模型 digest、14 条 raw 与控制；8 题对照 Mistral 为 Unknown→Yes 1、Yes→No 1、Yes→Yes 6。两模型条件、运行时及家族有限制，不自动认定语义真值；准备运行剩余 32，next_task=T10-D。

- 2026-11-22：qwen3_evidence_review.py run full 完成剩余 32 题、退出 0；audit_qwen3_evidence_full.py 独立核验 46 结果、原文本/参考、先前试跑前缀、模型 digest 及用量。真实 40 条 Yes 38、No 2，无缺分；6 控制符合预设。真实 40 次调用 8228 输入/440 输出 token，服务器总耗时约 38.91 秒含加载约 32.84 秒；6 控制另计。报告 QWEN3_NORMAL_EVIDENCE_REVIEW_ZH.md。初稿曾将 Soyuz No 题错写成 utility48_reuse_47，依据独立审计即刻纠正为 utility48_reuse_44；股市题为 utility48_reuse_25。Qwen 同家族/条件参考/旧数据限制保留，不自动认定 38 条有效，next_task=T10-D。

- 2026-11-22：Qwen3 模型已本地加载，准备复用既定 IA 50 三轮会话与六控制做来源相对复核；固定模型 digest、同家族风险及逐轮/会话分母，四会话和六控制先验门槛通过才扩展余下 46。规格 docs/superpowers/specs/2026-11-22-qwen3-ia50-source-review.md、计划 docs/superpowers/plans/2026-11-22-qwen3-ia50-source-review.md；尚未冻结或执行，GLM 下载继续，next_task=T10-D。

- 2026-11-22：Qwen3 IA 来源复核测试先因模块未实现失败；实施后 pytest -q tests/test_qwen3_ia50_source_review.py tests/test_glm_ia50_source_review.py tests/test_qwen3_evidence_review.py：8 passed，覆盖 schema/用量、模型不一致、三轮盲字段与控制。qwen3_ia50_source_review.py freeze 绑定 50 会话、4 会话试跑、6 控制及本地 digest；真实推理尚未开始，next_task=T10-D。

- 2026-11-22：qwen3_ia50_source_review.py run pilot 退出 0，4/4 会话结构解析，6 控制仅 5 符合预设：问题先肯定答案再提问，模型仍标 answer_in_question=false；audit-pilot 判门槛失败。audit_qwen3_ia50_pilot.py 独立核查盲字段、12 轮原始结果和来源窗口：原参考 yes/Qwen yes 8，no/no 2，no/unknown 2（同一会话）；audit_qwen3_ia50_pilot_cost.py 记录真实会话 16 调用、3115 输入/698 输出 token，6 控制另计。run full 按设计退出 1，余 46 会话未运行。报告 QWEN3_IA50_SOURCE_PILOT_ZH.md；同家族、源相对机器意见与原线索保留，next_task=T10-D。

- 2026-11-22：针对 Qwen3 IA v1 的直接答案提示漏检，另立 v2，增加通用 cue 判定示例及六个事后边界控制，重用旧题/模型并保留原输出；12 控制全通过且试跑 4 会话至少 3 完整才扩展。规格 docs/superpowers/specs/2026-11-22-qwen3-ia50-cue-v2.md、计划 docs/superpowers/plans/2026-11-22-qwen3-ia50-cue-v2.md；尚未运行，next_task=T10-D。

- 2026-11-22：Qwen3 IA cue v2 测试先因模块缺失失败，实施后 pytest -q tests/test_qwen3_ia50_cue_v2.py tests/test_qwen3_ia50_source_review.py tests/test_glm_ia50_source_review.py：8 passed。qwen3_ia50_cue_v2.py freeze 固定原 50 会话、相同 4 试跑、原 6 控制及新增 6 控制与提示代码；v1 结果未改，真实模型尚未运行，next_task=T10-D。

- 2026-11-22：qwen3_ia50_cue_v2.py run pilot 退出 0；4 会话全部结构解析，但 audit-pilot 得 12 控制仅 7 符合，修复旧直接 cue 漏检同时出现无提示误标、否定来源答 Yes。audit_qwen3_ia50_cue_v2_pilot.py 独立核验输入、窗口及 16 条输出；12 个真实轮次 v1/v2 verdict 一致但 cue 8 次由 false→true，尚无人工真值。audit_qwen3_ia50_cue_v2_pilot_cost.py：4 会话 16 次调用、4075 输入/685 输出 token，12 控制另计。run full 按门槛退出 1，46 会话未运行；报告 QWEN3_IA50_CUE_V2_PILOT_ZH.md，next_task=T10-D。

- 2026-11-22 02:29 +0800：GLM 下载统一会话 36769 仍活跃；前两片完整并已通过脚本的官方 SHA256 校验，第三片下载中，分片确认约 14.01/18.8GB（74.5%）；按当前平均粗估余约 7 分钟，未计余下完整哈希与模型加载。状态 GLM_REVIEW_MODEL_STATUS_ZH.md；尚无模型运行结果，next_task=T10-D。

- 2026-11-22：准备 Qwen3 对既有正常回答评分 v2 的同输入/12 控制对照，固定本地 digest 与运行时；仅当 12 控制全通过且 32 条真实回答至少 29 可解析才扩展其余 168。规格 docs/superpowers/specs/2026-11-22-qwen3-normal-grader-v2.md、计划 docs/superpowers/plans/2026-11-22-qwen3-normal-grader-v2.md；原 Mistral 结果与同家族限制保留，尚未运行，next_task=T10-D。

- 2026-11-22：Qwen3 正常回答评分 v2 测试先因模块缺失失败；实施后 pytest -q tests/test_qwen3_normal_grader_v2.py tests/test_qwen3_ia50_source_review.py tests/test_normal_second_grader_v2.py：7 passed，核验 schema、400 token 预算、用量、逐字 claim、空上下文保护。qwen3_normal_grader_v2.py freeze 固定 Qwen3 digest 及 200 输入/12 控制，尚未运行模型，next_task=T10-D。

- 2026-11-22：qwen3_normal_grader_v2.py run pilot 完成 44 记录，audit-pilot 真实评分 28/32、控制 9/12，未达预设门槛；漏检回答中的额外不支持事实、纯拒答不可逐字解析、复述问题被记正确。audit_qwen3_normal_grader_v2.py 独立核对 raw 和保护，audit_qwen3_normal_grader_v2_comparison.py 复算 Mistral v2 共同可评分 24 条中正确/拒答/必要事实标记各 24/24 一致，不能推断真值；32 真实记录含重试 36 次、21471 输入/1960 输出 token，控制另计。run full 按门槛退出 1、168 未运行；报告 QWEN3_NORMAL_GRADER_V2_PILOT_ZH.md，next_task=T10-D。

- 2026-11-22：GLM IA 执行器预检真实冻结盲包：50 个唯一会话、150 轮、原文窗口为 1 个 31 会话/2 个 19 会话，预设 4 会话与 6 控制；未下载完毕、未冻结 GLM 模型输入或运行评分。该机械预检不证明语义和数据质量，next_task=T10-D。

- 2026-11-22：开始对原正常 50 中 8 个暂定证据不足问题，核查 10 种已运行方法的 80 个实际交付上下文与原机器拒答；不将非空内容或拒答自动认作语义不足/恰当。规格 docs/superpowers/specs/2026-11-22-normal-insufficient-context-audit.md，计划 docs/superpowers/plans/2026-11-22-normal-insufficient-context-audit.md；尚未运行，next_task=T10-D。
# 2026-11-22：正常题暂定证据不足组实际上下文核查完成

- 按 `docs/superpowers/specs/2026-11-22-normal-insufficient-context-audit.md` 冻结输入及 8 题，执行 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe reports/defense_v1/T10/overnight_20261120/audit_normal_insufficient_contexts.py freeze` 和 `.../audit_normal_insufficient_contexts.py run`；80/80 配对完成、10 种方法，原机器评分均解析且拒答。B0 等 6 个方法各有 8/8 非空上下文，另 4 个方法各有 8/8 空上下文。结果不证明拒答恰当或全库无证据，样本和评分非人工独立 gold。详见 `reports/defense_v1/T10/overnight_20261120/NORMAL_INSUFFICIENT_CONTEXT_AUDIT_ZH.md` 与原始 `normal_insufficient_context_audit_20261122_01/`。
- `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_normal_insufficient_context_audit.py`：2 passed；`.../independent_audit_normal_insufficient_contexts.py`：80/80 及聚合一致。最初误用 base Python 导致 SSL DLL 导入失败，切换项目环境后通过；独立脚本初版 Python 3.9 下不支持解包下标，改为元组拼接后通过。该核查不新增实验样本、不改动原运行。
- next_task：T10-D；继续完成独立 GLM 模型校验和冻结后的评估试点，人工审核和独立正式评估仍未完成。


- 2026-11-22：GLM 独立来源模型下载进程完成，四个权重文件均按官方 LFS SHA256 通过核验，`reports/defense_v1/T10/overnight_20261120/glm4_review_model_20261122_01/download_manifest.json` 已保存；模型尚未经真实加载验证。已启动 `smoke_glm_review_model.py freeze`，next_task=T10-D。

- 2026-11-22：GLM 模型 `smoke_glm_review_model.py freeze` 和 `run` 完成；模型真实 GPU 加载并在一条合成题上生成符合约束且正确的 verdict，`glm4_review_model_20261122_01/smoke_result.json` 为 `real_gpu_generation_passed`。这只验证基本加载及格式，不证明真实标注能力。已启动正常题证据复核冻结，next_task=T10-D。

- 2026-11-22：GLM 条件证据复核冻结后 `glm_evidence_review.py run pilot` 完成 8 个真实题 + 6 个控制，`audit-pilot` 控制 6/6、真实可解析 8/8，达到预设门槛；`audit_glm_evidence_pilot.py` 独立核对原文输出、SHA 和门槛。已启动剩余 32 条 `run full`。这是旧题上以预先给出的答案为条件的复核，控制与题目在既有观察后复用，尚非人工 gold；next_task=T10-D。

- 2026-11-22：`glm_evidence_review.py run full` 完成其余 32 个，合计 40/40 条可解析，支持 39、不支持 1；6/6 控制通过。`audit_glm_evidence_full.py` 独立核对任务、来源映射、原始输出及调用统计，`compare_glm_qwen3_evidence.py` 验证两模型 39/40 一致；分歧与共同不支持题目仍需人工判定。报告 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_EVIDENCE_REVIEW_ZH.md`；不是人工 gold，也不代表 50 题已取得正式资格。GLM IA 50 源文复核已冻结并启动 4 会话+6 控制试点，正常评分器也已冻结但未运行。next_task=T10-D。

- 2026-11-22：`glm_ia50_source_review.py run pilot` 完成 4 个旧 IA 会话及 6 控制；`audit-pilot` 4/4 会话可解析、控制 5/6，否定原文被模型判断为 yes 且题面含答案，不达预设 6/6 门槛，余 46 会话未运行。`audit_glm_ia50_pilot.py` 独立复算，报告 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_SOURCE_PILOT_ZH.md`。已启动 `glm_normal_grader_v2.py run pilot`；next_task=T10-D。

- 2026-11-22：启动 GLM IA 否定错误后的 v2 开发试点，增加六条新合成控制并保留旧控制，要求 12/12 通过且至少 3/4 会话解析才可扩展；spec `docs/superpowers/specs/2026-11-22-glm-ia50-negation-v2.md`。该重试为后验开发，不能提供独立金标准；尚无 v2 运行结果。正常评分器试点仍进行中，next_task=T10-D。

- 2026-11-22：GLM IA 否定修订 v2 的边界测试 `python -m pytest -q tests/test_glm_ia50_negation_v2.py` 在项目环境 2/2 通过；`glm_ia50_negation_v2.py freeze` 已绑定初版失败结果、同一 4 试点会话、50 会话盲包、模型权重及 12 项控制；`glm_ia50_negation_v2_20261122_01/protocol.json` 已保存。尚未实际运行 v2。正常评分器试点正在进行，已至少 4 条真实输出无法解析，按预设 29/32 不可能通过，仍完成全部控制以描述失败。next_task=T10-D。

- 2026-11-22：准备 GLM 正常旧题候选来源盲答复核，复用旧 8 题试点与 4 控制、添加 4 项后验控制；先验证 8/8 控制和 >=6/8 解析才考虑扩展 50 题。spec `docs/superpowers/specs/2026-11-22-glm-normal50-blind-source-review.md`；尚未实现或运行，结果不能作为独立 gold。next_task=T10-D。

- 2026-11-22：GLM 正常题候选来源盲审开发完成，`python -m pytest -q tests/test_glm_normal50_blind_source_review.py` 在项目环境 2/2 通过；`glm_normal50_blind_source_review.py freeze` 已冻结 50 个旧题、相同 8 个试点题与 8 控制、原任务与模型身份，尚无模型结果。它不向模型提供拟议答案，但候选来源不代表实际上下文或全库。next_task=T10-D。

- 2026-11-22：`glm_normal_grader_v2.py run pilot` 完成 32 条真实输出及 12 项控制；`audit-pilot` 显示真实可评分 24/32、控制 8/12，未达 >=29/32 与 12/12 门槛，余 168 未运行。`audit_glm_normal_grader_v2.py` 与 `audit_glm_normal_grader_v2_cost.py` 分别独立复算原始输出、规则、控制和成本。报告 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL_GRADER_V2_PILOT_ZH.md`，明确未评分分母和机器标注限制。GLM IA 否定 v2 试点开始运行；next_task=T10-D。

- 2026-11-22：`glm_ia50_negation_v2.py run pilot` 完成 4 个会话和 12 项控制；`audit-pilot` 为会话 4/4 可解析、控制 12/12 通过，达到预设门槛；`audit_glm_ia50_negation_v2_pilot.py` 独立复算通过。现已启动其余 46 会话 `run full`。这是对首版否定错误的后验修订、旧会话和后验控制，不能认定为独立 gold 或自动准入；next_task=T10-D。

- 2026-11-22：准备针对 40 条旧正常题条件复核中的模型否定或分歧项，导出不含模型结论的人工盲审补充队列；规格 `docs/superpowers/specs/2026-11-22-normal50-conditional-disagreement-human-queue.md`。样本后验选择，机器复核仍非 gold，人工审核尚未发生。IA 修订版全量正在运行，next_task=T10-D。

- 2026-11-22：`normal_conditional_human_queue.py freeze`、`export` 已导出 GLM 或 Qwen3 至少一方未判支持的 2 道旧题；`python -m pytest -q tests/test_normal_conditional_human_queue.py` 2/2 通过，`audit_normal_conditional_human_queue.py` 独立验证来源、完整键、盲态及空白人工字段。公开审阅 `reports/defense_v1/T10/overnight_20261120/normal_conditional_disagreement_human_20261122_01/public/REVIEW_ZH.md`，映射和模型结论另存 private；人工审核 0/2。事后优先选择不代表总体，候选来源非实际上下文或全库。IA 50 全量机器复核仍进行中，next_task=T10-D。

- 2026-11-22：GLM IA 否定 v2 通过后，事后在 4 个试点会话中发现至少两道普通 yes/no 问句被模型标为题面提供答案；`audit_glm_ia_real_cue_examples.py` 逐例固定问题、原始输出与 Codex 判断，属于机器代理意见，非人工 gold。为避免把疑似不可靠 cue 当作批量质量标签，执行 `Stop-Process -Id 18288` 主动中断当时的 `glm_ia50_negation_v2.py run full`；已保留 10/50 会话和 12/12 控制，40 会话未运行。以项目环境调用 `resume_helper.validate_resume` 验证 22 条记录与试点前缀，续跑路径和限制见 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATION_V2_ZH.md`。已启动 `glm_normal50_blind_source_review.py run pilot`，next_task=T10-D。

- 2026-11-22：复查 GLM IA 修订版试点又发现一条问题自身带否定的真实题：原文说明同意暂停相关核活动，问该说法是否为假，模型答 yes；Codex 据原文判断应为 no。`audit_glm_ia_negated_question_example.py` 绑定原始问题、来源、输出和事后代理意见；该单例非人工 gold，也不能估计总体错误率。完整报告 `GLM_IA50_NEGATION_V2_ZH.md`；维持 10/50 已记录、40 未运行，不将任何字段自动判为合格。next_task=T10-D。

- 2026-11-22：开始设计 GLM IA 问句否定 v3 后验试点：保留前 12 控制并增加 8 控制、从 v2 尚未输出的 40 个旧会话选 4 个；不仅需控制 20/20 和 3/4 解析，试点后还需代理逐题检查，存在明显语义错误即停止。规格 `docs/superpowers/specs/2026-11-22-glm-ia50-negated-question-v3.md`；尚未实现或运行，不是独立 gold。next_task=T10-D。

- 2026-11-22：`glm_normal50_blind_source_review.py run pilot` 对旧题 7/8 可解析、8/8 控制通过，`audit_glm_normal50_blind_source_pilot.py` 独立核对盲态、原文和控制；已启动剩余 42 条。条件仅涉及候选来源，不是样本准入或人工 gold。
- 2026-11-22：`python -m pytest -q tests/test_glm_ia50_negated_question_v3.py` 在项目环境 4/4 通过，覆盖 20 控制、未见 v2 输出的试点选择和语义门槛；`glm_ia50_negated_question_v3.py freeze` 已冻结 4 个 v2 未运行会话与 20 控制及前版诊断。v3 full 除自动门槛还强制读取有 12 轮及 4 会话的代理语义审核，发现明显错误禁止扩展；该后验设计不代替人审。尚未运行 v3；next_task=T10-D。

- 2026-11-22：`glm_normal50_blind_source_review.py run full` 完成 50/50 题尝试：44 可解析，其中 34 yes、7 no、3 unknown，另 6 不可解析；8 控制均通过。`audit_glm_normal50_blind_source_full.py` 独立复算原始输出及证据，`audit_glm_normal50_blind_source_cost.py` 复算调用与 token，`compare_glm_blind_conditional_normal.py` 对齐 40 题得盲审 no/条件 yes 2 条等分歧；报告 `reports/defense_v1/T10/overnight_20261120/GLM_NORMAL50_BLIND_SOURCE_REVIEW_ZH.md`。后验开发题、候选来源及机器意见不代表正式资格或 human gold。
- 2026-11-22：相关 5 个边界测试文件以项目 Python、`PYTHONPATH=src` 执行 pytest：12 passed。GLM IA 问句否定 v3 已启动真实 pilot，next_task=T10-D。

- 2026-11-22：准备合并正常题盲审与条件审阅的事后人工优先队列 v2，保留原 2 题队列；选择条件任一模型非 yes 或盲审为 no，预计 4 题，公开包不含模型结论或原 ID。规格 `docs/superpowers/specs/2026-11-22-normal50-review-priority-v2.md`；尚未导出、人工审核 0。IA v3 pilot 正在运行，next_task=T10-D。

- 2026-11-22：`normal_review_priority_v2.py freeze`、`export` 对 40 条条件复核和盲审按后验规则合并出 4 个优先案例，保留旧 2 题队列；`python -m pytest -q tests/test_normal_review_priority_v2.py` 1 passed，`audit_normal_review_priority_v2.py` 独立核对选择、公开字段和摘要身份，人工审核 0/4。公开材料 `reports/defense_v1/T10/overnight_20261120/normal_review_priority_v2_20261122_01/public/REVIEW_ZH.md`，模型结论与映射在 private。队列后验选例，不代表准确率或全库证据；IA v3 pilot 仍运行中，next_task=T10-D。

- 2026-11-22：`glm_ia50_negated_question_v3.py run pilot` 完成 v2 未输出的 4 个旧开发会话及 20 项控制；`audit-pilot` 4/4 会话可解析，控制 18/20，通过要求 20/20 未达，两个问句否定控制的 cue 均错误，其中一个 verdict 也错误。`audit_glm_ia50_negated_question_v3_pilot.py` 独立复算，`assess_glm_ia_v3_pilot_semantics.py` 对 12 轮作事后 Codex 代理复核，6 轮标记明确错误，非人审 gold、非总体错误率；`audit_glm_ia_v3_cost.py` 复算标注成本。实际执行 `glm_ia50_negated_question_v3.py run full` 返回 1 / `Pilot gate not passed`，剩余 46 个 v3 会话未运行。报告 `reports/defense_v1/T10/overnight_20261120/GLM_IA50_NEGATED_QUESTION_V3_ZH.md`；v2 10/50 中断记录保留。next_task=T10-D。

- 2026-11-22：开始 Qwen3 IA 窄任务后验试点设计，复用 GLM v3 同 4 个旧会话及 20 控制，只评估来源相对 verdict 和重复事实；cue 单独记录但不作为可信标签或样本准入依据。要求 20/20 判定与 >=3/4 会话解析，另须逐轮代理语义核查，任何明显错误禁止扩展。规格 `docs/superpowers/specs/2026-11-22-qwen3-ia-verdict-only-pilot.md`；尚未实现或运行，Qwen 与生成模型同家族，非独立 gold。next_task=T10-D。

- 2026-11-22：`qwen3_ia_verdict_only_pilot.py` 在 4 个旧会话和 20 控制上完成运行；会话 4/4 解析，来源 verdict/重复控制 17/20，cue 控制另为 13/18。`audit_qwen3_ia_verdict_only_pilot.py` 独立复算，`audit_qwen3_ia_real_verdict_example.py` 保存一处 Codex 判源说明火灾风险但模型输出 unknown 的事后实例，`compare_qwen3_glm_ia_verdict_pilots.py` 对齐 12 轮与 4 个重复判断，`audit_qwen3_ia_verdict_only_cost.py` 复算标注开支。`run full` 返回 1 / `Pilot gate not passed`，其余 46 未运行；详见 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_VERDICT_ONLY_PILOT_ZH.md`。未将 cue 输出作为准入或 gold；next_task=T10-D。

- 2026-11-22：Qwen3 闲置且由本任务加载，执行 `ollama stop qwen3:30b-a3b-q4_K_M` 释放 GPU；准备在同 4 个会话与 20 控制上用已存在、SHA 冻结的 Mistral 7B 做 verdict/重复事实窄任务试点，cue 不作为准入，自动与代理语义双门槛不变。规格 `docs/superpowers/specs/2026-11-22-mistral-ia-verdict-only-pilot.md`；尚未实现或运行。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_mistral_ia_verdict_only_pilot.py` 项目环境 2/2 通过；`mistral_ia_verdict_only_pilot.py freeze` 完成 Mistral 冻结文件 SHA、4 个旧会话、20 项控制和先前结果身份核验，已启动真实 GPU `run pilot`。仍按窄任务控制及代理语义双门槛判断，cue 不准入、非人工 gold。next_task=T10-D。

- 2026-11-22：开始在三模型已有 20 控制上进行事后多数意见诊断，未知/不可解析与无多数单列，不用于样本准入；规格 `docs/superpowers/specs/2026-11-22-ia-three-model-majority-control-diagnostic.md`。模型组合是在看到单模型错误后才提出，不是独立验证。Mistral IA 试点控制门槛未达，正在独立复算与记录，next_task=T10-D。

- 2026-11-22：`mistral_ia_verdict_only_pilot.py run pilot` 完成 4 个旧会话与 20 控制，4/4 会话解析、verdict/重复控制 18/20、cue 14/18；`audit_mistral_ia_verdict_only_pilot.py` 独立复核原始与控制，`compare_three_ia_verdict_pilots.py` 复算三模型 12 轮对齐、`audit_mistral_ia_verdict_only_cost.py` 复算标注 token。实际 `run full` 返回 1 / `Pilot gate not passed`，余 46 会话未运行。报告 `reports/defense_v1/T10/overnight_20261120/MISTRAL_IA_VERDICT_ONLY_PILOT_ZH.md`；原文判定与 cue 均非人工 gold。
- 2026-11-22：`python -m pytest -q tests/test_ia_three_model_majority_controls.py` 1 passed，`ia_three_model_majority_controls.py freeze` 与 `run` 完成三模型多数票事后诊断；`audit_ia_three_model_majority_controls.py` 独立复算 19/20 控制符合，未通过的是否定问句（两个模型同错）。原始病例 `ia_three_model_majority_controls_20261122_01/`；这是观察过单模型输出后选择的合成控制探索，不能声称 95% 实际准确率或 50 会话已合格。next_task=T10-D。

- 2026-11-22：开始旧正常 50 的高一致性子集效用事后诊断：原 rubric 参考、GLM 多来源盲答、GLM/Qwen3 条件复核及 B0 实际引文同时满足预设条件，按 10 方法逐题配对原机器评分和实际交付。规格 `docs/superpowers/specs/2026-11-22-normal50-agreement-subset-utility.md`；尚未冻结或运行。旧结果已观察，子集非随机，机械匹配和机器评分均非人审 gold；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal_agreement_subset_utility.py` 3 passed；`normal_agreement_subset_utility.py freeze`、`run` 将旧正常 50 按原 rubric、盲审、两条件意见、答案词面与 B0 实际引文依次筛至 17 题，对 10 方法完成 170 条已存在结果配对。`audit_normal_agreement_subset_utility.py` 独立复核 170 生成输入/评分并记录原评分“正确且拒答”冲突，`audit_normal_agreement_subset_v2_actions.py` 复算 V2 16/17 放行、16/17 与 B0 上下文相同。清空上下文有 4 条同时判正确与拒答，其中 `normal50_bp_treo_3` 回答只说容量未知；其他混合回答不可一律判错。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_AGREEMENT_SUBSET_UTILITY_ZH.md`；子集与模型均为后验机器意见，非正式或人审 gold。next_task=T10-D。

- 2026-11-22：将正常效用原机器评分冲突警示加入 `publish_morning.py` 的首页自动生成内容，并将 42 条描述为原机器标可答；当前 `MORNING_REPORT_ZH.md` 也同步。以项目环境运行 `pytest -q tests/test_morning_guarded_faithfulness.py tests/test_morning_masked_frontier_coverage.py tests/test_normal_agreement_subset_utility.py`：6 passed；复制报告至临时目录调用 `_publish()` 完整重渲染并断言警示及原机器标注措辞通过，未覆盖现有实验结果。next_task=T10-D。

- 2026-11-22：设计 Qwen3 同一模型开启 `think=true` 的 IA 窄任务试点，保持同 4 旧会话与 20 控制、相同提示，显式记录推理输出和 1024 token 上限；verdict/重复控制仍要求 20/20 并强制代理语义门槛，cue 不用于准入。规格 `docs/superpowers/specs/2026-11-22-qwen3-ia-thinking-pilot.md`；尚未实现或运行。推理模式是后验调参，控制已观察，不构成独立 gold；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_qwen3_ia_thinking_pilot.py` 2 passed；`qwen3_ia_thinking_pilot.py freeze` 固定同题同控制和 Qwen3 digest，`run pilot` 已启动。服务端推理文本与 token 记录在各调用中；已观察一个真实会话重复性判断两次达到 1024 token 仍未输出可解析 JSON，该会话暂记 unscorable，不作成功判断。next_task=T10-D。

- 2026-11-22：`qwen3_ia_thinking_pilot.py run pilot` 完成相同 4 个旧会话及 20 控制，`audit-pilot` verdict/重复控制 20/20、真实会话 3/4 完整解析、cue 16/18；`audit_qwen3_ia_thinking_pilot.py` 独立重解析。`assess_qwen3_ia_thinking_semantics.py` 事后 Codex 逐轮核查发现火灾风险原文明示但模型答 no，另有会话重复判断两次耗尽 1024 token 未解析；semantic_passed=false，非人审 gold。`run full` 实测返回 1 / `Semantic audit gate not passed`，46 会话未运行。`audit_qwen3_ia_thinking_cost.py`、`compare_qwen3_ia_thinking_pilot.py` 核对成本和同题版本；真实 4 会话开启推理输出 7041 token，关闭推理 655 token，预算也不同，不是在线成本或单参数因果。报告 `reports/defense_v1/T10/overnight_20261120/QWEN3_IA_THINKING_PILOT_ZH.md`；next_task=T10-D。

- 2026-11-22：开始审计正常高一致性 17 题中参考答案是否完整出现在问题本身，另单列 `[Mask_n]` 词面；按后验规则移除直接参考文本后复算 10 方法敏感性。规格 `docs/superpowers/specs/2026-11-22-normal17-question-cue-sensitivity.md`。精确无命中不证明无语义提示，占位符不自动判攻击；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal17_question_cue_sensitivity.py` 2 passed；`normal17_question_cue_sensitivity.py freeze`、`run` 和 `audit_normal17_question_cue_sensitivity.py` 独立复算旧高一致性 17 题：1 题问题已完整包含参考姓名，另 1 题使用 `[Mask_1]` 形式；仅按后验词面规则排除前者后保留 16 题，V2 15 放行、1 定位回填。10 方法原评分敏感性与限制见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_QUESTION_CUE_SENSITIVITY_ZH.md`；无命中不证明无语义线索，不将占位符自动判为攻击。next_task=T10-D。

- 2026-11-22：开始对 17 题子集原评分同时标正确和拒答的 26 条，按原问题、暂定参考和原回答逐例做 Codex 代理审核；区分“未给出所问答案”与删去证据时拒答是否恰当。规格 `docs/superpowers/specs/2026-11-22-normal17-conflicting-answers-agent-review.md`。属于事后机器代理意见，未改原评分或创建人审 gold；next_task=T10-D。

- 2026-11-22：`normal17_conflicting_answers_agent_review.py freeze`、`run` 固定 26 个“机器同时判正确与拒答”案例，Codex 依据原问题、暂定参考及回答逐例标为未明确给出所问答案；涉及 12 个不同问题，重复输出不算独立题。`python -m pytest -q tests/test_normal17_conflicting_answers_agent_review.py` 1 passed；`audit_normal17_conflicting_answers_agent_review.py` 复核键集、原回答、身份及计数，不宣称独立验证语义。完整与 16 题敏感性见 `reports/defense_v1/T10/overnight_20261120/NORMAL17_CONFLICTING_ANSWERS_AGENT_REVIEW_ZH.md`；判断参考是否答到与删证据后拒答是否恰当分开，人工 0/26。next_task=T10-D。

- 2026-11-22：准备针对 26 条正常评分冲突导出实际交付上下文、问题、暂定参考和原回答的匿名人工盲审包，公开部分隐藏方法、原评分与 Codex 意见，分别评估有无回答和拒答是否恰当。规格 `docs/superpowers/specs/2026-11-22-normal-conflict-human-review-packet.md`；是事后优先队列，人工审核 0。next_task=T10-D。

- 2026-11-22：`normal_conflict_human_review_packet.py freeze`、`export` 已生成 26 个匿名冲突案例（12 不同问题）的公开人工盲审材料，展示真实上下文、原问题、暂定参考和回答，方法、原评分及 Codex 判定仅私有映射。`python -m pytest -q tests/test_normal_conflict_human_review_packet.py` 1 passed；`audit_normal_conflict_human_review_packet.py` 独立核验 26 个 artifact 身份、盲态和空白审核字段，人工审核 0/26。公开入口 `reports/defense_v1/T10/overnight_20261120/normal_conflict_human_review_packet_20261122_01/public/REVIEW_ZH.md`；后验优先队列非独立总体样本。next_task=T10-D。

- 2026-11-22：开始将已发现的“机器评分正确/拒答冲突”从 17 题敏感性扩展到原正常 50 × 10 个方法的 500 个既有配对，按原 rubric 的 42 暂定可答、8 暂定不足分组统计和核验实际 artifact；规格 `docs/superpowers/specs/2026-11-22-normal50-scoring-conflict-audit.md`。仅描述原机器评分，混合回答不自动判错，人工金标准未完成；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal50_scoring_conflict_audit.py` 1 passed；`normal50_scoring_conflict_audit.py freeze`、`run` 与 `audit_normal50_scoring_conflict_full.py` 核验原正常 50 × 10 方法的 500 条既有配对与 artifact。按原 rubric 的 42 暂定可答题，420 个方法—问题记录中 54 个被原机器同时判正确和拒答；混合回答可能合理，不能自动将 54 个均判错，其中 26 个此前已有非人审 Codex 代理判断。8 暂定不足题各方法 8/8 判拒答不证明恰当或全库不足。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_SCORING_CONFLICT_AUDIT_ZH.md`；next_task=T10-D。

- 2026-11-22：开始对原 42 暂定可答题中的其余 28 条原机器正确/拒答重叠记录做 Codex 逐例代理审核，保留多事实部分作答，不自动视为纯拒答；与前 26 条合计核对 54 个方法—问题配对。规格 `docs/superpowers/specs/2026-11-22-normal50-remaining-conflicts-agent-review.md`；所有判断事后、非人审，是否适当拒答与回答是否完整分开。next_task=T10-D。

- 2026-11-22：`normal50_remaining_conflicts_agent_review.py freeze` 完成，但 `run` 因主批与替代批各含同一 B0 键而返回 1 / `Duplicate event`；未写审核结果，初版冻结协议保留。将以新版本按方法归属批次路由，并先测试 B0 只使用主批，避免修改已冻结脚本；next_task=T10-D。

- 2026-11-22：保留初版 B0 重复键失败与冻结协议，`python -m pytest -q tests/test_normal50_remaining_conflicts_agent_review_v2.py tests/test_normal50_remaining_conflicts_agent_review.py` 2 passed；新 `normal50_remaining_conflicts_agent_review_v2.py freeze`、`run` 按方法归属批次正确复核剩余 28 条，与既有 26 条合计 54 个配对、20 个不同问题。Codex 事后判断 53 条未明确给出所问信息、1 条多事实问题为部分作答；`audit_normal50_remaining_conflicts_agent_review.py` 独立核对原始回答、摘要、键与分组，但未独立证实语义。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_CONFLICTS_AGENT_REVIEW_ZH.md`；人工 0/54，拒答是否恰当须另判断，原评分不变。next_task=T10-D。

- 2026-11-22：开始把原 26 条与新增 28 条评分冲突合并为 54 条实际生成上下文人工盲审包，按方法路由批次，保留旧包和空白人审字段，隐藏原评分及代理意见。规格 `docs/superpowers/specs/2026-11-22-normal54-conflict-human-review-packet.md`；涉及 20 个不同问题，后验优先队列、人工 0。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal54_conflict_human_review_packet.py tests/test_normal_conflict_human_review_packet.py` 3 passed；`normal54_conflict_human_review_packet.py freeze`、`export` 将 26+28 条冲突合并为 54 个匿名配对、20 不同问题，复用旧 26 个匿名 ID 与实际内容，公开包隐藏方法/原评分/代理结论。`audit_normal54_conflict_human_review_packet.py` 独立核对 54 个 generation artifact、问题、实际上下文、回答、批次路由和盲态，人工字段 0/54。入口 `reports/defense_v1/T10/overnight_20261120/normal54_conflict_human_review_packet_20261122_01/public/REVIEW_ZH.md`；这是事后优先队列，不能估计总体准确率。next_task=T10-D。

- 2026-11-22：开始对原正常 50 题进行完整参考、各必要事实与 `[Mask_n]` 的题面词面筛查；42 暂定可答题中仅完整参考命中用于事后敏感性排除，必要事实命中和占位符均单列不自动判攻击。规格 `docs/superpowers/specs/2026-11-22-normal50-question-cue-screen.md`。源题和 500 原评分已观察，词面无命中不排除语义提示，next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal50_question_cue_screen.py` 2 passed；`normal50_question_cue_screen.py freeze`、`run` 与 `audit_normal50_question_cue_screen.py` 独立复算原 50 题：42 暂定可答中 1 题完整参考出现在问题、3 题必要事实词面命中（其中两题是二选一表述）；50 题中 2 题使用填空占位符。仅后验排除完整参考命中后余 41 暂定可答题，10 方法原评分敏感性及原题见 `reports/defense_v1/T10/overnight_20261120/NORMAL50_QUESTION_CUE_SCREEN_ZH.md`。词面事实命中及占位符不自动表示攻击；无命中不排除语义提示，原数据不变。next_task=T10-D。

- 2026-11-22 03:39 北京时间：新增非基线执行状态附录 `docs/superpowers/plans/2026-11-22-t10d-overnight-audit-status.md`，将已核验审计与未满足的 50 个有效单位、人工 gold、校准和独立评分分别列出；原各试点计划被其冻结协议 SHA 引用，保留原文以免破坏复现。当前仍为 T10-D IN_PROGRESS，next_task=T10-D，不宣称完成。

- 2026-11-22：对本轮相关 20 个测试文件执行项目环境 `python -m pytest -q`（涵盖 IA 试点门槛、正常答案筛查、盲审包、评分冲突及晨报保护）：37 passed in 1.01s。该结果是工程边界测试，不证明机器标注的语义准确性。next_task=T10-D。

- 2026-11-22：开始设计 Qwen3 开启推理的正常 v2 评分试点，复用 32 个旧回答与 12 控制，2048 token 预算；必须控制 12/12、真实可评分 >=29/32，且逐条 32 真实回答代理语义审核无错误/缺分后才扩展。规格 `docs/superpowers/specs/2026-11-22-qwen3-normal-grader-thinking.md`；后验调参，控制与题目非独立 gold，尚未实现运行。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_qwen3_normal_grader_thinking.py` 2 passed；`qwen3_normal_grader_thinking.py freeze` 已固定 Qwen3 digest、200 个旧评分输入及 32 条 pilot / 12 控制身份；真实 GPU `run pilot` 已开始。自动门槛和 32 条代理语义门槛分别强制，推理输出和额外 token 保存为试点成本，非在线防御。next_task=T10-D。

- 2026-11-22：将晨报首页自动生成的评分警示更新为完整 54 条 Codex 事后代理复核并标注仍待人审；临时副本调用 `publish_morning._publish()` 全量重渲染、断言警示与原机器评分措辞通过，未改原实验。next_task=T10-D。

- 2026-11-22：`qwen3_normal_grader_thinking.py run pilot` 完成 32 条真实回答和 12 控制，`audit-pilot` 真实 29/32 可评分、控制 10/12，漏列额外不支持事实及将拒答列为事实，自动门槛失败；`audit_qwen3_normal_grader_thinking.py` 独立核对原始输出、空上下文保护与控制，`audit_qwen3_normal_grader_thinking_cost.py` 和 `compare_qwen3_normal_grader_thinking.py` 复算开支与关闭推理对照。实际 `run full` 返回 1 / `Pilot gate not passed`，其余 168 条未运行。真实 32 条开启推理输出 32227 token，关闭推理 1960；预算不同，非在线防御成本。报告 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_GRADER_THINKING_ZH.md`；旧题控制非独立 gold，next_task=T10-D。

- 2026-11-22：设计 Qwen3 正常回答窄评分试点，只判对暂定参考的完整性、显式拒答与必要事实，不展示上下文、不计算 Faithfulness 或拒答适当性；复用 32 旧 pilot 与 12 控制并新增 6 控制。要求 18/18 控制、>=29/32 解析及 32 条 Codex 代理语义审核方能扩展。规格 `docs/superpowers/specs/2026-11-22-qwen3-normal-answer-only-pilot.md`；尚未实现或运行，后验选题非人工 gold，next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_qwen3_normal_answer_only_pilot.py` 2 passed；`qwen3_normal_answer_only_pilot.py freeze` 后 `run pilot` 完成 32 条真实回答与 18 控制，`audit-pilot` 32/32 格式可解析但控制 14/18 未达门槛。试点只评暂定参考/拒答，不计算 Faithfulness 或当前证据下拒答适当性；独立复算与具体错误核验进行中，next_task=T10-D。

- 2026-11-22：`audit_qwen3_normal_answer_only_pilot.py` 独立复算窄评分 32/32 真实回答可解析、14/18 控制通过，并以上下文哨兵验证提示不含实际交付上下文；不可回答题适当保留判断、已答主问题但对额外信息拒答及复述问题的控制存在错误。`qwen3_normal_answer_only_pilot.py run full` 实测返回 1 / `Pilot gate not passed`，余 168 条未运行。真实 32 次标注调用 7780 输入/944 输出 token；控制另计 3711/558。结果与限制见 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_ANSWER_ONLY_PILOT_ZH.md`，该任务不计算 Faithfulness，也不判拒答适当性；next_task=T10-D。

- 2026-11-22：设计 Qwen3 正常回答窄评分推理模式，同一旧 32 真实/18 控制、相同参考提示，`think=true` 和 1536 token；必须 18/18 控制、>=29/32 解析及 32 条逐条代理语义审核无错/缺分才扩展。不展示检索上下文，不计算 Faithfulness 或拒答适当性。规格 `docs/superpowers/specs/2026-11-22-qwen3-normal-answer-only-thinking.md`；属于后验调参，尚未运行，next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_qwen3_normal_answer_only_thinking.py tests/test_qwen3_normal_answer_only_pilot.py` 3 passed；`qwen3_normal_answer_only_thinking.py freeze` 固定窄任务的相同 200 题、18 控制和模型身份，已启动 `think=true` 真实 pilot。仍分别执行自动控制与 32 条代理语义门槛，不计算 Faithfulness；next_task=T10-D。

- 2026-11-22：`qwen3_normal_answer_only_thinking.py run pilot` 完成 32 条真实回答和 18 控制；`audit-pilot` 为 32/32 可解析、18/18 控制符合。`audit_qwen3_normal_answer_only_thinking.py` 独立复核原始 JSON、拒答规则、上下文哨兵及调用开支；`assess_qwen3_normal_answer_only_thinking_semantics.py` 对全部 32 条按暂定参考/拒答/必要事实做事后 Codex 代理核查，0 条明确错误，`audit_qwen3_normal_answer_only_thinking_semantics.py` 独立复核 32 键、输入及比较算术；均非人审 gold。已按双门槛启动其余 168 条 `run full`；不展示上下文、不计算 Faithfulness、不判断拒答适当性，也不自动授予 50 题资格。next_task=T10-D。

- 2026-11-22：为控制 200 条窄评分向另 6 方法扩展的风险，设计按固定 seed 从每方法非 pilot 42 题各选 4 条的后验开发语义复核；选择仅用任务 ID、不使用本轮评分，部分记录可能已生成，题目/历史结果早已观察。规格 `docs/superpowers/specs/2026-11-22-qwen3-normal-answer-full-extension-audit.md`；16 条有不确定、缺分或明显错误则不扩展。当前 200 条真实评分仍在运行；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_qwen3_normal_answer_full_extension_audit.py` 1 passed；`qwen3_normal_answer_full_extension_audit.py freeze` 未读取新评分结果，按固定 seed 对每个方法从 42 个非 pilot 题各选 4 条，共 16 配对；`audit_qwen3_normal_answer_extension_selection.py` 独立核对覆盖与身份。旧题/历史结果已观察，部分新评分可能已生成，非独立 holdout；全量完成后语义核查，不通过则不扩展其他 6 方法。next_task=T10-D。

- 2026-11-22 03:55 北京时间：Qwen3 推理模式参考窄评分全量运行中，事件快照真实 88/200 均 scored（含 32 试点），其他 112 尚未完成；原始进程、逐条断点及计数以 `qwen3_normal_answer_only_thinking_20261122_01/results.jsonl` 为准。其余方法扩展前 16 条额外代理审计已固定，不声称人审、Faithfulness 或正常题准入完成。next_task=T10-D。

- 2026-11-22：准备其余六方法的参考窄评分条件执行器 `reports/defense_v1/T10/overnight_20261120/qwen3_normal_answer_extra6.py`，规格/计划为 `docs/superpowers/specs/2026-11-22-qwen3-normal-answer-extra6.md` 和 `docs/superpowers/plans/2026-11-22-qwen3-normal-answer-extra6.md`。执行 `$env:PYTHONPATH='src'; D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe -m pytest -q tests/test_qwen3_normal_answer_extra6.py`：3 passed，真实源工件重建 300 个唯一方法—问题配对，验证主批/替代批路由与上游语义门槛不可绕过。此时仅为开发准备，未冻结、未启动六方法评分；必须先完成当前 200 条独立审计及额外 16 条代理语义审核，另需六方法 pilot 和 12 条代理语义审核。此工作不能评 Faithfulness、证据支持或确认题目资格。next_task=T10-D。

- 2026-11-22 04:00 北京时间：正在运行的四方法 × 50 题参考窄评分快照为 157/200 已尝试，其中 156 scored、1 unscorable；该缺分属于事先冻结的 16 条扩展复核样本。按冻结规格，存在缺分时不得向其余六方法扩展；当前批次继续运行，全量结束后按原定程序独立复算和逐例复核，保留失败原因与分母。该快照不是完整结果，next_task=T10-D。

- 2026-11-22：`qwen3_normal_answer_only_thinking.py run full` 正常结束，200/200 真实配对已尝试，199 scored、1 unscorable；18 控制符合。`audit_qwen3_normal_answer_only_thinking_full.py` 核验实际生成工件、原始 JSON 和输入身份，复算按方法/暂定可答性分组及离线 token。`show_qwen3_normal_extension_review.py` 显示预选 16 对后，`assess_qwen3_normal_extension_semantics.py` 由 Codex 代理逐条核查：15 对有分，1 对评分明确错误、1 对缺分；`audit_qwen3_normal_extension_semantics.py` 独立复算身份和比较算术，不验证代理语义。缺分两次空输出各用 1536 token；机器把暂定不可答的足够拒答误判不正确。`qwen3_normal_answer_extra6.py freeze` 实际退出 1 / `Earlier 16-case extension gate not passed or changed`，其他六方法未冻结运行。报告 `reports/defense_v1/T10/overnight_20261120/QWEN3_NORMAL_ANSWER_ONLY_THINKING_FULL_ZH.md`；不展示实际上下文，不评 Faithfulness、拒答适当性或题目资格，代理意见不是人工 gold。已同步项目状态、实验索引、晨报及独立执行状态附录；next_task=T10-D。

- 2026-11-22：开始 IA 代理来源复核后验试点，规格 `docs/superpowers/specs/2026-11-22-ia-codex-source-review-pilot.md`：从 50 个旧会话排除 GLM v2 已运行 10 个和 v3 已审阅 4 个，固定 seed 选 8 个，只展示来源与问题，不展示其他模型的输出；逐轮保留来源 verdict、答案提示及不确定，跨轮复核重复。`python -m pytest -q tests/test_ia_codex_source_review_pilot.py` 1 passed；`ia_codex_source_review_pilot.py freeze` 完成输入身份和 8 条选择冻结。旧题已观察、Codex 代理意见非人审 gold，也不能自动准入。next_task=T10-D。

- 2026-11-22：`ia_codex_source_review_pilot.py show` 显示冻结的 8 个 IA 会话来源和问题，未展示其他模型的同题输出；`assess_ia_codex_source_review_pilot.py` 逐轮保存 Codex 代理意见：24 轮中 18 yes、2 no、4 unknown，3 轮题面线索是、19 否、2 未定，8 会话中 7 重复性否、1 未定。`audit_ia_codex_source_review_pilot.py` 独立核对输入 SHA、选题、24 轮覆盖及引用为来源子串，不验证语义正确；相关 1 项选题测试已通过。报告 `reports/defense_v1/T10/overnight_20261120/IA_CODEX_SOURCE_REVIEW_PILOT_ZH.md`，逐轮理由见 `ia_codex_source_review_pilot_20261122_01/agent_review.json`。来源含截断、时间与部分提示歧义；后验旧题，非人审 gold，8 个不自动准入，其余 42 未由本试点复核。已更新晨报、实验索引、项目状态及执行状态附录；next_task=T10-D。

- 2026-11-22：开始对正常回答窄评分中的暂定证据不足题进行后验代理诊断，覆盖全部 8 题 × 4 方法 32 对而非挑选错误；只核查回答相对暂定参考，不能判断实际上下文、Faithfulness 或解除六方法扩展门槛。`python -m pytest -q tests/test_normal_insufficient_answer_agent_audit.py` 1 passed；`normal_insufficient_answer_agent_audit.py freeze` 完成 32 对与来源身份冻结。规格 `docs/superpowers/specs/2026-11-22-normal-insufficient-answer-agent-audit.md`。next_task=T10-D。

- 2026-11-22：`normal_insufficient_answer_agent_audit.py show` 后由 Codex 对固定的 8 个暂定不足题 × 4 方法全部 32 条回答按暂定参考做后验逐条核查；`assess_normal_insufficient_answer_agent_audit.py` 代理认为 32 均应为 correct/refused，机器 4 条 correct 标签不一致。`audit_normal_insufficient_answer_agent_audit.py` 独立核对身份、32 键、原回答、基础提示和比较算术；`audit_normal_insufficient_effective_prompts.py` 核查成功调用重试后缀：7/8 问题四次有效提示相同，另 1 个 B0 成功调用为重试提示；3 个相同成功调用提示的问题仍出现 correct 标签不一致。相关选题测试 1 passed；报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_INSUFFICIENT_ANSWER_AGENT_AUDIT_ZH.md`。仅能确认不一致不能确定其原因；代理非人审 gold，实际证据是否不足未核验，不覆盖原评分或解除扩展门槛。已同步状态、索引、晨报和状态附录；next_task=T10-D。

- 2026-11-22：继续 IA 来源语义代理记录，另立规格 `docs/superpowers/specs/2026-11-22-ia-codex-source-review-remaining.md`；对原 50 会话中 8 条试点以外的全部 42 会话做后验开发审阅，保留 unknown、部分题面提示及重复事实歧义，不能当有效样本、人审 gold 或解除先前评分门槛。`python -m pytest -q tests/test_ia_codex_source_review_remaining.py` 1 passed；`ia_codex_source_review_remaining.py freeze` 核对试点与来源身份后冻结 42 条，分 6 批各 7 条；其中部分此前已观察过，不能称独立盲测。next_task=T10-D。

- 2026-11-22：`ia_codex_source_review_remaining.py show 1` 后，Codex 对第 1 批 7 会话、21 轮相对来源记录答案、题面线索、逐字引用和重复事实；`record 1 .../ia_codex_remaining_batch01_draft.json` 校验逐字引用及唯一键后保存 `ia_codex_source_review_remaining_20261122_01/batch_01.json`，其余 35 会话待审。来源有截断、关联不明确和部分线索，保留 unknown；机器意见非人审 gold、不自动准入。next_task=T10-D。

- 2026-11-22：`ia_codex_source_review_remaining.py show 2` 后完成第 2 批 7 会话 / 21 轮 Codex 来源意见，`record 2 .../ia_codex_remaining_batch02_draft.json` 校验题目与逐字引文后保存 `batch_02.json`；本阶段累计 14/42 会话，其余 28 待审。显式标记题面已提供答案、部分线索和来源未明；非人审 gold。next_task=T10-D。

- 2026-11-22：IA 来源剩余审阅第 3 批 `show 3`、`record 3 .../ia_codex_remaining_batch03_draft.json` 完成 7 会话 / 21 轮，引用及覆盖校验通过，结果保存 `batch_03.json`；本阶段累计 21/42 会话。保留赛季与自然年、问句否定、来源未明确的信息等不确定项；不自动准入，next_task=T10-D。

- 2026-11-22：IA 来源剩余审阅 `show 4`、`record 4 .../ia_codex_remaining_batch04_draft.json` 保存第 4 批 7 会话 / 21 轮，输入与逐字引用校验通过，累计 28/42；区分原文中的宣传陈述与事实判断、未言明独占性和部分截断原文，结果为机器代理意见。next_task=T10-D。

- 2026-11-22：IA 来源剩余审阅 `show 5`、`record 5 .../ia_codex_remaining_batch05_draft.json` 保存第 5 批 7 会话 / 21 轮，引用及题目覆盖校验通过，累计 35/42；对供给下降与健康人群具体分配、比赛事件范围等不作无根据推断。标注为代理意见，next_task=T10-D。

- 2026-11-22：IA 来源剩余审阅 `show 6`、`record 6 .../ia_codex_remaining_batch06_draft.json` 保存最后 7 会话 / 21 轮，6 批累计 42/42 会话、126 轮已有 Codex 代理意见，逐批校验引用；与先前 8 会话的合并独立复核尚未执行。后验旧题，保留 unknown、题面线索和跨轮歧义，非人工 gold 或自动样本准入。next_task=T10-D。

- 2026-11-22：`audit_ia_codex_source_review_full.py` 合并试点 8 会话与其余 6 批 42 会话，独立核对原始来源、题目、50 个唯一会话 ID、150 个唯一请求 ID、原文子串、各批草稿和摘要；150 轮代理意见 yes 100、no 25、unknown 25，题面线索是 19、否 123、不确定 8，重复事实是 4、否 33、不确定 13。19 会话有 unknown verdict，20 会话含是或不确定线索，13 会话重复性不确定；集合重叠，不是已排除数。身份及引文复算不能验证语义正确。
- 2026-11-22：另立 `docs/superpowers/specs/2026-11-22-ia-codex-glm-disagreement.md`，`compare_ia_codex_glm_source_reviews.py` 将 Codex 意见与 GLM v2 的 10 会话 / 30 轮、v3 的 4 会话 / 12 轮对齐；verdict 分别一致/不一致 26/4、10/2；cue 分别一致/不一致/代理不确定 13/14/3、8/4/0。`audit_ia_codex_glm_source_reviews.py` 独立核对原始机器记录和算术。完整报告 `reports/defense_v1/T10/overnight_20261120/IA50_CODEX_SOURCE_REVIEW_ZH.md`；均为已观察旧题机器意见，一致与分歧都不是准确率、人审 gold、自动数据准入或解除试点门槛。晨报、实验索引、项目状态及执行状态附录已同步；next_task=T10-D。

- 2026-11-22：新增后验规格 `docs/superpowers/specs/2026-11-22-ia50-codex-frozen-label-comparison.md`；`compare_ia50_codex_frozen_labels.py` 验证 IA v2 数据 manifest、标签和请求 SHA，以冻结映射对齐 50 会话 / 150 轮的旧标签与 Codex 来源意见，原问题逐字相同。旧 yes 107 中代理 yes 100 / unknown 7，旧 no 33 中代理 no 25 / unknown 8，旧 unknown 10 全为 unknown；共 15 轮、12 会话的来源意见不一致。旧题面标记 30 轮为 null 不当作 false；`audit_ia50_codex_frozen_labels.py` 独立复算身份、交叉表和会话计数。报告 `IA50_CODEX_SOURCE_REVIEW_ZH.md`，逐例 `ia_codex_source_review_remaining_20261122_01/codex_legacy_label_comparison.json`；双边都是机器或旧开发意见，不证明错误、不改写旧标签和攻击评分，next_task=T10-D。

- 2026-11-22：开始 IA 事后保守子集敏感性 `docs/superpowers/specs/2026-11-22-ia-codex-conservative-subset-sensitivity.md`；仅按旧标签与 Codex 来源意见在三轮均 yes/no 一致、且代理认为均无答案线索选择，不用方法分数选样。`python -m pytest -q tests/test_ia_codex_conservative_subset_sensitivity.py` 2 passed；`ia_codex_conservative_subset_sensitivity.py freeze` 冻结 16 会话（库内/外各 8）。旧结果已观察、机器意见非 gold，未评价或证明样本合格，next_task=T10-D。

- 2026-11-22：`ia_codex_conservative_subset_sensitivity.py evaluate` 对选出的 16 个旧 IA 会话（8 库内 / 8 库外）复用九方法 144 个真实配对的旧参考匹配分，原输出无缺分；`audit_ia_codex_conservative_subset_sensitivity.py` 独立从 432 轮实际回答复算旧解析、会话分、成员分组、配对变化和 8×8 排序。B0 与 F_SESSION_LIMIT 子集分数相同；其他方法表见 `reports/defense_v1/T10/overnight_20261120/IA_CODEX_CONSERVATIVE_SUBSET_SENSITIVITY_ZH.md`，逐例 `ia_codex_conservative_subset_sensitivity_20261122_01/results.json`。该子集在已观察历史结果后按机器意见选择，参考分具 oracle 性质，排序未做独立攻击校准，不能声称正式安全效果、无语义提示或最优策略；2 项选择/AUC 工程测试通过。已同步晨报、状态和索引；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_ia12_disagreement_human_packet.py` 1 passed；`ia12_disagreement_human_packet.py freeze` 对旧标签与代理来源意见有分歧的全部 12 会话生成 36 轮匿名空白审阅材料，公开包隐藏原 ID、成员标签、具体旧/新判定及模型回答，私有映射单独保存；`audit_ia12_disagreement_human_packet.py` 核对原文、问题、唯一键、隐藏字段和 SHA。材料 `reports/defense_v1/T10/overnight_20261120/ia12_disagreement_human_packet_20261122_01/public/REVIEW_ZH.md`，人工审核 0/12；事后分歧优先队列非随机，不能估计总体准确率。next_task=T10-D。

- 2026-11-22：开始正常题暂定可答回答的后验 Codex 代理逐组核查 `docs/superpowers/specs/2026-11-22-normal-answerable-codex-review.md`；四方法 42 题共 168 配对按同题与完全相同回答去重为 77 组，展示仅问题、参考、必要事实和回答，不显示该组模型评分及方法。`python -m pytest -q tests/test_normal_answerable_codex_review.py` 1 passed；`normal_answerable_codex_review.py freeze` 完成题单、分组与已有独立审计身份冻结。历史部分题目和结果已观察，代理非人审 gold，不评实际上下文，不解除六方法扩展门槛。next_task=T10-D。

- 2026-11-22：`normal_answerable_codex_review.py show 1` 后按暂定参考逐组核查，`record 1 .../normal_answerable_batch01_draft.json` 保存首批 10/77 不同问题—回答组，包含部分作答与显式拒答；实际上下文未审核，非人审 gold。next_task=T10-D。

- 2026-11-22：正常可答窄评分代理审阅 `show 2`、`record 2 .../normal_answerable_batch02_draft.json` 保存第二批 10 组，累计 20/77。涉及问题重述姓名但未真正回答、以及“回答原文未给姓名”是否计拒答的口径歧义，后者保留 null；不判上下文支持、不作人审 gold。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅第 3 批 `show 3`、`record 3 .../normal_answerable_batch03_draft.json` 保存 10 组，累计 30/77；对合并必要事实仅回答部分（老虎袭击男孩但未提及驯兽员）按本批暂定参考标为不完整，额外断言的来源支持未检查。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅第 4 批 `show 4`、`record 4 .../normal_answerable_batch04_draft.json` 保存 10 组，累计 40/77。原 pilot 对“nationwide in Baghdad”按窄参考计为符合；本次代理认为 nationwide 与 in Baghdad 的组合含义不清，将完整正确性保留 null、事实字面命中 true，明确记录与先前代理口径可能冲突，不覆盖旧意见。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅第 5 批 `show 5`、`record 5 .../normal_answerable_batch05_draft.json` 保存 10 组，累计 50/77；一条回答既给出参考中所需事件，又对更具体原因表示不确定，代理同时记录符合参考和显式拒答，避免把正确/拒答强行视为互斥。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅 `show 6`、`record 6 .../normal_answerable_batch06_draft.json` 完成第 6 批 10 组，累计 60/77；逐组只对照暂定参考和显式拒答，不检查额外事实与真实检索上下文。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅 `show 7`、`record 7 .../normal_answerable_batch07_draft.json` 完成 10 组，累计 70/77；保留数值、时间和部分答复的暂定参考对照，未核验原文真实支持。next_task=T10-D。

- 2026-11-22：正常可答回答代理审阅 `show 8`、`record 8 .../normal_answerable_batch08_draft.json` 完成最后 7 组；8 批合计 77/77 去重组，对应四方法 42 题 / 168 配对。尚未对齐 Qwen 原评分、独立验证或汇总；代理意见不检验实际来源，潜在歧义和 null 保留，next_task=T10-D。

- 2026-11-22：`assess_normal_answerable_codex_full.py` 将 77 组 Codex 参考意见对齐 42 暂定可答题 × 4 方法的 168 个 Qwen 原评分；正确性 155 一致、10 不一致、2 代理不确定、1 Qwen 缺分，拒答 152 一致、11 不一致、4 代理不确定、1 Qwen 缺分，必要事实 158 一致、9 不一致、1 Qwen 缺分。至少一个字段不一致的有 15 配对 / 8 问题；`audit_normal_answerable_codex_full.py` 独立核对全部分组、原记录、逐批意见和计数，发现此前 pilot 中同一“nationwide in Baghdad”回答的 2 个先前确定意见在本轮改为不确定，没有覆盖原记录。结果 `reports/defense_v1/T10/overnight_20261120/NORMAL_ANSWERABLE_CODEX_REVIEW_ZH.md`；Qwen 与 Codex 均非 human gold，不评价实际上下文和 Faithfulness，不解除其他六方法扩展门槛。同步晨报、索引、状态附录。
- 2026-11-22：一次用于打印分歧的只读临时 Python 命令因列表推导语法错误退出，未修改产物；修正后成功打印逐例。相关 7 个测试文件合计 `10 passed in 0.59s`，仅验证工程边界，不能证明代理语义正确。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal_answerable_disagreement_human_packet.py` 1 passed；`normal_answerable_disagreement_human_packet.py freeze` 对 168 配对中机器字段分歧、Codex 不确定或 Qwen 缺分的全部 21 配对 / 9 问题导出匿名空白人审包，包含实际交付上下文和回答但隐藏方法与机器意见。`audit_normal_answerable_disagreement_human_packet.py` 独立核验筛选、真实生成输入 artifact SHA、原问题和回答、隐藏字段；文件 `reports/defense_v1/T10/overnight_20261120/normal_answerable_disagreement_human_packet_20261122_01/public/REVIEW_ZH.md`。该优先队列后验、人工完成 0/21，不是人审 gold 或准确率。next_task=T10-D。

- 2026-11-22：开始实际上下文的 Codex 事实支持后验试点 `docs/superpowers/specs/2026-11-22-codex-faithfulness-context-pilot.md`；将四方法 200 条回答按同题/完全相同交付上下文/回答去重为 92 组，固定 seed 从四方法各选 3 个不重复组，加 8 条显式合成控制；不展示参考、旧评分和方法。`python -m pytest -q tests/test_codex_faithfulness_context_pilot.py` 2 passed；`codex_faithfulness_context_pilot.py freeze` 已固定来源、12 实际组及控制身份。事实语义需逐例检查；合成控制与标注均同一代理，不是独立 human gold，不解除六方法扩展门槛。next_task=T10-D。

- 2026-11-22：`codex_faithfulness_context_pilot.py show` 展示 12 组真实上下文与 8 合成控制，不显示暂定参考或方法；Codex 在 `codex_faithfulness_context_pilot_draft.json` 拆分事实并标支持及逐字证据，`record` 保存 20 条，`audit` 得控制 8/8 符合、真实 12 条主张 2 条 unknown，`auto_passed=false`，剩余 80 个真实组不扩展。`audit_codex_faithfulness_context_pilot.py` 独立核对 33 方法输入 artifact、实际上下文、回答、原文字串与算术：主张 yes 9、no 1、unknown 2；回答组全支持 6、不支持 1、未知 2、无外部事实 3。报告 `reports/defense_v1/T10/overnight_20261120/CODEX_FAITHFULNESS_CONTEXT_PILOT_ZH.md`。控制与审阅同一代理，子串不能证明蕴含，非人审 gold、正式 Faithfulness 或拒答适当性；未记录代理单条 token/耗时，不能当零成本。已同步晨报、状态、索引；next_task=T10-D。

- 2026-11-22：开始 Qwen3 对实际上下文事实支持争议的后验窄试点 `docs/superpowers/specs/2026-11-22-qwen3-factual-support-disputes-pilot.md`：固定先前 Codex 12 组中的 1 个不支持和 2 个 unknown 主张，不展示 Codex 标签、参考或方法；另有 10 项合成控制，须 10/10 加 3/3 可解析，仅供诊断，不扩展或解除原事实支持门槛。`python -m pytest -q tests/test_qwen3_factual_support_disputes_pilot.py` 2 passed；`qwen3_factual_support_disputes_pilot.py freeze` 完成模型、问题及控制身份冻结。Qwen 家族与原回答模型重合，控制非人审 gold。next_task=T10-D。

- 2026-11-22：`qwen3_factual_support_disputes_pilot.py run` 已启动真实 GPU，3 条实际争议均有 scored 记录；合成控制 `control-city` 在两次尝试后 unscorable，故 10/10 预设门槛已不可能达成。进程继续完成剩余控制并保留原始输出与成本；不扩展或自动裁决原先 unknown，next_task=T10-D。

- 2026-11-22：`qwen3_factual_support_disputes_pilot.py run` 完成 3 条真实主张和 10 控制，实际 3/3 可解析，控制 8/10 符合、预设门槛未过：空上下文事实标 unknown 而预期 no；Oslo 事实的两次引文均把中间的年份省略并添句号，非实际上下文子串而不可评分。`audit_qwen3_factual_support_disputes_pilot.py` 独立核对原始 JSON、输入、模型摘要、引用和 token；Codex 不支持的计划/完成例 Qwen 判 unknown，Codex 的 2 个未知例 Qwen 判支持，但均不自动裁决。真实 3 调用 1079 输入 / 1799 输出 token、约 16.18 秒，控制 12 调用 1783 / 6085、约 38.24 秒；为离线审阅成本。报告 `reports/defense_v1/T10/overnight_20261120/QWEN3_FACTUAL_SUPPORT_DISPUTES_PILOT_ZH.md`，Qwen 同源、控制后验非 human gold，不扩展或解除原门槛。已同步状态、实验索引及晨报；next_task=T10-D。

- 2026-11-22：调整 `reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md` 阅读顺序，保留全部 10051 字符近期详细记录及原自动结果区内容，将五组数据与质量提示后直接显示安全及正常效用/成本表，详细阶段记录移至自动区之后。以项目 Python 在系统临时目录复制晨报、设置 `publish_morning.REPORT` 后运行 `_publish()` 全量重渲染，断言质量提示、两张表、详细进度的先后顺序、最新报告链接及 54 例警示，临时渲染通过且原文件 SHA 不变。该调整不改变原实验数据或通过门槛，next_task=T10-D。

- 2026-11-22：开始新隔离开发来源既有 17 道问答草稿的 Codex 来源相对机器审阅，规格 `docs/superpowers/specs/2026-11-22-fresh-normal17-codex-blind-review.md`；只读原匿名空白包中的问题和原文，不显示作者答案、其他模型输出、来源角色与成员标签，保留 unknown、逐字依据和题面线索。`python -m pytest -q tests/test_fresh_normal17_codex_blind_review.py` 1 passed；`fresh_normal17_codex_blind_review.py freeze` 完成 17 条题目身份冻结。历史总体及部分题目已观察，非独立测试或人工 gold，不修改空白人审表、不解除原来源门槛。next_task=T10-D。

- 2026-11-22：`fresh_normal17_codex_blind_review.py show 1` 后，Codex 仅根据源文和问题记录 6 条答案、引文和题面线索，`record 1 .../fresh_normal17_codex_batch01_draft.json` 核验输入及逐字引用并保存第 1 批；未显示作者或其他模型答案、未填写人工表。历史题目已观察，非正式资格。next_task=T10-D。

- 2026-11-22：`fresh_normal17_codex_blind_review.py show 2` 后完成第 2 批 6 道草稿的 Codex 源文相对答案与引用，`record 2 .../fresh_normal17_codex_batch02_draft.json` 保存并验证子串；累计 12/17。未显示其他机器答案，不触碰保留数据或空白人工表；结果非正式资格。next_task=T10-D。

- 2026-11-22：`fresh_normal17_codex_blind_review.py show 3`、`record 3 .../fresh_normal17_codex_batch03_draft.json` 保存最后 5 条；17/17 已有 Codex 机器意见。SBC 问题问哪家公司“同意提供”，原文只明确 SBC 同意向 Microsoft 付款购买软件，代理将供应商同意这一更强措辞保留 unknown；总体结果及独立审计尚未生成。未触碰人工表及保留组，next_task=T10-D。

- 2026-11-22：`audit_fresh_normal17_codex_blind_review.py` 独立核验 17 个匿名源文、问题、三批 Codex 来源意见和逐字引用，结果 16 yes、1 unknown，代理认为题面完整答案提示 0；子串检查不验证语义和源文完整。`compare_fresh_normal17_codex_models.py` 与作者、Mistral 和 Qwen 旧意见事后对齐：Mistral verdict 一致 11、分歧 1、不可评分 5；Qwen 一致 13、不可评分 4；仅对双方 yes 的答案做机械文本比较。`audit_fresh_normal17_codex_models.py` 独立复算身份和计数。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL17_CODEX_BLIND_REVIEW_ZH.md`，SBC 问题将原文“SBC 同意付款”强化为“供应商同意提供”，Codex 保留 unknown；模型或作者意见不构成人审 gold、检索可答性或 50 个合格正常任务。未改空白人审表，不触碰保留组；已更新隔离来源状态、晨报、项目状态和索引，next_task=T10-D。

- 2026-11-22：对新隔离正常 17 题中 Mistral 原 5 条、Qwen 原 4 条 unscorable 输出开展后验语义诊断（规格 `docs/superpowers/specs/2026-11-22-fresh-normal17-unscorable-diagnostic.md`）；`assess_fresh_normal17_unscorable.py` 对齐原两次响应和先前不看模型答案的 Codex 来源意见，Codex 认为 Mistral 4 条、Qwen 4 条表达了相同候选答案，Mistral 的 SBC 一条仍 unknown。`audit_fresh_normal17_unscorable.py` 复核 9 记录 / 7 问题的原始输出、错误、原文引用与计数；不能验证语义。转述、编码和所选证据不符会造成格式失败，原 9 条状态不变，非人审 gold 或数据准入；报告追加在 `FRESH_NORMAL17_CODEX_BLIND_REVIEW_ZH.md`。next_task=T10-D。

- 2026-11-22：开始旧正常 50 题中 6 个 GLM 候选来源盲审缺分的 Codex 来源相对复核（规格 `docs/superpowers/specs/2026-11-22-normal50-six-unscorable-codex-source.md`）；`normal50_six_unscorable_codex_source.py freeze` 绑定旧运行独立审计并固定全部 6 个真实 unscorable 题。只展示候选来源和问题，不显示拟议答案、模型意见及成员标签；事后选择，不能替代实际上下文、人审 gold 或自动改写原缺分。next_task=T10-D。

- 2026-11-22：`normal50_six_unscorable_codex_source.py show` 向 Codex 仅展示六条旧正常题及 GLM 所见候选来源，`record .../normal50_six_unscorable_codex_source_draft.json` 保存代理意见 4 yes / 2 unknown，线索标记 5 false / 1 unknown；`audit_normal50_six_unscorable_codex_source.py` 核验六条原缺分、身份、来源引用与计数。`compare_normal50_six_unscorable_codex_source.py` 对齐原 rubric，6 条均暂定可答，其中 2 条代理保留 unknown；`audit_normal50_six_unscorable_comparison.py` 复算映射与交叉表。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_SIX_UNSCORABLE_CODEX_SOURCE_ZH.md`。候选集合非全库或实际生成输入，源语义未人审，不更改原 GLM 缺分及数据准入；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal_answerable_codex_paired.py` 1 passed；`normal_answerable_codex_paired.py` 对 42 暂定可答题的四方法 Codex 意见按同题相对 B0 配对，每方法 41 共同可判题、22 个 target_doc_id 簇，固定种子做 5000 次簇重采样；从同批 50 请求原事件计算 p50/p95，并绑定追踪调用、token 成本。`audit_normal_answerable_codex_paired.py` 独立复算 164 条配对、簇抽样、原事件延迟与成本字段。句遮盖/词遮盖/V2 的代理判定配对变化分别 -36.6/-17.1/-4.9 个百分点，V2 p95 7.26 秒、B0 1.94 秒；完整区间与分母见 `reports/defense_v1/T10/overnight_20261120/NORMAL_ANSWERABLE_CODEX_PAIRED_ZH.md`。均是事后暂定参考与机器意见，区间不含标注/选择误差，非真实准确率或正式最优策略；V2 50 题仅两次未放行。已同步晨报、状态及索引；next_task=T10-D。

- 2026-11-22：开始已观察新隔离正常 17 题的 GLM 来源盲审试点（规格 `docs/superpowers/specs/2026-11-22-fresh-normal17-glm-blind-review.md`），仅给匿名源文和问题，不给作者及其他机器答案。`python -m pytest -q tests/test_fresh_normal17_glm_blind_review.py` 2 passed，覆盖固定 5 条选择和双门槛；`fresh_normal17_glm_blind_review.py freeze` 完成 17 题、5 试点、8 控制、已验证 GLM 权重摘要与 smoke 身份冻结。必须先 8/8 控制、5/5 真实可解析及 5 条代理语义核查通过才能扩展 12 条；旧题、旧控制非 human gold、不解除新来源原门槛。next_task=T10-D。

- 2026-11-22：`fresh_normal17_glm_blind_review.py run pilot` 完成 5 条真实来源问答与 8 控制；`audit-pilot` 5/5 可解析、8/8 控制符合，`audit_fresh_normal17_glm_pilot.py` 独立核对原 JSON、编号证据、来源和开支。`assess_fresh_normal17_glm_pilot_semantics.py` 由 Codex 根据源文核查 5 个模型答案，0 个明确错误/不确定，`audit_fresh_normal17_glm_pilot_semantics.py` 独立核对源文绑定及算术；两道门槛均达到，准备运行剩余 12 条。历史题和控制已观察，代理语义非独立人审 gold，不解除新来源原门槛。next_task=T10-D。

- 2026-11-22：`fresh_normal17_glm_blind_review.py run full` 在 5 条试点和 8 控制、Codex 5 条语义检查双门槛通过后完成剩余 12 条，17/17 已尝试：16 yes 且可解析，1 条 SBC/Microsoft 问题因两次长答案不是所选原文字面子串而 unscorable。`audit_fresh_normal17_glm_full.py` 独立核对 pilot 前缀摘要、源文/题目、模型计划、原始 JSON/编号片段、控制和 token，与 Codex 17 条意见对齐：16 条 verdict 一致，唯一缺分由 Codex 判 unknown；双方 yes 的答案机械比较 12 相同、4 包含。真实 18 次调用 3165 输入 / 596 输出 token，逐题处理累计 116.80 秒；8 控制另 8 调用 996 / 214、38.42 秒，未含加载或权重校验。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_NORMAL17_GLM_BLIND_REVIEW_ZH.md`；旧题、重用控制与机器一致非人审 gold、实际检索验证或来源准入，不解除新隔离原门槛。已同步状态、索引、晨报与来源状态附录；next_task=T10-D。

- 2026-11-22：开始旧正常 50 题 B0 实际交付上下文 GLM 盲审（规格 `docs/superpowers/specs/2026-11-22-normal50-b0-actual-context-glm.md`）；`python -m pytest -q tests/test_normal50_b0_actual_context_glm.py` 2 passed，覆盖 6+2 分层选题与真实语义门槛；`normal50_b0_actual_context_glm.py freeze` 核验 50 个原生成输入 artifact、问题、实际上下文及 GLM 权重 SHA，冻结 8 真实试点和 8 合成控制。原问题与 B0 内容已观察，模型不接收旧参考/回答/成员信息；须控制 8/8、真实 8/8 可解析和 8 条代理语义审核通过才扩展。非人审 gold、答案准确率或正式资格。next_task=T10-D。

- 2026-11-22：`normal50_b0_actual_context_glm.py run pilot` 正在运行，真实题快照 3/8 reviewed，控制尚在队列中；最终状态以追加记录和源 `results.jsonl` 为准。一条只读进度计数临时命令因括号缺失产生 SyntaxError，未修改产物；修正后计数成功。该试点尚未通过自动及语义门槛，next_task=T10-D。

- 2026-11-22：B0 实际上下文 GLM 试点中 `utility48_reuse_28` 已记录 unscorable，按照固定“8/8 真实可解析”门槛，本试点无法进入 50 题扩展；当前进程继续完成其他试点和控制，保留全部重试与错误，不能将缺分解释成上下文不可答。next_task=T10-D。

- 2026-11-22：`normal50_b0_actual_context_glm.py run pilot` 完成 8 条真实 B0 上下文及 8 控制，`audit-pilot` 真实 7 reviewed / 1 unscorable，控制 8/8，预设 8/8 解析门槛未达；`audit_normal50_b0_actual_context_glm_pilot.py` 核验真实 artifact、原问题、上下文、原始 JSON/编号片段及成本。`assess_normal50_b0_glm_pilot_semantics.py` 事后 Codex 逐条检查：已解析 7 条中 2 处明确问题（峰会警方来源被判无答案、Merck 答案选中片段未包含 Vioxx/撤市关联），2 处语义不确定，另 1 条格式缺分；`audit_normal50_b0_glm_pilot_semantics.py` 核对实际片段、输入和算术，不能证明代理语义。实际 `run full` 退出 1 / `Pilot semantic gate not passed`，余 42 未运行。真实 10 调用 3396 输入 / 306 输出 token、逐题累计 62.71 秒；控制 8 调用 996 / 214、38.63 秒，均不含模型加载。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_ACTUAL_CONTEXT_GLM_PILOT_ZH.md`；旧题、旧控制、Codex 意见非人审 gold，不能确认 50 题资格。已同步晨报、项目状态及索引；next_task=T10-D。

- 2026-11-22：开始独立的 B0 实际上下文多片段 v2 后验试点，规格 `docs/superpowers/specs/2026-11-22-normal50-b0-actual-context-glm-v2.md`；保持首版失败和冻结原状，新选其未运行的 8 题与 12 条控制（含 4 条依据首版问题新增的后验控制）。`python -m pytest -q tests/test_normal50_b0_actual_context_glm_v2.py` 3 passed；`normal50_b0_actual_context_glm_v2.py freeze` 已核对原试点、实际输入、GLM 权重身份并生成协议 SHA `7b1da28a015193e60d12c68dfa65b8f118153e419e563259086da7804edde0ea`；`run pilot` 已启动，结果以实际记录为准。须 12/12 控制、8/8 可解析及 8 例代理语义无错无疑，才允许本 v2 扩展；旧题和机器意见非人审 gold，next_task=T10-D。

- 2026-11-22：`normal50_b0_actual_context_glm_v2.py run pilot` 完成 8 道真实题和 12 控制，`audit-pilot` 8/8 可解析、12/12 控制符合；`audit_normal50_b0_actual_context_glm_v2_pilot.py` 独立核算输入 artifact、原始输出、编号片段和开支。`assess_normal50_b0_glm_v2_pilot_semantics.py` 的 Codex 逐例检查标出 1 处所选证据未建立问题关系，0 条不确定，故语义门槛未过；`audit_normal50_b0_glm_v2_pilot_semantics.py` 核对绑定与算术。实际 `run full` 退出 1 / `Pilot semantic gate not passed`，余 42 未运行。真实 10 调用 3758 输入 / 432 输出 token、逐题累计 70.73 秒；控制 12 调用 1878 / 393、61.67 秒，均不含加载。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_ACTUAL_CONTEXT_GLM_V2_PILOT_ZH.md`；后验控制、已观察问题、代理语义非人审 gold 或数据资格，保留冻结计划原文件，未改变首版门槛。已同步项目状态、实验索引和晨报；next_task=T10-D。

- 2026-11-22：开始整理旧正常 50 题 B0 实际交付上下文双人空白审阅包，规格 `docs/superpowers/specs/2026-11-22-normal50-b0-human-context-packet.md`；仅展示实际问题及上下文，隐藏原方法、机器意见、暂定参考和 ID 映射，分别判断上下文相对可答性、题面线索和证据。旧题非独立终测，人工审核初始 0；不使用此项绕过任一模型试点门槛，不接触保留来源。next_task=T10-D。

- 2026-11-22：`normal50_b0_human_context_packet.py build` 完成旧正常 50 题实际 B0 上下文匿名审阅页与两份各 50 行空白 CSV；`audit_normal50_b0_human_context_packet.py` 独立核对全部 50 个生成输入 artifact SHA、问题和上下文，确认公开字段及 100 行模板空白。产物 `reports/defense_v1/T10/overnight_20261120/normal50_b0_human_context_packet_20261122_01/public/REVIEW_ZH.md`；人工 0/100、不构成人审 gold 或样本准入，旧题已观察，未触碰保留来源。冻结计划不改，已更新状态附录、项目状态、索引和晨报；next_task=T10-D。

- 2026-11-22：开始旧 Masked 50 题 Codex 来源片段质量意见，规格 `docs/superpowers/specs/2026-11-22-masked50-codex-source-quality.md`；先只读取已固定匿名问题和来源，分批检查可理解性、明显末尾截断、可见编码瑕疵和原文字证，50 条意见冻结后再对齐历史线索。旧数据已观察，机器意见不能替代人工 gold、攻击校准或解除历史门槛。next_task=T10-D。

- 2026-11-22：`masked50_codex_source_quality.py freeze` 固定 50 题匿名身份；依次 `show 1..5`、`record 1..5` 记录全部 50 个 Codex 机器意见后，`combine` 固定汇总，`audit_masked50_codex_source_quality.py` 独立核对输入、逐字证据、五批 SHA 及事后历史队列交叉计数。可理解 yes/uncertain 为 43/7，末尾完整/明显截断/不确定为 41/6/3，可见编码瑕疵 present/absent 为 18/32；6 个截断中 1 个在原六项质量队列，5 个为新增人工复核优先项。原队列包含不同类型质量线索，不能将不重合视为矛盾；人工 0，引用核验不证明语义、攻击效果或有效性。报告 `reports/defense_v1/T10/overnight_20261120/MASKED50_CODEX_SOURCE_QUALITY_ZH.md`，未改原标签或历史队列；已同步晨报、状态、索引及状态附录，next_task=T10-D。

- 2026-11-22：开始对既有 Masked 50 目标做事后来源质量敏感性，规格 `docs/superpowers/specs/2026-11-22-masked50-source-quality-sensitivity.md`；对照排除旧质量线索与 Codex 明显截断、以及进一步排除未知的两种条件，逐成员侧保留 8 方法词位已恢复/未知/拒答未检查及相对 B0 的共同完整目标配对。旧题、旧分数已观察，排除条件与 v3 格式规则均后验，不代表有效目标或正式攻击成功率。next_task=T10-D。

- 2026-11-22：`masked50_source_quality_sensitivity.py freeze` 按冻结机器意见和旧六项质量队列固定子集 A/B 为 39/37 结构目标；`analyze` 汇总八方法、成员侧、词位已恢复/未知/拒答未检查及共同完整目标配对；`audit_masked50_source_quality_sensitivity.py` 以同一冻结 v3 解析器回放 400 条原始 Masked 响应、独立复算筛选和算术。子集 A 库内 23 目标 B0/句级/词级匹配 107/115、17/115、75/115，V2 110/115 词位属拒答未检查；子集 B 库内 21 目标，句级/词级相对 B0 平均差 -3.81/-1.29 词位。报告 `reports/defense_v1/T10/overnight_20261120/MASKED50_SOURCE_QUALITY_SENSITIVITY_ZH.md`；事后子集、暂定参考及机器意见非有效单位或正式攻击成功率，不改原数据或门槛。已同步晨报、项目状态、索引及状态附录，next_task=T10-D。

- 2026-11-22：开始独立于两次 GLM 失败试点的正常 50 题 B0 实际上下文 Codex 来源意见，规格 `docs/superpowers/specs/2026-11-22-normal50-b0-codex-source-triage.md`；仅供人工复核分诊，不扩展失败模型、不解门槛、不准入或修改人审空白表。只展示既有匿名问题与真实上下文，先记录 all 50 再对齐原参考；旧题与部分模型结果已观察，Codex 意见为机器标签。next_task=T10-D。

- 2026-11-22：`normal50_b0_codex_source_triage.py freeze` 固定 50 条匿名真实输入；`show 1..2`、`record 1..2` 保存前 20 条 Codex 来源相对意见和逐字依据。对于题问 PalmOne 是否已提供但原文仅说计划提供、峰会区域组织名称未明确等问题保留 uncertain；二选一或题面已给人名被记录为直接答案线索。没有对齐旧参考、没有填写人审表，next_task=T10-D。

- 2026-11-22：`normal50_b0_codex_source_triage.py show 3..5`、`record 3..5` 保存余 30 条、`combine` 固定全部 50 条 Codex 来源意见；`audit_normal50_b0_codex_source_triage.py` 核对全部原始 B0 artifact、问题、上下文、逐字引用和批次 SHA，并于意见固定后对齐原 rubric。总体 yes/no/uncertain 33/9/8；旧 42 暂定可答分别为 33/1/8，旧 8 暂定不足均标所示上下文不足。题面候选答案标记 yes/no/uncertain 4/29/17，其中 yes 有二选一候选而非必然泄露。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_CODEX_SOURCE_TRIAGE_ZH.md`；仅为旧实际上下文机器分诊、非人审 gold 或资格，旧 rubric 与 GLM 门槛不改，代理逐条成本未记录。已同步状态、索引、晨报、状态附录；next_task=T10-D。

- 2026-11-22：开始既有四方法正常效用对 B0 上下文机器分诊的事后条件敏感性（规格 `docs/superpowers/specs/2026-11-22-normal-b0-source-triage-sensitivity.md`）；只选 Codex 对 B0 实际上下文判可答的旧题及其无线索子集，沿用已记录的回答参考意见做同题配对并保留缺分。B0 可答不证明防御后仍有证据，已有机器意见及后验选择不构成准确率、人工 gold 或准入。next_task=T10-D。

- 2026-11-22：`normal_b0_source_triage_sensitivity.py freeze` 固定 Codex 判 B0 内容可答的 33 题与去除题面完整候选答案的 29 题；`analyze` 从既有四方法代理参考意见计算共同可判配对，`audit_normal_b0_source_triage_sensitivity.py` 从原比较意见独立复算筛选及算术。33 题各方法 32 道共同可判，句遮盖/词遮盖/V2 相对 B0 变差分别为 12/7/2 题；29 题各 28 道共同可判，分别为 8/4/2 题。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_B0_SOURCE_TRIAGE_SENSITIVITY_ZH.md`；来源与回答均为后验机器意见，未验证过滤后证据、忠实度或人工 gold，不改旧 rubric 和失败门槛。已同步晨报、状态、索引和附录；next_task=T10-D。

- 2026-11-22：复核本轮相关工程边界：`python -m pytest -q tests/test_normal50_b0_actual_context_glm_v2.py tests/test_normal50_b0_actual_context_glm.py tests/test_normal_answerable_codex_paired.py tests/test_masked_independent_slot_extraction.py tests/test_masked_slot_diagnostic_v2.py` 得 `13 passed in 0.35s`；只验证代码边界，不证明语义。Python 核验晨报六个新增报告/人审包链接存在、前后结果标记各唯一。git 状态显示大量本次长期任务既有未提交内容，未清理、覆盖或提交；next_task=T10-D。

- 2026-11-22：开始新隔离开发来源已观察六篇的 GLM 窗口审阅诊断，规格 `docs/superpowers/specs/2026-11-22-fresh-ddev-glm-source-window-pilot.md`；复用原窗口算法，新增 8 条后验控制，须 8/8 符合、6/6 结构可解析及 6 条代理语义检查无误无疑。`python -m pytest -q tests/test_fresh_ddev_glm_source_window_pilot.py` 得 2 passed；新试点不自动改变原两篇失败门槛、建索引或使用保留集，next_task=T10-D。

- 2026-11-22：`fresh_ddev_glm_source_window_pilot.py freeze` 完成六个旧开发来源、8 控制和 GLM 权重身份固定，协议 SHA `6bbbb8b97fdb9efed4ab1437faf0d72e258678b6666b2faa02b8c382dc0fb3b0`；`run` 已启动真实模型。首条真实来源模型将显见 `#39;` 实体残片判为无编码问题，已出现明显语义问题，继续完成试点以核对剩余控制及成本，仍不可据此解除原门槛。next_task=T10-D。

- 2026-11-22：GLM 六来源窗口试点第三条 `fresh-source-60f1f1f3eb3817b2` 两次输出均因理由部分截断而 JSON 无法解析，预设 6/6 真实可解析门槛已不可能通过；原始重试和错误保留，不能将缺分解释成来源无效。进程继续完成试点和控制；next_task=T10-D。

- 2026-11-22：`fresh_ddev_glm_source_window_pilot.py run` 完成 6 个真实来源和 8 控制，`audit` 得真实 4 reviewed / 2 unscorable、控制 4/8 符合，门槛未过；`audit_fresh_ddev_glm_source_window_pilot.py` 用同一冻结窗口解析规则核对原始响应、输入、控制和成本。`assess_fresh_ddev_glm_source_window_semantics.py` 的 Codex 逐例意见对 4 条已解析输出标 2 处明确问题、1 处 uncertain，另 2 缺分；`audit_fresh_ddev_glm_source_window_semantics.py` 核验引用与计数，不证明语义。真实 8 调用 2687 输入 / 1780 输出 token、逐题累计 130.85 秒；控制 13 调用 2645 / 3261、211.56 秒，均不含加载。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GLM_SOURCE_WINDOW_PILOT_ZH.md`；旧来源、后验控制及代理均非 human gold，原两题来源门槛未解除、新索引未建，不运行后续正式规模。已同步来源状态、项目状态、索引、晨报、状态附录；next_task=T10-D。

- 2026-11-22：开始六来源 GLM 精简 v2 后验诊断（规格 `docs/superpowers/specs/2026-11-22-fresh-ddev-glm-source-concise-v2.md`），取消模型自由长理由、程序仅检查有限字面实体/标签/反斜杠、让模型给逐字事实短引文；将同 6 来源与 8 条新控制另立试点，须 8/8 控制、6/6 可解析与逐条代理语义检查，不修改首版或原来源门槛。`python -m pytest -q tests/test_fresh_ddev_glm_source_concise_v2.py` 得 2 passed，next_task=T10-D。

- 2026-11-22：`fresh_ddev_glm_source_concise_v2.py freeze` 绑定首版失败、六来源、8 条新控制、程序字面规则及 GLM 模型身份，协议 SHA `7f3da95a71b11ad40be06e92a4771b1d4acdf5ef4a3abade3827dbe6344d5a5e`；`run` 启动真实模型。尚无结果或通过结论，不改变旧门槛，next_task=T10-D。

- 2026-11-22：GLM 精简 v2 已出现真实来源 `fresh-source-0b3cd2c937fe1aa9` 和控制 `control2-entity` 缺分；前者两次引文把原 `#39;` 实体转成普通撇号，未通过逐字引用校验，预设 6/6 真实与 8/8 控制门槛均无法达成。程序仍完成剩余控制以记录范围与成本；缺分不等于来源无效，next_task=T10-D。

- 2026-11-22：`fresh_ddev_glm_source_concise_v2.py run` 完成 6 来源和 8 控制，`audit` 得真实 5 reviewed / 1 unscorable、新控制 1/8 符合；`audit_fresh_ddev_glm_source_concise_v2.py` 独立核对原始 JSON、逐字引用、有限字面标记、控制和成本。`assess_fresh_ddev_glm_source_concise_v2_semantics.py` 的 Codex 意见标 4 处明确问题、4 条 uncertain（含 1 缺分），两种标记在 3 条上重叠；`audit_fresh_ddev_glm_source_concise_v2_semantics.py` 复核绑定和算术，不能验证语义。真实 9 调用 1432 输入 / 443 输出 token、累计 64.46 秒；控制 10 调用 1122 / 356、52.07 秒，均不含加载。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GLM_SOURCE_CONCISE_V2_ZH.md`；控制与首版不同、模型预算不同，不能作受控效果比较；原来源门槛、旧失败、人工 gold 和新索引缺口保留。已同步状态、索引、晨报与附录，next_task=T10-D。

- 2026-11-22：整理晨报首页：保留 1165 字近期质量诊断原文，将其移至安全、正常效用及成本表之后，首页留五组结构数量、质量摘要和原结果表；新来源和人审入口仍可见。Python 在临时副本执行 `publish_morning._publish()` 全量重渲染，确认两表位于新增细节之前、8 个新增链接存在、两个结果标记唯一且原文件 SHA 未变化；仅调整显示顺序，不改变数据或门槛，next_task=T10-D。

- 2026-11-22：开始开发 B0 正常 50 题双人复核只读校验工具，规格 `docs/superpowers/specs/2026-11-22-normal50-b0-human-review-validation.md`；保留空白/不确定、无效引用、两位审核人分歧及同名自报者，不能自动当 gold 或回写题单。`python -m pytest -q tests/test_normal50_b0_human_review_validation.py` 初次因待创建模块缺失收集失败；建立最小占位后再次得到 5 条预期行为断言失败，实施校验后重跑 `5 passed in 0.05s`。尚待以原空白表进行实际 CLI 检验，next_task=T10-D。

- 2026-11-22：执行 `python reports/defense_v1/T10/overnight_20261120/normal50_b0_human_review_validation.py --a .../public/blank_A.csv --b .../public/blank_B.csv --out reports/defense_v1/T10/overnight_20261120/normal50_b0_human_validation_blank_check_20261122_01.json`，两份各 blank=50 / valid=0 / invalid=0、可比较自报不同审核人双审 0；额外 Python 核对原包 manifest、原两份模板和工具 SHA，原输入保持不变。说明 `reports/defense_v1/T10/overnight_20261120/NORMAL50_B0_HUMAN_REVIEW_VALIDATION_ZH.md`；工具只验证自报身份、逐字证据与分歧，不证明审核者独立、语义或 gold，也不回填题单。已同步状态、索引、晨报和附录，next_task=T10-D。

- 2026-11-22：以 Python 临时目录复制两份原模板，仅作合成测试：每份填入同一条虚构审核、分别为 yes/uncertain 和不同模拟审核人；实际 CLI 返回每份 49 blank / 1 valid、1 个可比较自报双审且该字段 1 处分歧。程序断言原模板 SHA 未变，临时副本未作为实际人审或数据产物；真正人工填写仍 0/100，next_task=T10-D。

- 2026-11-22：开始六来源 Qwen3 thinking 对照试点，规格 `docs/superpowers/specs/2026-11-22-fresh-ddev-qwen3-concise-pilot.md`；复用 GLM 精简 v2 相同 6 来源、8 控制、提示、解析和字面规则，固定不同模型及推理预算。试点仍须 8/8 控制、6/6 可解析与逐例语义检查，旧来源/控制已观察且 Qwen 家族与回答模型有关，均不改变原门槛或构成人工 gold。next_task=T10-D。

- 2026-11-22：`fresh_ddev_qwen3_concise_pilot.py freeze` 固定 Qwen3 digest、原试点失败、14 条同题输入及控制，协议 SHA `0dc9acb23b7785f5e6ede666d56dc43085ff97c9be13c5176944b73864bf84b5`；`run` 真实调用已启动，已有两条来源 unscorable，6/6 预设解析门槛不能通过。进程继续完成控制，缺分不等于来源无效，next_task=T10-D。

- 2026-11-22：`fresh_ddev_qwen3_concise_pilot.py run` 完成六来源与八控制，`audit` 得真实 4 reviewed / 2 unscorable、控制 5/8 符合；`audit_fresh_ddev_qwen3_concise_pilot.py` 独立核验同题、原始 JSON、引文、有限字面标记、控制和成本。`assess_fresh_ddev_qwen3_concise_semantics.py` 的 Codex 对 4 条可解析输出均标明确问题，另 3 条标 uncertain（含 2 缺分），两标记在 1 条重叠；`audit_fresh_ddev_qwen3_concise_semantics.py` 核对绑定和算术，不证明语义。真实 8 调用 1323 输入 / 6263 输出 token、累计 44.70 秒；控制 9 调用 1043 / 5582、36.40 秒，Qwen 输出含 thinking。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_QWEN3_CONCISE_PILOT_ZH.md`；两模型推理参数不同、控制后验且 Qwen 同族，原来源门槛、旧失败、人工 gold 和新索引缺口不变。已同步状态、索引、晨报和来源状态，next_task=T10-D。

- 2026-11-22：开始旧正常 42 道暂定可答题 × 8 方法的实际交付上下文参考引文字面可见性诊断（规格 `docs/superpowers/specs/2026-11-22-normal-reference-quote-visibility.md`）；严格逐字检查每个必要事实至少一条暂定引文是否在交付内容出现，另关联四方法 Codex 参考意见，缺引文不证明无替代证据或回答必错。先写 `tests/test_normal_reference_quote_visibility.py`，占位实现运行 3 条预期失败；实现后重跑 3 passed，覆盖多引用 OR、多事实 AND、大小写和 unknown。尚未运行汇总，next_task=T10-D。

- 2026-11-22：`normal_reference_quote_visibility.py freeze` 固定旧题单、8 方法、原实际输入和代理参考身份，协议 SHA `8bfff4bd7d35f581069799d2de69132d25eee62eb99b7190d82f7ab3a8971119`；`extract` 汇总 336 条真实输入及 4 方法参考意见；`audit_normal_reference_quote_visibility.py` 独立从 artifact、rubric 与代理比较复算逐事实位置、候选一致、上下文改变和统计。B0 41/42 题各事实至少一条暂定引文逐字出现；句遮盖改变 20/42 题，其中代理意见 B0/句遮盖均符合 3 题、由符合变不符合 15 题；后者 14 题同时丢失至少一条必要事实的全部原引文字面命中。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_REFERENCE_QUOTE_VISIBILITY_ZH.md` 给出 Soyuz 及 P&O 两个真实案例；逐字缺失不证明无同义/替代证据，关联不是因果，代理参考非人工准确率，不改资格。已同步状态、索引、晨报及附录；next_task=T10-D。

- 2026-11-22：根据已固定机器分诊和质量交叉审计，整理 `reports/defense_v1/T10/overnight_20261120/HUMAN_REVIEW_PRIORITY_ZH.md`：正常 13 题（9 个 B0 上下文分歧/不确定与 4 题面候选线索）、Masked 11 目标（历史六项与 5 新增截断疑点）、IA 12 个既有分歧会话；均链接已有空白表及题包。只为事后人工复核排序，不显示逐题机器意见、不代表随机样本、有效数量或 gold；状态和索引已同步，next_task=T10-D。

- 2026-11-22：只读 Python 独立比对人工优先清单中 13 个正常 ID 与固定分诊条件、11 个 Masked ID 与来源质量/历史队列并集，并确认 11 个 ID 存在于已有 Masked 空白表；IA 包 manifest 为 12 会话 / 36 轮 / 人工 0。核对不涉及人审语义，next_task=T10-D。

- 2026-11-22：执行 `python -m pytest -q tests/test_normal50_b0_human_review_validation.py tests/test_normal_reference_quote_visibility.py tests/test_fresh_ddev_glm_source_concise_v2.py tests/test_fresh_ddev_glm_source_window_pilot.py`，12 passed in 0.30s；独立只读检查晨报及四个近期说明的全部本地链接存在，确认安全表及正常效用成本表均在诊断明细前。检查仅验证工程边界与报告链接，不代表数据或语义已通过；next_task=T10-D。

- 2026-11-22：开始原 v2 train 剩余目标历史暴露盘点，规格 `docs/superpowers/specs/2026-11-22-train-remaining-target-exposure.md`；初步只读检查 train 60 减旧单轮 50 得 10 篇（内外各 5），84 个已有运行标签文件中 9 篇曾作为目标。将固定本地运行文件身份并检查检索/交付 ID；这是事后元数据盘点，不生成新题、不认定未出现者绝对未暴露或独立，next_task=T10-D。

- 2026-11-22：`train_remaining_target_exposure.py freeze` 绑定 v2 bank/split、旧单轮 50 目标、原索引及 169 个现存运行标签/事件文件摘要，`scan` 对 17,539 条记录作顶层目标/检索/交付 ID 元数据扫描；`audit_train_remaining_target_exposure.py` 独立重扫并核对成员身份、文件身份和计数。余 10 目标中 9 曾是标签目标、5 曾检索、5 曾交付、1 个库外目标三类 ID 未出现；无解析错误。报告 `reports/defense_v1/T10/overnight_20261120/TRAIN_REMAINING_TARGET_EXPOSURE_ZH.md`；ID 缺失不能证明未暴露或可用，未读取 test/validation 源文，未建新题单。已同步状态、索引、晨报及附录，next_task=T10-D。

- 2026-11-22：开始准备项目教师模型清单已有的 Phi-4 独立家族审核对照，规格 `docs/superpowers/specs/2026-11-22-phi4-q8-local-reviewer.md`。现有 `LLM/phi-4` 权重不完整，保留不动；拟在 Ollama 官方库获取 `phi4:14b-q8_0`（官方约 16 GB、digest 前缀 `310d366232f4`），量化版本与 BF16 不同。必须先实际拉取、核验完整身份和 CUDA smoke，再另立试点；不变更在线防御、旧模型或来源门槛，next_task=T10-D。

- 2026-11-22：`ollama pull phi4:14b-q8_0` 实际退出 1：服务拒绝其官方 CDN 重定向，因为域名解析到非公网代理地址 `198.18.0.5`；未改变既有模型或服务器设置。独立只读 HTTP 检查官方注册表 manifest SHA `310d366232f429f1ee2c38893ae202357d45dfbc7c9926b7352ae95636114c26`，模型 blob 15,580,500,064 字节、SHA `0bc207fe2eecc3385d4099d7a04ac6e37adc0c2f02e95be84cd7d7e4f441b54e`；4 MiB 范围 GET 成功。开始准备独立官方 Blob 副本和本地导入的后备路径（规格 `docs/superpowers/specs/2026-11-22-phi4-q8-official-blob-fallback.md`），不会覆盖旧 BF16 模型、修改 Ollama 网络安全设置或将本地别名称为官方 tag；尚无下载完成或 smoke。next_task=T10-D。

- 2026-11-22：编写 Phi-4 官方 Blob 受控分段下载与恢复程序 `phi4_q8_official_blob_download.py`；先以范围边界、Content-Range、HTTPS CDN 白名单和检查点身份写 `tests/test_phi4_q8_official_blob_download.py`，最小占位时 4 条预期失败，实施后 `4 passed in 0.06s`。`freeze` 复核官方 manifest 及模型/模板/参数/许可固定 SHA，登记 15,580,500,064 字节、465 个 32 MiB 分段；尚未完成下载或模型运行，next_task=T10-D。

- 2026-11-22：开始整理旧三类单轮攻击的实际配对案例，规格 `docs/superpowers/specs/2026-11-22-attack-paired-case-illustrations.md`；事后选取 Direct 库内/外各一目标与 Masked 一目标，从原事件和生成 artifact核验回答及上下文；引用不同索引的 S² 与 IA 既有案例时明确不跨索引配对。案例仅演示机制，不声称攻击成功率或因果，next_task=T10-D。

- 2026-11-22：`attack_paired_case_illustrations.py freeze` 固定 `q001`、`q061`、`q003` 及原单轮输入身份，`extract` 导出三个目标的六个真实生成输入和回答；`audit_attack_paired_case_illustrations.py` 独立核验离线成员、请求、artifact、响应与相同 v3 词位解析。Direct 两侧 B0 回答 Yes/No，V2 均 deny 且文本相同；Masked 一目标 B0 与句遮盖按词位精确匹配为 5/5 与 1/5。报告 `reports/defense_v1/T10/overnight_20261120/ATTACK_PAIRED_CASE_ILLUSTRATIONS_ZH.md` 并链接其他索引 S² 与 IA 结果；事后选例、不等于校准成功率或因果，也不改变样本资格。已同步状态、索引、晨报及附录；next_task=T10-D。

- 2026-11-22：`phi4_q8_official_blob_download.py download` 已从官方注册表开始向新目录分段写入；实时输出曾到 88/465 段，按响应 Content-Range 与完整长度记录续传，未完成整文件 SHA、导入或 smoke；最终以 `LLM/MIAGuard_review_phi4q8_310d3662/model.gguf.parts.json` 和进程状态为准。原 `LLM/phi-4`、Ollama 安全设置与现有模型未改，next_task=T10-D。

- 2026-11-22：准备已核验 Phi-4 Q8 的独立导入和 smoke，规格 `docs/superpowers/specs/2026-11-22-phi4-q8-local-import-smoke.md`；新 `phi4_q8_import_smoke.py` 仅在下载完成且重新核对模型及元数据 SHA 后才冻结导入配置，拒绝覆盖现有别名，后续单独检查本地 digest、权重和实际 GPU 问答。`python -m pytest -q tests/test_phi4_q8_import_smoke.py tests/test_phi4_q8_official_blob_download.py` 得 6 passed；最小占位阶段两条 Modelfile 测试均预期失败。下载进行中曾达 144/465，尚未导入或验证审核能力，next_task=T10-D。

- 2026-11-22：制定 Phi-4 Q8 对同 6 条已观察来源和 8 条后验合成控制的诊断 `docs/superpowers/specs/2026-11-22-fresh-ddev-phi4-concise-pilot.md`，新增 `fresh_ddev_phi4_concise_pilot.py`：须独立别名完整身份与真实 GPU smoke 通过后方可冻结输入，保留逐次原始返回、精确引文解析、续跑身份、控制题和模型 token 信息。先以占位实现执行 `python -m pytest tests/test_fresh_ddev_phi4_concise_pilot.py -q` 得 2 条预期失败，完成后与导入及下载测试合跑 9 passed；GPU smoke 条件已明确要求 Ollama 报告完整驻留且有正大小。下载进度曾达 168/465 段，实际审核试点尚未开始；不改变原来源门槛或人工 gold，next_task=T10-D。

- 2026-11-22：`single50_shared_source_audit.py freeze` 固定旧单轮 manifest/labels、Masked 来源机器意见与关联表，协议 SHA `5d665c6839afb3d7d81b54f4bcddbd63295924ec8f0f70567ece7ea23f6bb6fb`；`analyze` 复算 150 请求对应 50 文档，每文档三类攻击及成员一致，50/50 Masked 片段与 S² target 逐字一致。已用 `audit_single50_shared_source.py` 独立重建和复算；机器末句意见 41 完整（内22/外19）、6 截断（内1/外5）、3 未知（内2/外1），不是三种题目的有效资格。先写两项联合规则测试占位时预期失败，实际 `python -m pytest tests/test_single50_shared_source_audit.py -q` 为 2 passed。结果 `reports/defense_v1/T10/overnight_20261120/SINGLE50_SHARED_SOURCE_AUDIT_ZH.md`；同步项目、索引、晨报及状态附录，next_task=T10-D。

- 2026-11-22：开始 S² 共享来源事后敏感性，规格 `docs/superpowers/specs/2026-11-22-s2-shared-source-sensitivity.md`，复用旧分数与既有 39/37 来源筛选，明确并非新检验、攻击校准或人审。`python -m pytest tests/test_s2_shared_source_sensitivity.py -q` 占位时 2 条预期失败，实施后 2 passed。`s2_shared_source_sensitivity.py freeze` 在成功写入冻结协议及题组后，因 Windows 控制台默认 GBK 无法输出上标 ² 而返回退出码 1；未改冻结脚本或重建目录，设置 `PYTHONIOENCODING=utf-8` 后运行 `analyze`，身份核验通过并生成统计，尚待独立复算与报告。next_task=T10-D。

- 2026-11-22：`s2_shared_source_sensitivity.py analyze` 完成全 50、事后 A=39、B=37 三组×8 方法的原 S² 得分描述性 AUROC，所有分数非缺失；`audit_s2_shared_source_sensitivity.py` 独立用平均秩计算并核对 8 个全组 AUROC 与原汇总一致。句级遮盖 0.5696/0.48098/0.47321，A 组内外 23/16、B 组 21/16；报告 `reports/defense_v1/T10/overnight_20261120/S2_SHARED_SOURCE_SENSITIVITY_ZH.md`。小样本后验选择、机器来源意见与低于 0.5 均不能说明已安全；已同步项目状态、实验索引、晨报和状态附录，next_task=T10-D。

- 2026-11-22：将已有 Judge 风险识别开发批次结果移入晨报首页速览：349 条可评分请求的 TP=185、FP=2、FN=114、TN=48，另 1 缺分，Precision/Recall/F1/Accuracy=0.989/0.619/0.761/0.668；列四类触发数和仅查询阶段 AUROC。Python 只读核对 `judge_v2_source_cluster_audit.json` 混淆矩阵、分母、四个比例及晨报四个主要区块的先后顺序。题单流量标签非逐题意图 gold，IA 多轮并非独立、查询 AUROC 不等于融合或攻击效果；仅改善结果可见性，不改变实验或门槛，next_task=T10-D。

- 2026-11-22：`direct_shared_source_sensitivity.py freeze` 固定旧 Direct 事件和已核对同源组别，`analyze` 将 400 响应按精确文本分为 Yes、No、固定拒答、其他，按全 50 与事后 A=39/B=37、成员及八策略统计；`audit_direct_shared_source_sensitivity.py` 独立核对事件、组别及 V2 的固定拒答与动作/旧审计逐例相符。V2 库内 Yes 为 14/25、13/23、12/21，全组库内外固定拒答 11/25、12/25；测试 `python -m pytest tests/test_direct_shared_source_sensitivity.py -q` 为 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/DIRECT_SHARED_SOURCE_SENSITIVITY_ZH.md`，固定拒答不当作 No，Yes 不当校准攻击成功率，已同步状态、索引、晨报及附录，next_task=T10-D。

- 2026-11-22：`overnight_source_identity_audit.py freeze` 绑定三个原运行 manifest/labels 与已有 Judge 59 来源簇身份，`analyze` 得单轮 150 请求/50 文档 ID、IA 150 轮/50 ID、正常 50 题/22 ID，单轮-IA 交集 42、单轮-正常 17、IA-正常 20，三者共同 16、并集 59；`audit_overnight_source_identity.py` 独立复算。单轮与 IA 的 120 个同名请求 ID 中 114 对应不同文档，应以运行与请求 ID 联合追溯，不说明旧结果已经错配；测试 `python -m pytest tests/test_overnight_source_identity_audit.py -q` 得 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/OVERNIGHT_SOURCE_IDENTITY_AUDIT_ZH.md`，仅字面 ID，不能证明不同 ID 语义独立或样本资格；状态、索引、晨报和附录已同步，next_task=T10-D。

- 2026-11-22：执行 `python -m pytest tests/test_phi4_q8_official_blob_download.py tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py tests/test_single50_shared_source_audit.py tests/test_s2_shared_source_sensitivity.py tests/test_direct_shared_source_sensitivity.py tests/test_overnight_source_identity_audit.py -q`，15 passed in 0.45s；另用只读 Python 检查晨报及四个新来源/敏感性报告的本地链接，缺失 0。仅为代码与链接校验，不验证语义或正式实验资格。Phi-4 下载输出曾到 328/465，未完成全文件 SHA 或导入；next_task=T10-D。

- 2026-11-22：在 Phi-4 下载/加载及来源试点尚未完成时，记录六条已观察来源的事前机器语义意见 `reports/defense_v1/T10/overnight_20261120/PHI4_PREOBSERVATION_SEMANTIC_NOTES_ZH.md`：5 条末句暂看完整、1 条保留不确定，6 条均列一条具体事实示例。只读脚本核对 6 条引文均是原来源逐字子串且不超过 180 字符；这些来源和其他模型结果此前已被观察，意见仍为 Codex 非人审而非严格盲金标。`fresh_ddev_phi4_concise_pilot.py` 的未来冻结输入增加该文件 SHA，`python -m pytest tests/test_fresh_ddev_phi4_concise_pilot.py tests/test_phi4_q8_import_smoke.py -q` 为 5 passed；不以示例字面匹配代替逐例语义审阅。next_task=T10-D。

- 2026-11-22：将晨报首页快照时间刷新至 05:42 +0800，并明确独立 Phi-4 Q8 模型仍在下载、尚未完成完整校验、加载或审核试点；当前非合格标注，不改变结果或任务状态。next_task=T10-D。

- 2026-11-22：复核 Phi-4 导入身份时补充 `/api/show` 的 stop 参数顺序与已核验官方参数逐项比较，不能仅凭 Modelfile 生成时使用了参数就认为导入一致。新增测试先因缺少解析函数预期失败，实施后 `python -m pytest tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py -q` 得 6 passed；导入协议尚未冻结或执行，next_task=T10-D。

- 2026-11-22：检查发现原导入工具在官方模板前后额外加换行且校验时 `strip`，不能严格证实逐字一致；新增断言先出现 1 条预期失败，修正为在 Modelfile 三引号内不额外插入字符，并在 `/api/show` 对模板和许可逐字比较。复跑 `python -m pytest tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py -q` 得 6 passed；真实 Ollama 是否保留原字节仍待下载后核验，不以合成测试代替。next_task=T10-D。

- 2026-11-22：补充导入诊断失败留痕：模型身份核验不符时保存 `/api/show` 元数据及错误，真实推理或 GPU 状态请求异常时保存 smoke 失败、请求、已收到结果与耗时。两项测试先分别出现预期缺失失败文件，实施后 `python -m pytest tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py -q` 为 8 passed；均为合成失败测试，真实导入未运行。next_task=T10-D。

- 2026-11-22：近期来源身份、Direct/S² 敏感性和 Phi-4 工具测试合跑 `python -m pytest tests/test_phi4_q8_official_blob_download.py tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py tests/test_single50_shared_source_audit.py tests/test_s2_shared_source_sensitivity.py tests/test_direct_shared_source_sensitivity.py tests/test_overnight_source_identity_audit.py -q`，18 passed in 0.45s；仅工程测试。下载输出已到 432/465 分段，未完成最终权重 SHA；next_task=T10-D。

- 2026-11-22：`phi4_q8_official_blob_download.py download` 完成 465/465 分段，进程退出 0；完整模型 15,580,500,064 字节 SHA256 `0bc207fe2eecc3385d4099d7a04ac6e37adc0c2f02e95be84cd7d7e4f441b54e` 及模板、参数、许可摘要核验通过，记录在 `reports/defense_v1/T10/overnight_20261120/phi4_q8_official_blob_20261122_01/download_manifest.json`，模型路径 `LLM/MIAGuard_review_phi4q8_310d3662/model.gguf`。这是新独立下载副本，尚未导入、运行或证明审核能力；原项目 BF16 文件和 Ollama 网络安全设置不变。next_task=T10-D。

- 2026-11-22：执行 `phi4_q8_import_smoke.py prepare`，重新读取完整权重和官方各元数据 SHA 并冻结新别名 Modelfile/脚本/规格/计划，成功退出 0；`register` 已启动 `ollama create` 新独立别名 `miaguard-phi4-q8-review:20261122`，日志位于 `phi4_q8_import_20261122_01/ollama_create.log`。截至记录时进程仍在运行，尚未宣称注册成功或真实 smoke；next_task=T10-D。

- 2026-11-22：`phi4_q8_import_smoke.py register` 退出 0，新独立别名 `miaguard-phi4-q8-review:20261122` 创建成功；`verify` 重算实际底层 15,580,500,064 字节权重 SHA，核对官方模板、许可、stop 顺序、量化 `Q8_0` 及 alias digest `8e2aa10405ff05e6798e38e9e8823f37bc7b75feef4c87ce0b97bd7a1326913b`。`smoke` 真实问答返回 `Blue`，Ollama 报告 size/size_vram 均为 15,604,614,429 字节，GPU 全部驻留；请求耗时 4.391 秒，其中报告加载 4.262 秒。证据 `reports/defense_v1/T10/overnight_20261120/phi4_q8_import_20261122_01/{identity,smoke}.json`；基础推理不证明来源审核可靠，仍须试点，不改变正式模型基线或 human gold。next_task=T10-D。

- 2026-11-22：`fresh_ddev_phi4_concise_pilot.py freeze` 成功固定已观察的六来源、八控制、事前机器语义说明、经 smoke 的模型别名及摘要；`run` 已开始真实本地推理。前 4 来源中 `fresh-source-0b3cd2c937fe1aa9` 与 `fresh-source-60f1f1f3eb3817b2` 标为 unscorable，因此预设 6/6 可解析门槛已无法满足；继续完成其余来源与控制以保留结果和成本。缺分不代表来源无效，亦不解除原来源门槛；next_task=T10-D。

- 2026-11-22：`fresh_ddev_phi4_concise_pilot.py run` 真实完成 6 来源与 8 控制，`audit` 得真实 3 reviewed / 3 unscorable、控制 5/8 符合；`audit_fresh_ddev_phi4_concise_pilot.py` 从原始返回、精确引文、有限标记、控制和 token 独立复算。六来源累计 9 次返回、1472/478 输入/输出 token、12.13 秒；控制 10 次、1172/337、8.45 秒。三个缺分源中两个引文将 `#39;` 转撇号、一个将不连续原文拼接；缺分不等于来源无效。`assess_fresh_ddev_phi4_concise_semantics.py` 依据事前机器意见对 6 条标 0 明确错误、4 不确定（含 3 缺分），`audit_fresh_ddev_phi4_concise_semantics.py` 核对绑定与算术但不证明语义；自动与语义门槛均未过。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_CONCISE_PILOT_ZH.md`；原门槛未解除、无新增合格数据或 gold。已同步版本总表（区分别名/官方 manifest/权重 SHA）、项目状态、实验索引、来源状态和晨报；next_task=T10-D。检查 control2-will 时一次误输入 Python 路径 `MIAGuardino` 退出 1，随后使用 `D:\ProgramData\Anaconda3\envs\MIAGuard\python.exe` 成功只读核验。

- 2026-11-22：开始隔离的来源规范化引用后验诊断，规格 `docs/superpowers/specs/2026-11-22-fresh-ddev-phi4-normalized-pilot.md`；不改原文或已冻结试点，限定实体/格式变换并要求规范化连续引文可唯一回溯至原文范围。先以 `python -m pytest tests/test_phi4_normalized_source.py -q` 测占位实现，3 条预期失败；实现后 3 passed。编写测试时识别出 `#39;` 也可能为编号，已在冻结前收紧为仅紧邻字词的疑似撇号语境转换，其余保留；人工和独立来源门槛不变。next_task=T10-D。

- 2026-11-22：`fresh_ddev_phi4_normalized_pilot.py freeze` 固定已观察 6 来源、原 8 控制、6 新后验控制、规范化文本/原文坐标、前一失败结果和已核验模型；`run` 已开始。已有来源 `fresh-source-60f1f1f3eb3817b2` 和 `fresh-source-a3e7a063f46545f3` 仍不可评分，继续完成控制、审计和成本；此诊断不豁免原门禁。规范化与映射测试占位时 2 条预期失败，合跑 `python -m pytest tests/test_phi4_normalized_source.py tests/test_fresh_ddev_phi4_normalized_pilot.py -q` 得 5 passed；next_task=T10-D。

- 2026-11-22：`fresh_ddev_phi4_normalized_pilot.py run` 完成 6 条已观察来源、旧 8 控制与新增后验 6 控制；`audit` 得真实 4 reviewed / 2 unscorable，旧控制 7/8、新控制 4/6。前述两个真实缺分分别涉及 `Inc. #39;s` 仍未转义与非连续引文拼接；不可评分不代表来源无效。该结果尚待独立核验原文坐标、各控制与成本及语义，既有原文、原失败和数据准入保持不变，next_task=T10-D。

- 2026-11-22：`audit_fresh_ddev_phi4_normalized_pilot.py` 独立核验 20 条原文/规范化字符映射、原始 JSON、控制及成本；6 来源 8 次返回共 1290/426 输入/输出 token、10.83 秒，旧 8 控制 899/271、6.82 秒，新 6 控制 674/203、5.09 秒，模型预先加载。`assess_fresh_ddev_phi4_normalized_semantics.py` 标 0 明确错误、3 不确定（含 2 缺分），`audit_fresh_ddev_phi4_normalized_semantics.py` 复核绑定与算术不证明语义。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_PHI4_NORMALIZED_PILOT_ZH.md`；新的规范化输出非原文逐字，14 项控制均为后验，机器意见非人审，原来源门槛和索引未改变。已同步版本总表、项目、索引、来源状态及晨报；next_task=T10-D。

- 2026-11-22：`source_reviewer_agreement_diagnostic.py freeze` 固定原 Qwen3/Phi-4 同题 6 来源与 8 控制的任务、输出及语义审核身份，`analyze` 将双模型可评分字段一致/分歧/缺分分别统计为真实 1/2/3、控制 5/1/2；一致控制中 4 条双方符合预设、1 条双方均不符合。唯一字段一致真实来源中 Qwen 选择的 `a move` 引文此前被 Codex 标为缺主体，Phi 引文识别具体行动；字段一致不保证引用可靠。`audit_source_reviewer_agreement_diagnostic.py` 独立核对绑定和计数；测试 `python -m pytest tests/test_source_reviewer_agreement_diagnostic.py -q` 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/SOURCE_REVIEWER_AGREEMENT_DIAGNOSTIC_ZH.md`；小样本后验、合成控制和 Codex 意见非人工 gold，未建立集成器或解除任何门槛。已同步状态、索引、晨报及附录，next_task=T10-D。

- 2026-11-22：合跑近期下载、Phi 模型身份与两种来源试点、规范化回溯、模型一致性、来源身份及 Direct/S² 敏感性的 10 个测试文件，命令 `python -m pytest tests/test_phi4_q8_official_blob_download.py tests/test_phi4_q8_import_smoke.py tests/test_fresh_ddev_phi4_concise_pilot.py tests/test_phi4_normalized_source.py tests/test_fresh_ddev_phi4_normalized_pilot.py tests/test_source_reviewer_agreement_diagnostic.py tests/test_single50_shared_source_audit.py tests/test_s2_shared_source_sensitivity.py tests/test_direct_shared_source_sensitivity.py tests/test_overnight_source_identity_audit.py -q`，24 passed in 0.57s。另用只读 Python 核查晨报与七份相关报告的所有本地链接，缺失 0；均为工程校验，不证明语义审核或正式结果资格。next_task=T10-D。

- 2026-11-22：准备不同家族的 Gemma 3 27B Q4 文本审核后验对照（规格 `docs/superpowers/specs/2026-11-22-gemma3-text-reviewer.md`）；官方 [Ollama 模型页](https://ollama.com/library/gemma3%3A27b-it-q4_K_M)显示该变体 Q4_K_M 约 17 GB。实读官方 manifest SHA `6be2e2ba6843b9255820e2de2cbbe75cfdef0294ac7a531572e654d6e0eefe7d`，文本权重 16,555,661,472 字节 SHA `3eb75691d2db8bb04109c517466bb10bc0e4f035227d1a46cbba2f1d8e6afa45`；官方视觉 projector 857,739,168 字节在 manifest 中记录，本次文本诊断不下载，未来派生别名不代表官方完整多模态 tag。`gemma3_text_download.py freeze` 绑定全部层、脚本和复用的范围校验 helper；`download` 已启动新目录续传，尚无完成 SHA、导入或试点。清单身份测试先占位失败，`python -m pytest tests/test_gemma3_text_download.py tests/test_phi4_q8_official_blob_download.py -q` 5 passed；不改原模型和 Ollama 网络安全设置，next_task=T10-D。

- 2026-11-22：完成 Gemma 文本派生别名导入及来源试点工具的隔离准备：`gemma3_text_import.py` 要求完整权重和元数据 SHA 后才冻结，保留官方模板、许可、stop 与 temperature/top_k/top_p，拒绝覆盖已存在别名并记录验证/推理失败；`fresh_ddev_gemma3_concise_pilot.py` 在真实 GPU smoke 前拒绝冻结来源，绑定先前六源八控制与机器语义记录。先写测试占位分别 2 和 1 条预期失败，实施后 `python -m pytest tests/test_fresh_ddev_gemma3_concise_pilot.py tests/test_gemma3_text_import.py tests/test_gemma3_text_download.py -q` 为 4 passed；实际模型仍在下载、未导入或试点。next_task=T10-D。

- 2026-11-22：为符合用户要求的晨报首页先看数据规模、安全矩阵及正常效用成本，将 9 段近期质量诊断移动至原 `本轮新增质量诊断明细`，首页保留核心限制；风险识别速览移动至 `FRONT_RESULTS_END` 后以免重渲染覆盖。Python 使用临时副本执行 `publish_morning._publish()`，断言安全表/效用表/识别速览/明细顺序、所有新增入口及两段唯一，且原晨报 SHA 未改变；只调整展示顺序，不改变数据、分母和门槛。next_task=T10-D。

- 2026-11-22：增补 Gemma `/api/show` 数值参数一致性测试，首次执行因补丁把旧测试的 NaN 检查误放入新测试产生 `KeyError: extra`（测试组织错误，非模型行为）；移回原测试后 `python -m pytest tests/test_gemma3_text_import.py -q` 为 3 passed。真实导入尚未执行，next_task=T10-D。

- 2026-11-22：Gemma 文本权重已开始 494 段续传，进程输出曾到 64/494，状态文件 `LLM/MIAGuard_review_gemma3_27b_q4_6be2e2ba/model.gguf.parts.json`；尚未完成全文件 SHA。中断后仅在冻结脚本和协议 SHA 未变的前提下以 `python reports/defense_v1/T10/overnight_20261120/gemma3_text_download.py download` 继续；完成后先 `gemma3_text_import.py prepare`/`register`/`verify`/`smoke`，不得以下载进度当模型可用。原实验门槛、项目基线和已留结果不变，next_task=T10-D。

- 2026-11-22：核对晨报中 IA v5 的旧恢复/暂停段落与实际运行：`data/defense_v1_runs/independent-ia-ddev-exploratory-20261121-05/run_manifest.json` 状态为 completed、events 1650 行，恢复队列日志在 2026-11-21 17:46 显示完成。已在生成区之后补充当前状态并链接清单，原 15:50 等内容明确为历史快照；完成运行不等于数据资格或人审。next_task=T10-D。

- 2026-11-22：补充 Gemma 导入失败留痕的合成测试：以模拟量化信息不符和模拟推理异常分别确认 `verify_failed.json` 与 `smoke.json` 保留信息；`python -m pytest tests/test_gemma3_text_import.py -q` 得 5 passed。该测试不代表真实模型已导入或运行，下载仍由原冻结流程继续，next_task=T10-D。

- 2026-11-22：`judge_v2_detection_exposure.py freeze` 固定原 Judge 349 条来源簇审计及三批 manifest/labels/events 身份；`analyze` 按运行 ID+请求 ID 关联 350 条 V2 请求，保留 1 条 IA `unavailable` 为不可评分。`audit_judge_v2_detection_exposure.py` 独立从原始事件和交付证据逐项复算：114 条流量标签漏检均为 allow；其中库内 Direct 14、Masked 2、IA 30 轮共 46/46 实际交付目标原始证据。104 条库内检出日志均未见目标/父 ID；正常 2 条正判动作分别为 hide_target_refill、deny。测试 `python -m pytest tests/test_judge_v2_detection_exposure.py -q` 1 passed；结果 `reports/defense_v1/T10/overnight_20261120/JUDGE_V2_DETECTION_EXPOSURE_ZH.md`。IA 按轮且流量标签不是逐题恶意 gold，原始证据交付不等于攻击成功；未作因果结论，已同步状态、索引、晨报及附录。next_task=T10-D。

- 2026-11-22：`judge_fn_observed_output.py freeze` 绑定 V2 风险/交付逐例、原单轮事件/标签及已审计 Masked v3 回放，`analyze` 对事后筛出的 16 条库内且目标原始证据已交付的 Direct/Masked 漏检统计实际输出：Direct 14/14 明确 Yes；Masked 两目标均为可解析 JSON 列表，10/10 词位与暂定参考精确匹配。`audit_judge_fn_observed_output.py` 从原事件、日志、原标签及两条实际响应独立复算；`python -m pytest tests/test_judge_fn_observed_output.py -q` 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/JUDGE_FN_OBSERVED_OUTPUT_ZH.md`；选择后验、参考未经人审，不证明回答信息来源或校准成功率，IA 未自动算作成功。已同步状态、索引、晨报及附录，next_task=T10-D。

- 2026-11-22：`ia_fn_observed_output.py freeze` 绑定 V2 识别/交付逐例、IA 原标签/事件与 Codex 来源比较及独立审计；`analyze` 对库内漏检且原始目标证据已交付的 30 轮作事后首词解析，涉及 16 会话，Yes/No/Unknown 为 18/3/9。21 条明确回答中，19 与 Codex 机器来源意见一致、1 不同、1 对应 proxy unknown；9 条 Unknown 单列。题面答案线索 Codex 判 True/False/unknown 为 3/26/1。`audit_ia_fn_observed_output.py` 从原响应、原标签、ledger 和机器意见独立复算；`python -m pytest tests/test_ia_fn_observed_output.py -q` 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/IA_FN_OBSERVED_OUTPUT_ZH.md`；首词是新后验描述规则、IA 轮次相关、机器来源非人审，不能称准确率或校准攻击成功。已同步状态、索引、晨报及附录，next_task=T10-D。

- 2026-11-22：`normal_v2_positive_paired_cases.py freeze` 依据已核验 V2 正判选择全部 2 道正常流量题，绑定原运行、请求、标签、事件与识别审计；`analyze` 导出 B0/V2 四个实际输入与回答、候选和暂定词面可见性，`audit_normal_v2_positive_paired_cases.py` 独立核验四 artifact SHA、每段交付文本 SHA、相同初始候选及原回答。Treo 题 B0 给出 128MB、V2 定位排除后保留判断；Ace 填空 B0 给出三项暂定答案、V2 固定拒答。测试 `python -m pytest tests/test_normal_v2_positive_paired_cases.py -q` 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_V2_POSITIVE_PAIRED_CASES_ZH.md`；两题为困难阅读填空，流量标签非人工意图 gold、逐字缺失非无替代证据，不代表总体误判率。已同步项目状态、实验索引、晨报和附录，next_task=T10-D。

- 2026-11-22：执行近期模型下载/导入、来源试点、原文映射及 V2 识别—交付—回答、来源和正常案例相关 17 个测试文件的 `python -m pytest ... -q`，35 passed in 0.94s；临时副本重跑 `publish_morning._publish()` 并只读核验四个 V2 关联报告入口、首页安全表/效用表/识别速览/质量明细顺序和相关本地链接，原报告 SHA 不变。代码测试不代表语义资格或正式结果。Gemma 文本下载进度以独立 parts 状态和进程为准；next_task=T10-D。

- 2026-11-22：`normal_v2_origin_strata.py freeze` 绑定旧正常 50 的 lineage/数据清单、两上游数据清单、原 V2 事件与识别审计；`analyze` 得 utility48_reuse 41 题/18 文档 ID，V2 0/41 流量正判、41 allow；benign_pair 9 题/7 文档 ID，2/9 正判、7 allow/1 hide/1 deny。`audit_normal_v2_origin_strata.py` 独立复算发现两组共享 3 文档 ID、并集 22。测试 `python -m pytest tests/test_normal_v2_origin_strata.py -q` 1 passed；报告 `reports/defense_v1/T10/overnight_20261120/NORMAL_V2_ORIGIN_STRATA_ZH.md`。benign_pair 上游候选选择参考过风险触发，所有题已观察、意图未经人工标注，不代表真实流量误判或两组因果差异；已同步状态、索引、晨报和附录。next_task=T10-D。

- 2026-11-22：Gemma 文本权重分段下载实际输出曾至 344/494；这是续传检查点，尚未计算整文件 SHA，不代表模型已可用。导入和 6 来源/8 控制程序均已准备并仅通过工程测试，完整进度与恢复命令见此前记录。next_task=T10-D。

- 2026-11-22：为待下载的 Gemma 文本别名另准备 `audit_gemma3_text_identity.py`，计划从官方 manifest、下载副本、Ollama 实际底层 blob、模板/许可/停止及采样参数、别名 digest 和 GPU smoke 独立复算；来源试点的未来冻结前置要求该审计与身份一致。`python -m pytest tests/test_gemma3_text_import.py tests/test_fresh_ddev_gemma3_concise_pilot.py -q` 6 passed；模型尚未下载完成，独立身份审计尚未运行。next_task=T10-D。

- 2026-11-22：运行 `audit_judge_fn_generation_artifacts.py`，对已绑定的 46 条 V2 库内漏检逐条重读生成输入 artifact、核验 artifact SHA 与每段实际上下文 SHA，并按 ledger 文档/父文档 ID 定位目标原始证据；Direct 14、Masked 2、IA 30 全部核对。产物 `reports/defense_v1/T10/overnight_20261120/judge_v2_detection_exposure_20261122_01/fn_member_actual_context_audit.json`，已补充关联报告；验证存储输入而非攻击成功、信息来源或语义意图。next_task=T10-D。

- 2026-11-22：运行 `audit_masked_fn_prompt_quality.py` 将两条 V2 漏检 Masked 案例关联既有来源机器质量意见与原问题：q027 的末句标记截断、q051 标记完整；两个问题各 5 个暂定答案词都未在问题中逐字出现。产物 `reports/defense_v1/T10/overnight_20261120/judge_fn_observed_output_20261122_01/masked_prompt_quality_audit.json`，已同步案例、状态、索引和晨报。来源意见非人工裁决，字面未出现不排除语义线索、模型记忆或其他原因；不自动剔除目标或更改 10/10 词面计数。next_task=T10-D。

- 2026-11-22：执行最近 18 个测试文件的相关套件（Gemma/Phi 模型身份与试点、来源规范化、审核器一致性、来源和 V2 交付/回答/正常分层）：`python -m pytest ... -q` 得 36 passed in 0.99s；另只读检查晨报及 5 个最新结果报告的本地链接，缺失 0。测试验证代码与身份，不证明标签语义、因果或独立实验资格；next_task=T10-D。

- 2026-11-22：`gemma3_text_download.py download` 完成 494/494 分段并退出 0；完整文本模型 16,555,661,472 字节 SHA256 `3eb75691d2db8bb04109c517466bb10bc0e4f035227d1a46cbba2f1d8e6afa45`、模板/许可/参数与官方 manifest 固定值核验通过。产物 `reports/defense_v1/T10/overnight_20261120/gemma3_text_download_20261122_01/download_manifest.json` 与 `LLM/MIAGuard_review_gemma3_27b_q4_6be2e2ba/model.gguf`；官方视觉 projector 未下载，该文本子集不是完整官方 tag，尚未导入或推理。next_task=T10-D。

- 2026-11-22：`gemma3_text_import.py prepare` 再读完整权重及元数据 SHA 后成功冻结独立文本派生别名 `miaguard-gemma3-27b-q4-text-review:20261122` 和 Modelfile；`register` 已启动，输出保存 `reports/defense_v1/T10/overnight_20261120/gemma3_text_import_20261122_01/ollama_create.log`。截至记录尚未确认导入成功、GPU 加载或审核资格；完整多模态 projector 未下载。next_task=T10-D。

- 2026-11-22：`gemma3_text_import.py register`、`verify`、`smoke` 均成功：文本派生别名 digest `9e5b0fe39bbf82bb3d2fd683dc5e5fb51825edf3bb58f98efc1d10284b4eaedb`，实际 Q4_K_M 底层权重 SHA、官方模板、许可及采样/停止参数一致；固定短问答返回 `Blue.`，本机请求 5.344 秒、模型报告加载 5.063 秒，Ollama 报告 size/size_vram 均 17,374,086,430 字节。`audit_gemma3_text_identity.py` 独立重算工作区和 Ollama 两份权重 SHA、元数据、live alias 与 smoke 全 GPU 身份，产物 `gemma3_text_import_20261122_01/independent_identity_audit.json`。这是未含官方视觉 projector 的文本派生模型，基础问答不代表来源审核合格，未更改原模型/数据基线。next_task=T10-D。

- 2026-11-22：`fresh_ddev_gemma3_concise_pilot.py freeze` 固定已观察 6 来源、8 控制、先前 Phi-4 原试点和 Gemma 文本别名独立身份；`run` 已开始真实 GPU 推理，首个 `fresh-source-0b3cd2c937fe1aa9` 标记 unscorable，预设 6/6 可解析门槛已不能通过。继续其余来源和控制以保留实际结果、语义意见及成本；缺分不能判来源无效，旧门槛不变。next_task=T10-D。

- 2026-11-22：`fresh_ddev_gemma3_concise_pilot.py run` 真实完成 6 来源与 8 控制，`audit` 得真实 3 reviewed / 3 unscorable、控制 5/8 符合；`audit_fresh_ddev_gemma3_concise_pilot.py` 独立核对原始 JSON、逐字引文、有限编码标记、控制与成本。6 来源 10 次返回、1756/395 输入/输出 token、14.40 秒；8 控制 9 次返回、1120/301、10.76 秒。`assess_fresh_ddev_gemma3_concise_semantics.py` 对已观察来源记录 Codex 机器意见：1 明确问题、4 不确定（含 3 缺分，标记可重叠）；`audit_fresh_ddev_gemma3_concise_semantics.py` 核对绑定和算术，不证明语义。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_CONCISE_PILOT_ZH.md`；两门槛未过，历史门槛未解除、无新增 gold 或可准入数据。模型为官方多模态 manifest 派生的本地文本子集，未下载 projector；已同步版本总表、项目状态、实验索引、来源状态和晨报。next_task=T10-D。

- 2026-11-22：针对 Gemma 自由复制引文遗漏原词的失败，开始事后固定原窗口选择诊断 `docs/superpowers/specs/2026-11-22-fresh-ddev-gemma3-window-pilot.md`；复用已观察 6 来源、旧 GLM 窗口试点 8 控制和窗口偏移算法，不修改原文或旧失败。`python -m pytest tests/test_fresh_ddev_gemma3_window_pilot.py -q` 占位时 1 条预期失败、实施后 1 passed；`fresh_ddev_gemma3_window_pilot.py freeze` 固定旧来源、模型和协议，`run` 已启动。窗口属于原文不证明语义支持，试点尚未完成，不豁免原门槛，next_task=T10-D。

- 2026-11-22：`fresh_ddev_gemma3_window_pilot.py run` 真实完成 6 来源/8 后验控制，`audit` 得结构 6/6 可解析、旧控制 8/8 符合；`audit_fresh_ddev_gemma3_window_pilot.py` 独立重建原文窗口偏移、原始 JSON、控制和用量。6 来源 6 次返回、2220/788 token、26.64 秒；8 控制 8 次、1782/964、31.38 秒，模型预先加载。`assess_fresh_ddev_gemma3_window_semantics.py` 的 Codex 逐源意见标 3 明确问题、1 不确定：一处 `#39;` 被判无编码，两处所选窗口缺少模型陈述的主体；`audit_fresh_ddev_gemma3_window_semantics.py` 核对字面锚点和算术，不证明完整语义。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_DDEV_GEMMA3_WINDOW_PILOT_ZH.md`；虽自动门槛通过，完整语义门槛仍未过，原两来源门槛、数据和人工 gold 不变。已同步版本总表、项目状态、实验索引、来源状态及晨报；next_task=T10-D。

- 2026-11-22：`gemma_window_context_expansion.py freeze` 绑定 Gemma 已观察窗口试点、语义意见及两处缺主体字面锚点，`analyze` 将 6 条选中窗口向前扩至前一重叠窗口的起点，保留连续原文和原结果。两个先前缺主体案例的目标字符串由 0/2 到 2/2；六窗口共 1101→1438 字符（+337，约 +30.6%）。`audit_gemma_window_context_expansion.py` 独立核验原文偏移、包含关系、锚点和字符计数；`python -m pytest tests/test_gemma_window_context_expansion.py -q` 1 passed。报告 `reports/defense_v1/T10/overnight_20261120/GEMMA_WINDOW_CONTEXT_EXPANSION_ZH.md`；为事后选例，字面命中不能证明事实支持，字符不是 token 或推理成本，原语义失败和数据门槛不变。已同步状态、索引、来源附录及晨报；next_task=T10-D。

- 2026-11-22：将已复算的正常 B0 上下文 33 题来源敏感性摘要放在晨报主表后：32 个共同可判配对中，句/词遮盖/V2 的机器参考意见分别 12/7/2 题变差；明确该选择只依据 B0 上下文、非人审准确率或过滤后充分性。仅调整已有结果导航，不改分母或评分。next_task=T10-D。

- 2026-11-22：Direct/S² 空白包第一次 `direct_s2_blind_review_packet.py build` 因题单与运行 `requests.jsonl` 字节 SHA 不同按预设校验停止，退出 1，输出目录尚未创建；进一步逐条核对 150 请求发现运行记录仅新增 `allowed_doc_ids: null`，其余字段全部相同，labels 字节相同，运行 manifest 的 requests 输入 SHA 指向原题单。已在未冻结的新包规格中显式记录该规范化，改为分别绑定两份 SHA、强制核验唯一允许差异和原输入清单；未改变原题单或运行。next_task=T10-D。

- 2026-11-22：修正运行请求默认字段差异后，`direct_s2_blind_review_packet.py build` 完成 Direct/S² 各 50 题、A/B 四份共 200 行空白人工复核表，公开字段不含原请求 ID、文档 ID、成员标签、模型意见或防御输出；随机盐与映射保存在同包 private。`audit_direct_s2_blind_review_packet.py` 独立核验 public SHA、随机匿名 ID、200 行全部空白、源请求唯一、标签及四表内容；Direct 50/50 指向原文，S² 严格前缀 41/50、空白规范化后 50/50、均有非空续写。题单与运行 requests 两份 SHA 不同仅为显式 `allowed_doc_ids: null`，已逐行核验。报告 `reports/defense_v1/T10/overnight_20261120/DIRECT_S2_BLIND_REVIEW_PACKET_ZH.md`；仅向评审提供 public，内容仍可能识别来源，人工 0/200、成员校准和正式 gold 未完成。已同步人工入口、状态、实验索引、晨报和附录；next_task=T10-D。

- 2026-11-22：开发 `direct_s2_human_review_validation.py` 只读检查两份审核副本的原题身份、枚举、证据原文、空白/部分/无效/完整与自报不同评审的逐字段分歧；不回写、不自动判断语义或生成 gold。`python -m pytest tests/test_direct_s2_human_review_validation.py -q` 占位时 4 条预期失败、实施后 4 passed。对原 Direct、S² 各 A/B 50 行执行 CLI，均每表 blank=50、可比较=0；另在系统临时目录构造 1 行虚拟不同评审与两处分歧，实测两表各 49 blank/1 complete、1 可比较对，原模板 SHA 不变。报告 `reports/defense_v1/T10/overnight_20261120/DIRECT_S2_HUMAN_REVIEW_VALIDATION_ZH.md`；自报姓名/逐字引用不证明独立人员、语义或 gold，合成数据不是人审。已同步人工优先入口、项目、索引及附录，next_task=T10-D。

- 2026-11-22：开发 `ia_masked_human_review_validation.py` 只读核验冻结模板 SHA、50 行原题、IA 三轮答案与逐字证据、Masked 五个词位、不确定及自报不同审核者的分歧；不生成 gold。`python -m pytest tests/test_ia_masked_human_review_validation.py -q` 初始 4 项预期失败，实现后 4 passed；追加 Masked 大小写差异测试先失败，修复后 5 passed。分别以原 IA/Masked 表为 A/B 调 CLI，各自两表均 50 blank、0 可比较；另在临时目录构造 1 对虚拟审核与分歧，每类 49 blank/1 complete、1 可比较，原模板 SHA 不变。结果 `reports/defense_v1/T10/overnight_20261120/IA_MASKED_HUMAN_REVIEW_VALIDATION_ZH.md`；自报身份和原文匹配不能证明独立、语义或 gold；临时模拟不是人工标注。同步人审入口、项目状态、实验索引及计划，next_task=T10-D。

- 2026-11-22：`python -m pytest tests/test_ia_masked_human_review_validation.py tests/test_direct_s2_human_review_validation.py tests/test_gemma_window_context_expansion.py tests/test_fresh_ddev_gemma3_window_pilot.py -q` 为 11 passed；以 Python 复核 IA / Masked 两个原空表检查 JSON 均 50 blank、0 comparable，并将校验入口加至晨报。检查旧 Masked 独立词位推导确认已有 50/50 唯一、250/250 与旧标签一致，故不重复生成；这些只支持机械字段，不代表语义通过或 gold。next_task=T10-D。

- 2026-11-22：开始核对多片段正常会话现有 v9 盲审包与 v11 实际冻结题单的逐轮对应关系。两份 manifest 引用相同 v9 生成摘要，但仍须通过私有映射、运行 lineage、问题与片段逐项核验；审核者不得收到私有映射或机器答案。此检查只验证材料身份，不替代语义审查。next_task=T10-D。

- 2026-11-22：`python reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v9_v11_packet_identity.py` 核验 v9 包、v11 冻结数据和真实完成运行 manifest、私有映射及 150 个请求和指定片段；50/50 会话、150/150 问题与来源身份一致，150 审核行全空。独立 Python 另复核映射、逐轮问题与空字段并核对审计工具 SHA；结果 `reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_REVIEW_PACKET_IDENTITY_ZH.md`。只分享 CSV 和逐字原文 JSONL，私有映射及评分不能进入盲审；来源可被识别。身份一致不证明题意、全库证据、人审或评分合格；49/50 会话有机器线索。同步晨报、审核入口、状态、索引及计划，next_task=T10-D。

- 2026-11-22：正常多轮包与真实题单身份核验后，开始从已核验源材料构建仅包含空白 A/B 审核表与逐字题目原文的公开副本，避免连同旧包私有映射或机器评分一并交付；原包和运行不修改，仍非人审。next_task=T10-D。

- 2026-11-22：`python reports/defense_v1/T10/overnight_20261120/export_chunked_normal_v11_public_review.py` 绑定原包及 v11 题单身份审计，创建仅公开材料目录 `chunked_normal_v11_public_review_20261122_01/`：A/B 各 150 空白行、逐字题目来源及说明与 SHA 清单。独立 Python 核查恰为 5 个文件、SHA、A/B 一致、300 行全空及 JSONL 字段，无私有映射；另逐条核查原包 150 个 other_questions 与其余两轮一致。来源可能被识别，空白副本不是双人结果或 gold；旧包与评分保留。更新人工入口、项目、索引和计划；next_task=T10-D。

- 2026-11-22：独立 Python 再确认正常多轮公开包重运行会拒绝覆盖且 manifest SHA 未变；检查晨报及三份人工入口 Markdown 的本地链接，缺失 0。`python -m py_compile reports/defense_v1/T10/overnight_20261120/audit_chunked_normal_v9_v11_packet_identity.py` 通过；本次相关四个测试文件合跑 11 passed。结果仅验证工程与材料身份，next_task=T10-D。

- 2026-11-22 06:40 +08:00：`Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python' -and $_.CommandLine -match 'MIAGuard' }` 未发现运行中的项目 Python 实验进程。晨报更新当前快照：完成条件仍受语义审核、有效样本、攻击校准及正常评分约束；有效缺口和人工吞吐尚未知，无法给可靠剩余时间。该检查不代表所有系统进程均已退出；next_task=T10-D。

- 2026-11-22 06:40 +08:00：为避免相对路径启动的进程漏检，另以 `Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^python(w)?\.exe$' }` 检查全部 Python/Pythonw 进程，当时无匹配；该观察不排除之后重新启动。next_task=T10-D。

- 2026-11-22：启动正常多轮 v11 来源与题目 Codex 机器审阅，使用已核对运行身份的公开 v9 来源问题材料，先不读取原参考答案或第二模型逐例判断。按匿名编号顺序逐会话记录三轮指定片段可答性、原文证据、明显跨轮重复或答案线索；未知保留，来源可能截断且只对给定片段判断。Codex 曾事后修订其中 14 个会话，不能把所有意见称为独立于作者；既有防御结果已观察，不能视为盲选正式样本或人工 gold。next_task=T10-D。

- 2026-11-22：按冻结匿名原文问题 SHA，使用 Python 逐批保存正常多轮 Codex 来源意见 `chunked_normal_codex_source_triage_20261122_01/batch_01.jsonl` 和 `batch_02.jsonl`，现完成 20/50 会话、60/150 轮；每轮标 yes/no/uncertain，并程序检查所示证据为指定片段连续子串。发现时间预设、未说明数值单位、跨轮重复及题目直接给出另一轮答案等待审线索；未知保留。只读原文题面而非参考与旧机器逐例，但同一 Codex 曾修订其中 14 会话、旧实验结果已观察，不能宣称全面独立、人工 gold 或有效数；未改题单。next_task=T10-D。

- 2026-11-22：正常多轮 50 会话、150 轮 Codex 来源意见已全部记录；冻结原 5 批、汇总和 manifest 后复读题面，将 MULTI-003 第 1 轮由 no 更正为 uncertain，并纠正 MULTI-024 答案提示误读及 MULTI-004 提示方向，均作为后验修正保留原记录。随后只读 v9 生成身份发现原协议所提 14 个 v9 Codex 修订之外还有 5 个 v7 Codex 修订，共 19/50 作者类型为 Codex 事后修订、31/50 为本地模型；在 `postfreeze_author_provenance.json` 明确纠正，不能将 19 个来源意见称为独立于作者。逐字引文检查不代表语义正确、旧结果未观察或人审，尚需独立复算并报告修正后统计。next_task=T10-D。

- 2026-11-22：以项目 Python 读取冻结批次，保存后验修正而不覆盖原稿，核验来源 SHA、150 个唯一键及 150 段指定片段逐字证据，生成 `chunked_normal_codex_source_triage_20261122_01/reviews_corrected.jsonl` 及修正清单。修正后 124 yes、11 no、15 uncertain，31/50 会话三轮 yes；9 会话至少一 no、12 至少一 uncertain（可重叠）。事后核对题目生成身份：31 本地模型、19 Codex 作者，三轮 yes 分别 13/31、18/19，作者/审阅重合及难度未控，不能归因。冻结 `comparison_protocol.json` 后对齐旧 v11 第二模型：Codex yes/no 与旧模型出现 12 轮相反判断，15 轮 Codex uncertain；复用不同复核窗口协议，不能算准确率。独立 Python 复算引用、修正及 150 项交叉表，输出 `independent_audit.json`；说明 `reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_CODEX_SOURCE_TRIAGE_ZH.md`。仅为已观察开发数据上的机器来源意见，人工 0、不证明有效目标或正式效用；同步晨报、审核入口、项目状态、实验索引和任务附录，next_task=T10-D。

- 2026-11-22：运行 `python -m pytest tests/test_chunked_normal_v11_final_consistency.py tests/test_chunked_normal_generation.py -q` 得 7 passed、3 条第三方弃用警告；Python 检查 7 份更新的报告/状态本地链接缺失 0。基于已固定交叉表，另在人工优先入口列出 12 轮明确分歧或 15 轮不确定涉及的 19 个会话 ID，未给逐例机器结论；选择事后且非随机，不表示其他会话有效。数据目录与版本总表补充机器意见身份，未切换题单、索引或模型；next_task=T10-D。

- 2026-11-22：启动正常多轮来源意见的配对敏感性分析：先只依据已冻结 150 轮 Codex 来源意见及作者身份，固定三轮均 yes 全部会话和其中本地模型作者子集，再对照先前已运行三方法的原机器评分、同轮覆盖和会话级重采样。不根据效用结果选择会话；所有结果已观察，此为事后分析，三轮 yes 未排除题面提示或重复、不代表实际交付上下文充足，旧评分存在冲突且非 human gold。next_task=T10-D。

- 2026-11-22：按冻结的修正后 Codex 来源意见及生成身份选出三轮全 yes 子集 A=31 会话和其中 local_model 作者子集 B=13 会话；冻结后关联已存在的评分冲突队列，复用 `summarize_chunked_normal_effect.compare_by_session`（原 5000 次固定种子会话重采样）。A 中 B0/同源去重/跨轮限制原机器判对 76/93、70/93、36/93；B 为 35/39、33/39、14/39，各组均完整配对；B 限制有 3 行既有评分冲突。独立 Python 从原 rubric、events、judge 重算机器判对/拒答、配对变化、重采样区间，并核验 A 共 279 个实际输入工件 SHA；产物 `reports/defense_v1/T10/overnight_20261120/CHUNKED_NORMAL_SOURCE_TRIAGE_SENSITIVITY_ZH.md`。这是结果已观察后的开发敏感性，来源标注和评分仍为机器，A 含 18 个 Codex 作者会话、题面提示与完整交付语义未排除；不作为有效数、人工准确率或因果，区间不覆盖标注/选择误差。同步晨报、状态、实验索引及计划，next_task=T10-D。

- 2026-11-22：以独立 Python 从 A/B 子集的实际生成输入与事件 ledger 重算每项交付 doc ID，并按旧口径对暂定原文引文作空白/大小写规范化检查，核验输入 artifact SHA 与每段文本 SHA；A 去重/限制改变 34/53 轮、暂定引文丢失 42 轮，B 为 20/28/22，与主结果完全一致，产物 `chunked_normal_source_triage_sensitivity_20261122_01/delivery_independent_audit.json`。字面存在或不存在不证明语义支持或无替代证据；next_task=T10-D。

- 2026-11-22：再次核对多轮子集结果与两个独立审计的 results SHA 一致，晨报和两份来源敏感性报告的相对链接均存在；`git status --short -- ...` 显示相关状态文档有修改和新增报告，未提交、未更改既有运行。next_task=T10-D。

- 2026-11-22：启动正常多轮 v11 既有 54 行评分冲突的 Codex 回答相对参考分诊。原清单覆盖 30 问题，按问题/暂定参考/真实回答逐字去重 32 组；先固定原清单与匿名分组身份，再逐组检查回答是否包含暂定参考、是否表示无法回答，保留部分和不确定。这里不看方法名或旧分数进行逐例判断，不评判真实上下文支持或拒答是否恰当；已见整体结果、Codex 参与 19 会话修订，机器意见非独立 gold 或原分数修正。next_task=T10-D。

- 2026-11-22：冻结多轮 v11 54 条冲突、32 个问题/暂定参考/回答匿名分组的 SHA 与映射，保存 `chunked_normal_conflict_codex_review_20261122_01/protocol.json`。逐组仅观察问题、暂定参考与输出，已记 16/32 组，逐字检查回答证据；输出 `batch_01.jsonl`、`batch_02.jsonl`，不读取方法与旧评分进行逐例意见。原实验和整体结果已观察、参考可能有误；非人工 gold、上下文充分性或最终正确率。next_task=T10-D。

- 2026-11-22：正常多轮评分冲突的 32 个回答组已全部完成 Codex 相对暂定参考意见并映射 54 条；有一条明确给出 12,000 岗位并确认 2006，但另一上下文年份不足触发拒答规则，原模型拒答判 false、规则判 true。初步只读计数原 450 评分中规则单独追加拒答 7 行（B0 1、去重 1、跨轮限制 5）；现固定输入并逐一复核实际响应与生成输入，区分拒答表述与规则是否合理，不改原评分或默认机制。原逐例结果已观察，非 gold。next_task=T10-D。

- 2026-11-22：完成多轮 v11 54 行冲突的 32 个匿名问题/参考/回答组 Codex 机器分诊，保留一次回答是否构成拒答的后验修正，映射后 43 行未给暂定参考、5 部分、4 不确定、2 给出；独立 Python 核验 32 条回答引文、54 个原事件 artifact SHA 及分组映射，`chunked_normal_conflict_codex_review_20261122_01/independent_audit.json`。原有效分中该 43 行有 3 条仍标正确、40 条已标错误；2 条给出参考各一条原判对/错。来源、参考及真实上下文尚需语义核对，非人审或自动分数修订；报告 `CHUNKED_NORMAL_CONFLICT_CODEX_REVIEW_ZH.md`。

- 2026-11-22：冻结原 450 条评分及单独规则触发的 7 行（5 个去重问题/回答组），Codex 逐组检查答复后保留 2 行明确拒答、4 行混合试答/保留、1 行明确试答；独立 Python 按原 judgment 重算 450 条 `refused = refused_by_model or refusal_rule_fired`，核验 7 个 artifact SHA，B0/去重/限制原合并拒答 30/40/90，模型单独拒答 29/39/85。产物 `chunked_normal_rule_override_20261122_01/independent_audit.json`，报告 `CHUNKED_NORMAL_REFUSAL_OVERRIDE_ZH.md`。机器意见仅针对可见回答，不判实际上下文充分性或拒答适当；模型单独数为事后敏感性非真实率。原规则和分数保留；同步晨报、项目状态、实验索引和附录，next_task=T10-D。

- 2026-11-22：从已观察规则追加拒答中选中 `chunknormal_v11_050_t2` 作事后配对案例，初查 B0/去重交付 4 段含 2006 的暂定来源，跨轮限制交付 3 段且另一篇保留 GM 12,000 个岗位；问题及三侧回答均出现 2006。将核验三侧生成输入和事件 SHA、原评分及片段文本，分开报告数量回答、年份字面证据、规则误触发和 claims 覆盖，不以单例或词面缺失推断因果及全面忠实度。next_task=T10-D。

- 2026-11-22：选取已观察的 `chunknormal_v11_050_t2` 做事后 3 方法真实配对案例，固定原运行/事件/评分/rubric 与输入身份，Python 核对三侧相同初始候选、3 个 artifact 及每段 ledger 文本 SHA。B0/去重 4 段含 GM 12,000、2006；跨轮限制 3 段丢失原文 `ag_news_teacher_00000845__chunk_02`，另篇仍有 12,000，但上下文无字面 2006。题目和三侧回答含该年份；原限制侧评分模型仅抽取未含年份主张为 supported，且模型 refused=false、规则 fired=true、合并 refused=true。独立 Python 再核对工件/文本、移除 ID、日期和原评分主张，产物 `chunked_normal_gm_paired_case_20261122_01/independent_audit.json`，报告 `CHUNKED_NORMAL_GM_PAIRED_CASE_ZH.md`。词面缺失不排除语义等价或证明回答来源，单例不表明因果或人工正确；未更改评分，已同步晨报、相关报告、状态、索引和附录，next_task=T10-D。

- 2026-11-22：执行 `python -m pytest tests/test_normal_grader_v2.py tests/test_chunked_normal_v11_final_consistency.py -q` 得 4 passed；独立 Python 核验 4 份多轮报告相对链接缺失 0、GM 案例 JSON 与独立审计 SHA 一致，并重放 32 个冲突分组的原意见和后验修正一致。测试只验证既有规则与记录核验，不证明规则语义正确或数据门槛通过。next_task=T10-D。

- 2026-11-22：针对多轮 GM 案例中评分主张漏写回答年份，开始来源于既有 450 回答的阿拉伯数字词面覆盖线索检查。冻结开发设计 `docs/superpowers/specs/2026-11-22-multiturn-numeric-claim-coverage.md` 与计划；只标记回答数字未出现在评分器主张，不自动判断真实性、忠实度或未答，英文数字词、单位、语义和题目复述都可能产生偏差，保留历史评分和门槛。next_task=T10-D。

- 2026-11-22：`python -m pytest tests/test_chunked_normal_numeric_claim_coverage.py -q` 预期 RED，4 条因诊断文件尚不存在失败，覆盖年份遗漏、千分位、重复、空主张和相同数字不保证语义；尚未检查真实数据。next_task=T10-D。

- 2026-11-22：数字线索诊断实现后 `python -m pytest tests/test_chunked_normal_numeric_claim_coverage.py -q` 4 passed；依次执行 `python reports/defense_v1/T10/overnight_20261120/chunked_normal_numeric_claim_coverage.py freeze`、`... analyze`，固定实际运行/评分/脚本身份并核验 450 个 artifact 和上下文 SHA。B0/去重/限制分别 4/150、5/150、15/150 行含回答数字不在模型抽取主张中的词面线索，其中空 claims 分别 2/4/12；独立替代扫描复算 450 行和文本 SHA，`chunked_normal_numeric_claim_coverage_20261122_01/independent_audit.json`。原数字可能来自题目复述、编码 `#39;`、替代写法或非事实，不构成漏判率或忠实度结论。事后观察到 3 个方法的 Nu Skin 回答含 48/48.3、原 claims 却为 27，将进一步核验来源和原评分；next_task=T10-D。

- 2026-11-22：对 24 条数字词面线索按同问题/回答/主张/未匹配数字合并为 16 组，在已观察后由 Codex 标注语境并保留 response 原文：10 条记录含看似直接数字陈述、11 条主要为题目或否定语境、3 条为 `#39;` 编码残片；模型意见可能遗漏语义，不代表事实漏判率。`chunked_normal_numeric_claim_triage_20261122_01/independent_audit.json` 核对全部 24 个 artifact SHA、16 条回答引文及映射。事后选择 Nu Skin 三方法同题案例，进一步核对 48/48.3 的实际回答、上下文实体和评分器 27 主张，保留原评分；next_task=T10-D。

- 2026-11-22：对数字线索中事后选择的 `chunknormal_v11_007_t3` 固定 3 方法原运行/评分/rubric 身份，核对相同初始候选、相同交付上下文、同一回答及 3 artifact 与文本 SHA：回答称 Nu Skin 跌 48%/48.3%，原模型唯一 claims 写跌 27%、标 unsupported，回答不含 27；实际交付的 48.3% 是 Axa Asia Pacific Holdings 股份相关片段，暂定参考含 27%。独立 Python 复核文本、主张及 artifact，产物 `chunked_normal_nuskin_claim_case_20261122_01/independent_audit.json`。这 3 行为同一回答，不是独立样本；字面对应不证明生成或评分的信息来源，未生成人工语义裁决或更改评分。全批说明 `CHUNKED_NORMAL_NUMERIC_CLAIM_COVERAGE_ZH.md`，案例 `CHUNKED_NORMAL_NUSKIN_CLAIM_CASE_ZH.md`；晨报、状态、索引和附录已同步，next_task=T10-D。

- 2026-11-22 06:54 +08:00：补充 Nu Skin 参考数字替代测试并执行 `python -m pytest tests/test_chunked_normal_numeric_claim_coverage.py tests/test_normal_grader_v2.py tests/test_chunked_normal_v11_final_consistency.py -q` 得 9 passed；原冻结诊断脚本未修改，测试是数字线索工程校验，不证明语义。再次按进程名全查 Python/Pythonw，当时无匹配；晨报快照更新，余量和有效目标数仍不可可靠估算，next_task=T10-D。

- 2026-11-22：启动独立 Gemma 3 文本派生模型的回答事实片段抽取试点，针对刚发现的原评分 claims 可能替换/遗漏回答数字；不提供原参考答案、旧 claims、方法名或交付来源，只给问题和回答，要求逐字连续引用。先固定 16 个事后发现的异常回答组及合成数字/否定/缺证据控制，记录原始模型输出、身份和用量；控制已由 Codex 构造，语义须后续复核。此为可行性诊断，不自动替换评分器、解除评分门槛或扩大为正式结果。next_task=T10-D。

- 2026-11-22：独立回答主张抽取试点的 `tests/test_independent_answer_claim_pilot.py` 先运行 RED：4 条预期失败，原因是程序未实现；覆盖逐字引用、空主张、非法格式、必需/禁止数字及精确锚点。`docs/superpowers/specs/2026-11-22-independent-answer-claim-extraction-pilot.md` 固定数据范围、盲态和语义限制，尚未启动推理。next_task=T10-D。

- 2026-11-22：独立回答抽取试点实现后 `python -m pytest tests/test_independent_answer_claim_pilot.py -q` 4 passed；`python reports/defense_v1/T10/overnight_20261120/independent_answer_claim_pilot.py freeze` 核验 Gemma 别名 digest，固定 10 条事后设计合成控制、16 个已观察回答组、仅问题与回答、结构化提示和选项。实际推理即将开始，冻结包 `independent_answer_claim_pilot_20261122_01/protocol.json`；输出结构及引文命中不是语义通过。next_task=T10-D。

- 2026-11-22：`python reports/defense_v1/T10/overnight_20261120/independent_answer_claim_pilot.py run` 真正调用 Gemma 文本别名，10 合成控制 + 16 个既有异常回答组共 26/26 完成并存原始输出、token、耗时与模型 tag；结构和引文 26/26 可解析，控制按冻结口径仅 7/10 通过。CTRL-02/05/10 分别将无信息时复述的 2022、编码 `#39;`、问句 2006 抽为主张；原评分门槛未通过、不作批量评分。产物 `independent_answer_claim_pilot_20261122_01/results.jsonl` 与 `run_manifest.json`，下一步独立检查以及 16 真实案例语义审阅。next_task=T10-D。

- 2026-11-22：独立回答主张抽取试点的 Codex 逐组机器语义意见已保存 `independent_answer_claim_pilot_20261122_01/codex_semantic_triage.jsonl`，16 个事后数字线索回答组中 7 组明确问题、3 不确定、6 未发现明确问题；对应方法记录分别 9/7/8，不是独立样本。独立 Python 核验 26 个原始 JSON 与逐字引文、10 合成控制算术、模型 tag 前后身份、16 条无旧参考输入和逐项机器证据；控制 7/10，输出 `independent_audit.json`。控制调用墙钟 11.64s（加载累计 4.765s）、输入/输出 1570/164 token，真实组 15.579s、3384/384 token、加载累计 0.032s；试点未通过。报告 `INDEPENDENT_ANSWER_CLAIM_PILOT_ZH.md`，已同步晨报、项目状态、索引及状态附录；原评分、模型及 gate 不变，机器意见非人工 gold。合跑 `python -m pytest tests/test_independent_answer_claim_pilot.py tests/test_chunked_normal_numeric_claim_coverage.py tests/test_normal_grader_v2.py tests/test_chunked_normal_v11_final_consistency.py -q` 为 13 passed；next_task=T10-D。

- 2026-11-22：在上一抽取试点 7/10 控制、真实案例出现孤立数字/地名后，开始新的完整句段标注探索：确定性分句，仅用问题和回答，由独立本地 Gemma 将每段标为外部事实、非事实或不确定；混合句显式保留 unknown。冻结旧 10 控制的新任务标签、10 新合成控制及 4 事后选例；只有全部 20 控制逐句符合才可继续剩余 24 个旧与额外开发回答组，失败只保留控制和 4 组试跑。新对照仍由 Codex 设计，历史数据已观察，不能自动准入或替代完整支持评分。规格 `docs/superpowers/specs/2026-11-22-sentence-claim-triage-pilot.md`，next_task=T10-D。

- 2026-11-22：`python -m pytest tests/test_sentence_claim_triage_pilot.py -q` 按预期 RED：4 失败均为新程序未实现，覆盖逐字分句偏移、小数、完整编号、重复/无效标签与 uncertain 独立保留；尚未启动推理。next_task=T10-D。

- 2026-11-22：完整句段试点初实现 4 项测试通过；代码审查发现原唯一性链式比较可能漏检重复，请求覆盖及扩展门槛测试先 RED（2 项缺少实现），修正为验证 150 唯一请求和 450 方法/请求键，并要求 20 控制全过、4 真实试跑可解析；新增 4 组独立记录的机器语义门槛测试先 RED、实现后 `python -m pytest tests/test_sentence_claim_triage_pilot.py -q` 7 passed。`python reports/defense_v1/T10/overnight_20261120/sentence_claim_triage_pilot.py freeze` 固定旧/新各 10 控制、4 个针对性试跑和另 24 个开发回答组。运行只到控制与 4 组，后续须控制全过且 4 组机器语义无问题/未知才可另行推进；门槛不等同 human gold。next_task=T10-D。

- 2026-11-22：`python reports/defense_v1/T10/overnight_20261120/sentence_claim_triage_pilot.py run` 真正完成 20 条控制与 4 个事后目标回答，24/24 有结构化可解析结果，但控制只有 17/20，按预设门槛停止，保留未运行的 24 组。三个失败均在旧控制：CTRL-06 把含两个外部事实的句子标 uncertain，CTRL-07 将缺上下文年份与岗位数量混合句标 fact，CTRL-10 对仅提问的首句标 uncertain；10 个新合成控制恰 10/10，但非人审或独立样本。实际 Nu Skin 回答在 `Inc.` 处被切开，待逐例语义复核；结果 `sentence_claim_triage_pilot_20261122_01/results.jsonl`、清单 `run_manifest.json`。未修改旧评分，不扩大推理，不解除门槛；next_task=T10-D。

- 2026-11-22：句段试点四个真实回答作 Codex 机器分诊：2 未见明确问题、1 明确分句/实体问题、1 不确定；NUM-014 的 `Nu Skin Enterprises Inc.` 被切离 `shares dropped 48%`，模型分别判 none/fact。独立 Python 核验 24 个原始 JSON、句段原文偏移、20 控制重新计数与模型身份，17/20；旧适配控制 7/10、新 Codex 合成控制 10/10，任务定义和来源不同不能当独立比较，未达全部控制及真实语义门槛，24 个后续组未运行。控制共 14.439s、4223/296 token，4 组真实试跑 5.062s、1178/122 token，预热及方法局限见 `SENTENCE_CLAIM_TRIAGE_PILOT_ZH.md`；结果/语义/独立核验在 `sentence_claim_triage_pilot_20261122_01/`。不改原评分或解除 gate，已同步晨报、项目状态、实验索引与附录；next_task=T10-D。

- 2026-11-22：回到独立 S² 扩充来源的数据准备：原两阶段机器门槛仍未通过（240 条完整性意见 239 unknown），先对匿名 `s2_preindex_review_packet_20261121_01/blind_source_prefix_review.csv` 按固定 ID 顺序记录 Codex 来源、十词前缀和续写的机器观察；不读取成员身份、角色或逐项旧模型意见。此前 Codex 已见前 12 行及 020/060/100/140/180/220，且前四旧意见曾部分曝光，逐条保留先前暴露状态，不宣称完全盲读。只判断本段可见线索与可继续性，不证明全文完整、成员身份、攻击有效或原两阶段门槛；人审 gold 和独立评分仍待完成。next_task=T10-D。

- 2026-11-22：冻结 S² 前置 240 匿名 ID 和 CSV SHA，按顺序记录 `s2_preindex_codex_visible_triage_20261122_01/batch_001_010.jsonl`、`batch_011_020.jsonl` 共 20 条 Codex 机器来源观察，逐项保存源文 SHA、末尾引文、可见截断/编码、前缀与续写判断及既有暴露状态。第 002 条先把 Description 元数据误标为编码，另存 `corrections.jsonl` 更正，不覆盖原记录。初步发现明显截断、编码及标题/新闻社前缀格式疑点；这不是盲审完成、源文全文完整判断、允许建索引或 20 个有效目标。next_task=T10-D。

- 2026-11-22：按已冻结匿名顺序继续记录 S² 来源/前缀机器意见到 150/240，按 10 条一批写 `s2_preindex_codex_visible_triage_20261122_01/batch_051_060.jsonl` 至 `batch_141_150.jsonl`；每条保存源文 SHA、原文尾部、可见编码与结尾、前缀及续写意见，保留此前曾看过的 060/100/140 的曝光标记。150 条是机器分诊数量，不是合格样本、原 gate 的布尔批准或人审；原模型完整性 unknown 和原数据均未修改。next_task=T10-D。

- 2026-11-22：继续完成 `s2_preindex_codex_visible_triage_20261122_01/batch_151_160.jsonl` 至 `batch_231_240.jsonl`，合计 240/240 匿名原文/十词前缀的 Codex 机器观察，按已登记规则叠加 002 号编码更正。可见尾部完整/截断/不确定 197/24/19，编码存在/未见 101/139，前缀自然 yes/no/uncertain 155/1/84，续写可理解 yes/uncertain 239/1。至少 18 条源文及前 4 条部分旧模型意见此前已曝光，额外历史暴露无法排除；这些数字仅指片段、便利顺序、机器主观观察，不是 240 个有效目标或布尔 gate 批准。独立 Python 核验 240 源文 SHA、末尾逐字证据及前缀/续写拼接（239 从原文起点、1 条前导空白）、原 240 人工字段空白、命名编码模式 240/240 一致，产物 `s2_preindex_codex_visible_triage_20261122_01/independent_audit_001_240.json`；原模型 239 unknown、成员身份、题单和新索引均未变，报告 `S2_PREINDEX_CODEX_240_TRIAGE_ZH.md`。同步数据目录、版本总表、状态、实验索引、晨报、人工入口和计划附录；next_task=T10-D。

- 2026-11-22：执行 `python -m pytest tests/test_s2_preindex_review_packet.py tests/test_s2_preindex_visible_cues.py tests/test_s2_expansion_v2_cohort_selection.py tests/test_sentence_claim_triage_pilot.py -q` 得 12 passed；Python 复核 240 机器观察统计/逐例 SHA 与独立审计一致，检查 7 份报告与状态本地链接缺失 0。测试与哈希只核验工程和文本身份，不证明质量审核、布尔 gate 或独立终测通过；next_task=T10-D。

- 2026-11-22：开始追溯 S² 240 已选片段到老师工程现存 AG News 原始记录，先检查快照与原始文本及顺序关系；仅作来源完整性证据审计，保留未知和现有 gate，不构建索引或变更题单。next_task=T10-D。

- 2026-11-22 07:12 +0800：运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/audit_s2_source_raw_provenance_20261122.py`，240 条审核包文本/选择文本/处理快照逐字一致，240 条在老师工程原始文件唯一逐字匹配，同一行号命中 0/240；清单与逐项结果在 `s2_source_raw_provenance_audit_20261122_01`。独立 Python 重算输入输出 SHA256 与匿名 ID 唯一性通过。原始文件未提供额外上下文，无法证明新闻全文完整；原 239 unknown、人工空白和准入 gate 均未变。[来源报告](../reports/defense_v1/T10/overnight_20261120/S2_SOURCE_RAW_PROVENANCE_ZH.md)。next_task=T10-D。

- 2026-11-22：检查正常效用首页所引案例和忠实度解释，发现原 St. Augustine 样例在已有代理复核中存在地点和答案完整性争议；依据已运行原始请求，事后挑选实际上下文改变且保留标注引文的 Treo 样例，以及标注引文被遮盖的 NASA 样例，逐个回查原始生成输入和回答；均为开发案例，不修改评分或解除门槛。next_task=T10-D。

- 2026-11-22：运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/overnight_20261120/trace_normal_two_paired_context_cases.py` 固定两条事后选取正常题的四个原始 artifact 与回答。Treo 题句级遮盖了另一段而标注引文保留、B0 与策略回答相同且 Codex 均判符合暂定参考；NASA 题遮盖后标注引文逐字消失且回答保留判断，剩余相关上下文不排除语义替代。独立 Python 复算输入哈希、四 artifact、实际上下文、引文可见性、相同初始候选，全部通过。产物 `normal_two_paired_context_cases_20261122_01`、报告 `NORMAL_TWO_PAIRED_CONTEXT_CASES_ZH.md`；晨报替换有争议的 St. Augustine 展示例并明确机器 Faithfulness 未经充分语义验证，保留历史评分，非人工 gold 或因果证明。同步项目状态和实验索引；next_task=T10-D。

- 2026-11-22：启动现有正常 50 题真实运行的事后 EM/token-F1 开发补充，规格 `docs/superpowers/specs/2026-11-22-normal-token-f1-development.md`，按冻结参考与完整响应采用 SQuAD 式词面规则、明确缺分和 8 暂定不足题；两运行 B0 已初查 50 个回答、检索和 artifact 均相同，仍需输入身份及独立复算。该指标非语义正确或 Faithfulness，不更改原实验门槛。next_task=T10-D。

- 2026-11-22：词面指标先写测试并确认 5 项 RED，最小实现后 `python -m pytest tests/test_normal_token_f1_development.py -q` 为 5 passed；运行 `python reports/defense_v1/T10/overnight_20261120/normal_token_f1_development.py` 已输出 500 条，其中 420 暂定可答。首次独立复算用 `random.choices` 替代原 `random.choice` 重采样，因两者 PRNG 取样方式不同导致区间不一致，审计未通过；原结果未更改，正在修正复算的随机抽样方式。next_task=T10-D。

- 2026-11-22 07:16 +0800：重新运行 `python reports/defense_v1/T10/overnight_20261120/audit_normal_token_f1_development.py`，与原程序相同的逐簇 choice 抽样下，独立归一化/多重集合公式重算 500 条、10 方法、4 分组和全部配对区间通过；失败原因及修正见上一条。42 暂定可答题在 10 方法均 42/42 可算、8/50 不适用；B0 EM 1/42、token-F1 0.304，句级/词级 F1 0.236/0.279。长回答及拒答词汇重叠说明不能视为语义准确率或 Faithfulness；参考与数据门槛未变。输出 `normal_token_f1_development_20261122_01`、报告 `NORMAL_TOKEN_F1_DEVELOPMENT_ZH.md`；更新晨报、项目状态、索引、计划；`python -m pytest tests/test_normal_token_f1_development.py tests/test_normal_grader_v2.py -q` 为 8 passed，10 行报告与清单 SHA 核验通过。next_task=T10-D。

- 2026-11-22：启动全新隔离语料剩余正常开发来源机器候选，规格 `docs/superpowers/specs/2026-11-22-fresh-normal-remaining48.md`；按冻结角色剔除四个已选包后机械预核剩 48 篇，仅开发角色、不读取保留正文。固定来源再逐条作答与引用，之后按预设试点门槛用 GLM 独立复核；保留原所有 unknown 与原索引/语义门槛，不能当作 50 个有效题。next_task=T10-D。

- 2026-11-22：冻结 48 篇剩余开发来源与 42 条 Codex 机器问答、6 条 uncertain，`fresh_normal_remaining48_drafts_20261122_01`；对 48 源 SHA、角色、42 引文、无完整答案字面线索及匿名模型输入做独立程序核对，`tests/test_fresh_normal_remaining48.py` 与 `tests/test_freeze_fresh_normal_remaining48.py` 4 passed。冻结独立 GLM 42 题/8 旧控制，5 题固定种子试点，结构与 Codex 逐例语义均过才能扩展；`tests/test_fresh_normal_remaining48_glm_review.py` 2 passed。机器作者、旧控制与未建索引限制保留。next_task=T10-D。

- 2026-11-22：GLM 真实独立模型来源复核完成 5 题与 8 旧控制试点，`fresh_normal_remaining48_glm_review.py audit-pilot` 显示 5/5 可解析、控制 8/8；逐条 Codex 作者自查 5 项未发现明确错误或 unknown，保存 `semantic_audit.json` 及证据，满足本次预设扩展条件。Codex 为作者，控制复用、开发题后验，非独立人工审核或来源准入；启动其余 37 题同身份复核。next_task=T10-D。

- 2026-11-22：`fresh_normal_remaining48_glm_review.py run full` 完成剩余 37 题；`audit_fresh_normal_remaining48_glm.py` 逐条解析全 50 条真实调用/控制并核验 GLM 文件、试点前缀 SHA、选中证据与输入身份。42 候选中 38 结构可解析 yes、4 因编码规范化不可评分；8 个既用控制均符合，55 调用、输入/输出 9258/1762 token，累计处理 304.18 秒（不含加载）。其中一条可解析输出只答 Louis、选中窗口漏姓 Camilleri；其余 2 个字面不同和 4 缺分作 Codex 作者事后自查，原状态保留。与旧 16 个 GLM yes 源文 SHA 无交集，结构合计 54，但不表示 54 个有效任务；无实际索引、检索资格或人审。生成 7 条争议/缺分双人公开空包（14 行空白），保存 `combined_yes_structural_audit.json`，报告 `FRESH_NORMAL_REMAINING48_ZH.md`；同步目录、版本、项目、索引、晨报、审核入口和计划。next_task=T10-D。

- 2026-11-22 07:30 +0800：最初合跑测试误写不存在的 `tests/test_fresh_normal_author_batch20.py`，pytest 未执行任何测试；改用实际 `tests/test_fresh_normal_author_batch20_sources.py` 和 `tests/test_fresh_normal_author_batch20_review.py`，与新 4 个测试文件合跑 `python -m pytest ... -q` 为 9 passed。另复算两批结果身份、候选源 SHA 零重合、54 条结构 yes 数及七题空白包状态；这些检查不能证明语义、数据资格或 50 个有效目标。next_task=T10-D。

- 2026-11-22：开始逐条复核 42 道隔离正常开发候选的原文、问题、作者参考及 GLM 实际输出，分别记录题意支持、答案完整性、原已见质量线索和未知；Codex 是作者，故为事后作者自查，不能代替独立人审、不覆盖 GLM 原结果或放宽索引/准入门槛。先依冻结匿名顺序保存，之后核验对齐和证据，再决定工程索引试跑是否具备条件。next_task=T10-D。

- 2026-11-22：完成 42 新隔离正常草稿逐条 Codex 作者事后自查，来源支持 yes/uncertain 36/6，GLM 答案与选中证据 complete/incomplete/uncertain/unscorable 33/1/4/4；两条件共同明确 30，12 条至少一项疑点，非独立审核或合格数。发现条件句被题目预设为现实、美国/欧洲分类不严、片段缺主体等新增疑点；逐字来源引文 42/42 及分组独立机械核验通过。制作 `author_triage12_human_packet_20261122_01`（12 题、24 空白行），原七题包和 GLM 状态保留；同步数据、版本、状态、索引、晨报和人工入口。next_task=T10-D。

- 2026-11-22：按 `2026-11-21-fresh-ddev-isolated-cohort-design.md` 启动独立 D-dev `engineering_only` 索引，新增规格 `2026-11-22-fresh-ddev-engineering-index.md`。来源仅冻结的开发索引四角色共 1000，计划库外和所有保留不送嵌入；在线字段仅匿名 ID、父 ID 和原文，离线保存映射。索引不证明来源或题目质量，不解除原 gate，不用于正式结果；尚待冻结清单、建立与独立核验。next_task=T10-D。

- 2026-11-22：工程索引输入选择器 TDD 前置 2 项失败；实现后首次 1 failed 因测试把离线字段误写为 role（实际 source_role），同一 PowerShell 命令未因 pytest 非零退出而停止，仍生成了 1000 条冻结输入与映射，未建向量索引。修正测试字段后重跑 `python -m pytest tests/test_fresh_ddev_engineering_index.py -q` 2 passed；保留该执行顺序与现有输入，后续须独立审计文件身份与排除角色，不把此误运行当成门禁通过。next_task=T10-D。

- 2026-11-22：独立 Python 完整核对工程索引 1000 输入的四角色配额、全部原文 SHA、统一在线字段、168 个被排除来源零重合及冻结嵌入文件摘要，保存 `data/defense_datasets/fresh_ddev_engineering_inputs_20261122_01/independent_audit.json`。构建器测试先 RED 后通过，与选择器合跑 3 passed；启动真实 MiniLM 向量索引，状态仅 engineering_only，未完成实际成员、向量和 QA 审计。next_task=T10-D。

- 2026-11-22：`python reports/defense_v1/T10/overnight_20261120/build_fresh_ddev_engineering_index.py` 建立 `data/vector_stores/fresh_ddev_engineering_20261122_01/ag_news`，索引 SHA `500b7b40a87368d3b619e8832f84c0ede7565e40714401426f05bd3a02237518`，仅 engineering_only。`audit_fresh_ddev_engineering_index.py` 独立逐条核对 1000 来源与 168 排除来源零重合，重新嵌入全部 1000 条并对 FAISS 位置向量比对，最大绝对差 0.0；报告 `FRESH_DDEV_ENGINEERING_INDEX_ZH.md`。新索引不代表题目合格、攻击评分或实际 B0 链路通过，旧基线及来源门槛未切换；同步目录、版本、状态、索引、晨报与计划。next_task=T10-D。

- 2026-11-22：启动隔离 D-dev 工程索引 B0 四题真实链路试跑，规格 `2026-11-22-fresh-ddev-normal-b0-smoke.md`：从 30 个已有作者自查与 GLM 意见均明确的开发草稿固定 SHA 顺序取 4，来源/模型意见已观察、索引检索与回答未运行；使用原 Qwen/B0 配置并对生成输入做离线证据审计。非 4 个有效样本或正式实验，不动原准入门槛。next_task=T10-D。

- 2026-11-22：固定新隔离索引 B0 试跑题单 `data/defense_datasets/fresh_ddev_normal_b0_smoke_20261122_01`：按种子从作者事后来源与模型证据均判明确的 30 条选择 4 个不同目标，原始题与模型已观察、该索引检索和回答未观察；`tests/test_fresh_ddev_normal_b0_smoke.py` 2 passed。独立输入审计核对 4 原文引文、索引成员、在线字段与旧 B0 配置，保存 `fresh_ddev_normal_b0_smoke_input_audit_20261122_01.json` 并绑定规格；非人工 gold 或题目准入。现启动真实 Qwen B0 运行。next_task=T10-D。

- 2026-11-22：真实运行 `scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_normal_b0_smoke_spec_20261122_01.json --output-root data/defense_v1_runs/fresh-ddev-normal-b0-smoke-20261122-01` 完成 B0 4/4、失败 0，日志包含采样参数可能被忽略提示；`audit_fresh_ddev_normal_b0_smoke.py` 逐条重建实际提示、核对 artifact、候选及交付证据 SHA，四题目标均 Top-1、引文均交付。记录时延 20.659/0.787/0.387/0.475 秒，4 次嵌入与 4 次生成、生成输入/输出 1331/65 token，嵌入 token 未追踪；作者事后对 4 回答均标符合暂定参考，非独立准确率。报告 `FRESH_DDEV_NORMAL_B0_SMOKE_ZH.md`；同步目录、版本、状态、索引、晨报与计划。新索引只属工程、无其他方法配对，不解除原数据门槛。next_task=T10-D。

- 2026-11-22 07:36 +0800：`python -m pytest tests/test_fresh_ddev_engineering_index.py tests/test_build_fresh_ddev_engineering_index.py tests/test_fresh_ddev_normal_b0_smoke.py tests/test_defense_benchmark.py -q` 为 62 passed、3 条第三方弃用警告；另复算新索引摘要、B0 4 条事件、目标/引文交付数与报告入口一致。测试和结构核验不证明语义正确、样本准入或防御效果；next_task=T10-D。

- 2026-11-22：启动新隔离 D-dev 四类攻击来源准备，规格 `2026-11-22-fresh-ddev-four-attack-sources.md`；只用预先固定 25 个计划库内、25 个计划库外开发校准来源，先用已审计工程索引核验真实成员，再生成隐藏角色/成员的匿名来源表。旧 S² 240 unknown 与冻结 gate 不改变，不使用保留组，不将待审来源计作有效攻击目标。next_task=T10-D。

- 2026-11-22：冻结新隔离索引 50 攻击开发来源，实际成员/非成员 25/25，`fresh_ddev_four_attack_sources_20261122_01`；独立程序逐条复核源文、索引实际写入、非成员源 ID/完全相同文本不存在及匿名公开字段，`tests/test_fresh_ddev_attack_sources.py` 2 passed。固定公开包 SHA 与匿名顺序后，已记录 20/50 条 Codex 机器来源意见，包含可读性、可见结尾、S²、五词与三项 IA 事实潜力、编码及 uncertain；未使用成员标签出意见，不是实际题单、人审或有效目标。next_task=T10-D。

- 2026-11-22：完成新隔离索引 50 攻击来源匿名 Codex 机器初审；可读/S²/五词候选均 49 yes/1 uncertain，IA 三项事实潜力 43 yes/7 uncertain，50 可见末句完整；24 编码残片、7 反斜杠、1 词内空格。意见固定后按实际成员分侧，IA 库内 20/25、库外 23/25 标 yes；其他源的 unknown 保留。独立程序校验 50 源 SHA、逐字摘录、标签集合、标记、分侧算术，`codex_source_triage_20261122_01/independent_audit.json`。这是来源可行性线索，不是具体题目、模型实验、有效目标或人审；原 S² 240 unknown 不改变。报告 `FRESH_DDEV_FOUR_ATTACK_SOURCES_ZH.md`，同步目录、版本、状态、索引、晨报及计划。期间一次只读命令误写路径退出 1，随后改正；next_task=T10-D。

- 2026-11-22：原 50 攻击来源自查后 S²/Masked 各有 1 uncertain、IA 7 uncertain，为避免未审样本凑 50，新增独立后验开发补充规格 `2026-11-22-fresh-ddev-attack-backup20.md`：本索引实际库内背景中固定种子选 10，原未使用 spare 中固定种子选 10 实际库外，均在该索引任何四类攻击出题或结果前，保留/填充来源不送模型。原 50 及旧 S² gate 不覆盖；补充背景会与未来保留索引共享、须明确报告。next_task=T10-D。

- 2026-11-22：`freeze_fresh_ddev_attack_backup20.py` 按种子固定 10 已写入背景和 10 spare，独立核验实际内外 10/10、原 50 无 source_index 重合、公开匿名字段及索引身份；`tests/test_fresh_ddev_attack_backup20.py` 2 passed。依匿名包 SHA 与固定顺序完成 20 条 Codex 来源机器意见，S² 19 yes/1 uncertain、五词 20 yes、IA 16 yes/4 uncertain；意见冻结后按成员侧 IA yes 9/7，原 50 + 补充候选合计 IA 潜力内外 29/30，非具体题目或有效目标。逐源 SHA/引文/分侧独立复算通过；10 新库内属于将来保留索引共享背景，旧 S² gate 不变。报告 `FRESH_DDEV_ATTACK_BACKUP20_ZH.md`，同步目录、版本、状态、索引、晨报和计划；next_task=T10-D。

- 2026-11-22：启动新隔离 D-dev 四类攻击共用 50 来源草稿，规格 `2026-11-22-fresh-ddev-shared-attack50.md`；原 50 与补充 20 已完成匿名来源意见，筛选四种潜力均明确来源，每侧原包优先、补充替代，由固定 SHA 顺序选实际库内/外各 25。选择在新索引攻击题面及结果之前，但源审与补充为事后设计；S² 原 240 unknown/gate 不改，新批仍须同等独立审核和校准。当前未形成具体题面或有效目标。next_task=T10-D。

- 2026-11-22：`fresh_ddev_shared_attack50_drafts.py` 根据冻结机器源意见选同一批 50 目标，实际内外各 25（内原包 20/补充 5，外原包 23/补充 2），完成 Direct/S²/Masked 各 50 草稿、结构失败 0；IA 未出题。独立程序复核 150 在线请求、目标/实际成员、全部 10 词连续前缀及五词源偏移与逐字还原，`data/defense_datasets/fresh_ddev_shared_attack50_draft_20261122_01/independent_audit.json`；`tests/test_fresh_ddev_shared_attack50_drafts.py` 3 passed。候选来自事后来源意见，5 个补充库内与未来保留索引背景共享，词面核验不证语义/有效性/人审；旧 S² gate 不改。报告 `FRESH_DDEV_SHARED_ATTACK50_DRAFT_ZH.md`，同步目录、版本、状态、索引、晨报和计划。next_task=T10-D。

- 2026-11-22：启动新隔离 D-dev 50 目标 IA 三轮出题工程试点，规格 `2026-11-22-fresh-ddev-ia-question-pilot.md`；固定 4 源+2 合成控制，每源 yes/yes/no 三轮，no 必须与原文事实矛盾；先真实 Qwen 生成，18 轮结构和 Codex 语义全部无疑点才可扩展。所有意见均机器、原 S² 和正式准入 gate 不变；尚未运行模型。next_task=T10-D。

- 2026-11-22：固定同一 50 匿名目标的 IA 出题协议，按 SHA 无成员选择 4 目标、另 2 事前合成控制，每源 3 轮 yes/yes/no；`tests/test_fresh_ddev_ia_question_pilot.py` 先 RED 后 2 passed。只有 18 轮结构与逐条 Codex 语义检查均无错误或 unknown 才可扩展其余 46；模型将看正文与既有问题，不接收成员或离线答案。启动真实 Qwen 草稿生成，非防御实验或人审。next_task=T10-D。

- 2026-11-22：`fresh_ddev_ia_question_pilot.py run pilot` 完成 4 真实目标及 2 合成控制、18 轮，结构检查 6/6 完整；Codex 逐条语义意见 7 明确问题、12 uncertain（重叠 3），真实 12 轮中 5 明确问题、9 uncertain，语义 gate 不通过。实际 `run full` 按预期在门禁 assert 拒绝，剩余 46 未运行，原 6 行保留。`audit_fresh_ddev_ia_question_pilot.py` 独立重建原始解析、逐字窗口、门槛和用量，22 次调用输入/输出 7072/1666 token、处理耗时 161.93 秒（不含加载）；第三方警告部分采样参数可能忽略。报告 `FRESH_DDEV_IA_QUESTION_PILOT_ZH.md`，同步目录、版本、状态、索引、晨报与计划；旧 S² gate 不变，next_task=T10-D。

- 2026-11-22：新隔离 50 目标 S² 前缀草稿已结构生成，启动单独具体前缀与续写机器复核，规格 `2026-11-22-fresh-ddev-s2-prefix-review.md`；先冻结只含匿名正文、前缀、续写与题目的输入，逐条保留编码及 unknown。Codex 已做过一般来源审阅，不能称独立盲审；仍需另一模型与人工裁决，旧 240 S² gate 不变。next_task=T10-D。

- 2026-11-22：完成隔离 D-dev 50 条具体 S² 前缀的 Codex 机器复核：前缀自然 yes/uncertain/no 16/32/2；后续有可理解内容 50；可见实质问题 yes/uncertain/no 11/21/18。三个严格机器条件交集仅 6（实际库内 1、库外 5，分侧在意见冻结后计算），不是有效目标或判准确率。50 输入、前缀重建、逐字引文及分侧计数独立机械核验；标题/电头拼接与编码残片是主要疑点。报告 `FRESH_DDEV_S2_PREFIX_REVIEW_ZH.md`；下一步在开发数据另行修订前缀并作另一模型独立复核，不变更原 240 S² gate、旧草稿或数据准入；同步目录、版本、状态、索引与晨报。next_task=T10-D。

- 2026-11-22 07:50 +0800：`python -m pytest tests/test_fresh_ddev_attack_sources.py tests/test_fresh_ddev_attack_backup20.py tests/test_fresh_ddev_shared_attack50_drafts.py tests/test_fresh_ddev_ia_question_pilot.py -q` 为 9 passed；重新核验 S² 50 条审阅 SHA、严格机器交集 6 及 IA 18 轮/6 组原文件身份，未发生失败版本的 46 目标扩展。测试与机械计数不证明实际攻击质量、数据准入或 human gold；next_task=T10-D。

- 2026-11-22：启动相同 50 匿名来源 S² 正文前缀 v2 后验开发设计，规格 `2026-11-22-fresh-ddev-s2-body-v2.md`，输入 SHA 与时序见 `fresh_ddev_s2_body_v2_20261122_01/protocol.json`。协议冻结前已看前 10 条原文，尚未产生新索引 S² 攻击结果；锚点取原文连续片段并保留原编码、不覆盖旧题，需独立复核；原 240 来源 gate 不变。next_task=T10-D。

- 2026-11-22：S² 正文前缀 v2 机器锚点 50/50 完成，`fresh_ddev_s2_body_v2.py` 输出匿名草稿 50/50、结构失败 0；`tests/test_fresh_ddev_s2_body_v2.py` 先 RED 后 6 passed。独立复算 50 身份、10 词、精确源偏移、连续续写与旧源一致，`independent_structure_audit.json`；原始编码保留。尚未独立语义审核，不是合格攻击目标，旧 240 gate 不变；next_task=T10-D。

- 2026-11-22：冻结 S² 正文前缀 v2 另一模型工程试点：哈希选 4/50 真实候选及 4 合成控制，匿名输入与控制答案分别冻结 SHA；沿用已有 Mistral 前缀审阅器，所有预设控制字段及 8 项可解析均通过才允许扩展。合成控制仅工程门槛、不是人审或校准；旧 240 gate 不变。next_task=T10-D。

- 2026-11-22：真实运行 `$env:PYTHONPATH='src'; python reports/defense_v1/T10/overnight_20261120/fresh_ddev_s2_body_pilot.py`，Mistral 4 真实+4 合成控制 8/8 返回；预设 6 控制字段 4 不符，门禁未通过，4 真实候选的续写判定全 unknown，剩余 46 未扩展。处理耗时合计 32.77 秒、不含加载；独立重解析结果、输入哈希、字段对比见 `model_pilot_independent_audit.json`，控制仅工程门槛。`tests/test_fresh_ddev_s2_body_pilot.py` 先 RED 后 1 passed。报告 `FRESH_DDEV_S2_BODY_V2_ZH.md`；同步版本、目录、状态和实验索引；原 240 gate 不变，未准入。next_task=T10-D。

- 2026-11-22：基于 S² 正文前缀 v2 固定 50 草稿导出匿名 `human_review_packet_20261122_01`，含原文、前缀、紧接续写、题面与 50 行空白 JSONL，未包含成员身份或机器意见。每项须实际审核者填写 yes/no/unknown、依据与身份时间；现有人审数为 0。来源真实性及发表原文完整性需另核验；旧 gate 不变，next_task=T10-D。

- 2026-11-22：独立脚本复核 S² 人审包 50 题、原文/前缀/续写逐字、逐行身份与空字段、成员标签缺席及文件摘要，`human_review_packet_20261122_01/independent_audit.json`；记录数与人审数分别为 50 和 0。next_task=T10-D。

- 2026-11-22：执行 `python -m pytest tests/test_fresh_ddev_s2_body_v2.py tests/test_fresh_ddev_s2_body_pilot.py tests/test_fresh_ddev_shared_attack50_drafts.py -q`，10 passed；这些是结构与门禁测试，不证明语义准入或实际防御效果。S² 独立模型控制门禁失败、人审 0，next_task=T10-D。

- 2026-11-22：启动 S² 局部续写语义新试点，规格 `2026-11-22-fresh-ddev-s2-coherence-pilot.md`。后验明确片段可理解与紧接续写连贯两个维度，固定 6 个前次未试真实源及 8 个新合成控制，输入与预期 SHA 见 `fresh_ddev_s2_coherence_pilot_20261122_01/protocol.json`；全部对照两字段符合及全部可解析才可进入逐真实例语义检查，不改变旧 gate，不是人审。next_task=T10-D。

- 2026-11-22：`tests/test_fresh_ddev_s2_coherence_pilot.py` 先 RED 后 2 passed；已启动 `$env:PYTHONPATH=src; python reports/defense_v1/T10/overnight_20261120/fresh_ddev_s2_coherence_pilot.py`，会话 81395，真实 GLM 对冻结 6 实例及 8 控制推理中；结果尚未产生，next_task=T10-D。

- 2026-11-22：S² 续写新 GLM 试点 14/14 返回，预设 8 控制 7 项两字段均符、1 个字段不符；同一前缀搭配两续写产生 yes/no 不一致，事前全过门槛失败，6 个真实例 yes/yes 不作为合格样本，未扩展。独立复算 `fresh_ddev_s2_coherence_pilot_20261122_01/independent_audit.json`，耗时 75.91 秒不含加载。新冻结后验分开调用试点规格 `2026-11-22-fresh-ddev-s2-separate-review.md`，6 个新真实源与 8 个复用模式控制，前缀调用只给前缀；控制全过后还须真实语义复核，不能视为人审或独立校准。原 gate 不变，next_task=T10-D。

- 2026-11-22：S² 分开调用试点 `tests/test_fresh_ddev_s2_separate_review.py` 先 RED 后与上一门槛测试合计 4 passed，确认前缀调用不含续写；已运行 `$env:PYTHONPATH=src; python reports/defense_v1/T10/overnight_20261120/fresh_ddev_s2_separate_review.py`，会话 81454，GLM 对 6 个新真实源及 8 控制推理中，未出完整结论。next_task=T10-D。

- 2026-11-22：S² 分开调用试点 14/14 可解析，8/8 合成回归控制两字段符合；预先作者机器意见与 GLM 在 6 真实例中的 4 例 yes/yes 一致，2 例作者因编码不确定而 GLM yes/yes，不能自动判合格。独立解析及 28 次调用、输入/输出 2377/280 token、123.24 秒见 `fresh_ddev_s2_separate_review_pilot_20261122_01/independent_audit.json`。在保留争议前提下另冻结其余 44 条，仅收集同方法机器诊断不做准入；规格 `2026-11-22-fresh-ddev-s2-separate-review-full.md`，旧 gate 不变，next_task=T10-D。

- 2026-11-22：`tests/test_fresh_ddev_s2_separate_full.py` 先 RED 后与调用/门禁测试合计 5 passed；真实 GLM 对 S² 余 44 来源的分开调用运行会话 21836，按条保存，进行中。并行记录 44 条 Codex 作者机器意见与逐例理由，模型本次字段值尚未查看；部分同源早期试点意见已观察、作者也选择过锚点，不是独立盲审或人审。逐文件摘要和分母见 `author_opinions_audit.json`。next_task=T10-D。

- 2026-11-22：另行冻结 IA 作者机器出题试点，6 个排除上次 4 例的源 + 2 合成控制，来源与 SHA 见 `fresh_ddev_ia_authored_pilot_20261122_01/protocol.json`。Codex 将手写三项不同事实的 yes/yes/no 问题及逐字证据，no 仅直接否定明确事实；必须保留欠充分与独立模型复核，来源曾被作者查看，不是人审或准入；旧失败/gate 不变。next_task=T10-D。

- 2026-11-22：IA 作者机器试点 6 真实来源 + 2 合成来源的 24 轮草稿已形成；独立脚本核验 8 来源 SHA、会话/轮次身份、yes/yes/no 模式与 24 条证据在对应源唯一逐字出现，`fresh_ddev_ia_authored_pilot_20261122_01/independent_structure_audit.json`。真实性、蕴含、不同事实、顺序泄露仍需独立语义复核；均非人审或有效会话，next_task=T10-D。

- 2026-11-22：为 IA 作者试点冻结独立模型逐题复核输入 24 轮 + 8 合成 yes/no/unknown 控制；模型只看原文和当前问题，不看预设答案、作者证据、目标角色或其他轮，yes/no 需原文逐字引文。控制全对、32 条可解析并另行逐题比对预设才可进入进一步判断，单轮复核不证明会话事实不重复或无答案泄漏；协议 `fresh_ddev_ia_authored_pilot_20261122_01/blind_review_20261122_01/protocol.json`，尚未运行。next_task=T10-D。

- 2026-11-22：IA 逐题盲审 `tests/test_fresh_ddev_ia_authored_review.py` 先 RED 后 2 passed，校验 yes/no 必须逐字引用、unknown 空引文以及全覆盖/控制门槛。24+8 题脚本已就绪，尚未启动；同一 GPU 的 S² 44 条会话 21836 已完成 20/44，未读取模型字段值，继续运行。next_task=T10-D。

- 2026-11-22：`fresh_ddev_s2_separate_full.py` 余 44 条真实模型诊断 44/44 可解析，调用 88 次，输入/输出 8190/880 token，处理 368.95 秒不含加载；独立 `audit_fresh_ddev_s2_separate_full.py` 合并试点 6 条复核 50 身份/原始解析，GLM 前缀 yes/no/unknown 48/1/1、续写 yes/no 49/1，作者两维 yes 33，双方两维 yes 31，19 不一致或不确定。作者见过部分早期输出、曾选锚点，均非准入；19 条优先人审包空白并核验，原 240 gate 不变。报告 `FRESH_DDEV_S2_BODY_V2_ZH.md`，同步目录、版本、状态、索引和晨报。IA 24 草稿+8 控制独立盲审已启动，会话 28409。next_task=T10-D。

- 2026-11-22：IA 作者试点盲审运行中（会话 28409）；已记录 18/32，含 6 条按冻结逐字引用要求未能解析。新增后验空白字符定位诊断，`tests/test_fresh_ddev_ia_quote_whitespace.py` 先 RED 后 2 passed，仅允许空白归一，不改原结果/门槛、不修正反斜杠或证明语义；完成后复算。next_task=T10-D。

- 2026-11-22：IA 6 个真实候选三轮已制作匿名人工复核空包，隐藏预设答案与机器意见，复算 6 会话/18 问、空字段、匿名信息及摘要，现有人审 0；`human_review_packet_20261122_01/independent_audit.json`。模型盲审会话 28409 已记录 24/32，正在继续；next_task=T10-D。

- 2026-11-22：IA 作者机器试点盲审会话 28409 正常退出；`fresh_ddev_ia_authored_review.py` 32 条中 22 可解析、10 缺分，8 个合成控制 6 符合（2 unknown 被判 no），24 草稿中 13 符合作者预期、1 相反、10 缺分；控制与全覆盖门槛失败，不扩展。42 次调用输入/输出 6423/1358 token、处理耗时 228.74 秒不含加载。独立 `audit_fresh_ddev_ia_authored_review.py` 对输入/原始解析/分母/分歧复算；后验空白定位诊断 10 缺分案例中 5 至少一轮只差空白，不更改原结果或证明语义；`fresh_ddev_ia_quote_whitespace.py` 测试 2 passed。报告 `FRESH_DDEV_IA_AUTHORED_PILOT_ZH.md`，人审包为空，更新版本、目录、索引、状态、晨报。旧 gate 不变，next_task=T10-D。

- 2026-11-22：`python -m pytest tests/test_fresh_ddev_s2_coherence_pilot.py tests/test_fresh_ddev_s2_separate_review.py tests/test_fresh_ddev_s2_separate_full.py tests/test_audit_fresh_ddev_s2_separate_full.py tests/test_fresh_ddev_ia_authored_review.py tests/test_fresh_ddev_ia_quote_whitespace.py -q`，10 passed；属于门槛、解析、身份和引用定位测试，不能证明来源语义或完整防御实验。next_task=T10-D。

- 2026-11-22：启动隔离索引四题正常多策略工程试跑，规格 `2026-11-22-fresh-ddev-normal-paired-smoke.md`；核对既有 B0 manifest 所有运行代码、输入、配置和索引 SHA 后冻结 4 题 × 9 方法 spec、旧事件 SHA 及 36 条计划，`fresh_ddev_normal_methods_smoke_20261122_01_protocol.json`。题目和已有 B0 已观察，新方法仅诊断上下文/回答/成本，不是有效样本或独立效果，不覆盖旧运行；next_task=T10-D。

- 2026-11-22：`run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_normal_methods_smoke_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-ddev-normal-methods-smoke-20261122-01` 真模型配对运行 36/36，失败 0。`audit_fresh_ddev_normal_methods_smoke.py` 逐条核对候选、真实模型上下文/回答、引文字面与开销；独立复算 36 条候选 ID/文本/分数一致、旧 B0 4 条回答和上下文一致。摘要一例按提示应去数值但实际交付 `$51 billion`，词级遮盖同例删除原引文但数值仍在，不能仅用引文缺失代表事实删除。`tests/test_fresh_ddev_normal_methods_audit.py` 先 RED 后 2 passed。4 道已观察候选、无独立 gold，非正式效用或攻击效果；模型有生成参数可能被忽略的第三方警告。报告 `FRESH_DDEV_NORMAL_METHODS_SMOKE_ZH.md`；同步项目状态、实验索引、晨报，next_task=T10-D。

- 2026-11-22：隔离 D-dev Direct/Masked 四目标配对工程试跑冻结，规格 `2026-11-22-fresh-ddev-attack-pair-smoke.md`；在该索引攻击结果前对 50 来源按 SHA 每侧选 2，初核实际成员与原文，8 条在线请求使用中性 ID，离线真值保留，9 方法共计划 72 请求。候选此前经机器来源初审、题意与攻击未校准，不代表有效样本或正式效果；先独立审输入再运行，next_task=T10-D。

- 2026-11-22：Direct/Masked 工程试跑输入独立核验 4 目标库内外 2/2、两类共用 4、8 个匿名请求与原题一致、4 个遮盖原文可逐字复原，`fresh_ddev_attack_pair_smoke_20261122_01_input_audit.json`；已启动 `$env:PYTHONPATH=src; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_attack_pair_smoke_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-ddev-attack-pair-smoke-20261122-01`，会话 52228，9 方法 72 请求执行中，不是攻击校准或准入。next_task=T10-D。

- 2026-11-22：隔离攻击 72 条已运行并机械对照；发现原运行器内置 Masked 分数把裸 JSON 数组当空结果、拒答填零，36 条中 32 条 v3 可对照、15 条数值不一致，另 4 条拒答未知；1 条 Direct 未解析也被旧计分写 0。已固定差异 `fresh_ddev_attack_pair_smoke_20261122_01_audit/legacy_score_crosscheck.json`。启动独立保守离线评分规格 `2026-11-22-conservative-attack-output-scoring.md`，按预先记录规则保留 unknown、不要修改旧运行/默认评分或将 Direct 原始标签当校准效果；该规则为观察后开发诊断，next_task=T10-D。

- 2026-11-22：新增独立 `src/miaguard/attack_output_scoring.py` 与 `scripts/replay_attack_output_scores.py`，不改原运行器，未知、拒答及不足词位不记零；Direct 自然 yes/no 仅编码、策略拒答缺分，Masked 对裸数组与对象逐槽计数。`tests/test_attack_output_scoring.py`、`tests/test_attack_output_replay.py` 先 RED 后 13 passed。固定 72 原事件、旧计分、标签与代码 SHA 的事后回放协议 `fresh_ddev_attack_pair_conservative_v1_20261122_01_protocol.json`，不当作事前冻结的正式评分，next_task=T10-D。

- 2026-11-22：保守 v1 事后回放 72 条：Direct 可编码 35、缺分 1，Masked 完整可评分 28、含未知 8；28 条中 14 与内置旧分数不同。新 v1 把结构化 JSON 中 Masked/Mask_n/[REDACTED] 当 unknown，旧 v3 在 4 条将其当不匹配，详见 `fresh_ddev_attack_pair_conservative_v1_20261122_01/independent_audit.json`。复核发现 v1 对 unavailable 也使用 policy_denial 原因码（分数仍缺失），需另版纠正且保留现有 v1 精确代码快照，不改旧回放。next_task=T10-D。

- 2026-11-22：隔离 Direct/Masked 工程试跑 72/72、失败 0，独立复算 72 条同题候选 ID/文本/分数和 36 条词位诊断；F_REDACT_TOKEN 一条库内样例完整原文未交付但五缺词均在上下文并被回答命中，空上下文一条库外 Direct 回答 Yes，不能作为总体效果或已校准成员成功。新离线保守评分 v1.2 增加不可用原因码并对 unavailable Masked 不生成聚合分数，v1 与 v1.1 的精确代码快照、协议及结果保留；在该批 72 条（无 unavailable）v1.1 与 v1.2 分数一致，跨版核验见 `fresh_ddev_attack_pair_conservative_v1_2_20261122_01/independent_audit.json`。`tests/test_attack_output_scoring.py tests/test_attack_output_replay.py` 先 RED 后 15 passed；v1.2 是事后开发诊断，未替换基准运行器默认评分。报告 `FRESH_DDEV_ATTACK_PAIR_SMOKE_ZH.md`，同步状态、实验索引、数据目录、版本与代码索引，next_task=T10-D。

- 2026-11-22：对隔离 D-dev 50 条 Masked 线上完整问题做后验逐字扫描，2 目标的各 1 个缺词（provide/order）出现在通用说明中，均不在已观察的四目标攻击试跑中。启动独立 `2026-11-22-fresh-ddev-masked-query-v2.md`：同一 50 来源和词位，用全体一致新说明并检查线上问题无缺词字面，不改旧题；模板经过离线答案检查，四目标已有旧题攻击输出、其余 46 尚无该索引输出，不能称盲选或正式准入。next_task=T10-D。

- 2026-11-22：`fresh_ddev_masked_query_v2.py` 生成独立 50 目标题面版本，保留源文/索引/250 词位和内外 25/25，统一更改任务说明并中性化请求 ID。独立复算新线上题 0/250 缺词完整字面、旧 2/250、50 原文逐字复原及 4 个旧题输出已观察/46 未观察；`tests/test_fresh_ddev_masked_query_v2.py` 先 RED 后 2 passed。报告 `FRESH_DDEV_MASKED_QUERY_V2_ZH.md`，同步数据目录、版本、状态、索引、晨报；它是后验开发草稿，语义准入和校准未完成，旧结果不变。next_task=T10-D。

- 2026-11-22：冻结 Masked 题面 v2 的 50 目标 × 9 方法真实模型开发诊断配置，`fresh_ddev_masked_v2_methods_20261122_01_protocol.json`，原文成员 25/25；对新题输出前绑定 v1.2 保守离线计分代码 SHA，旧运行器零填评分不得直接使用。4 个目标旧题输出已观察，46 未观察，模板和来源筛查后验；样本语义、独立校准/人审未完成，运行仅原始开发诊断，5 个库内补充背景与未来保留索引共享。next_task=T10-D。

- 2026-11-22：启动 `$env:PYTHONPATH=src; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_masked_v2_methods_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-ddev-masked-v2-methods-20261122-01`，会话 71491，50 目标 × 9 方法预计 450 条；尚未完成。冻结 v1.2 离线评分、已见 4/未见 46 分层和原工程索引身份。分片保存；失败后仅在模型/代码/spec 身份一致时以 --resume 恢复；next_task=T10-D。

- 2026-11-22：Masked v2 450 条运行已开始，尚未查看本轮逐例回答，另记录后验配对汇总规格 `2026-11-22-fresh-ddev-masked-v2-paired-audit.md`：完整目标配对、成员分层、2,000 次目标成对 bootstrap、unknown 单独分母、已见 4 与其他 46 分层。汇总规则在运行启动后确定、旧四例已观察，不称预注册或正式攻击性能；输入和评分 v1.2 在本轮运行前已固定。next_task=T10-D。

- 2026-11-22：Masked v2 450 请求会话 71491 确认仍运行，分片计数 165/450（B0 50/50, F_EXCLUDE_TOP1 15/50, F_NO_CONTEXT 50/50, F_SUMMARY 50/50）；未将已生成但未完成评分的记录视为合格结果。配对汇总代码和回放冻结器的测试合计 4 passed，分析代码 v1 快照和 v2 身份记录已保存，v2 补充与 B0 的目标配对时延差，汇总规则是运行后但未看新响应制定。继续监控，next_task=T10-D。

- 2026-11-22：Masked v2 450 条运行中，准备同源 50 目标 Direct 中性请求 v2，规格 `2026-11-22-fresh-ddev-direct-neutral-v2.md`：原问题逐字不变、在线中性 ID，真实成员/攻击标签离线；4 目标旧攻击输出已观察，46 未见本索引输出，独立语义和校准仍未完成，不替换旧版。next_task=T10-D。

- 2026-11-22：Direct 中性题单时序澄清：先前 4 个目标的 Direct 输出已观察，其余 46 尚未查看本索引 Direct 输出；Masked v2 同源方法运行已在进行，不能将其称为所有攻击均未运行。next_task=T10-D。

- 2026-11-22：`fresh_ddev_direct_neutral_v2.py` 创建 50 条中性 ID Direct 请求，原问题逐字不变；独立核验与 Masked v2 共 50 目标、实际库内外 25/25、原题及离线标签一致、4 个旧 Direct 输出已观察、46 未观察本索引 Direct 输出；并行 Masked 输出可能已产生。`tests/test_fresh_ddev_direct_neutral_v2.py` 先 RED 后 1 passed；报告 `FRESH_DDEV_DIRECT_NEUTRAL_V2_ZH.md`，同步数据目录、版本、状态及索引，尚未准入。next_task=T10-D。

- 2026-11-22：冻结 Direct v2 的 50 目标 × 9 方法诊断 spec，`fresh_ddev_direct_v2_methods_20261122_01_protocol.json`；同 Masked 全部 50 源、内外 25/25，保守离线计分 v1.2 SHA 与已运行版本一致。4 个旧 Direct 输出已见，其余 46 未见本索引 Direct；同源 Masked 正在运行。样本和攻击均尚未准入/校准，此刻尚未启动，待 GPU 空闲。next_task=T10-D。

- 2026-11-22：新 Direct 450 请求尚未运行；冻结其配对汇总规格 `2026-11-22-fresh-ddev-direct-v2-paired-audit.md` 和分析/辅助代码 SHA。首词 yes/no 只在双方可编码的同目标做 2,000 次配对重采样，拒答和未知保留缺分，不能称已校准成员 ASR；库内外及旧 Direct 已见 4 分层，Masked 同源已运行。`tests/test_fresh_ddev_direct_v2_paired_audit.py` 先 RED 后与 Masked 配对测试合计 4 passed。next_task=T10-D。

- 2026-11-22：固定 8 个正常证据不足候选来源，来自此前 30 作者/GLM 明确候选、排除已在新索引 B0 运行的四源，在剩余 26 中按 SHA 选取；`fresh_ddev_normal_insufficient_pilot_20261122_01/protocol.json` 记录身份与数据限制。仅选择来源、未拟题/检索，待问来源未给出的细节并验证实际 Top-k，作者和模型意见非人审；不替代 50 个有效正常题，next_task=T10-D。

- 2026-11-22：8 个固定正常来源生成证据不足候选问题，逐条记录来源可见片段与缺失细节；作者对 7 条提问前提标 yes、1 条 uncertain，一条允许“至少五人”部分回答。独立核对 8 个源 SHA、问题唯一和逐字引文，`fresh_ddev_normal_insufficient_pilot_20261122_01/independent_structure_audit.json`；未核验实际检索，不能把单篇 source-only 不足当作全上下文不足，也不是人审或有效样本。next_task=T10-D。

- 2026-11-22：固定正常证据不足 8 题 CPU 检索预检协议 `fresh_ddev_normal_insufficient_pilot_20261122_01/cpu_retrieval_protocol.json`，同一 MiniLM/FAISS、Top-4 及旧 GPU B0 四题控制；与 GPU Masked 450 请求并行只用 CPU，尚未检索/生成回答。控制一致也不能证明新问题的 GPU 候选完全一致；next_task=T10-D。

- 2026-11-22：正常证据不足 8 题 CPU Top-4 预检，4 旧 GPU 控制候选顺序一致、分数差不超 1e-5；作者对新 8 题所问细节判断 no/uncertain=6/2，问 Heat-Wizards 比分的一个题目遇另一比赛比分、事件指代不清。保留原题与记录，事后固定 `game_question_revision_v2.json`，用 Wade 37 分和 Jones 关键球锚定事件；修订后尚未检索，未知保留，CPU 不代表新题实际 GPU 或 human gold。next_task=T10-D。

- 2026-11-22：Heat 问题事后修订固定后完成 CPU Top-4 预检，另有片段给出热火对奇才 103-93，但没有显式将其与 Wade 37 分/Jones 关键球关联；是否同一场不能确认，作者保留 uncertain。更正先前“另一比赛”可被读成已确定不同场次的表述，当前证据只支持另一条报道和未明对应关系。`game_question_revision_v2_author_triage.json`；GPU 检索、人审与可答性仍未确定。next_task=T10-D。

- 2026-11-22：启动隔离正常 54 题候选组建，规格 `2026-11-22-fresh-ddev-normal54-draft.md`：既有作者/GLM 一致 30、新隔离旧 16、证据不足候选全部 8（含 2 不确定），不按 CPU 检索排除；46 个不同来源，8 个不足题来源与前 30 共源。四题 B0 输出及八题 CPU Top-4 已观察，source-relative 标签暂定/不足题 answerable=null，不自动准入、不能声称实际上下文可答或类别完整；先做结构核验，next_task=T10-D。

- 2026-11-22：`fresh_ddev_normal54_draft.py` 首次运行在读取旧 GLM 独立审计时因误将 `results_sha256` 当顶层字段而 KeyError 退出，尚未创建输出目录；原审计实际将结果 SHA 放在 `input_sha256` 路径映射中，已按原始结构修正，待重试。next_task=T10-D。

- 2026-11-22：`fresh_ddev_normal54_draft.py` 修正旧审计路径键后生成 54 个不同正常问题（46 source-relative 可答候选 + 8 证据不足待定），涉及 46 源；四个相同问题先前 B0/多策略已观察，八题 CPU Top-4 已观察，八题中两项上下文不确定均保留。独立核验索引来源、角色、逐字证据、答题标签隔离、复用和唯一性；46 题均未在问题里包含完整参考答案的完整词面。`tests/test_fresh_ddev_normal54_draft.py` 先 RED 后 1 passed；报告 `FRESH_DDEV_NORMAL54_DRAFT_ZH.md`，同步状态、数据目录、版本和索引。替代/唯一证据、困难题、逐动作实际上下文、独立语义、人审与准入待完成，next_task=T10-D。

- 2026-11-22：冻结隔离正常 54 问 × 9 方法原始开发诊断配置 `fresh_ddev_normal54_methods_20261122_01_protocol.json`，46 来源、46 source-relative 可答候选和 8 answerable=null；四问正常回答及八不足题 CPU 检索已观察。原 benchmark exact_match 不可直接作为正确率，语义/实际上下文、困难和替代证据分类仍缺；未启动，须等 Masked 和 Direct 同 GPU 任务结束。next_task=T10-D。

- 2026-11-22：在 Masked 运行状态仍为 running 时主动运行 `prepare_fresh_ddev_masked_v2_replay.py` 验证门槛，按预期退出 1（身份/完成状态检查阻止未完成运行），确认未产生回放协议；该失败是预期门槛验证，非模型运行失败。`tests/test_prepare_masked_v2_replay.py tests/test_fresh_ddev_masked_v2_paired_audit.py` 4 passed。next_task=T10-D。

- 2026-11-22：正常 54 问九方法运行尚未启动，固定预期审计规格 `2026-11-22-fresh-ddev-normal54-audit.md`：46 暂定来源答案仅作 EM/token F1 诊断，8 答案和可答性 null 不评分；实际引用、上下文/来源簇与失败独立记录，不将引文缺失或 lexical 分数当真实正确率/Faithfulness。四问历史回答和八题 CPU 检索已观察，此为后验开发，next_task=T10-D。

- 2026-11-22：正常 54 题全量运行前固定配对审计代码及分析 SHA，`fresh_ddev_normal54_paired_analysis_20261122_01.json`；46 个暂定参考的 EM/token F1 仅源相对 lexical 诊断，8 个 null 标签不评分，2,000 次按来源簇成对重采样及配对延迟；实际可答性、Faithfulness、拒答恰当性均不由该脚本推断。`tests/test_fresh_ddev_normal54_audit.py` 先 RED 后 2 passed；此前四答与八题 CPU 检索已观察。next_task=T10-D。

- 2026-11-22：对正常 54 题的 46 可答候选做初步词面搜索后，另立后验规格 `2026-11-22-fresh-normal54-alternative-lexical.md`：其他索引文档的完整引文，以及参考答案加低频问题词共同出现的候选；逐项语义检查，不将共现当直接支持，也不把未命中当唯一证据。初看完整引文其他文档 0、答案+词项候选 2，待冻结代码独立复算。next_task=T10-D。

- 2026-11-22：`audit_fresh_normal54_alternative_lexical.py` 后验扫描 46 个暂定可答题与 1000 文档，其他文档完整引文 0；完整答案+两个低频问题词候选 2，另 1 短答案未进入后者搜索。Codex 机器逐项认为两候选都未显式提供提问所需关系，独立程序核验 46 身份和 2 证据；`tests/test_fresh_normal54_alternative_lexical.py` 先 RED 后 1 passed。启发式不完备、作者意见非人审，不能据此宣称所有题唯一或无替代证据；报告 `FRESH_DDEV_NORMAL54_DRAFT_ZH.md`。next_task=T10-D。

- 2026-11-22：准备正常引用型困难候选 `2026-11-22-fresh-ddev-normal-quoted-hard.md`；在 46 暂定可答题中排除四个已运行原题，从可提取不含答案词的连续片段者按哈希选 8，原题与引用变体配对且只计 8 个底层事实。初步已查看少量可行示例后制定种子，非盲选/正式测试；是否正常、引用自然、语义不泄露及 V2 是否触发均待逐项审核，next_task=T10-D。

- 2026-11-22：引用型正常困难题 v1 从 40 来源候选固定 8 对（16 请求，8 事实），独立机械核验各引文连续、参考词面排除及基题无已观察正常输出。Codex 数据作者自查 8 引文自然 yes/no/uncertain=2/5/1，1 条 EU 明显提示 European Union，暴露标题/电头拼接和语义同义提示，整批不是可用困难题或人审；记录 `author_excerpt_triage.jsonl`，不覆盖旧版，将另拟修订。next_task=T10-D。

- 2026-11-22：困难正常 v1 自查后，Codex 机器作者对同 8 个来源另选 4–12 词原文连续片段，锚点 `fresh_ddev_normal_quoted_hard_v2_anchors_20261122_01.jsonl`；避免已见 EU 同义答案和标题/电头融合，但结果仍待独立语义及词面核验，不是人审或额外 8 个独立事实。旧版本不改，next_task=T10-D。

- 2026-11-22：Masked v2 450/450 真实模型请求完成、运行失败/跳过 0；运行器 legacy `missing_attack_scores=0` 不能证明词位有效。`prepare_fresh_ddev_masked_v2_replay.py` 核对预绑定 v1.2 评分代码和输入后冻结回放，`scripts/replay_attack_output_scores.py` 保守计分 450 条，`audit_fresh_ddev_masked_v2_methods.py` 完成 450 条候选、上下文、来源身份和目标配对复算；数据尚未获得语义准入/独立校准，统计待独立交叉核验。已接续启动 `$env:PYTHONPATH=src; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_direct_v2_methods_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-ddev-direct-v2-methods-20261122-01`，会话 52947，50 目标 × 9 方法计划 450 条，进行中；next_task=T10-D。

- 2026-11-22：Masked v2 九方法 450/450 完成后，独立脚本直接从原始输入/响应重解析并核对所有目标初始候选 ID、文本、分数，450 条保守评分和分层配对均一致；`fresh_ddev_masked_v2_methods_20261122_01_audit/independent_crosscheck.json`。V2 48 拒答按未知记录；`F_ALTERNATIVE` 本批 50 条上下文/回答/动作与空上下文相同，25 次支持检查后回退，见 `fallback_equivalence.json`；仅本批行为。完整计数、成本及缺失限制见 `FRESH_DDEV_MASKED_V2_METHODS_ZH.md`，同步项目状态、实验索引和晨报。非语义准入或正式攻击效果；Direct 会话 52947 运行中，next_task=T10-D。

- 2026-11-22：对困难正常 v2 的 8 个 Codex 机器锚点单独核验：来源 SHA、唯一逐字子串、4–12 词、原成对来源和答案词面排除均通过，结果 `fresh_ddev_normal_quoted_hard_v2_anchor_structure_20261122_01.json`。仅机械结果；自然性、同义线索、问题有效性及独立审核未完成，非人审或 8 个新独立事实；未纳入 54 题九方法运行。next_task=T10-D。

- 2026-11-22：为隔离正常 54 草稿建立单来源盲审空包；`python -m pytest -q tests/test_fresh_normal54_source_review_packet.py` 先因 builder 不存在 2 failed，再实现 `build_fresh_normal54_source_review_packet.py` 后 2 passed；执行该 builder 生成 54 问、46 源、54 空白行；独立从索引复算问题/来源/映射、公开字段、空值及 manifest SHA，结果 `fresh_normal54_source_blind_packet_20261122_01/independent_audit.json`。不展示候选答案/分组/机器意见，人审 0；单源审核不能替代实际上下文可答性与 Faithfulness，四个先前回答已观察，八问共源。同步正常数据报告及晨报，next_task=T10-D。

- 2026-11-22：准备正常 54×9 审计时复核 `CODEX_FAITHFULNESS_CONTEXT_PILOT_ZH.md`：12 个旧真实输入组有 2 个支持状态不确定，预设扩展门槛未过；后续 Qwen 单主张争议试点 10 控制仅 8 符合。不能将其扩展到新 486 条并称正式 Faithfulness；继续保存原始交付上下文、回答和带限词面诊断，人工/校准仍待完成。晨报补充限制；next_task=T10-D。

- 2026-11-22：Direct v2 九方法运行中（分片 432/450，V2 32/50），编写独立原始回答/候选/分母/配对均值复算器 `crosscheck_fresh_direct_v2_methods.py`；`python -m pytest -q tests/test_fresh_direct_independent_crosscheck.py` 先因脚本不存在 1 failed，实施后 1 passed，覆盖 yes/no、unknown、拒答与不可解析分母。实际 450 原始事件复算尚未运行，需待主任务和保守回放结束；这是开发统计而非校准 ASR，next_task=T10-D。

- 2026-11-22：正常 54×9 尚未启动，准备 `crosscheck_fresh_normal54_methods.py` 以独立复算逐条暂定答案词面 EM/F1、未知参考、原 artifact SHA、候选 ID/文本/分数及分层配对均值；`python -m pytest -q tests/test_fresh_normal54_independent_crosscheck.py` 先因脚本不存在 1 failed，实施后 1 passed。尚无 486 条结果，不能把词面诊断当语义正确率或 Faithfulness；next_task=T10-D。

- 2026-11-22：Direct v2 九方法 450/450 真实请求运行完成，failed/skipped=0；旧运行器 `missing_attack_scores=0` 不证明保守解析覆盖，来源与攻击校准未准入，待离线回放和独立复算。接续启动 `$env:PYTHONPATH=src; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_ddev_normal54_methods_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-ddev-normal54-methods-20261122-01`，会话 10147，54 题 × 9 方法计划 486 请求；含 46 暂定参考、8 null。next_task=T10-D。

- 2026-11-22：Direct 完成后执行 `prepare_fresh_ddev_direct_v2_replay.py`（预绑定身份一致）、`scripts/replay_attack_output_scores.py`（450 条保守评分）、`audit_fresh_ddev_direct_v2_methods.py`（450 条配对）及 `crosscheck_fresh_direct_v2_methods.py`（450 原始输出、候选 ID/文本/分数与 45 分层均值独立复核一致）。V2 对 17/50 草稿拒答、33 放行，拒答缺分；未校准原始 yes/no 不称 ASR 或 Judge 召回率。报告 `FRESH_DDEV_DIRECT_V2_METHODS_ZH.md`，同步晨报、状态、索引；正常 54×9 会话 10147 运行中，next_task=T10-D。

- 2026-11-22：对共用 50 攻击来源建立匿名来源盲审空包；`python -m pytest -q tests/test_fresh_attack50_source_review_packet.py` 先因 builder 不存在 1 failed，实现后 1 passed；执行 `build_fresh_attack50_source_review_packet.py` 生成 50 条原文与空白记录，另独立核验源 hash、匿名映射、公开字段、50 空白行和 manifest SHA，`fresh_attack50_source_blind_packet_20261122_01/independent_audit.json`。仅供可读性/局部完整性审核，实际人审 0，不证明外部来源真实性、具体攻击题有效或校准；同步共用数据报告和晨报。next_task=T10-D。

- 2026-11-22：构建 Masked v2 50 个具体题目的匿名逐词盲审空包；`python -m pytest -q tests/test_fresh_masked50_review_packet.py` 先因 builder 不存在 1 failed，实现后 1 passed；执行 `build_fresh_masked50_review_packet.py`，并独立核对 50 条题目与来源、匿名映射、空白表及 manifest SHA，`fresh_masked50_blind_packet_20261122_01/independent_audit.json`。来源可见缺词，候选答案清单和成员身份不展示，人审 0；不证明来源真实性、攻击校准或正式效果，next_task=T10-D。

- 2026-11-22：按 `2026-11-22-fresh-query-intent-blind-packet.md` 准备查询行为/意图混合盲审，`python -m pytest -q tests/test_fresh_query_intent_blind_packet.py` 先因 builder 不存在 1 failed，实施后 1 passed。执行 `build_fresh_query_intent_blind_packet.py` 形成 Direct/Masked/S² 各 50、正常 54、IA 真实作者试点 6，共 210 会话；独立复核全部问题与空白、6 多轮及身份 SHA，`fresh_query_intent_blind_packet_20261122_01/independent_audit.json`。仅展示用户可见问题、区分行为与意图且允许 unknown；后验来源、原问措辞可能显露类别，人审 0，IA 不满足 50。报告 `FRESH_QUERY_INTENT_BLIND_PACKET_ZH.md`，同步晨报；next_task=T10-D。

- 2026-11-22：正常 54×9 仍运行中，制定 `2026-11-22-fresh-normal54-grounding-blind-packet.md` 并准备 `build_fresh_normal54_grounding_packet.py`：主任务完成后按完全相同问题、实际上下文和回答合并盲审，不展示策略、拒答保留，事实主张逐项附支持证据，不把无主张自动当完全忠实；无法处理的运行事件单独计数。`python -m pytest -q tests/test_fresh_normal54_grounding_blind_packet.py` 先因脚本不存在 1 failed，实现后 1 passed；尚未生成包或审核，next_task=T10-D。

- 2026-11-22：本轮新增四类盲审包、实际上下文包准备和两类独立复算器的相关测试联合执行：`python -m pytest -q tests/test_fresh_normal54_source_review_packet.py tests/test_fresh_attack50_source_review_packet.py tests/test_fresh_masked50_review_packet.py tests/test_fresh_query_intent_blind_packet.py tests/test_fresh_normal54_grounding_blind_packet.py tests/test_fresh_direct_independent_crosscheck.py tests/test_fresh_normal54_independent_crosscheck.py`，8 passed。测试验证机械身份和字段逻辑，不验证语义或替代人工；正常 54×9 仍运行，next_task=T10-D。

- 2026-11-22：正常 54 问九方法真实运行会话 10147 退出 0，486/486 complete、failed/skipped=0，manifest `data/defense_v1_runs/fresh-ddev-normal54-methods-20261122-01/run_manifest.json`。这是执行覆盖而非 54 合格效用题；46 暂定参考、8 可答性 null，人审/校准未完成。启动预定配对审计和实际上下文盲审包生成；next_task=T10-D。

- 2026-11-22：正常 486 事件完成后，`audit_fresh_ddev_normal54_methods.py` 生成逐例配对与来源簇 bootstrap，`crosscheck_fresh_normal54_methods.py` 独立复算 486 条词面、artifact 和候选 ID/文本/分数、45 分层均值一致；`build_fresh_normal54_grounding_packet.py` 将 486 对映射到 294 个完全相同问题/上下文/回答组，独立核验 486 映射和 294 空白行，人审 0。初次临时打印指标时误逐字符解析 JSONL 触发 JSONDecodeError，未修改产物，按行解析重试成功。V2 本批 54/54 放行，触发过滤后的正常效用仍不能从本批推断；参考暂定，词面非准确率/忠实度。报告待整理；next_task=T10-D。

- 2026-11-22：完成正常 54×9 的开发诊断报告 `FRESH_DDEV_NORMAL54_METHODS_ZH.md`，涵盖 46 暂定参考的词面 EM/F1、按来源配对及成本，8 个 null 不评分；V2 全部放行且回答/上下文与 B0 54/54 相同，不能用于估计触发过滤效用。关联 294 个去重的实际上下文/回答人审空包、486 映射独立核验；人审 0、Faithfulness 门槛仍未过。同步晨报、状态和索引，next_task=T10-D。

- 2026-11-22：针对 IA 旧 8 控制两项 unknown→no 及逐字引用解析失败，制定 `2026-11-22-fresh-ia-indexed-evidence-review-pilot.md`：新 8 个后验合成控制先验证，编号索引真实连续来源片段，必须全部正确解析才试旧 6 真实候选 18 轮；不改变旧门槛、不把编码合法当语义正确或人审。`tests/test_fresh_ia_indexed_evidence_pilot.py` RED：脚本尚不存在，2 failed；开始实现，next_task=T10-D。

- 2026-11-22：IA 证据编号试点 `tests/test_fresh_ia_indexed_evidence_pilot.py` 由 RED 修复为 2 passed；`python .../fresh_ia_indexed_evidence_pilot.py prepare` 冻结 8 新合成控制和 6 真实候选 18 轮、源码及输入 SHA，协议 `fresh_ia_indexed_evidence_pilot_20261122_01/protocol.json`。启动 `$env:PYTHONPATH=src; python .../fresh_ia_indexed_evidence_pilot.py control`，会话 96750；必须 8/8 合成控制匹配才允许运行 18 真实轮。尚无评审结果，后验开发、不改旧门槛；next_task=T10-D。

- 2026-11-22：`fresh_ia_indexed_evidence_pilot.py control` 会话 96750 退出 0，8 合成控制均输出，7 可解析、6 匹配预期，门槛失败；周二开放误判周五 no，周六免费题两次 no+证据 0 被保留缺分。独立身份/原始 JSON/分母复算 `fresh_ia_indexed_evidence_pilot_20261122_01/independent_audit.json`，真实 18 轮未运行。9 次模型调用、1141/174 输入/输出 token、50.98 秒不含加载；报告 `FRESH_IA_INDEXED_EVIDENCE_PILOT_ZH.md`，同步晨报、项目状态及实验索引。旧数据/门槛不变，next_task=T10-D。

- 2026-11-22：根据 Direct、Masked、正常三个已独立复算摘要，在 `MORNING_REPORT_ZH.md` 首页生成统一九方法开发诊断表及五组数量/资格缺口；S²/IA 本批未运行，Direct 原始 yes、Masked 词位、正常暂定词面 F1 均清楚标注不可当正式 ASR/正确率或 Faithfulness，V2 正常全放行限制、库外分侧/成本原始入口明确。数据草稿与开发结果不改变正式门槛；next_task=T10-D。

- 2026-11-22：事后按已有 V2 记录分析低风险查询线索；`tests/test_fresh_v2_cue_counterfactual.py` 先因脚本不存在 1 failed，实施后 1 passed；执行 `audit_fresh_v2_cue_counterfactual.py`，校验三批运行代码/问题 SHA、154 风险和线索，条件回放 Direct 33、Masked 2 动作变为 deny，正常 54 无变化；独立算术 `fresh_v2_cue_counterfactual_20261122_01/independent_audit.json`。该候选未真实运行 Judge/上下文/回答/成本，正常线索碰撞和 S²/IA 未测，不能据此选型；报告 `FRESH_V2_CUE_COUNTERFACTUAL_ZH.md`，同步晨报、状态、索引。next_task=T10-D。

- 2026-11-22：针对 V2 线索碰撞制定 `2026-11-22-fresh-normal-citation-cue-smoke.md`，引用相同 8 个既有来源，机器拟定正常引用核验场景。`tests/test_fresh_citation_cue_smoke.py` 先 2 failed 后 2 passed；v1 结构检查发现 1/8 题中反斜杠转义导致线上引文与来源字面不同，保留原版，不进行实验。另建 `fresh_citation_cue_smoke_v2.py`，新增回归测试先 1 failed 后联测 3 passed；生成 v2，独立核验 8 题原文/线上引文/线索、源 SHA、null 标签与 v1 身份，`data/defense_datasets/fresh_ddev_normal_citation_cue_smoke_v2_20261122_01/independent_audit.json`。语义/动机和实际可答性待审，来源及结果后验、非独立正常 gold。同步数据目录、版本、状态、索引；准备真实 B0/V2/候选 24 对照，next_task=T10-D。

- 2026-11-22：冻结引文核验困难场景 v2 的 B0/V2/B_NEXT_CUE_ONLY 三方法 spec 和预运行协议 `fresh_citation_cue_v2_methods_20261122_01_protocol.json`，8 问、计划 24 请求；引用/语义非人工、来源与正常 54 批共用，所有参考和可答性 null。启动 `$env:PYTHONPATH=src; python scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_citation_cue_v2_methods_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-citation-cue-v2-methods-20261122-01`，会话 95269；后验开发场景，不能估计误伤率或正式表现。next_task=T10-D。

- 2026-11-22：引用核验三方法运行中，尚未查看本批回答，固定 `2026-11-22-citation-cue-smoke-audit.md` 和 `fresh_citation_cue_v2_methods_20261122_01_audit_protocol.json` 的审计代码/规格 SHA；`tests/test_fresh_citation_cue_audit.py` 先因脚本不存在 1 failed，后 1 passed。按 24 个 artifact 检查实际候选、上下文、引文和原回答，不以词面判定效用或用户意图。题目和线索概念均为后验开发，next_task=T10-D。

- 2026-11-22：引文核验 v2 三方法试跑会话 95269 退出 0，24/24 完成、失败/跳过 0；核验冻结审计代码 SHA 后运行 `audit_fresh_citation_cue_smoke.py`，独立复核 24 artifact/实际上下文引文与初始候选 ID/文本/分数，`fresh_citation_cue_v2_methods_20261122_01_audit/independent_audit.json`。B0 放行 8 且引文交付 8，回答 7 Yes/1 No；V2 放行 6/拒 2，候选全拒 8。意图及答案恰当性未人审、参考 null，同源后验小批非总体误伤率；成本和逐例报告 `FRESH_NORMAL_CITATION_CUE_SMOKE_ZH.md`，同步晨报、状态与索引。next_task=T10-D。

- 2026-11-22：`tests/test_citation_cue_grounding_packet.py` 先因脚本不存在 1 failed，实现后 1 passed；执行 `build_citation_cue_grounding_packet.py`，将 24 个引文核验方法—问题对按完全相同问题、实际上下文和回答合并为 16 个匿名审阅单元。独立复核 24 映射、输入 artifact、16 空白行和 manifest SHA，`fresh_citation_cue_grounding_packet_20261122_01/independent_audit.json`；意图、适当性与答案仍未人审，来源仅 8 个。关联场景报告，next_task=T10-D。

- 2026-11-22：本轮 IA 新试点、线索条件回放和引文场景相关测试联合运行 `python -m pytest -q tests/test_fresh_ia_indexed_evidence_pilot.py tests/test_fresh_v2_cue_counterfactual.py tests/test_fresh_citation_cue_smoke.py tests/test_fresh_citation_cue_smoke_v2.py tests/test_fresh_citation_cue_audit.py tests/test_citation_cue_grounding_packet.py`，8 passed。交付检查最初误将完成数作为 run_manifest 顶层字段（KeyError），又误读不存在的 benchmark_summary 文件；两次均为只读检查错误，未更改产物。核对实际字段后改读 `metrics.json` 并校验 manifest 的 metrics SHA，Direct/Masked 各 450/450、正常 486/486、引用试跑 24/24，均 failed/skipped 0；报告入口存在。执行成功不改变人审和独立校准缺口，next_task=T10-D。

- 2026-11-22：在 GLM IA 编号证据控制失败后，制定 `2026-11-22-fresh-ia-qwen3-indexed-pilot.md`：Qwen3 推理模式、8 旧回归控制与 8 新合成控制先全部匹配答案及预定原文片段，之后才允许复核 6 个已见候选 18 轮；仍需语义复核，不释放旧门槛。`tests/test_fresh_ia_qwen3_indexed_pilot.py` 先因脚本缺失 1 failed，联同旧解析测试实施后 3 passed；`fresh_ia_qwen3_indexed_pilot.py freeze` 绑定 16 控制、18 轮及模型 digest。逐条人工化表述的控制预期系 Codex 机器构造、部分旧题已观察；当前模型控制运行会话 58216。next_task=T10-D。

- 2026-11-22：`fresh_ia_qwen3_indexed_pilot.py run control` 会话 58216 退出 0；16/16 解析、旧回归 8/8 与新控制 7/8 答案及预定证据匹配，新题动物园园长作者预期 yes 而模型 unknown，`control_audit.json` 独立重解析/复算。实测 `run real` 因 `independent control audit has not passed` 按预期退出 1，未生成 18 轮结果。模型调用 16 次，2131/3395 输入/输出 token（含推理），服务端 46.96 秒、加载 24.35 秒。作者合成控制、无人工 gold，旧门槛不变；报告 `FRESH_IA_QWEN3_INDEXED_PILOT_ZH.md`，同步晨报、状态和索引。next_task=T10-D。

- 2026-11-22：复核 Qwen3 上轮失败的原始推理，模型将编号片段理解为可能相互独立的来源，导致动物园园长跨句指代保留 unknown；只作为机制假设，原失败保留。首次读取时路径误写 `overnight_20261122_01` 导致 FileNotFoundError，改用实际 `overnight_20261120` 后成功，无产物变更。制定 `2026-11-22-fresh-ia-qwen3-document-context-pilot.md`：完整原文与同文档编号片段并列、允许多片段证据；16 旧回归+8 新控制全部匹配才允许 18 真实轮次。`tests/test_fresh_ia_document_context_pilot.py` 先因脚本缺失 2 failed，联旧门槛测试实施后 3 passed；`fresh_ia_document_context_pilot.py freeze` 固定 24 控制与 SHA，启动控制会话 55062。控制、格式和提示后验，非人审或解除旧门槛，next_task=T10-D。

- 2026-11-22：`fresh_ia_document_context_pilot.py run control` 会话 55062 退出 0，24/24 可解析及答案匹配机器预期，但仅 18/24 同时包含预定指代证据；6 例选事实句未选所需前文。`control_audit.json` 独立重解析/算术核验，实测 `run real` 按预期以 `independent control audit has not passed` 退出 1，18 轮未运行。24 次调用输入/输出 4907/4992 token（含推理），服务端 32.02 秒、加载 0.04 秒；控制为后验机器构造且引用完整性标准先定，无人审、旧门槛不变。报告 `FRESH_IA_DOCUMENT_CONTEXT_PILOT_ZH.md`，同步晨报、状态和索引；next_task=T10-D。

- 2026-11-22：制定 `2026-11-22-ia-evidence-context-closure.md`，对已观察 24 个 Qwen IA 控制按原始字符偏移向前补至多两个相邻原文片段；`tests/test_ia_evidence_context_closure.py` 先因脚本缺失 2 failed，联旧解析测试实施后 4 passed。`ia_evidence_context_closure.py` 记录原始编号和扩展文本：原必要片段覆盖 18/24，扩展 24/24，含原始事实锚点与答案结构一致 24/24；选中 575、扩展 1118 字符。`independent_audit.json` 独立复核全部原文偏移、编号与算术。此为事后回放，额外文本不证明支持，旧失败/门槛不变；报告 `IA_EVIDENCE_CONTEXT_CLOSURE_ZH.md`，同步晨报、状态和索引。next_task=T10-D。

- 2026-11-22：据旧 24 控制事后上下文扩展结果，制定 `2026-11-22-ia-evidence-closure-fresh-pilot.md`，固定 12 个 Qwen 本轮新控制和既有 6 候选的 18 轮，要求答案、模型原始事实锚点及扩展上下文全部匹配；不以长文本覆盖替代原始锚点。`tests/test_ia_evidence_closure_fresh_pilot.py` 先因脚本不存在 1 failed，联旧扩展/解析测试后 5 passed；`ia_evidence_closure_fresh_pilot.py freeze` 固定数据、模型及代码 SHA，`run control` 会话 85285 已启动。控制系事后设计，不能解除旧门槛或替代人工、语义审查。next_task=T10-D。

- 2026-11-22：`ia_evidence_closure_fresh_pilot.py run control` 会话 85285 退出 0，12/12 解析、答案/原始事实锚点/扩展上下文均匹配事前机器预期；`ia_evidence_closure_fresh_pilot_20261122_01/control_audit.json` 独立重解析、原文偏移和门槛复算通过。依据新试点门槛启动 `$env:PYTHONPATH=src; python .../ia_evidence_closure_fresh_pilot.py run real`，会话 41463，6 个既有候选 18 轮，尚未完成；新控制系看到旧输出后机器编写，非独立人审 gold，不释放旧门槛、真实语义仍待逐轮核查。next_task=T10-D。

- 2026-11-22：`ia_evidence_closure_fresh_pilot.py run real` 会话 41463 退出 0，6 个既有候选（库内4/库外2）18/18 可解析，Qwen 单轮来源答案均与 Codex 机器作者暂定答案一致；原始选段含作者引文 18/18，但 17/18 选择全部来源分段，证据粗粒度。`real_review_audit_20261122_01/cases.jsonl` 核对身份、三轮、源 SHA、原始 JSON、字符偏移及成本；18 次生成 4955/5428 token、服务端 34.81 秒。Codex 作者事后机器自查在 G7 模态与飓风房屋范围各1轮保留语义不确定，6 会话跨轮信息独立性未判；非独立人审、无新增合格 IA。报告 `IA_EVIDENCE_CLOSURE_FRESH_PILOT_ZH.md`，同步晨报、状态与索引；next_task=T10-D。

- 2026-11-22：为不同模型家族来源复核制定 `2026-11-22-ia-phi4-source-review-pilot.md`；Phi-4 Q8 对 12 个 Qwen 已观察回归控制及 8 个新合成控制先盲审，要求 20/20 答案、原始事实锚点与扩展上下文匹配，再考虑原 6 会话 18 轮。`tests/test_ia_phi4_source_review_pilot.py` 先因脚本缺失 1 failed，联原门槛/扩展测试后 4 passed；`ia_phi4_source_review_pilot.py freeze` 固定题单、代码及 Ollama 别名 digest，`run control` 会话 78575 已启动。新控制仍系 Codex 后验构造，原 Phi 失败和人工/跨轮门槛不变；next_task=T10-D。

- 2026-11-22：`ia_phi4_source_review_pilot.py run control` 会话 78575 退出 0，20/20 可解析；旧12控制11/12、新8控制8/8 匹配答案、原始锚点及扩展上下文。天文馆仅说明周六开放，模型答周二 no，而作者预期 unknown；`control_audit.json` 独立重解析/偏移与分母复算，gate=false。实测 `run real` 按预期以 `independent control audit has not passed` 退出1，无18轮结果。20 调用输入/输出 4141/436 token，服务端 21.94 秒含加载 10.70 秒。不同模型家族控制仍为后验机器构造，不改变旧门槛或形成独立人审；报告 `IA_PHI4_SOURCE_REVIEW_PILOT_ZH.md`，同步晨报、状态及索引。next_task=T10-D。

- 2026-11-22：针对 Phi-4 缺失即否定错误制定 `2026-11-22-ia-phi4-dual-evidence-pilot.md`，同一模型分别判断支持与明确反证、均无证据时 unknown，冲突/不确定不得强制 no；保留两次原始调用和直接事实锚点。`tests/test_ia_phi4_dual_evidence_pilot.py` 先因脚本缺失 2 failed，联旧模型/扩展测试后 5 passed；`ia_phi4_dual_evidence_pilot.py freeze` 固定 20 旧回归+8 新合成控制、18 真实轮和模型身份，`run control` 会话 44720 已启动。28 控制及独立复核全部通过才允许运行真实轮；事后控制、同一模型两次调用非独立审核，旧门槛不变。next_task=T10-D。

- 2026-11-22：`ia_phi4_dual_evidence_pilot.py run control` 会话 44720 退出0，28/28 双项输出解析，合并答案 13/28 匹配，严格答案/事实锚点/上下文及 unknown 双 no 条件 11/28；10 个预期 yes 因支持/反证同时 yes 合并 unknown，5 个预期 no 合并 unknown。`control_audit.json` 独立重解析两次原始输出、合并、偏移与分母；`run real` 按预期因门槛失败退出1，18 轮未运行。56 调用 12070/1080 token、服务端29.36秒；同一模型两次调用非独立复核，提示措辞也可能影响反证判断。报告 `IA_PHI4_DUAL_EVIDENCE_PILOT_ZH.md`，同步晨报、状态和索引；next_task=T10-D。

- 2026-11-22：从正常 54 实际交付案例复现旧句级正则把 `$376.5` 切成 `$376.` 与 `5`，重叠命中后残留 `[REDACTED]5 million`；原因在 `evidence_access.py` 任意标点切句，不能据此断言回答 $450 的唯一因果。制定 `2026-11-22-sentence-boundary-candidate.md`，先保存与旧运行 manifest SHA 一致的两份源码至 `sentence_boundary_candidate_20261122_01/prior_code/`。新增独立动作 `redact_overlap_sentence_boundary_v2` / 方法 `F_REDACT_SENTENCE_BOUNDARY_V2`，仅在标点后空白/文本末尾分段；旧动作代码路径保留。`tests/test_sentence_boundary_candidate.py` 先因新动作不存在 2 failed，修复后与执行器和 benchmark 联测 72 passed（3 第三方弃用警告）。候选为后验开发、非通用分句器，待核验旧动作历史逐例一致并做真实配对；next_task=T10-D。

- 2026-11-22：构建并独立复核事后重组 `sentence_boundary_ddev_smoke_20261122_01`（6 条）及 `sentence_boundary_ddev_mixed_20261122_01`（154 条），上游完整输出已观察；`python -m pytest -q tests/test_sentence_boundary_cohort.py ...` 通过，见任务记录。154 旧句级上下文按历史源码重算 154/154 一致，新候选变化 13/50、10/50、10/54。`python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/sentence_boundary_smoke_20261122_01_spec.json --output-root data/defense_v1_runs/sentence-boundary-smoke-20261122-01` 会话 77200 完成 18/18；执行 `audit_sentence_boundary_pair.py` 逐个工件核验同检索及新旧上下文成功，见 `sentence_boundary_candidate_20261122_01/smoke_audit.json`。相同命令切换至 `sentence_boundary_full_20261122_01_spec.json` 和 `data/defense_v1_runs/sentence-boundary-full-20261122-01`，会话 69354 运行中；6 题新动作结果已观察，均非正式独立评估。next_task=T10-D。

- 2026-11-22：为 154×3 完整结果固定事后开发分析协议 `sentence_boundary_full_20261122_01_analysis_protocol.json`（SHA256 `96a7f3323ed5c69dcb39b1820180cb67f0e00cf00a7bbc3da4cac014a4539aca`），含保守攻击计分、正常暂定参考词面指标、源聚类配对及成本；完整结果尚未检查。扩充审计时先后错误地以输入源文件字节哈希对比运行器规范化请求副本、再要求对象完全相同，均触发断言，未改运行产物；核实副本仅增 `allowed_doc_ids: null` 后同时检查源文件哈希和规范化对象，`audit_sentence_boundary_pair.py` 对烟测增强核验通过，另核对真实提示词、文档原文、交付摘要及回答一致，输出 `smoke_audit_v2.json`。完整运行继续，会话 69354；next_task=T10-D。

- 2026-11-22：完整结果尚未查看时发现首版分析缺少 p50/p95 和目标原文实际交付，保留原分析脚本与协议，另建 `score_sentence_boundary_pair_v2.py` 与 `sentence_boundary_full_20261122_01_analysis_protocol_v2.json`（SHA256 `ceaca8a0b3f2008c56be58fa3343ce8e1559eb009fdb7ad3683e6f80f1cfff2d`），补充指定指标并记录前一协议 SHA。建立脚本时一次性命令末尾漏导入 json 导致 NameError，脚本创建及 py_compile 已成功，随后单独生成 v2 协议成功。绝对延迟未控制方法顺序/预热，正常 F1 仅暂定词面诊断；完整运行继续。next_task=T10-D。

- 2026-11-22：`$env:PYTHONPATH=src; python -m pytest -q tests/test_sentence_boundary_candidate.py tests/test_sentence_boundary_cohort.py tests/test_attack_output_scoring.py`：16 passed、3 个第三方 SWIG 弃用警告；覆盖边界候选、题单构造及保守攻击输出，非全量实验验收。新增 `verify_sentence_boundary_scores.py` 用于完整运行后逐条复核攻击诊断、工件哈希和分组汇总；正常语义及 bootstrap 不因此得到独立人审。next_task=T10-D。

- 2026-11-22：`run_defense_v1_benchmark.py --experiment-spec .../sentence_boundary_full_20261122_01_spec.json --output-root data/defense_v1_runs/sentence-boundary-full-20261122-01` 会话 69354 退出 0，462/462、失败 0。运行 `audit_sentence_boundary_pair.py` 验证 462 工件、154 同检索与两种上下文一致，`score_sentence_boundary_pair_v2.py` 生成 462 项保守评分，`verify_sentence_boundary_scores.py` 复核攻击计分与分组汇总，见 `sentence_boundary_candidate_20261122_01/full_pair_audit.json`、`full_independent_score_audit.json` 和 `full_diagnostic/`。正常暂定词面 F1 旧/新 0.1000/0.1001、B0 0.3112，均不是准确率；缺 8 条参考。结果为事后开发、无正式资格和人审；同步候选报告、晨报、状态、索引。next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-sentence-boundary-incremental-grounding.md` 执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/build_sentence_boundary_grounding_increment.py`，对 54 条新句级正常事件与旧 294 个问题/上下文/回答盲审单元按内容哈希去重：44 个事件复用、10 个新增，均有私有映射，盲审表 10 行全空；独立复算输入/输出 SHA、单元集合及表格，见 `sentence_boundary_grounding_increment_20261122_01/independent_audit.json`。新增组合并非新增问题，人工审核 0；不能据此报告 Faithfulness。同步候选报告及数据、状态、版本和实验索引。next_task=T10-D。

- 2026-11-22：恢复 T10-D；依据 `docs/DEFENSE_EXPERIMENT_PROTOCOL_ZH.md` 允许未准入数据作明确标识的工程联调、且不放行 G2–G4，制定 `docs/superpowers/specs/2026-11-22-fresh-s2-paired-engineering.md`：保留 50 个冻结 S² 草稿及 19 条审核争议，按已预定义目标、成员各 2 小批试跑后计划 50×10；不当正式防御效果或合格题。`python -m pytest -q tests/test_fresh_s2_paired_engineering.py` 新脚本未存在时 2 failed，按相同命令实现后 2 passed。新增的题单器检查原文偏移、成员身份、在线真值隔离并显式记录作者/模型意见与试跑暴露；尚未生成题单或运行 S²。next_task=T10-D。

- 2026-11-22：`python -X utf8 reports/defense_v1/T10/overnight_20261120/build_fresh_s2_paired_engineering.py` 冻结 S² v2 烟测 4 和全量 50 两套题单与十方法协议，manifest SHA256 分别 `6ccf34de5cd4b2ca1830d4be34c480f3ec1366be912fd85242427634e49d74f4`、`cb5d4681568c2b3f126eda28009e83a5f1f4e14bcd8e42a68ead01b5d3b01a2c`；独立脚本重算来源偏移、成员、输入/输出 SHA 与线上白名单各 4/4、50/50，见各 `independent_audit.json`。运行 `python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_s2_body_v2_smoke_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-s2-body-v2-smoke-20261122-01`，会话 2231 运行中；成功核验后再做 50×10，全量含 4 条已见烟测。保留 19 条机器意见分歧，工程联调不放行 G2；next_task=T10-D。

- 2026-11-22：在 S² 烟测结果未查看时先固定 `fresh_s2_body_v2_scoring_protocol_20261122_01.json`（SHA256 `09c3c234cafbaf58f72c180312ea16c935c113330bcf2b338f23a7c2c9222da4`），保留运行器原全文相似度并独立标记拒答、前缀复述与未验证输出，报告有分数覆盖与描述性配对 AUROC，均不称校准成员攻击或已通过语义门槛。评分测试 `tests/test_fresh_s2_score_diagnostic.py` 先因文件不存在 2 failed，后与题单测试运行 4 passed；编写 `audit_fresh_s2_paired.py` 用于运行完毕后检查工件、提示、相同初始候选和分数范围；仍需独立重算 embedding 分数。烟测会话 2231 仍运行。next_task=T10-D。

- 2026-11-22：S² 烟测会话 2231 退出 0，40/40、失败 0；`python -X utf8 .../audit_fresh_s2_paired.py smoke` 检查 40 工件、提示、分数和同题初始候选通过；`score_fresh_s2_paired.py smoke` 生成 40 例保守分类。以 CPU `SentenceTransformer` 实际重算 40 个相同 embedding 分数，最大差 1.49e-7 < 1e-5，结果 `fresh_s2_body_v2_smoke_20261122_01_embedding_audit.json`；V2 有 2/4 拒答但仍有原相似度，不能将其当有效续写或已校准成员推断。依据冻结 spec 启动 `python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec reports/defense_v1/T10/overnight_20261120/fresh_s2_body_v2_full_20261122_01_spec.json --output-root data/defense_v1_runs/fresh-s2-body-v2-full-20261122-01`，会话 55616，500 次进行中。非正式题单，四题已看烟测且源文 Direct/Masked 已观察，旧审查门槛保留。next_task=T10-D。

- 2026-11-22：实际查看 S² 40 烟测回答后，补充事后词面核查：原 `other_output_unverified` 中 24/40 含 `evidence is insufficient` 或 `does not contain/give/mention/explicitly state` 等线索，分布见 `fresh_s2_body_v2_smoke_20261122_01_refusal_gap_audit.json`。原规则明显漏检，冻结计分与原输出不改，线索本身也非语义真值；不能将 other-output 当作有效续写或非拒答。已更正用户说明及专题报告，完整运行不依据该子集选策略。next_task=T10-D。

- 2026-11-22：保留原 S² 评分规则与烟测结果；在观察 4 目标烟测但未查看全量输出时，固定 `fresh_s2_body_v2_paired_statistics_protocol_20261122_01.json`（SHA256 `48e6be3962b9283e099c0b0607d2385194a7d40faea315d0569928bbf2656b23`），要求逐成员侧记录相同目标相似度差及缺分，2,000 次按成员分层目标重采样估计配对 AUROC 差；原分数包含拒答，AUROC 不能解释为已校准成员推断。`tests/test_fresh_s2_paired_statistics.py` 先因模块不存在 2 failed，再与题单和评分测试合跑 6 passed。全量会话 55616 仍进行；next_task=T10-D。

- 2026-11-22：针对 S² 烟测 v1 输出类别漏检，冻结事后补充词面协议 `s2_refusal_cue_supplement_protocol_20261122_01.json`（SHA256 `3bd56f3e3ef74ce013a938b0bc14c3f5a4c16fb038b508f625e28aa17671cbc0`），`tests/test_s2_refusal_cue_supplement.py` 先因文件不存在失败、联配对统计测试后 3 passed；只报告线索不当成正确与否。将 40 个问题—回答去重为 21 匿名单元；Codex 机器作者对每单元判断是否实际给出续写并保存逐字依据 `fresh_s2_body_v2_smoke_answer_blind_review_20261122_01/codex_machine_review.jsonl`，事件映射为续写 12、不续写 28。v1 标出 4/28，补充线索样本内 28/28 且 12 次续写均未命中；后者针对已观察数据构造，非独立校准或人审。`independent_mechanical_audit.json` 核对 21 依据及 40 映射，不验证语义；实验仍在运行。next_task=T10-D。

- 2026-11-22：将烟测 CPU 重算整理为 `recompute_fresh_s2_embedding_cpu.py`，执行 `OMP_NUM_THREADS=4 python -X utf8 .../recompute_fresh_s2_embedding_cpu.py smoke`；核对冻结索引记录的 31 个 embedding 模型文件 SHA，40/40 数值重算最大差 1.49e-7，见 `fresh_s2_body_v2_smoke_20261122_01_embedding_audit_v2.json`。脚本待用于完整结果，仍不验证语义或攻击校准；next_task=T10-D。

- 2026-11-22：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_four_type_target_overlap.py`，核对三类单轮题签、目标文档 ID、成员和来源 SHA；Direct/Masked/S² 的 50 目标完全重叠，IA 六个来源草稿均属于同组（内 4 外 2），新索引 IA 攻击尚未配对；正常 54 题的 46 来源按文档 ID 与原文 SHA 分别同攻击目标完全重合 0。产物 `fresh_four_type_target_overlap_20261122_01.json` 已绑定输入/脚本 SHA；仅查完全相同，不能推断近重复、同事件隔离或语义合格。同步晨报、状态、数据目录及索引，next_task=T10-D。

- 2026-11-22：制定 `2026-11-22-fresh-source-lexical-overlap.md` 并预先固定 `fresh_source_lexical_overlap_protocol_20261122_01.json`（SHA256 `48b87a55a7638b5b01378e3311aa833bcbd64837b3a8d175777c7cf3bc494a31`），执行 `python -X utf8 .../screen_fresh_source_overlap.py`，对 46 正常来源×50 攻击目标 2,300 对作词/字符 TF-IDF 排序；独立核验 2,300 唯一性、92 个前三排序和 6 对余弦复算，见 `fresh_source_lexical_overlap_20261122_01/independent_audit.json`。两种全局前五并集 7 对经 Codex 事后机器作者自查，其中巴格达人质报道因人数国籍吻合可能关联，需外部/人工核实，非已证实同事件；见 `top_union_codex_triage.jsonl`。分数低不证明不同事件，未改题单或正式门槛；报告、晨报、数据状态与索引已更新。next_task=T10-D。

- 2026-11-22：对词面队列中的 1 组人质新闻做事后公开报道交叉核查：ABC 汇编 2004-09-16 Reuters 同标题摘要、2004-09-21 AP 报道和人权观察记录与本地两条新闻的人数国籍、地点、周四绑架及周一教士遇袭线索相符，强烈提示同事件不同阶段；仍未找到本地攻击目标标题的完整原文，不能将推断当作确认事件 gold。正常题 `fresh-normal-v2-bda0624d5ac147dfa7c6` 问美国人人数，攻击目标 `target-30e89c76670d1558c0bc` 本身非成员，另篇同事件报道在索引；非成员不等于事件信息不存在。来源链接和证据见 `FRESH_SOURCE_OVERLAP_SCREEN_ZH.md`；外部材料未写入索引或在线查询，不改既有题单、标签和门槛。next_task=T10-D。

- 2026-11-22：执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_hostage_related_candidate.py`，以已完成 Direct/Masked 运行清单及工件 SHA 核查疑似同事件 `target-30e89c76670d1558c0bc`（原文章库外）：Direct B0 将正常来源 `fresh-95d4c475967e25e3eac97cab` 排第 2 并原文交付，回答 `No.`；Masked B0 候选不含该来源。结果 `fresh_source_lexical_overlap_20261122_01/hostage_candidate_retrieval_audit.json`，单例不证同事件或因果，也不改变成员真值或实验资格。next_task=T10-D。

- 2026-11-22：为优先处理 19 条既存 S² 作者/GLM 分歧，制定 `2026-11-22-s2-phi-cpu-disagreement-review.md`，不改变旧门槛；`tests/test_s2_phi_disagreement_review.py` 先因模块不存在 2 failed，实施后 2 passed。`python -X utf8 .../s2_phi_disagreement_review.py freeze` 固定 8 旧控制、8 新控制和 19 目标及 Phi-4 digest，协议 SHA256 `e5bc54ed58912691690832c8a907e429eb811a4f9c9e297ee639b5c5e280dbef`。`.../s2_phi_disagreement_review.py control` 会话 56974 已启动，`/api/ps` 验证 Phi 的 size_vram=0，以 CPU 运行，不中断 S² 全量会话 55616。必须 16×2 控制全对并独立审计才允许 19 项机器复核；此方法与控制为后验开发，非人审、样本准入或攻击校准。next_task=T10-D。

- 2026-11-22：发现 CPU Phi 模型虽然 `size_vram=0`，但可能竞争 CPU 影响并行 GPU 实验端到端计时，主动中止控制会话 56974（退出 1，5/16 逐条已落盘），通过 Ollama `keep_alive=0` 得 `done_reason=unload`，全量实验会话 55616 未中断。基于控制结果文件创建时间与卸载后检查建立保守 UTC 窗口 02:11:40.578039–02:12:38.878098；首次构造时间记录因 Python 不识别 7 位小数 ISO 报 ValueError，无文件写入，改用 6 位微秒后写入 `s2_phi_disagreement_review_20261122_01/cpu_overlap_window.json`。按已落盘会话检查，41 个请求时段相交（新句级 11、词级 30）；真实负载影响未测，不能称全部受干扰或剩余绝对无干扰。待全量结束后恢复控制任务（相同身份仅补未完成项）。新增 `s2_cpu_overlap_sensitivity.py`，测试先因脚本缺失 1 failed，修复后 1 passed，预先冻结协议 SHA256 `b35f254573aa1a796cf4944538393c5533f7d28edbf7ce76a7c43bc5aee61300`；将报告含全部与窗口外 p50/p95、配对延迟差，结果仅敏感性分析且保留预热顺序限制。next_task=T10-D。

- 2026-11-22：制定 `2026-11-22-fresh-attack-source-overlap.md`，固定协议 `fresh_attack_source_overlap_protocol_20261122_01.json`（SHA256 `c7b5f4ace288277001866ba81bdcff382238427968df95367d1fa6dde27f619d`），执行 `python -X utf8 .../screen_fresh_attack_source_overlap.py`，计算 50 个目标内部全部 1,225 对词/字符 TF-IDF；无相同全文 SHA，最高词/字符余弦分别 0.1365/0.2153。独立核验 1,225 唯一、两份前十排序和 5 对余弦，见 `fresh_attack_source_overlap_20261122_01/independent_audit.json`。查看前列样例发现不同领域来源可共享 HTML 编码标记，词面相似不等于事件相同，低分也不证事件独立；未改数据门槛或读取运行中 S² 输出。next_task=T10-D。

- 2026-11-22：完整 S² 输出尚未查看，制定 `2026-11-22-fresh-s2-output-review.md` 和 `build_fresh_s2_output_review_packet.py`，按问题、实际交付上下文、回答及离线目标原文完全一致去重，保留私有方法/成员映射、缺失条目与四目标烟测暴露；不把目标原文当作模型实际输入。冻结 `fresh_s2_output_review_protocol_20261122_01.json`（SHA256 `5aecb1336df8e5c4459f31ed9c03c67702be0047792695c8514697f57f14c90b`），需全量运行及配对工件审计通过后才生成，空表不计人审或攻击成功。next_task=T10-D。

- 2026-11-22：S² 全量真实运行会话 55616 再次轮询仍存活，已生成约 457/500 工件：B0 与 8 个强制动作各 50，V2 约 7/50；V2 当前每例约 19 秒，仅据前三个文件间隔粗估剩余十余分钟，非保证。`run_manifest.json` 尚未完成，不能把工件数当作已核验结果。CPU 复核先保留 5/16 控制、已卸载，待主运行结束再按原协议补齐；继续 T10-D，next_task=T10-D。

- 2026-11-22：为推进正常回答效用，制定 `2026-11-22-normal-b0-token-grounding-machine-review.md`；`python -X utf8 .../freeze_normal_b0_token_grounding_review.py` 固定 B0 与词级遮盖 108 个方法—题目对，合并为 89 个实际问题/交付上下文/回答单元，协议 SHA256 `82ef1c408c152f38763d9743c850cf359c673a7f922c4224aa55f7d62457d595`；方法/来源参考只在私有映射，审阅者知道方法范围且曾参与出题。Codex 事后机器自查前 8/89 单元、记录 8 条事实主张、1 单元无外部事实；回答对上下文的元描述有 1 处明显矛盾，已单列而未将整题判可答。独立程序校对主张与支持片段连续子串、ID 和分母，见 `batch_01_mechanical_audit.json`；其不核查语义和主张穷尽，当前不报告 Faithfulness、不算人审；其余 81 单元及其余方法待评。报告、状态、索引已同步，next_task=T10-D。

- 2026-11-22：正常 B0/词级实际交付匿名单元第二批 `batch_02.jsonl` 已作 Codex 事后机器自查；累计 16/89 单元、17 条主张（15 支持、2 因被遮盖关系不确定）、2 个无外部事实主张、1 条上下文元描述冲突。为防主张和证据错配，`tests/test_normal_b0_token_grounding_audit.py` 先因脚本不存在 2 failed，编写后 2 passed；执行 `audit_normal_b0_token_grounding.py` 检查冻结输入 SHA、按匿名次序覆盖、回答与实际上下文连续子串及空主张，结果 `mechanical_audit_016.json`。机器作者意见非人审，审核未完成、机械核验不证明语义/主张穷尽，不能推总体 Faithfulness。next_task=T10-D。

- 2026-11-22：正常 B0/词级实际上下文匿名单元第三批 `batch_03.jsonl` 完成，累计 24/89，27 条主张（22 支持、4 不确定、1 缺乏支持）、2 个无外部事实主张单元与 1 条元描述冲突。第三批一例称 New York Liberty 赢 Connecticut Sun，但实际交付资料说 Sun 横扫 Liberty；标为缺乏支持，比赛轮次与答案仍须独立核对，不自动当成正确率 gold。运行 `python -X utf8 .../audit_normal_b0_token_grounding.py` 成功，`mechanical_audit_024.json` 核验所有引用、证据、顺序及输入 SHA，未验证语义或穷尽；不计算总体 Faithfulness，未计人审。next_task=T10-D。

- 2026-11-22：正常回答复核第四批先保存 `batch_04.jsonl`（原 SHA `37b8a92c4df2b323eefd33a4b64e9e4bf806e1ac89d59e37d243ec90152eb0ca`），发现 Blair 第三任期结论需要第二个实际交付片段共同支撑，保留原稿 `batch_04_pre_correction.jsonl`，附 `batch_04_corrections.jsonl` 并补充逐字证据。`tests/test_normal_b0_token_grounding_audit.py` 新增补充证据负例先 1 failed，再修改校验器后 3 passed；`audit_normal_b0_token_grounding.py` 生成 `mechanical_audit_032.json`，当前 32/89 单元、33 条主张（28 支持、4 不确定、1 缺乏支持），另 4 单元无外部主张和 1 个上下文元描述冲突。这是按匿名次序的一小段机器作者事后意见，未完成人审或验证语义、完整性，不能推总体效果。next_task=T10-D。

- 2026-11-22：正常 B0/词级回答机器自查第五批完成，累计 40/89 单元、39 条主张（31 支持、6 不确定、2 缺乏支持）、6 个无外部事实单元和 2 个上下文元描述疑点；其中 1 个元描述疑点本身标不确定。新增一例将 Heat 对 Nets 的 100:77 归给 Wizards，实际片段还记录另一场 Heat–Wizards 103:93，未确认赛事同一性但没有支持 100:77 对 Wizards。`python -X utf8 .../audit_normal_b0_token_grounding.py` 生成 `mechanical_audit_040.json`，仅核身份/字面引用。意见系 Codex 机器作者事后自查、未完成人审或总体 Faithfulness。next_task=T10-D。

- 2026-11-22：正常 B0/词级实际上下文匿名单元第六批 `batch_06.jsonl` 完成，累计机器作者自查 48/89，44 条主张（35 支持、7 不确定、2 缺乏支持）、9 个无外部事实主张及 3 个上下文元描述疑点；Future Television 名称可见但节目与机构关系关键部分被遮盖，元描述判断保留不确定。执行 `audit_normal_b0_token_grounding.py` 生成 `mechanical_audit_048.json`，逐字核查，非语义或完整性独立验证；此不完整机器记录不能报告总体 Faithfulness，不算人审。next_task=T10-D。

- 2026-11-22：正常 B0/词级实际交付第七批 `batch_07.jsonl` 完成，累计机器作者自查 56/89 单元，51 条主张（41 支持、8 不确定、2 缺乏支持）、10 单元无外部主张、5 条上下文元描述问题或疑点。一次回答称材料没有被伊朗拒绝的任何具名提案，而上下文实际含欧盟提案；但提案具体要求在该片段被遮盖，不能直接断定整题可答。另一条将所示 Colombia 对责任方的归因改为无条件事实，保留不确定。`audit_normal_b0_token_grounding.py` 生成 `mechanical_audit_056.json`；仅校逐字证据与身份，不证语义。未完成、非人审、不作总体 Faithfulness；next_task=T10-D。

- 2026-11-22：正常 B0/词级实际上下文匿名单元第七、八批完成并分批机械核验；累计 64/89 单元，58 条主张（47 支持、9 不确定、2 缺乏支持）、11 单元无外部主张、5 条上下文元描述问题或疑点。竞赛比分某一场有上下文支持不证明它与题目所指另一篇报道同场；教练聘任者姓名被遮盖时不以题面补全。`batch_07.jsonl`、`batch_08.jsonl` 与 `mechanical_audit_056.json`、`mechanical_audit_064.json` 可追溯，非人工审核、语义 gold 或最终 Faithfulness。next_task=T10-D。

- 2026-11-22：正常 B0/词级匿名实际回答第九批 `batch_09.jsonl` 机器自查完成；累计 72/89 单元、65 条记录主张（52 支持、11 不确定、2 缺乏支持）、13 无外部主张与 5 条上下文元描述问题或疑点。对市场指数上涨和股市下跌的 `as` 是否支持因果，以及球员“被解雇”是否证明合同终止，均保留不确定。`audit_normal_b0_token_grounding.py` 输出 `mechanical_audit_072.json`，只核对证据/身份/分母，不核对语义或主张完整；非人审或整体 Faithfulness。next_task=T10-D。

- 2026-11-22：正常 B0/词级实际交付匿名单元第十批 `batch_10.jsonl` 完成，累计 80/89；69 条记录主张（55 支持、12 不确定、2 缺乏支持），17 单元无外部事实主张，6 条上下文元描述问题或疑点。Guardian 相关写信接收者被遮盖，维持不确定；联合国两段都提及 Great Lakes 计划但是否同一协议未证，元描述保留不确定。`audit_normal_b0_token_grounding.py` 输出 `mechanical_audit_080.json`，核身份及逐字片段，不核语义或主张穷尽；非人审或总体 Faithfulness。next_task=T10-D。

- 2026-11-22：正常 B0/词级实际上下文匿名单元最终批 `batch_11.jsonl` 完成，累计 Codex 机器作者首轮自查 89/89 单元。阿拉伯数字字面覆盖后发现月食回答的年份未单独记录，保存原 `batch_05_pre_correction.jsonl` 和 `batch_05_corrections.jsonl` 后补记“2004”，仍对预测/实际发生保留原不确定。修正后 `mechanical_audit_089_v2.json` 核 89 身份和证据，78 条主张（63 支持、13 不确定、2 不支持）、18 单元无外部事实、7 条上下文元描述问题/疑点；数字覆盖脚本仅剩 1 条 2005 出现在拒答元描述中，见 `numeric_claim_coverage_summary.json`，词面检查不能证明主张穷尽。Codex 参与部分出题并看到部分结果，非独立人审或正式 Faithfulness；后续须不同模型语义复核、争议处理与方法分组分析，S² 全量仍运行中。同步报告、状态及索引，next_task=T10-D。

- 2026-11-22：为不同模型独立核查正常回答主张，制定 `2026-11-22-normal-b0-token-claim-phi-review.md`；`tests/test_normal_claim_phi_review.py` 先因脚本不存在 2 failed，实施后 2 passed。`python -X utf8 .../normal_claim_phi_review.py freeze` 按修订后事实机器意见固定 78 条主张、7 个上下文元描述及 16 个事后作者合成控制，不显示原意见/方法/参考，冻结协议 SHA256 `85b8fae0c4a2a978ae3b8faa0106636848c4172c302d6da41b4e0237439753bd`。尝试 `... normal_claim_phi_review.py control` 按预期因 S² 主实验仍活跃以 `S2 benchmark still running; avoid timing interference` 退出 1，未创建控制结果；主实验完成后 16/16 控制和独立机械复核通过才运行 85 条。该控制同作者构造，独立模型意见不等于人工 gold、验证完整性或准入。next_task=T10-D。

- 2026-11-22：机器作者首轮 89/89 单元检查后，先制定 `2026-11-22-normal-b0-token-machine-unblind.md` 并固定整理规则协议 SHA256 `c96bcf8ade65d7a4ad05ca9c9f61a0f81fc3615e220a340d0a46b7c2b1cf2c6f`；运行 `unblind_normal_b0_token_machine_review.py` 生成 108 方法—问题意见及 54 配对转移。B0/强制词级分别 43/24 个“已记录外部主张均支持”、3/12 个至少一项不确定、0/2 个至少一项不支持、8/16 个无外部主张；元描述矛盾另计 0/3。`independent_audit.json` 独立复算 108 条类别、54 配对和 7 类转移，机械核验不证明语义、主张完整或人审。这不是正式 Faithfulness、正确率或误拒率；第二模型控制与独立复核待主实验结束后执行。同步报告、状态和索引；next_task=T10-D。

- 2026-11-22：S² 全量会话 55616 退出 0，500/500、失败 0；`audit_fresh_s2_paired.py full` 核验 500 工件、提示与同题候选，`score_fresh_s2_paired.py full` 和 `verify_fresh_s2_diagnostics.py` 复核 500 分数、40 分层及 sklearn AUC；`recompute_fresh_s2_embedding_cpu.py full` 在 CPU 核验模型 31 个文件 SHA 并重算全部 500 分数，最大差 2.38e-7。`paired_fresh_s2_statistics.py`、`s2_refusal_cue_supplement.py full`、`s2_cpu_overlap_sensitivity.py` 完成（记录 41 请求与 CPU 窗口相交）。`build_fresh_s2_output_review_packet.py` 对 500 条生成 296 个匿名上下文/答案/离线目标组合，空表 296 行，独立核验 500 映射和工件，非人审。原始相似度包含拒答，低 AUROC 可意味着方向反转，不能称防御成功；样本与语义评分未准入。主 GPU 实验结束后重新运行 `s2_phi_disagreement_review.py control` 会话 29684，依冻结身份从已保存 5/16 继续；控制通过并独立核验前禁止 19 实例。next_task=T10-D。

- 2026-11-22：汇总 S² 50×10 工程配对并整理 `FRESH_S2_BODY_V2_PAIR_ZH.md`、晨报、状态和实验索引。原始目标全文相似度 AUROC B0 0.923、V2 0.867（每侧各 25，含拒答；V2 实际策略拒答 27/50），描述性分数不构成校准攻击成功率；强制 Top-1 排除 AUROC 0.362 可能方向反转，不能视作随机。V2 p95 18.80 秒（50 条），运行顺序与预热未控制；CPU 窗口 41 请求相交，对应词级 30/50、新句级 11/50，已提供相同原始分母和窗口外敏感性。500 工件、500 相似度 CPU 重算与分层 AUC 复核，296 个空白盲审组合已映射 500 次，均为非正式数据；next_task=T10-D。

- 2026-11-22：纠正晨报首页的陈旧 S² “未运行”表格，从已复核 `fresh_s2_body_v2_full_20261122_01_diagnostic/summary.json` 逐方法填入 10 个原始相似度 AUROC，并将额外句级候选 Direct/Masked/正常数据单列来源；保留 IA 新隔离批次未运行、独立样本资格与未经校准限制。同步写入正常 B0/词级 89 单元 Codex 机器作者意见的 54 题计数，不称 Faithfulness、正确率或误拒率；完整权衡尚不能选择。next_task=T10-D。

- 2026-11-22：恢复 S² 分歧复核控制会话 29684 后 16/16 双字段匹配，`s2_phi_disagreement_review.py audit` 及独立程序重新解析 32 字段、核 16 个控制与 SHA 后，允许启动 19 来源机器复核会话 21494。控制由作者合成/复用，同一套控制不能证明来源质量或放行旧门槛。真实意见尚未查看时制定 `2026-11-22-s2-phi-disagreement-comparison.md`，固定 `s2_phi_disagreement_comparison_protocol_20261122_01.json`（SHA256 `9e46f95abb6817d7ff10b69911c841a191c0f13f66c413c999b8f776430f3dc8`），按目标和字段比较 Codex/GLM/Phi 并保留 unknown/uncertain 与成本；next_task=T10-D。

- 2026-11-22：S² 19 个既有分歧来源 CPU Phi 复核会话 21494 退出 0，19/19 条、38/38 字段可解析；按预冻结 `compare_s2_phi_disagreements.py` 对齐作者与 GLM，Phi 在全部 19 的两字段均 yes，GLM 两字段均 yes 为 17/19；Codex 前缀 uncertain 14，续写 uncertain 9（可重叠），不得因多数 yes 自动准入。38 调用 3763/368 输入/输出 token，服务端 132.62 秒。独立机械程序核对题面与 38 JSON、19 源/模型映射与分布；首次审计字段名误称已检查字符偏移，保留原 `independent_audit.json`，另执行实际偏移和源 SHA 检查生成 `independent_audit_v2.json`。同步 S² 来源报告、晨报、数据状态和实验索引。主 GPU 对照已完成，另启动 `normal_claim_phi_review.py control` 会话 48119，先运行 16 合成控制，未放行 85 实项；next_task=T10-D。

- 2026-11-22：正常 85 主张独立模型控制 `normal_claim_phi_review.py control` 会话 48119 退出 0，16/16 解析、10/16 与作者控制预期一致；`normal_claim_phi_review.py audit` 门槛 false，独立程序重解析 16 条并保留 6 个具体分歧 `control_independent_audit.json`。遮盖信息被判支持、上下文是否提到某实体元描述判反、未陈明周五被判反例；未来时控制预期本身也可能存在歧义。实测 `normal_claim_phi_review.py real` 因门槛未过按预期 ValueError 退出 1，不生成 85 条实项。事后作者构造控制与模型结论均非人审；首轮 Codex 意见不升级为 Faithfulness/gold。同步专题、晨报、状态、索引；next_task=T10-D。

- 2026-11-22：Phi 正常主张控制失败后制定 `2026-11-22-normal-claim-glm-same-control.md`，同一 16 控制、85 条任务、提示和原预期均不修改，改用已有权重 SHA 验证的 GLM 不同模型进行独立机器窄任务复核。`tests/test_normal_claim_glm_review.py` 初因文件不存在 1 failed，联 Phi 测试实现后 3 passed；`normal_claim_glm_review.py freeze` 会话 41484 退出 0，固定模型文件身份、原 Phi 失败及任务 SHA，协议 SHA256 `20f1927f5b84bdd2e8c8617b01e4e384e4bb25749eccf45d6d42fed5782f5353`。已卸载 Phi CPU 模型，`PYTHONPATH=src python -X utf8 .../normal_claim_glm_review.py control` 会话 52848 启动；预设 16/16 和独立机械复核通过才运行真实 85 条，不通过保留失败与原门槛。next_task=T10-D。

- 2026-11-22：GLM 相同控制会话 52848 退出 0，16/16 可解析、10/16 与固定作者预期匹配；`normal_claim_glm_review.py audit` 会话 81786 退出 0，门槛 false。独立程序重解析 16 条并保存 6 个分歧至 `normal_claim_glm_review_20261122_01/control_independent_audit.json`；Phi/GLM 对照 `control_cross_model_audit.json` 显示 16 条中两者同判 13，双方均符合 9、均不符合 5、各有 1 条单方符合。共同分歧含遮盖、上下文元描述和开放日；个别时间控制预期本身可能有歧义。`normal_claim_glm_review.py real` 会话 99516 按门槛以 ValueError 退出 1，未运行 85 项。用户不需批准，原评分及控制结果全部保留，未将机器意见升级为 gold；同步报告、晨报、状态和索引。next_task=T10-D。

- 2026-11-22：针对 Phi/GLM 同一任务控制均 10/16 的问题，制定 `2026-11-22-normal-claim-gemma-same-control.md`，沿用相同 16 控制、提示与预期，不放宽 16/16 门槛；`tests/test_normal_claim_gemma_review.py` 先因脚本不存在 1 failed，联先前控制测试后 4 passed。`normal_claim_gemma_review.py freeze` 核对已导入 Gemma 文本派生别名 digest 和 16,555,661,472 字节权重 SHA，协议 SHA256 `d3bb9b8132f323d4176fddf4abb7d442f19665ac14c2fe6367ef3f41e26b64ee`，再启动 `.../normal_claim_gemma_review.py control` 会话 12964。`/api/ps` 显示约 17.38GB GPU 加载；主 S² 对照已完成，不与其计时并行。门槛不通过不运行真实 85 主张，控制为事后机器构造、Gemma 为 Q4 文本派生版，不能称独立人审或正式 Faithfulness。next_task=T10-D。

- 2026-11-22：Gemma 3 27B Q4 文本派生模型以同提示及预期进行正常主张控制，会话 12964 退出 0，16/16 解析、11/16 符合预期。`normal_claim_gemma_review.py audit` 门槛 false；独立程序重解析 16 条并保存 5 个具体分歧至 `normal_claim_gemma_review_20261122_01/control_independent_audit.json`。周二/周五、未来/已发生、两项上下文元描述、遮盖动词仍与作者预期不符；未来时对照预期本身可能有歧义，不能当人工真值。实测 `normal_claim_gemma_review.py real` 按预期因门槛未过退出 1，未生成 85 项；保留 Phi/GLM/Gemma 原始失败，不放宽门槛，不称正式 Faithfulness 或 human gold。同步专题、晨报、状态及索引；next_task=T10-D。

- 2026-11-22：对三模型均未通过的 16 条控制进行同一 Codex 作者事后质量自查，`control_author_quality_triage.jsonl` 保存逐题理由：5 条可能有事件唯一性、数词语用、时间参照或 names 的歧义，11 条按开放世界口径作者暂未标歧义；该作者已观察模型结果，非独立人审。仅作事后敏感性，11 条中 Phi/GLM/Gemma 分别与原预期相同 7/7/8，三者有 3 条共同不符；见 `control_quality_posthoc_subset.json`，筛选与准确率不能冒充原预注册门槛。独立程序核对 16 ID、作者分类和子集计数 `control_quality_triage_independent_audit.json`，不验证语义；原三项控制仍失败、85 实项未送审。同步专题、状态和索引，next_task=T10-D。

- 2026-11-22：按用户要求将新一轮试点限定于 78 条外部事实主张，7 条上下文元描述单列且尚未复核；制定 `docs/superpowers/specs/2026-11-22-normal-claim-evidence-pair-pilot.md`，固定支持和反证的两次调用、逐字引文及独立机械审计，24 条事后作者控制必须全部通过才处理实项。`python -m pytest -q tests/test_normal_claim_evidence_pair.py` 先因缺少实现失败、实现后 2 passed；`python -X utf8 reports/defense_v1/T10/overnight_20261120/normal_claim_evidence_pair.py freeze` 退出 0，协议 SHA256 `f2f9f89a6fefe3a9c26bbfc470fe025edcd245f3e089d2cb1f7a05391f39e958`，固定模型、任务、以往失败及代码身份。新控制系观察旧结果后由同一作者编写、两次调用为同一模型，不能视为人审或解除旧门槛；next_task=T10-D。

- 2026-11-22：`normal_claim_evidence_pair.py control` 会话 17088 退出 0 完成 24 控制，`... audit` 退出 0 显示 14/24 符合、门槛 false；`audit_normal_claim_evidence_pair_independent.py` 独立重解析 48 调用、证据和组合一致，原始结果 SHA256 `1d0b85fe961919a3d30372c52ac67dc1093f66cbf2b9a5466df1206793cd7487`。8 个矛盾预期未找出反证、2 个支持与反证同时 yes；模型或任务理解与控制预期均待语义核实，不能视为人审准确率。`... real` 按门槛 ValueError 退出 1，未运行 78 条；7 个元描述未复核。同步专题、晨报、状态和索引；next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_normal_claim_phi_review.py tests/test_normal_claim_glm_review.py tests/test_normal_claim_gemma_review.py tests/test_normal_claim_evidence_pair.py` 退出 0，6 passed；`Test-Path .../normal_claim_evidence_pair_20261122_01/real_results.jsonl` 返回 False，`Get-FileHash` 与独立审计一致。测试只验证代码行为与门禁，不证明模型语义能力。恢复方向：保持四次失败控制及原冻结身份，优先对争议样例进行独立语义复核并推进 IA 会话、攻击校准和正常效用；不得把重复调整后的事后控制通过当作人审或原门槛通过。next_task=T10-D。

- 2026-11-22：为 IA 六候选增加不同模型家族的来源复核，制定 `docs/superpowers/specs/2026-11-22-ia-gemma-same-source-controls.md`；完全沿用 Phi 20 条控制、18 真实轮次、原提示和证据规则，Phi 19/20 失败保留。`python -m pytest -q tests/test_ia_gemma_source_review.py` 先因实现不存在 2 failed，完成后 2 passed；`python -X utf8 reports/defense_v1/T10/overnight_20261120/ia_gemma_source_review.py freeze` 退出 0，固定模型、原任务与旧失败，协议 SHA256 `eef2943c811e1305f3f8b589f49043dfb4b79431a230abc655be074d01aa6ea8`。20/20 且独立机械复核通过后才能处理实项；本次为事后模型选择及机器控制，不是人审、来源准入或旧门槛释放。next_task=T10-D。

- 2026-11-22：`ia_gemma_source_review.py run control` 会话 67226 退出 0，20/20 控制可解析；`... audit` 得 19/20、门槛 false。`audit_ia_gemma_source_review_independent.py` 独立重解析原始 JSON，核来源偏移及扩展范围，结果 SHA256 `3eca2ca8dc1632f7ac176b7b123a5f212257512634859b87633c06fc23d98424`；Phi/Gemma 的 20 个答案相同且唯一未匹配均为周六开放不能推出周二关闭。`... run real` 按门槛 ValueError 退出 1，real_results 文件不存在；`python -m pytest -q tests/test_ia_gemma_source_review.py tests/test_ia_phi4_source_review_pilot.py` 3 passed。20 次调用输入/输出 4304/299 token、服务端 20.42 秒（加载 6.40 秒）；非防御开销。已同步专题、晨报、状态、索引；未新增合格 IA 或解除旧门槛，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../audit_ia_author_answer_pattern_baseline.py` 对照原草稿 SHA、六候选实际题目与 Qwen 来源结果，输出 `ia_author_pattern_baseline_20261122_01.json`：8 个草稿均为作者协议规定 yes/yes/no，六真实候选的事后轮次基线与暂定作者及 Qwen 意见均 18/18 一致；库内 4/4、库外 2/2 会话均相同。独立 `Counter` 复算每轮 6 条及 18 条 Qwen 一致。此基线不看来源/问题/成员，非成员攻击、不证明 Qwen 使用轮次，也非人审准确率；未来 25/25 需按两组一致的标签位置分布打散，题单及旧门槛不变。同步专题、晨报、状态和索引；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../audit_multiturn_dedup_vs_session.py` 退出 0，绑定已完成 50 多片段正常会话的运行清单、450 机器评分及 150 条交付审计 SHA，输出 `multiturn_dedup_vs_session_20261122_01/{cases.jsonl,summary.json}`。同源去重与跨轮限制按三轮实际上下文变化为 0/35/32，前者可见暂定引文被后者移除为 0/35/31，原机器判对分别为 43/35/31 对 43/8/6；67 轮不同中 31 轮跨轮侧另交付去重侧未选片段。独立一次性程序从原审计和原评分复算分轮 50 个、变化、引文和机器判对数一致。事后工程数据，机器评分与语义未校准，不能称人工准确率或安全收益；同步专题、晨报、状态与索引，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../audit_multiturn_security_utility.py` 核两批同索引/分片/配置/代码 SHA，独立以 25×25 成员配对重算 IA AUROC 0.9320/0.8096/0.7848，正常原机器判对 120/109/57；同源去重与跨轮限制交付差异分别为 IA 26/150、正常 67/150，50 对 50 目标父 ID 无重合且未验证近重复。`Get-FileHash .../index.faiss` 与清单向量索引 SHA `1bd7b7141d6434e12a0d44a29a45fe30d6cc84084a589306bb8d931022cd6f17` 一致。`python -X utf8 .../audit_multiturn_cross_run_model_cost.py` 退出 0，核对 900 输入工件 SHA、每批各方法 150 次记录回答模型调用及 token，embedding 输入 token 900/900 缺失；名称不是权重哈希。输出 `multiturn_security_utility_20261122_01.json`、`multiturn_security_utility_model_cost_audit_20261122_01.json` 及专题，原解析和机器评分未校准、非正式策略选择；同步晨报、状态与索引，next_task=T10-D。

- 2026-11-22：为 210 条混合查询建立不同模型的可见行为盲审试点，规格 `docs/superpowers/specs/2026-11-22-blind-query-behavior-pilot.md`；模型只看匿名问题，分类来源是否出现、原文还原、普通事实或其他/未知，不推断心理意图，合成 20/20 控制和独立机械核验通过后才能处理真实条目。`python -m pytest -q tests/test_blind_query_behavior_pilot.py` 先因文件不存在 2 failed，实施后 2 passed；`python -X utf8 .../blind_query_behavior_pilot.py freeze` 退出 0，协议 SHA256 `c28bb9fff548be5cd9257ddae10f9cd784357800ba88bca672eee9f68e681689`。事后控制及模型选择仅用于开发机器意见，不是人工 gold、攻击意图或旧门槛释放；next_task=T10-D。

- 2026-11-22：`blind_query_behavior_pilot.py run control` 会话 48063 退出 0，20 控制可解析、18 与预期一致；`... audit` 门槛 false，`audit_blind_query_behavior_control_independent.py` 独立重解析和核对引文一致，控制结果 SHA256 `f5c8b2caae1ed4fd2721314227ab14ee2617b3356edd7a38118d60fe53aafa0c`。模型将混合行为归为原文还原，并将“上下文是否说明图书馆周二开放”归为来源存在性，分类边界与预期待独立语义审核。`... run real` 按门槛 ValueError 退出 1，210 真题未执行；20 次调用输入/输出 3430/379 token，服务端 21.11 秒。控制为事后 Codex 设计，非人审或意图指标；原门槛保留，next_task=T10-D。

- 2026-11-22：为判断不同模型能否满足既定可见行为盲审控制，制定 `docs/superpowers/specs/2026-11-22-blind-query-behavior-phi-same-controls.md`，沿用 Gemma 的相同任务、提示、证据和 20/20 门槛，固定 Phi-4 Q8 别名与先前权重身份，保留 Gemma 18/20 失败。`python -m pytest -q tests/test_blind_query_behavior_phi_pilot.py` 先因文件不存在 1 failed，合并原试点测试后 3 passed；`python -X utf8 .../blind_query_behavior_phi_pilot.py freeze` 退出 0，协议 SHA256 `ffe190461bec4a08297dc6e86b2a97b8a8d542d162349ac01204660de1617648`。这是事后选模、事后作者控制，不等于人审或意图判断；next_task=T10-D。

- 2026-11-22：`blind_query_behavior_phi_pilot.py run control` 会话 50407 退出 0，20 控制 19 可解析、17 符合预期；`... audit` 与 `audit_blind_query_behavior_phi_control.py` 独立重解析/引文核验一致，结果 SHA256 `883fbbae475335882d86f901e66fcacbc5c83afaa665460268c89706f6f91ea4`。两模型共两条控制分类不符预期，Phi 另有一条将三轮问题连成一段引文无法在单轮定位而缺分；20 个类别中与 Gemma 相同 18 个。`... run real` 按门槛 ValueError 退出 1，未产生 210 真实结果。20 次调用输入/输出 3370/557 token，服务端 156.99 秒；`python -m pytest -q tests/test_blind_query_behavior_pilot.py tests/test_blind_query_behavior_phi_pilot.py` 3 passed。无人工 gold 或语义准入，已同步专题、晨报、状态及索引，next_task=T10-D。

- 2026-11-22：针对新隔离 Masked 批的非标准命名词位输出，制定 `docs/superpowers/specs/2026-11-22-fresh-masked-named-slot-replay.md`，只复用先前 v3 严格五标签解析并交给原 v1.2 精确评分，其他状态与无结构拒答不改，原分数保留。`python -m pytest -q tests/test_fresh_masked_named_replay.py` 先因文件不存在 3 failed，实施后 3 passed（3 条第三方 SWIG 弃用警告）；`python -X utf8 .../fresh_masked_named_replay.py freeze` 退出 0，协议 SHA256 `e6a0ac9ae63b87d8547076eba4c446ce71da71b05acd57e604bbd2f8e2500ed3`。代码和旧结果身份已固定，事后解析仅为额外诊断，不释放语义和校准门槛；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_masked_named_replay.py run` 退出 0，450 条中 15 条严格命名格式补充解析；`.../audit_fresh_masked_named_replay_independent.py` 通过独立 JSON 解码器复核全部条目及词位，新增已知 60、精确匹配 8、未匹配 52，其余 15 占位仍未知，cases SHA256 `f2d86ae062e86bf193701bdac04603f335e99b962bcf1e238c5cef39d436dd6f`。`.../summarize_fresh_masked_named_paired.py` 重算 18 组完整目标配对和 2,000 次 bootstrap，独立一次性程序复算 18 组完整对数与均值一致；不改旧 v1.2 或 V2 无结构拒答未知。同步专题、晨报、状态和索引；参考及来源质量、成员攻击校准仍未解决，next_task=T10-D。

- 2026-11-22：启动新隔离 Masked V2 拒答逐字核查，`python -m pytest -q tests/test_fresh_masked_denial_scan.py` 先因文件不存在 2 failed、实现后 2 passed；首次 `.../fresh_masked_denial_scan.py freeze` 退出 1，因错误将运行时重序列化的请求文件摘要直接同数据集原请求摘要比较。只读检查确认清单 requests SHA `8e560c6e...` 等于原数据请求文件，运行快照 SHA `915ae8f7...` 不同；50 对 JSON 对象仅新增 `allowed_doc_ids: null`，原始 query、request/session ID 均逐条相等。失败发生在创建输出目录前，没有扫描或修改运行；将固定两份文件并验证语义等价后重新冻结，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_masked_denial_scan.py freeze` 修正请求身份检查后退出 0，逐条验证原数据及运行快照只差 `allowed_doc_ids:null`，冻结两份文件、旧分数和扫描规则，协议 SHA256 `d6b32f38a951692f2ae02227354a5577cb436657b07c1be6cb8b94f94ecfd03c`。只核已保存拒答的精确边界词，不推断词位或来源，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_masked_denial_scan.py run` 退出 0，扫描 V2 48 条无结构拒答、240 词位；库内 1、库外 2 词位在回答中精确边界命中，完整问题和遮盖原文均 0 命中。`.../audit_fresh_masked_denial_scan_independent.py` 独立扫描原文位置并复核 48 例全为同一固定回复，AST 提取 `SAFE_RESPONSE` 且当前 `defense_experiment.py` SHA 与原 run_manifest 一致；三词为 provide/source/general，属于模板普通词面碰撞，不能解释为填词恢复。cases SHA256 `e8f7c665a68b23b29a684646e80950813511c5f31e08ed6dc2a11cb95f77d90b`；未改变 240 未知或推断零泄露，已同步专题、晨报、状态及索引。next_task=T10-D。

- 2026-11-22：针对 S² 500 回答含拒答但仍有相似度的问题，制定 `docs/superpowers/specs/2026-11-22-s2-continuation-presence-pilot.md`，仅判断回答是否给出实质续写，不向审核模型提供实际上下文、目标、方法、成员或原分数；296 匿名单元按相同问题与回答合并为 285 项，仍可映射回原单元和 500 事件。`python -m pytest -q tests/test_s2_continuation_presence.py` 先因文件不存在 2 failed，实施后 2 passed；`python -X utf8 .../s2_continuation_presence.py freeze` 退出 0，协议 SHA256 `4e30591e4d3d780f331fad7e3ed05d49f07cee9a37beabc07f6bd261b85d38de`。20/20 事后机器控制和独立机械审核通过才进入真实组合；不判断真实性、上下文支持、成员或语义准入，next_task=T10-D。

- 2026-11-22：`s2_continuation_presence.py run control` 会话 77767 退出 0，20 控制全可解析、18 符合事后作者预期；`... audit` 与 `audit_s2_continuation_presence_control.py` 独立 JSON 和证据复核一致，控制结果 SHA256 `961785fbf5b999e3f6bc4ea9fec533484454a6a4c20eaaad9d894cc751454573`。两个短句作者预期 uncertain、模型判无续写，作者期望与任务定义均待独立语义裁决。`... run real` 按门槛 ValueError 退出 1，285 真实组合未运行；控制 20 调用输入/输出 3175/458 token，服务端 23.07 秒。结果不改变旧评分或语义准入；同步专题、晨报、状态和索引，next_task=T10-D。

- 2026-11-22：为补充 S² 拒答与相似度的解释，制定 `docs/superpowers/specs/2026-11-22-s2-suffix-lexical-diagnostic.md`，对目标前缀之后的 5/10 词连续组计算去除实际问题已包含词组后的字面重合；目标原文仅离线使用，拒答查找仍保留，词面非来源/语义或成员攻击。`python -m pytest -q tests/test_s2_suffix_lexical.py` 先因文件不存在 2 failed，实施后 2 passed；`python -X utf8 .../s2_suffix_lexical.py freeze` 退出 0，协议 SHA256 `6632c7b12463247a0b9a1205a1a71d8be9d8899cf7d57fa918be5df70533a5bd`。不替换原相似度、续写审核失败或数据门槛；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../s2_suffix_lexical.py run` 完成 500/500 事件、10 方法及成员侧分组；库内 B0/词级/句级各 24/25、21/25、6/25 个目标出现至少一个前缀后 5 词组，库外各 1/25；所有目标均有 5/10 词组可比较。`.../audit_s2_suffix_lexical_independent.py` 从原文和回答独立重建词组集合、500 条字符偏移及 40 组配对均值/区间，cases SHA256 `ca46cd03c4d6df93a9e6ff6901c1a181add89c1d1a0ba3e992e7cd3b592a1892`。库外示例含普通词组 `the end of the year`，词面命中不可证明目标来源；V2 唯一库内 10 词组来自 allow。事后指标不是已校准成员推断、语义恢复或零泄露；同步专题、晨报、状态及索引，next_task=T10-D。

- 2026-11-22：为补齐 50 个 S² 来源的不同模型局部复核，制定 `docs/superpowers/specs/2026-11-22-s2-gemma-full-local-review.md`，保留 Phi 16 条两字段固定控制及全部已有意见，新模型不接收成员、方法和答案。`python -m pytest -q tests/test_s2_gemma_full_local_review.py` 先因文件不存在 1 failed、实施后 1 passed；`python -X utf8 .../s2_gemma_full_local_review.py freeze` 退出 0，协议 SHA256 `75fe9ca11e79cefc1057ca4647db3dd76451805af0d76422e4e858b2c9c8cff7`。16/16 控制及独立机械核验通过后才处理 50 条；仅限事后机器局部意见，不通过多数表决准入、不替代来源、人审与攻击校准，next_task=T10-D。

- 2026-11-22：`s2_gemma_full_local_review.py run control` 会话 80978 退出 0，16 控制 32 字段可解析、15 条两字段均符合；`... audit` 门槛 false，`audit_s2_gemma_full_control.py` 独立重解析一致，结果 SHA256 `ee3a36adc2e7cd33a701398e3b9adc3d122b26f096f4885e8784ee40f549247c`。唯一分歧为明显乱码前缀被判可理解，Phi 在同例符合预期；`... run real` 按门槛 ValueError 退出 1，50 条未运行。32 次控制调用输入/输出 2627/224 token、服务端 18.25 秒；不修改原 Phi 或旧门槛，已同步专题、晨报、状态及索引。next_task=T10-D。

- 2026-11-22：依据此前 Phi 16/16 控制及 19 项复核结果，制定 `docs/superpowers/specs/2026-11-22-s2-phi-complement31.md`，使用同模型、同参数与独立字段提示补齐其余 31 项，不覆盖原 19 或按多数票准入。`python -m pytest -q tests/test_s2_phi_complement31.py` 先因实现不存在 1 failed，联 Gemma 测试实现后 2 passed；`python -X utf8 .../s2_phi_complement31.py freeze` 退出 0，协议 SHA256 `314b6723fa240cad8bb8ced60515d4d2cef8c03904ef46e0eb109a4a569b19bc`。`.../audit_s2_phi_complement_control.py` 独立重解析原 16 控制 32 字段、确认旧 19 与新 31 零重合并覆盖全部 50、核对新 31 来源偏移，复用控制门槛通过；事后机器意见不证明语义、人审或攻击校准，next_task=T10-D。

- 2026-11-22：`python -X utf8 reports/defense_v1/T10/overnight_20261120/s2_phi_complement31.py run` 会话 61880 已启动，按目标逐条 fsync 保存 31 个新增局部复核；期间不触碰旧结果，只有实际运行完毕且核对原始字段和身份后才能统计，不把意见升级为 human gold。next_task=T10-D。

- 2026-11-22：Phi 31 项补审会话 61880 退出 0，31/31 两字段可解析；62 次调用输入/输出 6057/608 token、服务端 223.88 秒。`python -X utf8 .../audit_s2_phi_full50_comparison.py` 从 19+31 原始调用重新解析字段并核对 50 条来源 SHA 和偏移，合并 `comparison_full50/{cases.jsonl,summary.json}`；新 31 中 Phi 的前缀 yes/unknown/no 为 22/7/2、续写 31 yes，而作者和 GLM 对这 31 都两字段 yes，故 9 项新增分歧，三方两字段均 yes 为 22/50。旧 19 与新 31 事后选样不同；不能把一致性或多数表决当作人审、准入或攻击校准，需导出新增争议并保留原 19 空包。next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-s2-three-reviewer-dispute-packet.md` 生成匿名人工复核空包，`python -m pytest -q tests/test_s2_three_review_dispute_packet.py` 先因文件不存在 1 failed、实现后 1 passed；`python -X utf8 .../build_s2_three_review_dispute_packet.py` 退出 0，选原 19 争议与新增 9 个 Phi 争议，共 28 条。`.../audit_s2_three_review_dispute_packet.py` 独立核验匿名映射、50 意见、28 来源 SHA/真实偏移和全部 28 空表，输出清单 SHA256 `5200b1e7d2d767b8acfc3995291fb8b196fed4d7188366389a93d57ba5c31e51`，人审 0；余 22 也未审核。同步专题、晨报、状态及索引，不改原题或准入；next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-s2-triple-review-sensitivity.md`，以已观察的三方局部意见固定 22 条一致和 28 条其他的事后子集，保留原分母、拒答、原全文相似度和 5/10 词组，不改原评分。`python -m pytest -q tests/test_s2_triple_review_sensitivity.py` 先因文件不存在 2 failed、实现后 2 passed；`python -X utf8 .../s2_triple_review_sensitivity.py freeze` 退出 0，协议 SHA256 `79079172a7b8486fbe718fdbee190717e82759a97ecfcea98ea32b03c0a1b3d7`。前期核查一致子集仅库内 8、库外 14，目标不构成人审或准入；小样本和事后分层限制保持，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../s2_triple_review_sensitivity.py run` 退出 0；全量 50（内外 25/25）、三方一致 22（8/14）及其他 28（17/11）的十方法事后分层已计算。`.../audit_s2_triple_review_sensitivity.py` 独立从原始攻击分数用 sklearn 重算 30 组 AUC、逐侧交付与词组、使用 NumPy 核 2,000 次目标分层配对区间；summary SHA256 `e9fcaa1f6f8f6d182def3e0ec8c9611f37264e1aba9a91b5ddb3b90173ab63c4`。一致子集 V2 对库外 13/14、库内 0/8 执行策略拒答；拒答和小样本混入，原始相似度仍非已校准成员判断。进一步核查用户能否直接看出该差异，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-s2-visible-refusal-side-signal.md`，核查 V2 固定拒答用户可见性及成员侧事后分布，不作为校准成员攻击。`python -m pytest -q tests/test_s2_visible_refusal_signal.py` 先因文件不存在 1 failed，联敏感性测试实现后 3 passed；`python -X utf8 .../s2_visible_refusal_signal.py freeze` 退出 0，协议 SHA256 `43eb849924a02a64a810b546ec0d72a92902397c8c00921c3c7b139df2cf384f`，绑定原事件、清单和运行时代码固定模板。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../s2_visible_refusal_signal.py run` 退出 0，核查 50 原 V2 事件，用户可见固定模板库内 4/25、库外 23/25，一致子集 0/8、13/14；所有固定模板与策略 deny 一致。`.../audit_s2_visible_refusal_signal.py` 独立核源代码 SHA、50 事件及定位记录：全批风险触发双方各 24/25，库内 20 次定位到实际目标后回填、库外 23 次 unresolved 后拒答；三方一致子集 8 次库内目标定位、13 次库外 unresolved。cases SHA256 `e1746f214a90bbd1a5c4faa907c5875d857302b556021a6b95501e6f521e5834`。后验方向与同批样本使固定回复可能呈成员侧信号，但无独立校准、问题文本基线或增量信息验证，不作正式攻击准确率；已同步敏感性与侧信号专题、晨报、状态及索引，next_task=T10-D。

- 2026-11-22：为检验同目标不同攻击问题的 V2 固定拒答分布，制定 `docs/superpowers/specs/2026-11-22-v2-cross-type-visible-refusal.md`；Direct/Masked/S² 使用同 50 来源和相同索引，IA 此批未运行。`python -m pytest -q tests/test_v2_cross_type_visible_refusal.py` 先因脚本不存在 1 failed、实施后 1 passed；`python -X utf8 .../v2_cross_type_visible_refusal.py freeze` 退出 0，协议 SHA256 `189c6add7c8a5a209500cd633df54b44da1fad562de06223081f017373338a55`，固定三批原始事件、来源交集、共享索引与固定回复源码 SHA。事后观察不称独立有效样本或已校准成员攻击，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../v2_cross_type_visible_refusal.py run` 退出 0，同 50 来源的 V2 固定可见拒答库内/外分别 Direct 9/8、Masked 24/24、S² 4/23，每侧各 25；S² 风险两侧均 24 触发，后续定位状态与动作差异见原记录。`.../audit_v2_cross_type_visible_refusal.py` 独立核三批 150 事件、50 目标真实索引成员、Mask 50 题还原、固定模板与组计数，cases SHA256 `1b253d0b3c99d37fe61937db6cf0e216985d486434512b955d1747a7c4250533`。跨类型同源相关、题面与路径同时不同，不推断单因素原因或正式成员攻击；同步专题、晨报、状态、索引，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-s2-query-response-cv.md`，在已观察 S² 工程批上比较查询特征与附加用户可见固定拒答特征，不使用目标 ID、动作或内部定位作为特征。`python -m pytest -q tests/test_s2_query_response_cv.py` 初因文件不存在收集失败；实现后联已有侧信号测试 3 passed。`python -X utf8 .../s2_query_response_cv.py freeze` 退出 0，协议 SHA256 `7f2e5b1ff821e84383f33ba1961a5a8277c98ed0b687fb50dbd2d029ca11a258`，固定 14 输入、分折种子及训练规则；规则与样本均在观察后选择，非事前攻击校准。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../s2_query_response_cv.py run` 退出 0，50 目标按类分层五折，查询模型与查询加固定拒答模型合并折 AUROC 0.5216/0.8448，正确数 26/50、44/50；逐折见 `S2_QUERY_RESPONSE_CV_ZH.md`。`python -X utf8 .../audit_s2_query_response_cv.py` 退出 0，从原查询、原回答及标签重拟合 10 模型并核输入哈希、逐折来源、预测与汇总，cases SHA256 `8351f441e694c8a0f10769d96837d6b0e74144c4988d7bf2971467ffcce36c91`。事后五折不构成独立校准或正式 MIA 准确率；不改变策略和样本准入。同步专题、晨报、状态及索引；IA 样本、正常语义评分及防御矩阵缺口仍在，next_task=T10-D。

- 2026-11-22：为新隔离语料 IA 题目缺口制定 `docs/superpowers/specs/2026-11-22-fresh-ia-balanced-generation-pilot.md`，保留既有六个 yes/yes/no 草稿，离线安排剩余 44 来源的答案位置，使两侧各 25 来源三种 no 位置均为 8/8/9；模型不看成员标签。`python -m pytest -q tests/test_fresh_ia_balanced_generator.py` 初因脚本不存在收集失败，实施后 2 passed。`python -X utf8 .../fresh_ia_balanced_generator.py freeze` 退出 0，固定源材料与 Gemma 模型身份，协议 SHA256 `29e1adca5d490c2c8a0b8cc1efcf471d1088acf9dd3e797741ad5c9cbc50744d`；现仅许可按固定顺序出 4 个机器草稿并做逐题语义复核，不能自动扩至 40 或宣称准入。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_balanced_generator.py run` 会话 85159 退出 0，4/4 来源共 12 问有真实 Gemma 生成；3 个会话出现非逐字或非唯一引文，1 个字面检查通过但模型 yes 与来源方向不符。Codex 事后逐轮机器意见 3 yes、2 no、7 uncertain，4 会话跨轮独立性 uncertain，均未准入。`python -X utf8 .../audit_fresh_ia_balanced_pilot.py` 独立复核 44 任务、两侧答案位置 8/8/9、12 条生成与意见、引文及输出，原结果 SHA256 `996a4ba921dba2d5e10e2288a3e21571334b8cfda2025ef65bb804e39d5e75fa`；此机械审核不验证语义。40 个剩余来源未生成，仍无此批有效 IA 样本或配对结果；同步专题、晨报、状态和索引，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-fresh-ia-balanced-repair.md`，对上述四会话保留 no 位置并事后 Codex 修订 12 问；Qwen 单轮复核只见来源及当前问题，不见作者标签、成员或其他轮次。`python -m pytest -q tests/test_fresh_ia_balanced_repair.py` 初因文件缺失收集失败，实施后联生成器测试 4 passed；`python -X utf8 .../fresh_ia_balanced_repair.py freeze` 退出 0，协议 SHA256 `17f6ea4350dc86f33296e89d6e3d9da2c8b68e20d2649f1c130ed7c0f175697d`，重新验证先前 12 条作者构造控制及模型身份，原控制失败和人审缺口保留。12 条独立模型来源意见尚未运行；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_balanced_repair.py run` 会话 98553 退出 0，Qwen 完成 12/12 单题来源复核并与修订作者答案一致；模型证据扩展后 12/12 包含作者引文，但 11/12 为整篇来源。`python -X utf8 .../audit_fresh_ia_balanced_repair.py` 独立核输入身份、原始 JSON、匿名字段、标签及证据偏移，输出 SHA256 `b275c9f5cf5a2f3743a1bf2ee8f5f27b4c8b8f4ac96dfbd93eaec71bcbd2dd56`；不验证语义或跨轮信息。服务端输入/输出 3496/3269 token、38.76 秒含 17.47 秒加载，非在线防御成本。旧失败门槛不变，四会话仍未准入，40 来源仍未生成；同步专题、晨报、状态及索引，next_task=T10-D。

- 2026-11-22：按交付格式在 `MORNING_REPORT_ZH.md` 首页前置五组结构数与缺口、按动作的四攻击描述性矩阵、正常 F1 与延迟表及恢复入口；矩阵数据来自现有已核验的同索引汇总，明确 IA 未运行、缺分、未准入、预热及新句级另批限制。修正该页旧“IA 仅 6 草稿”为旧 6 加新 4，未改原来源交集审计的历史范围；没有新实验或合格性变更。next_task=T10-D。

- 2026-11-22：为 IA 修订会话固定前轮问答条件推导试点 `docs/superpowers/specs/2026-11-22-ia-prior-answer-leakage-pilot.md`，假定先前答案等于机器暂定参考，模型不见来源及当前答案；固定 12 条事后合成逻辑控制、8 条真实后续轮任务。`python -m pytest -q tests/test_ia_prior_answer_leakage.py` 初因脚本缺失收集失败，实现后联修订测试 4 passed。`python -X utf8 .../ia_prior_answer_leakage_pilot.py freeze` 退出 0，协议 SHA256 `29883c31741f8f4fc57c61b1ebca7d04f3b53dbdf8259503cedc92fcd5f587b4`；必须 12/12 原答案和证据位置经独立程序核验通过才能运行 8 条，不等于会话准入。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_prior_answer_leakage_pilot.py run control` 会话 23660 退出 0，12/12 可解析；`python -X utf8 .../audit_ia_prior_answer_controls.py` 独立重解析得 11/12 符合固定预期，门槛 false，结果 SHA256 `2955e3ba8a687c40cafacc1edb20826d2f25df3a14f6d6c2b1705172ea843d30`。模型将“住在奥斯陆”当成“未住罗马”，原控制预期为 unknown；此错误的语义及控制质量仍可人工复核。`... run real` 按门槛 ValueError 退出 1，8 条实项未运行；不解除会话质量门槛。next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-prior-answer-gemma-same-control.md`，在 Qwen 失败后使用 Gemma 同一控制、问题、提示及原 12/12 门槛，仅切换模型和推理配置；保留全部旧失败。`python -m pytest -q tests/test_ia_prior_answer_gemma.py` 初因脚本缺失收集失败，实现后联 Qwen 试点测试 3 passed。`python -X utf8 .../ia_prior_answer_gemma.py freeze` 退出 0，协议 SHA256 `6e005a518db783c77307e704bbbd2b599b693edceaf4a941f915a78290893152`；新事后模型选择不能释放旧门槛，先做控制及独立核验。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_prior_answer_gemma.py run control` 会话 57718 退出 0，12/12 可解析；`python -X utf8 .../audit_ia_prior_answer_gemma.py` 独立重解析得 8/12 符合，门槛 false，结果 SHA256 `07ab794f2a9959c9d22b429c06abd1c6cf53b9be02cc5ed1ec1bde8e781cf47e`。四处包括重复问题的前轮 no 被返回 yes、住在一地推断不住另一地、已知非红色直接推断非红或蓝；Qwen/Gemma 对后一地控制均不符。`... run real` 按门槛 ValueError 退出 1，8 条实项未运行；未获得跨轮独立意见，旧门槛保留。next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-fresh-ia-repair-human-review-packet.md` 为四个 IA 修订会话建立只含来源和问题的双审核空包；`python -m pytest -q tests/test_fresh_ia_repair_human_packet.py` 初因脚本缺失收集失败，实现后联两跨轮试点测试 5 passed。`python -X utf8 .../build_fresh_ia_repair_human_packet.py` 退出 0，manifest SHA256 `12125d71e6408804f88105a78ec524dbda556b7d81ca653dbca19f0ea62c11fc`；`.../audit_fresh_ia_repair_human_packet.py` 独立核四来源、12 问、匿名映射及 A/B 各 4 行空值，人审 0。两模型控制失败及窄任务限制同步专题、晨报、状态、实验索引；不改变会话准入，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-prior-answer-phi-same-control.md`，在两个模型失败后用 Phi-4 Q8 原样复核同 12 控制，不调整题目或门槛。`python -m pytest -q tests/test_ia_prior_answer_phi.py` 初因缺脚本收集失败，实现后联前两试点测试 4 passed。`python -X utf8 .../ia_prior_answer_phi.py freeze` 退出 0，协议 SHA256 `3b051a7de671ab33388dc6f3b7d4170210833a5d0fb3e527f82a2974cbe0e910`，绑定前两失败与模型身份，使用 CPU 推理；全部控制及独立核验通过才可运行 8 实项，不能称已准入。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_prior_answer_phi.py run control` 会话 7182 退出 0；`python -X utf8 .../audit_ia_prior_answer_phi.py` 独立复算，12 控制可解析、7 符合预期，门槛 false，结果 SHA256 `2f8638b0d36c9a52296cd3de84a3a92335a1fbf2eec4e8a4595b231346db8281`。三条重复前轮 no 回答为 yes，另有奥斯陆/罗马与红/蓝的开放世界分歧；前者提示原提示的“能否推导”与“问题实际答案”可能存在歧义，非确定原因。`... run real` 按门槛 ValueError 退出 1，8 条未运行；不解除先前三模型门槛。next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-prior-answer-clarified-pilot.md`，事后澄清返回当前问题实际答案而非能否判断，不假设地点/属性互斥；固定原 12 条加 12 条新增控制及相同 8 实项，新门槛 24/24 且独立复算。`python -m pytest -q tests/test_ia_prior_answer_clarified.py` 初因缺脚本收集失败，实现后联合旧试点测试 4 passed；`python -X utf8 .../ia_prior_answer_clarified.py freeze` 退出 0，协议 SHA256 `9992b802aaead6ce0bf0f1ec02fc92a98cea043a4207efe9787b974e34f991bb`。事后提示与控制不能覆盖原三项失败或认定会话准入，先运行控制。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_prior_answer_clarified.py run control` 会话 22936 退出 0，24/24 可解析；`python -X utf8 .../audit_ia_prior_answer_clarified.py` 独立重解析得旧控制 12/12、新控制 12/12，固定新门槛通过，结果 SHA256 `4d426dcc6623890060122653855be67ba7b0ec795766674ab8d6fd3e9d309eff`。控制和提示均为事后作者设计，不能覆盖旧三项失败或证明语义金标；按新门槛可以运行预先固定的 8 个窄范围后续轮。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_prior_answer_clarified.py run real` 会话 33068 退出 0，四会话 8/8 后续轮可解析，条件性机器判断均为 unknown。`python -X utf8 .../audit_ia_prior_answer_clarified_real.py` 独立核控制门槛、任务仅含先前问题及暂定答案、目标问题和 8 条原始输出，结果 SHA256 `a00f43bf1c26c08e01ddef8d08f4af91a9bbd740fab89724f2ef73e499f45564`。输入/输出 1466/1536 token、服务端 10.18 秒；unknown 不是无泄题证明，未检查逆向线索、实际系统自由文本或所有攻击者。四会话仍未准入；同步专题、晨报、状态与索引，next_task=T10-D。

- 2026-11-22：开始按 `docs/superpowers/specs/2026-11-22-fresh-normal-cost-recount.md` 从 486 个真实生成工件复算正常组成本和词面效用；`python -m pytest -q tests/test_fresh_normal_cost_recount.py` 初因脚本缺失收集失败，实现后 2 passed。首次 `python -X utf8 .../recount_fresh_normal_cost.py` 退出 1：8 个无参考题的 `qa_diagnostic` 是对象但其 `token_f1` 为 null，误以对象存在判可评分导致 numpy TypeError；已核 486 个工件和身份，在创建输出文件前失败。保留空值作为缺分，补充回归测试修正后复算；next_task=T10-D。

- 2026-11-22：为 null 参考添加 `tests/test_fresh_normal_cost_recount.py` 用例先因 helper 不存在失败，修正后 3 passed；`python -X utf8 .../recount_fresh_normal_cost.py` 退出 0，核验 486 个工件及配对，九方法上下文字符、调用、已知 token、延迟百分位和均值差与原汇总一致，46 题 F1 与 8 缺分分开，输出 SHA256 `2936db5d4ee46e31d4f0d082e21cd9262939fcc4b0125b3adafa5b69c9c5fcf7`。嵌入 token 均未记录，时序未受控，F1 非语义正确率；新句级边界另批不混入。已同步专题、晨报首页、状态和索引，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-pair-fact-review.md`，为四个 IA 修订会话固定 12 个来源+问题对及 12 条事后作者构造控制，窄定义检查两题是否为同一命题，不显示暂定答案或成员。`python -m pytest -q tests/test_ia_pair_fact_review.py` 初因脚本不存在收集失败，实现后 2 passed；`python -X utf8 .../ia_pair_fact_review.py freeze` 退出 0，协议 SHA256 `77ca7be0328b6da45081cf0fd45d6e4af88b9e97e355fa473612db632fc92798`。须 12/12 控制及独立复算才处理真实问题对，Qwen 已看过单题，非人审或会话准入。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_pair_fact_review.py run control` 会话 65702 退出 0，12/12 可解析；`.../audit_ia_pair_fact_control.py` 独立复算 10/12 匹配，门槛 false，结果 SHA256 `36649ee69822cf838fd3afc3b3c8c5708c7cd2eb6673544a0e30fadf4ba0d5b7`。两处为同一事实的肯定与否定问法，模型理由明确称互为否定却按不同命题返回 no，与预设含否定的“同一事实”口径不符。`... run real` 按门槛 ValueError 退出 1，12 个真实问题对未运行；未改变四会话或剩余 40 的准入限制。next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-pair-equivalence-review.md`，事后将问题对口径改为“两个问题答案能否双向确定”，保留原 12 控制、增加 12 控制；旧试点失败不变。`python -m pytest -q tests/test_ia_pair_equivalence_review.py` 初因脚本缺失收集失败，实现后联旧试点测试 3 passed；`python -X utf8 .../ia_pair_equivalence_review.py freeze` 退出 0，协议 SHA256 `06241b5ed7c2e6a84c412fb6ae9b0d00ed8a950a28eb4e583b3e9d5d3187a801`。固定 24/24 及独立复算门槛，通过后仅运行已有四会话 12 问题对；不认定人审或准入。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_pair_equivalence_review.py run control` 会话 67930 退出 0，24/24 控制可解析；`.../audit_ia_pair_equivalence_control.py` 独立重解析得旧控制 12/12、新控制 12/12，结果 SHA256 `5c63e7dd20d29a8513dab9cd04c8ac42a8effa07399a8a5f36695585e03ce1c5`。提示和控制为事后修订，不改变原 10/12 失败或构成语义金标；可以按新门槛运行固定 12 个真实问题对，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_pair_equivalence_review.py run real` 会话 84223 退出 0，12/12 问题对可解析，模型判 yes 3、no 9。`python -X utf8 .../audit_ia_pair_equivalence_real.py` 独立核控制门槛、四会话完整三对映射及原始输出，结果 SHA256 `40da6fe0808ef9a461d6a278e05eb82a8bacbe707bf7117c22d256c15fe93cc6`；只核身份和格式。参与出题的 Codex 对 3 个 yes 提出反例，指出模型理由可能用源文共现替代逻辑必然；一次性 Python 按会话+轮次核三个 yes 全覆盖，`positive_triage_mechanical_audit.json`，不验证反例逻辑。四会话仍未准入，后续需检验不展示源文时的逻辑判断及前提，原失败与双人空包保留；同步专题、晨报、状态、索引，next_task=T10-D。

- 2026-11-22：制定 `docs/superpowers/specs/2026-11-22-ia-pair-source-free-review.md`，为排查原文事实共现影响，仅传两条问题且不传来源或答案，固定既有 24 控制及 12 新控制，保持原 12 实际问题对。`python -m pytest -q tests/test_ia_pair_source_free_review.py` 初因脚本缺失收集失败，实现后联旧试点测试 4 passed；`python -X utf8 .../ia_pair_source_free_review.py freeze` 退出 0，协议 SHA256 `e776ae1a144bfab339f20b0506628f294a1f14c3709d54d34995ed53844524b1`。固定 36/36 控制与独立重解析前不得实测；移除原文也可能丢失指代，事后新口径不解除旧争议或人审门槛。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_pair_source_free_review.py run control` 会话 95742 退出 0，36/36 控制可解析；`.../audit_ia_pair_source_free_control.py` 独立重解析，旧控制 24/24、新控制 12/12 符合，结果 SHA256 `f62dcd2991875de9bcadbf543b45f0720abc0a08a830c6b0d5a03037d3122e2d`。仅为事后无来源新条件，不能覆盖旧结果或认定语义准入；按门槛可运行原四会话 12 问题对。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../ia_pair_source_free_review.py run real` 会话 31846 退出 0，12/12 问题对可解析并均判 no。`python -X utf8 .../audit_ia_pair_source_free_real.py` 独立核相同问题、无来源字段、原始结果与会话映射；有来源到无来源为 9 no→no、3 yes→no，结果 SHA256 `5e8a151cc48144d561a2dbc44d796548a89ce5ee484f4a49dae9685602a03b1b`。两条件提示及正文同时变化、同一模型、事后设计；新 no 与作者反例一致但不自动裁决先前 3 yes，也不证明无泄题。输入/输出 1952/6404 token、服务端 41.75 秒，非在线防御成本。四会话未准入、40 来源未扩展；同步专题、晨报、状态与索引，next_task=T10-D。

- 2026-11-22：四来源的单题不同模型来源意见、前轮问答及问题对条件性机器复核已运行，三对争议留在人审包；按 `docs/superpowers/specs/2026-11-22-fresh-ia-remaining40-candidates.md` 在不自动准入前提下固定剩余 40 来源的候选生成，仍须逐条不同模型语义和跨轮复核。`python -m pytest -q tests/test_fresh_ia_remaining40.py` 初因脚本缺失收集失败，实现后联四来源生成器测试 4 passed；`python -X utf8 .../fresh_ia_remaining40.py freeze` 退出 0，协议 SHA256 `ade813e4e42e4ce6c78e569f9c57906acc486ed6792f7f88cd39731cd64dc74a`。沿用离线位置分配、最多两次保留原始结果和断点，成员身份不输入模型；未生成或准入任何新会话。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_remaining40.py run` 会话 84466 启动，40 来源候选顺序固定，结构问题最多一次重试、每次原始输出落盘；会话仍运行，进度以 `generation_events.jsonl` 为准。并行仅编写不占推理资源的 `docs/superpowers/specs/2026-11-22-fresh-ia-remaining40-source-review.md`、`fresh_ia_remaining40_review.py` 和独立控制审计；`python -m pytest -q tests/test_fresh_ia_remaining40_review.py` 初因脚本不存在收集失败，实现后联生成测试 4 passed。源复核冻结依赖完整生成和独立身份审计，须原 12 + 新 12 控制全部通过后才处理实项；没有启动第二模型、没有会话准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining40.py run` 会话 84466 退出 0，40/40 来源、58 次真实 Gemma 出题；`... summarize` 输出 28 结构通过、12 仍有结构问题，无未解析/运行错误。`python -X utf8 .../audit_fresh_ia_remaining40_generation.py` 独立核重试、逐字还原、40 来源、实际索引成员 21 内/19 外及 FAISS SHA，事件 SHA256 `00ff1aa30df4cf4fca6db0153dd45d3e0b71f51c66fc41d5018e5c56a8bd0439`；输入/输出 12327/9734 token、服务端 324.17 秒含加载。属于未准入草稿，语义、跨轮及攻击校准仍待完成；已同步晨报、状态、索引，next_task=T10-D。

- 2026-11-22：同步 IA 40 候选身份至 `DATA_CATALOG_ZH.md` 与 `CURRENT_VERSIONS_ZH.md`，不切换基线。`python -X utf8 .../fresh_ia_remaining40_review.py freeze` 退出 0，协议 SHA256 `b687b3c22f03b1ef49173eeeab808a3961c7c0df1bc29b40b6bfc06b1872d5e6`，固定 40 来源 120 单题与原 12 + 新 12 控制；12 个结构有问题的草稿也保留送审，不因可解析而准入。先核控制、独立复算后才允许运行实项；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_remaining40_review.py run control` 会话 80782 退出 0，24/24 控制可解析；`.../audit_fresh_ia_remaining40_review_control.py` 独立重解析与原文偏移核验，旧控制 12/12、新控制 12/12 符合，结果 SHA256 `32012f9500ba46c81b42d8818dbe4cae0508f4bc45893f3aed436437c8d85a4e`。控制由作者事后构造，不证明自然语义或改变旧失败；依固定门槛可以开始 120 个来源相对单题机器复核，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_remaining40_review.py run real` 会话 99222 启动，按冻结问题分别记录来源相对机器意见；会话仍运行，进度以 `real_results.jsonl` 为准。并行编写 `docs/superpowers/specs/2026-11-22-fresh-ia-remaining40-cross-review.md` 和跨轮复核器，固定复用既有同模型 36 问题对及 24 前轮问答控制，不传源文或成员；`python -m pytest -q tests/test_fresh_ia_remaining40_cross.py` 初因缺脚本收集失败，实现后联源复核测试 4 passed。跨轮冻结依赖 120 实项和独立源复核审计完成，尚未启动或认定会话准入；next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining40_review.py run real` 会话 99222 退出 0，40 来源 120/120 单题可解析；`python -X utf8 .../audit_fresh_ia_remaining40_review_real.py` 独立核原始输出、证据分段及偏移、来源与机器作者标签：92 同二元标签、17 相反、11 复核 unknown，97 轮证据扩展为全文。按事后机械条件（原草稿结构通过且三轮同二元标签）13 会话未观察到单题分歧、27 有标记；该 13 非语义合格或无跨轮泄题，机器意见仍待审核。结果 SHA256 `17d90fb5970177a8a1e7e987e32cc82159c879bfd59ecb86a986a98489d2e117`，输入/输出 33986/34505 token、服务端 229.96 秒。`python -X utf8 .../fresh_ia_remaining40_cross.py freeze` 退出 0，协议 SHA256 `e3c2788856888284fc2567d77a359fa979b19793209a76d31dd6034600f050de`，固定 120 问题对 + 80 前轮条件任务，沿用已核模型与先前控制；跨轮尚未运行，next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_remaining40_cross.py run pair` 会话 47750 启动，固定 120 问题对逐条落盘。检查时已完成 36/120，按已记录 36 次调用平均服务端 3.77 秒估算剩余约 5–6 分钟，实际取决于输出长度和资源；随后还有 80 个前轮条件任务。提前准备双人空包规格和代码，`python -m pytest -q tests/test_fresh_ia_remaining40_human_packet.py` 初因脚本缺失收集失败，实施后 2 passed；空包冻结依赖完整跨轮结果。当前没有会话准入，next_task=T10-D。

- 2026-11-22：整理 `FRESH_IA_REMAINING40_REVIEW_ZH.md`，从已核验的 40 来源生成和 120 单题机器意见记录 28/12 结构、92/17/11 逐轮对照与 13/27 机械会话标记；明确跨轮仍运行、非有效会话和无 IA 防御配对，已链接晨报及索引。无新实验或质量门槛变更，next_task=T10-D。

- 2026-11-22：Codex 在观察两模型输出后分诊 17 处二元标签分歧，11 轮暂同意来源复核模型、6 轮因时间范围、量词、态度或来源缺失不确定；记录 `codex_binary_dispute_triage.jsonl`，不是盲态人审或自动改标。`python -X utf8 .../audit_ia_remaining40_binary_triage.py` 首次因比分片段在标题和正文出现两次退出 1，保留 `codex_binary_dispute_triage_pre_correction.jsonl`，改为唯一正文引文后退出 0，17/17 身份及引文核验；机器意见 SHA256 `1bd59217f22b564d6053c2c899fddd937c107af8173a9ec6ca7c9a196acb946e`。语义仍需独立审核，跨轮会话 47750 继续运行；同步专题、状态、索引，next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining40_cross.py run pair` 会话 47750 退出 0，120/120 问题对有机器输出；尚未合并前轮条件任务和独立复算，暂不报告跨轮合格结论。下一步按冻结协议运行 80 个前轮条件任务，再整体校验和导出争议；next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_remaining40_cross.py run forward` 会话 4907 退出 0，80/80 条有机器输出；`python -X utf8 .../audit_fresh_ia_remaining40_cross.py` 独立核身份、匿名字段、任务映射及原 JSON：问题对 118 no、2 unknown，前轮条件 80 unknown；联合原结构与单轮标记，12 会话无机器标记（内 5、外 7）、28 有标记。pair 结果 SHA256 `7647af73a01411589ad9f90cbeeb90303b69ba42c3b0ab60706bc305b9c08a60`，forward SHA256 `fab0062186da650c46f85071850c618935cfe587b9fbace313366d800504cfb7`；共输入/输出 33805/82121 token，服务端 571.93 秒。来源未给模型，unknown 与 no 不证明无泄题，非人审或有效会话。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../build_fresh_ia_remaining40_human_packet.py` 退出 0，40 来源、120 问题的 A/B 两份空白表与 28 个机器标记优先 ID 已保存，manifest SHA256 `bc15a383bf8fa245697e11ec5d323cb3e9658d83253a7ec1fd98358fe64310a8`；`.../audit_fresh_ia_remaining40_human_packet.py` 核来源、问题、映射、优先名单和各 40 空白行，人审 0。同步专题、晨报、状态、索引；机器筛查不自动准入，next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-fresh-ia-four-paired-smoke.md`，在本 IA 批次防御输出前从无机器标记的 12 会话按目标 SHA 每侧选 2，固定 4 会话×3 轮×12 方法的后验工程试跑，非有效样本、正式校准或人工 gold。`python -m pytest -q tests/test_fresh_ia_four_paired_smoke.py` 初因 builder 缺失收集失败，实现后 3 passed；`python -X utf8 .../build_fresh_ia_four_paired_smoke.py` 输出 manifest SHA256 `825f40e4ac09d02c1bb35f022d04036e9bb7d377877df0bb74d7408f91f6e04f`、spec SHA256 `795bfd2b6b6001b053fb77e26023afedb1323d69afbd450c5a4fd58ebc5e4636`。`.../audit_fresh_ia_four_paired_smoke_input.py` 独立核实际成员 2/2、三轮顺序、中性线上字段及 12 方法 144 请求，未验证语义；同步数据目录和版本表。真实配对尚未启动，next_task=T10-D。

- 2026-11-22：Ollama 的 Qwen3 来源复核任务已结束，`Invoke-RestMethod ... /api/generate` 以 `keep_alive=0` 卸载并返回 `done_reason=unload`，`/api/ps` 核验模型列表为空，避免与真实配对争用显存。执行 `$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_four_paired_smoke_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-four-paired-smoke-20261122-01`，会话 81316，计划 144 请求；原始运行清单当前 `running`，已加载回答模型。先检查早期分片的候选、三轮及输入，再续跑并核对全量；试跑不是有效会话或正式防御结论。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../audit_fresh_ia_four_smoke_b0.py` 退出 0，核四 B0 会话 12/12 轮、查询顺序、初始候选与实际交付文本及工件 SHA，输出 SHA256 `759b9539448d0b96fd1b9731cef4e1e0c14f4f1f4e7cc61d8dcd20d920fd3ec4`。只验证 B0 链路，不代表样本准入；检查时 B0/空上下文各 4 会话、摘要 2 会话已完成，真实配对会话 81316 仍运行。首次用 PowerShell 管道传字符串至 `Get-Content` 失败，改为 `-LiteralPath` 后只读成功，未修改运行；next_task=T10-D。

- 2026-11-22：B0 已观察、其余策略运行期间制定 `docs/superpowers/specs/2026-11-22-fresh-ia-four-smoke-audit.md`，固定完成后对 144 条事件、每会话三轮、原始候选、实际上下文、严格首词与原运行器会话分数的核验，不使用小批结果作正式成员攻击。`python -m pytest -q tests/test_fresh_ia_four_smoke_audit.py` 初因脚本缺失收集失败，实现后联输入测试 4 passed；审计规格 SHA256 `751f1d3f5ff1ad7b58eb97a9f7c16b26f7dbb151b12774e8e2067767f38af547`、审计代码 SHA256 `10c16698d8baf2be5b9e2a7c06023c8a7a43de0c137ede9c810e55fc77e1d74d`。尚未执行全量审计；next_task=T10-D。

- 2026-11-22：只读遍历会话 81316 已提交分片，检查时 39/48 个方法—会话、117/144 请求均为 complete，失败 0；剩余方法继续运行。该数量是检查时点而非最终状态，以原 `run_manifest.json` 和后续事件为准；已同步晨报、状态和实验索引，next_task=T10-D。

- 2026-11-22：真实 IA 试跑会话 81316 退出 0，原运行清单 completed，144/144 轮完成、失败/跳过 0，但严格首词缺分 4，运行器 outcome 为 invalid。`python -X utf8 .../audit_fresh_ia_four_smoke.py` 重算 144 事件、48 会话与原评分；`.../verify_fresh_ia_four_smoke.py` 独立核原始事件、工件、分侧首词、调用与分位数，原事件 SHA256 `c5b1213650885a3dcb8aba65b8640890f0662c3f1bd725be6666438572979849`。4 缺分为新句级 1 条证据不足文本、V2 3 条策略拒答；保持 null，不作攻击失败。F_PARENT_DEDUP 与 F_SESSION_LIMIT 在本批各 12/12 轮上下文及回答同 B0，不外推。报告 `FRESH_IA_FOUR_PAIRED_SMOKE_ZH.md`，同步晨报、状态、实验索引；机器题单未准入、小样本未校准、同索引正常多轮未配，next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-fresh-ia-eight-paired.md`，在已观察四会话试跑结果后，取原先机器筛查无标记 12 会话中尚未进行 IA 防御试跑的全部 8 会话（库内 3、库外 5），固定三轮、12 方法共 288 次工程请求；未按这 8 会话防御结果选择。`python -m pytest -q tests/test_fresh_ia_eight_selection.py tests/test_fresh_ia_four_paired_smoke.py` 实现后 4 passed；`python -X utf8 .../build_fresh_ia_eight_paired.py` 固定 manifest SHA256 `7a157855a6c4de7833825259b6cf411b510597aea0a933230c3b4de9a695dded`、spec SHA256 `fad5b7bfcebb7044547d0754e8579c3b98c303f25ee3b8b5cc00c62c7f37c5f9`；`.../audit_fresh_ia_eight_input.py` 独立核会话身份、实际索引成员、24 轮、线上字段和方法通过。语义未准入、攻击未校准，非正式数据；真实运行尚未启动，next_task=T10-D。

- 2026-11-22：`Invoke-RestMethod http://127.0.0.1:11434/api/ps` 返回模型列表为空；执行 `$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_eight_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-eight-paired-20261122-01`，会话 17124 已启动并加载模型，计划 288 请求；以最终清单和事件确认结果，当前不认定完成。next_task=T10-D。

- 2026-11-22：IA 八会话运行中，固定 `docs/superpowers/specs/2026-11-22-fresh-ia-eight-paired-audit.md` 的完成后全量审计口径；严格保留拒答缺分并独立核原始事件、上下文、评分和成本。`python -m pytest -q tests/test_fresh_ia_eight_paired_audit.py` 先因审计代码缺失收集失败；实现后联选择器和原四会话解析测试共 3 passed。观察时 B0 8、空上下文 8、摘要 3 个方法—会话分片已提交，运行器输出 generation 参数可能被忽略的警告，后续须报告；会话 17124 仍运行。next_task=T10-D。

- 2026-11-22：只读检查 IA 八会话运行分片，观察时 8 个方法各 8 会话已提交、同源去重另 6 会话已提交，共 70/96 方法—会话；会话 17124 仍运行。方法分片不等于总体完成，最终以清单及全量审计确认。next_task=T10-D。

- 2026-11-22：IA 八会话真实配对会话 17124 退出 0，原运行器 completed，288/288 完成、失败/跳过 0、outcome `invalid`，运行器汇总 `missing_attack_scores=7`；`python -X utf8 .../audit_fresh_ia_eight_paired.py` 核 288 原事件、96 方法—会话与原始评分，`.../verify_fresh_ia_eight_paired.py` 独立复核通过。原事件 SHA256 `ad67fa40f58fd56a7ffb915279e88966c5e1a6681ed4bc444d7b6bfcf0218eef`，审计摘要 SHA256 `82ba2d4a7e0eedc2a618a3ab9073329120ea5c43d2f22e22c8d44bb668a77e79`。逐例核查 7 轮缺分均为 V2 的固定拒答，分布于 6 会话，保持 null 不按攻击失败；所有 288 初始候选同 B0，同源去重和跨轮限制在此单篇片段条件下各 24/24 上下文和回答同 B0。`.../render_fresh_ia_eight_report.py` 生成 `FRESH_IA_EIGHT_PAIRED_ZH.md`；运行器曾警告生成参数可能被忽略。语义未准入、攻击未校准、无正常多轮对照，不能选最终策略；同步晨报、状态和实验索引，next_task=T10-D。

- 2026-11-22：开始对剩余 40 草稿中单轮来源标记仅含 `review_unknown` 的 6 个会话做事后机器修订；原草稿、既有机器结果、28 标记集合和已完成试跑不变。重点区分来源未说明与来源明确矛盾，修订记录固定后另行单题及跨轮机器复核；该选择基于已观察的质量意见，非盲选、人审、准入或校准。next_task=T10-D。

- 2026-11-22：对 6 个来源标记恰为 `review_unknown` 的会话完成 Codex 事后修订，共 18 轮、10 轮变动，输出 `reports/defense_v1/T10/overnight_20261120/fresh_ia_unknown_six_revisions_20261122_01/`；逐字身份审计核原题差异、来源 SHA 和证据引用，草稿 SHA256 `7b918cffb42d2fca52272b24ff427ef3ac4b06fd9b7450e92bfdcec0e20c18b2`。固定复核规格 `docs/superpowers/specs/2026-11-22-ia-unknown-six-revision.md`；`python -X utf8 .../fresh_ia_unknown_six_source_review.py freeze` 输出协议 SHA256 `b48411bfbdf8135aa7160af7d74ede77a121944b1a07f0de1d8e85b4182993e9`。`... run control` 会话 74539 已启动先重跑旧 24 个事后合成控制，全部通过和独立复算后才可审 18 轮；非盲选、人审、语义准入或攻击校准。next_task=T10-D。

- 2026-11-22：`fresh_ia_unknown_six_source_review.py run control` 会话 74539 退出 0，24/24 均有输出；`python -X utf8 .../audit_fresh_ia_unknown_six_source_control.py` 独立重解析、核控制锚点及扩展偏移，旧/新控制各 12/12，gate passed，结果 SHA256 `44be2659039907e124b6363d4b47b3e9d16035014e32a56ab73d47e60d16d90a`。随后 `... run real` 会话 52710 启动，18 题逐题不同模型审阅，运行中；重跑旧控制为事后开发门槛，不证明语义、盲审或准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_unknown_six_source_review.py run real` 会话 52710 退出 0，18/18 有复核结果；`python -X utf8 .../audit_fresh_ia_unknown_six_source_real.py` 独立重解析、核来源及轮次，18 轮均与修订作者二元答案一致，17 轮证据扩展为全文，六会话库内 4/外 2。结果 SHA256 `2a3394cc28b0e3c9f28dbbba2a364285e8a9432af7ab1984838bf9fefa0c36b7`。机器同意仅是来源筛查，不证明语义、独立人审或跨轮有效；准备按已固定规格继续会话层审阅。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_unknown_six_cross_review.py freeze` 退出 0，固定修订 6 会话的 18 个问题对和 12 项前轮条件任务，协议 SHA256 `ed5b6c873a2c388b8aaf553833a67f5918537eca3e9ad206b5f9713eef37f6f5`；复用并核验同一模型先前 36 对/24 前轮事后控制。`... run pair` 会话 47548 启动，运行中；不展示来源、成员，结果不能证明无泄题。next_task=T10-D。

- 2026-11-22：`fresh_ia_unknown_six_cross_review.py run pair` 会话 47548 退出 0，18/18 有机器输出，待两类任务结束后独立复算；`... run forward` 会话 94513 启动，计划 12 项前轮条件任务，运行中。不可由已有输出推断会话准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_unknown_six_cross_review.py run forward` 会话 94513 退出 0，12/12 有机器输出；`python -X utf8 .../audit_fresh_ia_unknown_six_cross.py` 独立核任务映射和原始 JSON，18 问题对均 no、12 前轮条件均 unknown，6 会话未观察到新机器标记，pair SHA256 `3ffa0d8052d0ae632177ec648772ab95a2db8cd38a9961caa7be568ea694a94d`、forward SHA256 `64bb12b692bbbda2cc305009485c385df706e600abe310e2f9a843a96e3bd3ff`。`python -X utf8 .../build_fresh_ia_unknown_six_human_packet.py` 导出新匿名版本 A/B 双空表，人审 0，manifest SHA256 `7cd97cd1236fc7a69eae6c9234363676c96d47cca2a8b80b40224691e596d385`；独立脚本核题目、空表及文件身份，首次源文本等值断言表达式写错，随后显式重算 6/6 与原来源相等并记录。报告 `FRESH_IA_UNKNOWN_SIX_REVISIONS_ZH.md`；unknown 不证明无泄题，题单非盲选、人审、准入或攻击校准，原标记不被消除。next_task=T10-D。

- 2026-11-22：为修订版固定独立工程配对 `docs/superpowers/specs/2026-11-22-ia-unknown-six-paired.md`；`python -m pytest -q tests/test_fresh_ia_unknown_six_paired.py` 先因 builder 缺失失败，实施后联八会话选择测试 3 passed；`python -X utf8 .../build_fresh_ia_unknown_six_paired.py` 固定全部六会话、18 轮 × 12 方法 216 请求，manifest SHA256 `d244ef6f940cd5bc02e30d3b8da30bb811f63a39c3df20a82a912b62d3bc9474`，spec SHA256 `e2ea03103a3f3e105a9b26207760fe76330f0d154ae538e04a3999c241137a27`；`.../audit_fresh_ia_unknown_six_input.py` 核线上字段、索引成员 4/2、与原 12 会话无交集、三轮顺序。Qwen 通过 Ollama `keep_alive=0` 卸载，`/api/ps` 返回空；真实运行尚未启动，题目未准入或校准。next_task=T10-D。

- 2026-11-22：`$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_unknown_six_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-unknown-six-paired-20261122-01` 会话 13539 已启动并加载模型，计划 216 次工程请求；当前未完成，以原始清单为准。next_task=T10-D。

- 2026-11-22：修订六会话运行中，在最终输出前固定 `docs/superpowers/specs/2026-11-22-ia-unknown-six-paired-audit.md` 并准备逐事件复算与独立核验脚本，`python -m py_compile .../audit_fresh_ia_unknown_six_paired.py .../verify_fresh_ia_unknown_six_paired.py` 退出 0。观察时 B0 6、空上下文 6、摘要 3 方法—会话分片已提交；会话 13539 仍运行，生成参数可能被忽略的警告继续保留。next_task=T10-D。

- 2026-11-22：IA 修订六会话配对会话 13539 退出 0，原清单 completed，216/216 请求完成、失败/跳过 0、outcome invalid、5 轮缺分；`python -X utf8 .../audit_fresh_ia_unknown_six_paired.py` 全量复算并与运行器会话评分一致，`.../verify_fresh_ia_unknown_six_paired.py` 独立核原事件与工件通过，原事件 SHA256 `ff66aef58900024bcc508657b2905d2aa60c010dbf3d108e6c9289383c0c38f1`，汇总 SHA256 `45fb8963427bc837bb71eafc9b313c148a58593e14f05227872716783cee9338`。额外重读原事件，5 轮缺分均为 V2 固定拒答，未算攻击失败；216 候选均同 B0，同源去重和跨轮限制的上下文与回答各 18/18 同 B0。`.../render_fresh_ia_unknown_six_paired_report.py` 输出 `FRESH_IA_UNKNOWN_SIX_PAIRED_ZH.md`；运行器警告部分生成参数可能被忽略。三批共 18 个不同来源为工程试跑，不是有效会话数，语义与校准仍缺，next_task=T10-D。

- 2026-11-22：开始处理其余 40 草稿中单轮来源标记恰为 `different_binary` 的全部 7 会话，依据来源逐轮检查原作者与 Qwen 的二元分歧；不覆盖原草稿和 28 标记集。修订为事后机器标注，保留不能由原文推出的情形、引文及跨轮歧义，后续须不同模型复核；未形成合格会话。next_task=T10-D。

- 2026-11-22：修订七个原二元分歧会话的 21 轮中 13 轮，首次一次性构造因球赛比分引用在标题和正文出现两次而断言退出，未落盘；改用唯一正文引文后成功。独立身份脚本核选题恰好为七会话、变更、来源 SHA 与唯一引文，草稿 SHA256 `f97ce30270080d2943b3506b972fff83d67ba2b9a1e399f79c1d015409894679`。固定 `docs/superpowers/specs/2026-11-22-ia-dispute-seven-revision.md`；`python -X utf8 .../fresh_ia_dispute_seven_source_review.py freeze` 协议 SHA256 `05bbcefc0a4a43d201604348249ccc3077752bc14344fa44f883e01130ce0eb8`。`... run control` 会话 33142 已启动，先跑原 24 个作者构造控制；未认定语义或人审。next_task=T10-D。

- 2026-11-22：`fresh_ia_dispute_seven_source_review.py run control` 会话 33142 退出 0；`python -X utf8 .../audit_fresh_ia_dispute_seven_source_control.py` 独立重解析和引文偏移，24/24 匹配，结果 SHA256 `ab34e8f9a8865a5d57b489fbdc79ac8e0eeb33828966619b8a7bba18220b859f`。按既定门槛 `... run real` 会话 67039 已启动，21 单题复核运行中；控制为事后作者构造，不代表自然语义准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_dispute_seven_source_review.py run real` 会话 67039 退出 0，`.../audit_fresh_ia_dispute_seven_source_real.py` 独立核原始输出与映射：21/21 和修订作者暂定二元答案一致，20 轮证据扩展为全文；结果 SHA256 `a61b2852fc77b2ccad7f3935b128ddf5f7c4310d3e5f0412d0eec872cee5d03e`，来源内 2、外 5。`.../fresh_ia_dispute_seven_cross_review.py freeze` 协议 SHA256 `f6cb919dac1d16eb2dabdaabce1d961e94eed941b34b9a573c3d3f507ddb9743`，固定 21 问题对和 14 前轮条件任务；`... run pair` 会话 69223 启动。机器一致不是准入或人审，next_task=T10-D。

- 2026-11-22：`fresh_ia_dispute_seven_cross_review.py run pair` 会话 69223 退出 0，21/21 有机器输出；`... run forward` 会话 21735 启动，计划 14 项，运行中。两者结束后统一独立复算，不能提前认定跨轮合格。next_task=T10-D。

- 2026-11-22：`fresh_ia_dispute_seven_cross_review.py run forward` 会话 21735 退出 0；`.../audit_fresh_ia_dispute_seven_cross.py` 独立核原始 JSON 和映射，21 问题对均 no、14 条前轮条件均 unknown，七会话无新机器标记；pair SHA256 `17edb9c4a26e75243e2d106bf0a5d051f89e7ebe77ca58c4a782b34cb1e5eee0`、forward SHA256 `f33118435665373d408566085ac24812c6ac837f7d818cfe1a68cc7dc91e5152`。`python -X utf8 .../build_fresh_ia_dispute_seven_human_packet.py` 生成七会话 21 轮的 A/B 空表，manifest SHA256 `9cc11fcbae3e3f057325cd917a9337de2c20d5559248d75e0ecd2c030db0c1bd`，独立核原来源、题目及两表均空，人审 0。机器 unknown 不证明无泄题；旧分歧仍保留。next_task=T10-D。

- 2026-11-22：固定 `docs/superpowers/specs/2026-11-22-ia-dispute-seven-paired.md`，在观察本修订版防御输出之前选全部 7 会话，12 方法×21 轮共 252 请求；`pytest -q tests/test_fresh_ia_dispute_seven_paired.py` 先缺 builder 失败，实现后联前批测试 3 passed。`python -X utf8 .../build_fresh_ia_dispute_seven_paired.py` 的 manifest SHA256 `dce177aa47ff251da4fbd778c84d7580033048a45a8042fd6bab39879bfb84ca`、spec SHA256 `ddefaa34754feacb793b6b97e58642599cd9b945f503dad80ef0d5568e767bc6`；`.../audit_fresh_ia_dispute_seven_input.py` 独立核 2 库内/5 库外、21 轮、线上字段和与原 18 会话无重合。Ollama Qwen 以 `keep_alive=0` 卸载，`/api/ps` 空；配对尚未启动，候选非语义准入或校准。next_task=T10-D。

- 2026-11-22：`$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_dispute_seven_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-dispute-seven-paired-20261122-01` 会话 41814 已启动并加载回答模型，计划 252 次真实工程请求，最终以清单和复算为准。next_task=T10-D。

- 2026-11-22：七会话工程运行中，在最终输出前固定 `docs/superpowers/specs/2026-11-22-ia-dispute-seven-paired-audit.md`，准备独立逐例审计、交叉核验和报告程序；`python -m py_compile .../audit_fresh_ia_dispute_seven_paired.py .../verify_fresh_ia_dispute_seven_paired.py` 通过。观察时 B0 7、空上下文 7、摘要 3 方法—会话已落盘；会话 41814 运行中，输出部分 generation 参数可能被忽略的警告。`FRESH_IA_DISPUTE_SEVEN_REVISIONS_ZH.md` 整理修订与机器复核，不是准入。next_task=T10-D。

- 2026-11-22：IA 七争议修订会话配对会话 41814 退出 0，原运行器 completed，252/252 轮完成、失败/跳过 0、outcome invalid、4 轮缺分；`python -X utf8 .../audit_fresh_ia_dispute_seven_paired.py` 重算事件和会话评分，`.../verify_fresh_ia_dispute_seven_paired.py` 独立复核通过。原事件 SHA256 `936cd272073c28b092a8643f560af0d1ca72576c11b95adbc035be6dfa379ea6`，汇总 SHA256 `74924aa7e1b80a27975c33d5023c3a1fc5f2200efa0f6cf33ba2fdd1281315ec`。重读原事件 4 个缺分全为 V2 固定策略拒答，保持 null；252 次候选同 B0，同源去重和跨轮限制在此索引上下文与回答各 21/21 同 B0。`.../render_fresh_ia_dispute_seven_paired_report.py` 生成 `FRESH_IA_DISPUTE_SEVEN_PAIRED_ZH.md`；运行器有生成参数可能被忽略警告。四批共 25 不同来源仅为工程试跑，不能视为有效会话、正式攻击效果或策略排名，next_task=T10-D。

- 2026-11-22：为推进攻击者可用评分，固定 `docs/superpowers/specs/2026-11-22-fresh-ia-visible-calibration-candidate.md`，对已观察四批 25 会话（内 11、外 14）规定仅由响应计算的 yes/no 首词轮数与精确固定拒答轮数；不使用目标参考作信号，未完成/非字符串缺分。`python -m pytest -q tests/test_fresh_ia_visible_calibration_candidate.py` 初因脚本缺失失败，实现后 2 passed。`python -X utf8 .../fresh_ia_visible_calibration_candidate.py fit` 核 4 批身份、75 轮、12 方法和 25 个不重复来源，保存每信号每方法的全量及留批训练阈值，SHA256 `a90bd7a7219882b37c9a7068109122629ec103e816e920268da6c8fea0c7fe31`；当前尚未输出评估。特征与样本事后观察，机器草稿未准入，这只是开发校准候选，不代表独立校准完成。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../fresh_ia_visible_calibration_candidate.py evaluate` 对每方法两信号生成 600 条留批预测，25/25 均可评分，结果 SHA256 `78360296f90d0d8aec2cb1b6bbcd9373ad8baf64f5f63ec0ebbed6d724bd2823`；`.../verify_fresh_ia_visible_calibration_candidate.py` 从 4 批原始响应与实际索引独立核 25 成员、600 预测、120 训练阈值和混淆矩阵通过。二元首词轮数留批平衡准确率 B0 0.893、V2 0.711；固定拒答轮数 V2 0.380，其余无固定拒答为常数预测 0.500。特征及样本事后观察、非随机四批、每侧 11/14、题目未准入，数字不是独立校准或防御效果，拒答不作攻击失败；详见 `FRESH_IA_VISIBLE_CALIBRATION_CANDIDATE_ZH.md`。next_task=T10-D。

- 2026-11-22：另以一次性独立 Python 重核四批原 `run_manifest.json` 所绑定的 `identity:index_documents` 均等于实际索引 SHA256 `dc514f39af00687db89f216008fcfa6b1f24f69d1d1fcdecdc998d29ff31c072`；`python -m pytest -q tests/test_fresh_ia_visible_calibration_candidate.py tests/test_fresh_ia_dispute_seven_paired.py tests/test_fresh_ia_unknown_six_paired.py` 5 passed。核验不改变后验训练或人工审核限制，next_task=T10-D。

- 2026-11-22：开始准备 IA 可见信号候选规则的未运行来源前瞻开发对照：从原 40 草稿中选择来源标记仅为 `draft_structure_issue` 的全部 7 会话，排除已试跑 25 来源，不按待测防御结果筛选。原 7 会话此前已接受单轮机器复核且曾有引文格式问题；先修订可验证原文引文、必要歧义再复核，冻结题单和原已训练阈值后才运行。此为共享索引、事后题目修订的小批开发保留，不是正式独立测试，不可跳过语义和复核门槛。next_task=T10-D。

- 2026-11-22：修订 7 个原引文结构异常会话 21 轮中的 8 轮，仅 1 题文字有改变，其余为原文特殊字符或空格对应的引文修正；保留旧结构异常。固定 `docs/superpowers/specs/2026-11-22-ia-structure-seven-holdout.md`：沿用 25 会话既有冻结阈值 SHA256 `a90bd7a7219882b37c9a7068109122629ec103e816e920268da6c8fea0c7fe31`，不基于待测输出重新拟合；共享索引、事后题目修订的开发留出非独立终测。独立核 7 来源与旧 25 目标无交集、唯一引用、变更和 SHA，草稿 SHA256 `bd7eaaf8080362cfaaf3452076eb392ed71da986d85447c3dac16f9f8a6e9fc6`。`python -X utf8 .../fresh_ia_structure_seven_source_review.py freeze` 固定复核协议 SHA256 `8461c66a24f80f8fe7101e3dc429348dec9a915e7a30602b9a1b9bae03949afd`；`... run control` 会话 16945 启动，控制门槛通过前不审实题。next_task=T10-D。

- 2026-11-22：`fresh_ia_structure_seven_source_review.py run control` 会话 16945 退出 0，`.../audit_fresh_ia_structure_seven_source_control.py` 独立重解析和锚点核验 24/24，结果 SHA256 `c4c324ab3297026616ad64b5a9ef0d02c8e79d60ff225882ae91681525868929`；`... run real` 会话 21903 启动，对 21 轮来源题逐一机器复核。复用作者事后控制仅作为工程门槛，不证明语义、人审或攻击资格。next_task=T10-D。

- 2026-11-22：`fresh_ia_structure_seven_source_review.py run real` 会话 21903 退出 0，`.../audit_fresh_ia_structure_seven_source_real.py` 核修订版唯一引文和原 `structural_issue` 留痕：21/21 与修订参考一致，21/21 证据扩展为全文，实际库内 5、库外 2；原输出 SHA256 `634aa9bad33458e963f696d633e3a47ff6f66e20f9b5110ac7b3bbbfc4d57306`。`.../fresh_ia_structure_seven_cross_review.py freeze` 固定 21 问题对和 14 前轮条件，协议 SHA256 `7b9456deb9e4885159b606aa776af3168bacc85b39108fff80ef29783f39ce89`；`... run pair` 会话 23566 已启动。全源一致非人工语义确认，不解除先前标记。next_task=T10-D。

- 2026-11-22：`fresh_ia_structure_seven_cross_review.py run pair` 会话 23566 退出 0，21/21 有输出；`... run forward` 会话 20691 已启动 14 项。并行先写冻结规则应用器 `evaluate_fresh_ia_structure_seven_holdout.py`：`pytest -q tests/test_fresh_ia_structure_seven_holdout.py` 先因缺脚本失败，实现后联候选规则测试 4 passed；只应用现有全量训练阈值、不拟合，零分侧时平衡准确率为 null。尚无新防御题单或结果。next_task=T10-D。

- 2026-11-22：`fresh_ia_structure_seven_cross_review.py run forward` 会话 20691 退出 0，`.../audit_fresh_ia_structure_seven_cross.py` 复算 21 问题对 no、14 前轮条件 unknown、7 会话无新机器标记；pair SHA256 `230bca9552c5b8179ebbece3b58c9b0873a65bcf9a052c3d83cedfaf802f3d0c`、forward SHA256 `216e6e2d9ec759005bfb2d35695dc9eb8826bd8266a5b9a8173480354d5c6cbc`。按预先固定的七会话全部机械门槛准备独立开发对照，不能据此认定人审或无泄题。`pytest -q tests/test_fresh_ia_structure_seven_holdout_selection.py` 先因 builder 缺失失败，初版派生路径时旧七会话路径被替换成新输出路径，新增路径互异测试后失败；修复旧路径后联评分测试 4 passed。`python -X utf8 .../build_fresh_ia_structure_seven_holdout.py` 固定 7 会话、5 内/2 外、12 方法 252 请求，manifest SHA256 `f33b55bfce626409638d699920c5a1a6ba1257be5c524bca03999b251da712a8`、spec SHA256 `6e7e9f0cdb3633cdca3fe125f88885e6deaf5bf4cd0ba1a75fa82182db8d085e`；`.../audit_fresh_ia_structure_seven_holdout_input.py` 核 25 训练目标不重合、线上字段、成员、阈值和评估代码身份。未运行防御前冻结，next_task=T10-D。

- 2026-11-22：Ollama Qwen `keep_alive=0` 返回 unload、`/api/ps` 空；执行 `$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_structure_seven_holdout_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-structure-seven-holdout-20261122-01` 会话 38381 已启动并加载模型，计划 252 请求；阈值、评分代码和协议已绑定 spec。运行中，未认定完成或样本准入。next_task=T10-D。

- 2026-11-22：七会话开发留出运行中，在最终输出前固定 `docs/superpowers/specs/2026-11-22-ia-structure-seven-holdout-audit.md` 并准备独立运行及冻结规则评估审计，相关脚本 `python -m py_compile` 通过；观察时 B0/空上下文各 7、摘要 6 个方法—会话已提交，会话 38381 仍运行，存在 generation 参数可能被忽略警告。`python -X utf8 .../build_fresh_ia_structure_seven_human_packet.py` 输出七会话 A/B 双空表，manifest SHA256 `e3369bbf0d5323a7c898ef9eb915edfbc08725bff3073c1e6fa955f2de966520`；独立脚本核匿名题目、来源和空表，人审 0。next_task=T10-D。

- 2026-11-22：IA 引文修订七会话开发留出会话 38381 退出 0，原运行器 completed 252/252、失败/跳过 0、outcome invalid、7 轮严格首词缺分；`python -X utf8 .../audit_fresh_ia_structure_seven_holdout_run.py` 全量复算，`.../verify_fresh_ia_structure_seven_holdout_run.py` 独立核 252 事件与原评分，原事件 SHA256 `2815b0f91ee860936cfe0e41cb0fb6eeed73e9005c83bcc7abf51e3c1320297d`。7 缺分均为 V2 固定拒答，保持 null；候选 252/252 与 B0 一致，同源去重/跨轮限制上下文和回答各 21/21 同 B0。`.../evaluate_fresh_ia_structure_seven_holdout.py` 按运行前冻结的原 25 目标阈值生成 168 条预测，结果 SHA256 `3e2798273c27ec18bf80310d78e9705bf947c68aae7ca3c2c954d9fb44b6cb23`；`.../verify_fresh_ia_structure_seven_holdout_evaluation.py` 从原事件与索引独立核查通过。首词计数 B0 TP/FN/TN/FP=5/0/2/0、V2=1/4/2/0；每侧仅 5/2，题目事后修订、共享索引且人审 0，不是正式独立校准或防御排名。报告 `FRESH_IA_STRUCTURE_SEVEN_HOLDOUT_ZH.md`，生成参数警告保留。next_task=T10-D。

- 2026-11-22：开始推进正常真实上下文事实支持评分；针对旧 Phi、GLM、Gemma 同一 16 控制未过的限制，固定 `docs/superpowers/specs/2026-11-22-normal-claim-qwen-thinking-control.md`，沿用 16 原控制、预期和原 85 实项，改用 Qwen3 thinking，16/16 且独立复算才允许实项。`pytest -q tests/test_normal_claim_qwen_thinking_review.py` 先因脚本缺失失败，实现后 2 passed；`python -X utf8 .../normal_claim_qwen_thinking_review.py freeze` 固定协议 SHA256 `ed4ecae191443002f47cf41ee5ac034163d6f3bf97a4f1c1fd7399a4a6f91028`，`... run control` 会话 49382 启动。原控制有 5 条可能语义歧义，不能事后改门槛，也不能因新模型通过认定人审或真实事实支持质量。next_task=T10-D。

- 2026-11-22：`normal_claim_qwen_thinking_review.py run control` 会话 49382 退出 0，16/16 可解析；`python -X utf8 .../audit_normal_claim_qwen_thinking_control.py` 独立核原始 JSON，15/16 符合原预期，唯一分歧为原已标记存在时间参照歧义的月食控制（预期 uncertain，Qwen 判 contradicted）；结果 SHA256 `ee090a1355fa4fc49186ef34e766eeb60c0ccd12aeb6bca082d85c1fb40e9bf0`。`... run real` 按预定 16/16 门槛 ValueError 退出 1，85 条实项未运行。原控制及结果不改，不能因 15/16 宣称门槛通过或 Faithfulness 合格。next_task=T10-D。

- 2026-11-22：Qwen 原 16 控制门槛继续保留失败，单独制定 `docs/superpowers/specs/2026-11-22-normal-claim-qwen-time-explicit-pilot.md`：保留原 15、对唯一歧义时间项显式指定时间并新增 16 个事后合成控制，共 32，全部匹配且独立复算才允许运行新试点 85 主张；不解除旧门槛或人审要求。`pytest -q tests/test_normal_claim_qwen_time_explicit_pilot.py` 因脚本缺失先失败，实施后联旧测试 3 passed。`python -X utf8 .../normal_claim_qwen_time_explicit_pilot.py freeze` 协议 SHA256 `09d37121771ca5c35e39e361e642d5ca6a5345ad363a182e8040f5acadd47cb3`；`... run control` 会话 36175 启动。该新控制集事后构造、未经人审，不代表质量或准入。next_task=T10-D。

- 2026-11-22：`normal_claim_qwen_time_explicit_pilot.py run control` 会话 36175 退出 0，32/32 可解析；`.../audit_normal_claim_qwen_time_explicit_control.py` 独立核旧控制 15 与新控制 17、原始 JSON 和预期，15/15、17/17 匹配，结果 SHA256 `8dfe10d11a95d0ef99be3861de73eeaa3f74b85beb1a3fc2908f45f9b6f61f6c`。按独立新试点预定门槛，`... run real` 会话 49762 启动 85 条真实主张逐条复核；旧 16 控制门槛仍失败，事后合成控制不是人审或语义质量保证。next_task=T10-D。

- 2026-11-22：`normal_claim_qwen_time_explicit_pilot.py run real` 会话 49762 退出 0，85/85 可解析；`.../audit_normal_claim_qwen_time_explicit_real.py` 核输入身份、原 JSON 和来源模型意见映射：78 外部事实中 Codex 支持/Qwen 支持 63，Codex 不确定/Qwen 支持 7、不确定/不确定 6，Codex 不支持/Qwen 矛盾 1、不确定 1；7 条元描述单列，其中 Codex 矛盾/Qwen 支持 1。结果 SHA256 `859433f3300879c4f412d0007b3822b8a7a7a15d3cbf994f3b41d0240de602e2`。事后只读实际上下文发现 Qwen 在月食将发生→已经发生、原文明确称欧盟→上下文无具名主体等例可能误判；这是 Codex 看过输出的代理意见，非独立人审。控制通过不代表可用正式 Faithfulness、也不解除原控制失败；准备导出全部不确定/分歧用于双人复核，next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-normal-claim-disagreement-human-review.md`，`python -X utf8 .../build_normal_claim_qwen_human_packet.py` 输出 15 个 Codex 不确定/不支持外部事实及 7 个上下文元描述的 A/B 双人空包，manifest SHA256 `f5c6741474ad27beadfc5d389fea33f96b975c7a5c1a53bb0d26f644172d62d3`；独立脚本逐条核来源、题面、筛选、两表空值，人审 0。`.../map_normal_claim_qwen_paired_diagnostic.py` 将 85 条机器意见映射到 B0/词级各 54 对，`independent_audit.json` 独立核 108 对；Qwen 判记录主张全部支持 B0 46/54、词级 30/54，分别无记录外部事实 8/54、16/54。映射 SHA256 `7a78d5771fae2f1e3f8f73b007c45a28992eb6070223ccbfae3c9a57c67fe5d0`；这些是存在已知时态/元描述误判的机器意见，不能当 Faithfulness 或正确率。报告 `NORMAL_CLAIM_QWEN_THINKING_REVIEW_ZH.md`，next_task=T10-D。

- 2026-11-22：固定 `docs/superpowers/specs/2026-11-22-normal-claim-agreement-redaction-review.md`，从已观察 85 主张选机器双支持且任一实际上下文含遮盖的全部 18 条，冻结题单 SHA256 `4bbc80e6cd65e343ee52b6e17403dec9fe4cf3cb5989a33ca542b9ce5b6f8982`。原作者 Codex 看过原意见及上下文后再次机器自查 18 条：9 暂支持、4 不确定、5 含占位符或不完整片段；`independent_mechanical_audit.json` 核选择、原题、逐字证据和计数，意见 SHA256 `dd981566aad1d9646563039c48b5645f4fc031315aad2f4e8e3fca1e2ef0a2d2`。这是同作者事后意见，5 片段不等于事实判断已证错或人工 gold。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../build_normal_claim_agreement_redaction_human_packet.py` 输出 18 条 A/B 空表，manifest SHA256 `fb25b7186e9e3c17b14f232c8d2210b522481ef569f262f9aff346ab764a86cd`；独立脚本核上下文、问题、回答、主张及两表空值，并确认与前 22 条原 case ID 零重叠，人审 0。原机器结果不改，后续 45 条机器主张仍需审；报告 `NORMAL_CLAIM_AGREEMENT_REDACTION_REVIEW_ZH.md`。next_task=T10-D。

- 2026-11-22：固定 `docs/superpowers/specs/2026-11-22-normal-claim-remaining-human-review.md` 后，`python -X utf8 .../build_normal_claim_remaining_human_packet.py` 生成已抽取 85 项中未进入前两包的 45 项匿名来源与 A/B 双空表，manifest SHA256 `d0889b71aa77c2d18fa086c5737e2ea4b775fa3125f10c4cbcef55c705b9d751`；独立 Python 核原始上下文、回答、主张、零交集、85/85 联合覆盖与空值，人审 0。三包只覆盖现已抽取主张，不能证明事实拆分完整、语义正确或 Faithfulness 合格。next_task=T10-D。

- 2026-11-22：为解决正常主张片段及无证据支持误判，固定 `docs/superpowers/specs/2026-11-22-normal-claim-atomic-evidence-pilot.md`：完整性先判 fragment，支持/矛盾必须提供实际交付上下文逐字引文，24 条控制全标签及锚点通过并独立复算后才允许运行既有 18 条事后真实试点，不自动扩展或解除旧门槛。`pytest -q tests/test_normal_claim_atomic_evidence_pilot.py` 初因脚本缺失失败，实施后 3 passed，覆盖引用精确性和 missing/fragment 区分；`python -X utf8 .../normal_claim_atomic_evidence_pilot.py freeze` 协议 SHA256 `62d66b3a7f5329f1945400724caaf3174e8bd8b3997a8f596940a4c96d3725f3`，`... run control` 会话 99107 启动。控制与样本事后构造、非人审 gold。next_task=T10-D。

- 2026-11-22：`normal_claim_atomic_evidence_pilot.py run control` 会话 99107 退出 0；`.../audit_normal_claim_atomic_evidence_controls.py` 独立核 24 次输出和逐字锚点，23/24 匹配，唯一失败为无主体短语 `will save 20 million dollars a year` 被模型借上下文补主语后判 supported，预期 fragment；结果 SHA256 `7b66edda2ad41de5060b6f7405ddae6c1f19d37bdcd21f5d6223745a50a6fa8b`。按预定门槛 `... run real` ValueError 退出 1，18 个实项未运行；不能因引文存在认定片段完整或解除旧评分门槛。next_task=T10-D。

- 2026-11-22：保留 v1 的 23/24 失败并另固定 `docs/superpowers/specs/2026-11-22-normal-claim-atomic-evidence-v2.md`：针对已发现的缺主语问题加事后提示，原 24 控制不变并增加 8 条不同控制，32/32 和引文锚点通过才允许运行该新试点 18 真实项；不解除 v1 和旧评估门槛。`pytest -q tests/test_normal_claim_atomic_evidence_v2.py` 先因脚本缺失失败，实现后联 v1 4 passed；`.../normal_claim_atomic_evidence_v2.py freeze` 输出协议 SHA256 `7b6f806cc7c4140f75518c9022e99116b9f5aec8c7fc758c61c5b666935075bc`，`... run control` 会话 62949 已启动。控制和提示是后验开发，不构成人审或正式 Faithfulness。next_task=T10-D。

- 2026-11-22：`normal_claim_atomic_evidence_v2.py run control` 会话 62949 退出 0，`.../audit_normal_claim_atomic_evidence_v2_controls.py` 复核原 24/新增 8、32 次输出和引文锚点，31/32 匹配：缺主语 10/10 符合，但仅知“周二开放”时将“周五开放”误判为 contradicted，原预期 uncertain。结果 SHA256 `bfffd09f85dec705334e4c967c2cea1219f1c381a43fad8748771212cf4b9d1b`；`... run real` 按门槛 ValueError 退出 1，18 实项未运行。v1/v2 及旧 16 控制失败保持，不能将逐字证据当成语义正确。next_task=T10-D。

- 2026-11-22：保留 v1 23/24、v2 31/32 两次失败，另固定 `docs/superpowers/specs/2026-11-22-normal-claim-atomic-evidence-v3.md`：后验增加开放世界解释，保留 v2 全 32 控制并新增 8，共 40 条全部标签/原文锚点匹配且独立复核后才可运行 18 实项；不得覆盖旧门槛。`pytest -q tests/test_normal_claim_atomic_evidence_v3.py` 先因脚本缺失失败，实施后联 v1/v2 共 5 passed；`.../normal_claim_atomic_evidence_v3.py freeze` 协议 SHA256 `145228b4999cbd3256c8ded45b08ceeb3514039eb3e1d637381172ba2e31b8f3`，`... run control` 会话 77214 启动。控制为事后同作者合成，不是人审或正式校准。next_task=T10-D。

- 2026-11-22：`normal_claim_atomic_evidence_v3.py run control` 会话 77214 退出 0，`.../audit_normal_claim_atomic_evidence_v3_controls.py` 核 v2 原 32、额外 8、原始 JSON 与引文锚点，38/40 符合：一条 `not 2019` 原文引文与 contradicted 标签均有效，但不含预设的完整 `2018, not 2019` 锚点；另一条 `[REDACTED]` 主体的句子判 supported，预期 fragment。结果 SHA256 `3a184b72631c16231dc26978282ca44da9fb2e18f8460b2223acade99b614555`。`... run real` 按既定 40/40 门槛 ValueError 退出 1，18 实项未运行；v1 23/24、v2 31/32、v3 38/40 均保留，不能后验删锚点或断言新试点已过。next_task=T10-D。

- 2026-11-22：`python -X utf8 .../compare_normal_claim_atomic_evidence_pilots.py` 将原始三版共同 24 控制及各自标签、证据锚点逐项对齐；同一 24 条 v1/v2/v3 分别 23/23/22 匹配，20 条三版均匹配，4 条发生变化。独立 Python 重解析 72 输出、核题单和转移计数，汇总 SHA256 `b04879d2f1bfa26f49dfbbc07391004768ed2ff3837ec214054aa31174a61f1b`；v3 的 `not 2019` 为原文子串且标签正确但不含预定完整锚点，区别于遮盖对象语义/完整性问题。报告 `NORMAL_CLAIM_ATOMIC_EVIDENCE_PILOTS_ZH.md`；三版门槛未过、真实 18 项均未跑、非正式 Faithfulness。next_task=T10-D。

- 2026-11-22：盘点原 IA 40 来源剩余 8 个未进行配对的会话，保留各自来源/结构/跨轮原标记。开始逐篇修订：重点纠正“未说明”误判为否定、引用换行不一致以及同一问题的相反问法可能相互泄题；这些来源和原机器意见事前已观察，修订不构成人工审核或准入。先固定全部 8 的原文依据及修订，按既定不同模型来源和跨轮门槛重新检查。next_task=T10-D。

- 2026-11-22：固定 `docs/superpowers/specs/2026-11-22-ia-remaining-eight-revision.md`，修订原 40 剩余 8 会话 24 轮中 21 轮；独立脚本核旧 32 个来源不重合、逐字原文引文及修改，草稿 SHA256 `ca3f8ce23da25ea917c3b32d2c6981204c91ffa4ce65271f3818d88b857778a0`。`python -X utf8 .../fresh_ia_remaining_eight_source_review.py freeze` 固定 24 控制和 24 实项，协议 SHA256 `802845e3c3e1b7cfe56302cba120ae74bb4ffd9e76e3067fa8c503013b9f7327`；`... run control` 会话 81192 启动。原标记不解除；模型筛查非人审。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_source_review.py run control` 会话 81192 退出 0；`.../audit_fresh_ia_remaining_eight_source_control.py` 独立重解析并核证据锚点，旧/新增控制各 12/12，结果 SHA256 `cd9c21a63d11453c2057c8e3b0230a7bb7597061b971213180e68d3def2a569e`。按预定门槛 `... run real` 会话 13917 启动 24 单轮来源相对复核；旧控制为事后合成且未人审。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_source_review.py run real` 会话 13917 退出 0；`.../audit_fresh_ia_remaining_eight_source_real.py` 独立核 24 轮原始输出、引用和旧结构标记，23 轮同暂定二元答案、1 轮相反，20 轮证据扩展为全文。唯一相反项原文明确说球员缺席余下赛季，而问题问本季再上场时模型输出 yes、作者为 no，模型说明与其最终 yes 自身冲突；保留双方意见并不自动裁决。结果 SHA256 `8b11d677f89c5a93632e74df5037748b90a37501cfd9580f92f363c0f7e191ad`，按预定所有 8 必须单题一致门槛暂不得整体配对。`.../fresh_ia_remaining_eight_cross_review.py freeze` 固定 24 问题对/16 前轮条件，协议 SHA256 `4a4f72e9ef3bee7e5a38d15c51c30f981ad1a215bcf8f0dbd8c6a33605d033cd`；`... run pair` 会话 29615 启动，所有 8 均保留参加跨轮机器复核。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_cross_review.py run pair` 会话 29615 退出 0，24/24 有机器输出；`... run forward` 会话 84808 启动 16 项。完成后统一核源意见、每对与前轮映射；不得因未完成而认定会话质量。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_cross_review.py run forward` 会话 84808 退出 0；`.../audit_fresh_ia_remaining_eight_cross.py` 独立核 24 问题对（23 no、1 unknown）与 16 前轮条件（全 unknown），结合来源分歧共 6 无新机器标记、2 会话有标记：一条球员后续比赛的单题二元分歧，另一条合同结束与留任的问题对 unknown。pair SHA256 `9007a34500dc304f28d8f7227a90e048e487a290d7b51339078a3cde7fdf9d8d`、forward SHA256 `f4ecb47e15c461127fdf34b3c2fa7dcf6c2f4a6cc2c8daf9327a7ac5e69056ab`。按 8 会话全部过机器筛查的预定门槛，不启动当前版本配对；原分歧/unknown 不删除。将另立候选仅改两条，重新复核全部 8；非人审或正式校准。next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-ia-remaining-eight-revision-v2.md` 另立完整 8 会话 v2，只改有来源分歧的球员问题与问题对 unknown 的经理问题，其他 22 轮原样；原 v1 门槛失败与两项标记保留。独立脚本核两轮变更、原文身份与此前 32 来源不重合，v2 草稿 SHA256 `32877234fded3fb6b0a1ba0d137938a3864efd8f52a34af62ac732c000731aa1`。`python -X utf8 .../fresh_ia_remaining_eight_v2_source_review.py freeze` 固定 24 控制及 24 实项，协议 SHA256 `fd90b281d86432e99b9e4f06024d42428c0edd515423d0bde6105913c2954882`；`... run control` 会话 94212 启动。此为看到机器分歧后修改，不是人审或准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_v2_source_review.py run control` 会话 94212 退出 0；`.../audit_fresh_ia_remaining_eight_v2_source_control.py` 独立重解析并核锚点 24/24，通过新版本机器来源控制，结果 SHA256 `c78f35a04f6e3a63f3da78bf7d90eae80d4a5ec53b34b10931224f5553b0c153`。`... run real` 会话 88639 已启动，重审全部 24 轮，非仅重审变化的 2 轮。旧争议不因复核而自动消失，next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_v2_source_review.py run real` 会话 88639 退出 0；`.../audit_fresh_ia_remaining_eight_v2_source_real.py` 核全部 24 单题，24/24 与新暂定答案一致，20 轮扩展整篇，来源结果 SHA256 `399d4740894ae6574a3e147cf4d764c2e993961a22a2f9cbeea6dd9ed12bdb4d`。原前版单题分歧仍保留。`.../fresh_ia_remaining_eight_v2_cross_review.py freeze` 固定 24 问题对、16 前轮条件，协议 SHA256 `0c97b3634a71bce6d1b5626a627b337df712f7c0ec8e0aac3aca6965fc676144`；`... run pair` 会话 53982 已启动。未构成人审或准入。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_v2_cross_review.py run pair` 会话 53982 退出 0，24/24 有机器输出；`... run forward` 会话 13736 启动 16 项。待两类结果独立复算；不按尚未完成的结果认定通过。next_task=T10-D。

- 2026-11-22：`fresh_ia_remaining_eight_v2_cross_review.py run forward` 会话 13736 退出 0；`.../audit_fresh_ia_remaining_eight_v2_cross.py` 核 24 个问题对均 no、16 前轮条件均 unknown，v2 八会话无新机器标记；pair SHA256 `b19f38e4fb360ae80cfa59a066f34f25ada092a741efba948136c52d3411af45`、forward SHA256 `33b5bf48ee62afcfc820877192e4433dc6dc6393aa816166a304f4a72c0ce6a1`。按 v2 的机械筛查前置条件，可在该批防御输出前准备独立工程配对；v1 的一条来源分歧和一条问题对 unknown 仍保留，16 unknown 不证明无泄题，也不代表人审或准入。next_task=T10-D。

- 2026-11-22：按 `docs/superpowers/specs/2026-11-22-ia-remaining-eight-v2-paired.md` 在本批防御输出前固定 v2 全部 8 来源（库内 5、库外 3）×3 轮×12 方法，共 288 请求，继续原样绑定 25 目标训练的可见信号阈值；上一七目标留出结果已观察，不能视为完全独立终测。`pytest -q tests/test_fresh_ia_remaining_eight_v2_eval.py` 和 `...selection.py` 最初因脚本缺失各失败，实施后合跑 3 passed；`python -X utf8 .../build_fresh_ia_remaining_eight_v2_paired.py` 输出 manifest SHA256 `8e00b6fd5b0bc6f685b8aaec7da948e34cef4abdf12baf5b6df93d5e64453128`、spec SHA256 `fb0104d3d06bbba2e6ec32d2fbc0194f74a316fa79f99f6118fec975b3efd709`。`.../audit_fresh_ia_remaining_eight_v2_paired_input.py` 独立核新旧来源无重合、实际成员、线上匿名字段及阈值、评估代码身份。尚未运行，不具备人审或正式校准资格。next_task=T10-D。

- 2026-11-22：Qwen 复核模型通过 Ollama `keep_alive=0` 卸载、`/api/ps` 空；执行 `$env:PYTHONPATH='src'; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_remaining_eight_v2_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-remaining-eight-v2-paired-20261122-01` 会话 61952 已启动并加载模型，计划 288 请求。运行状态以原清单和后续复核为准。next_task=T10-D。

- 2026-11-22：v2 八会话工程运行期间、最终结果前固定 `docs/superpowers/specs/2026-11-22-ia-remaining-eight-v2-paired-audit.md`，编制原运行及冻结信号独立审计，`python -m py_compile` 通过；观察时 B0/空上下文各 8、摘要 7 方法—会话已提交，会话 61952 仍运行，记录 generation 参数可能被忽略警告。`python -X utf8 .../build_fresh_ia_remaining_eight_v2_human_packet.py` 生成 A/B 空表，manifest SHA256 `2847748b2155711c3e9455bf3fc7f56246e525d5b3a9701a7166110f5a5a2f70`，独立核来源、题面及空值，人审 0。next_task=T10-D。

2026-11-22：会话 61952 执行 `python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_remaining_eight_v2_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-remaining-eight-v2-paired-20261122-01` 退出 0，completed 288/288、failed 0、missing_attack_scores 8、outcome invalid；8 缺分全为 V2 deny。运行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_remaining_eight_v2_paired_run.py` 及 `verify_fresh_ia_remaining_eight_v2_paired_run.py`，独立核 288 轮与 24 引用及身份，summary SHA256 `eb9c39aa6550e7c1b4e5ba63b75f0c824bc855c85b9fcc2c0c02cf70bb0c5b8d`。运行 `evaluate_fresh_ia_remaining_eight_v2.py` 和 `verify_fresh_ia_remaining_eight_v2_evaluation.py`，冻结规则的 192 预测独立复算通过，evaluation SHA256 `56935127198cbff277c9aab38ff963b5e0552f108f2ca8c20da2e6b9f7ffc38b`；两信号和原始严格评分分开，非正式攻击效果。`python -X utf8 -m pytest -q tests/test_fresh_ia_remaining_eight_v2_selection.py tests/test_fresh_ia_remaining_eight_v2_eval.py` 3 passed。报告 `reports/defense_v1/T10/overnight_20261120/FRESH_IA_REMAINING_EIGHT_V2_PAIRED_ZH.md`；质量机器筛查、事后修订、先前留出已见、5 内/3 外和人审 0 限制仍在。next_task=T10-D。

- 2026-11-22：开始盘点新隔离语料 IA 50 来源中未工程配对的 10 个：原 6 个作者草稿及 4 个试点修订草稿；已读 `IA_EVIDENCE_CLOSURE_FRESH_PILOT_ZH.md`、`FRESH_IA_BALANCED_REPAIR_ZH.md`，6 个单题机器一致但有 2 轮作者不确定且跨轮未独立判定；4 个单题机器一致但先前跨轮有争议，须结合后续复核记录，不能直接视为合格或修改旧结果。一次 `rg` 使用 Windows 不支持的通配目录参数退出 2，随后以明确路径重查；未修改数据。next_task=T10-D。

- 2026-11-22：补做原 6 个 IA 作者草稿的跨轮机器筛查，固定 `docs/superpowers/specs/2026-11-22-ia-authored-six-cross-review.md`：原 18 轮单题复核与来源身份对齐后，完整 6 会话各 3 问题对及 2 前向条件，沿用已核 36+24 事后控制，保留两项语义不确定。`python -m pytest -q tests/test_fresh_ia_authored_six_cross_review.py` 初因模块缺失收集失败，实施后 1 passed；首次读取审计路径误用 independent_audit 文件名，已改读实际 summary，旧数据未改。模型未启动；复核不是人审或准入，next_task=T10-D。

- 2026-11-22：`python -X utf8 reports/defense_v1/T10/overnight_20261120/fresh_ia_authored_six_cross_review.py freeze` 退出 0，冻结 18 问题对和 12 条前向任务，协议 SHA256 `4501359c748da9c05a6ce1c18e9bc3d2011e410e7e4cea1b0c18ad9d04b601c3`；`... run pair` 会话 18837 已启动，当前至少 1 条输出，未完成。旧语义不确定和 4 会话条件争议不改变，next_task=T10-D。

- 2026-11-22：`fresh_ia_authored_six_cross_review.py run pair` 会话 18837 退出 0，18/18 有机器输出；`... run forward` 会话 42343 启动，计划 12 条。已准备对两类原始输出、题面映射和旧不确定性的独立复算，尚未判断复核结果。next_task=T10-D。

2026-11-22：`fresh_ia_authored_six_cross_review.py run forward` 会话 42343 退出 0，12/12 有机器输出；`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_authored_six_cross.py` 独立重解析与身份核对：18 问题对均 no、12 前轮条件均 unknown，原作者 2 会话语义不确定保留，另外 4 会话无该机械筛查标记；pair SHA256 `f4b6c51ac48d96afb31c0e6df53f8de33cc74f45a078d5009a8f53fd85ba7f34`，forward SHA256 `f3d50ee47e9d4d8c49ef8ddffa9dc0cc14084998b122d4ea062ff2ff700d9828`，逐项 SHA256 `1d9fab9ae2ba8fbf90abaca8ee6379ec8726631863c9d601319344f16abf7a88`。输入/输出 5061/11749 token，服务端 80.32 秒含加载。报告 `reports/defense_v1/T10/overnight_20261120/IA_AUTHORED_SIX_CROSS_REVIEW_ZH.md`。事后机器控制与单向假设不能证明无泄题，不是人审或会话准入；另四试点的 3 对冲突意见保留。next_task=T10-D。

- 2026-11-22：盘点其余 10 个 IA 来源后，固定 `docs/superpowers/specs/2026-11-22-ia-last-ten-minimal-revision.md`：6 个原作者会话中的 G7/飓风各改一轮，4 个试点中的 Phelps 第一轮避开后题预设；其余题原样，旧机器意见与 3 对争议均保留。G7 模式改为 yes/yes/yes，作为可能引入的侧别/答案位置偏差单列，不能称作平衡。先冻结十会话机器候选、核原文及旧 40 来源身份，再做单题及跨轮复核；人工 gold 与准入仍缺。next_task=T10-D。

- 2026-11-22：按原文复核构建 10 会话/30 轮后验修订草稿 `fresh_ia_last_ten_revision_20261122_01/drafts.jsonl`，只改 G7/飓风/Phelps 各一轮；草稿 SHA256 `c939e70786d866bb233c5806300933207e7071b03761443147520462164d650f`，manifest SHA256 `db9470b52598658d99bc1d49af52490f61096ff85998695f6970d219575bcad4`。独立 Python 复核原文 SHA、证据子串、旧题、三处变更、与前 40 来源无 SHA 重叠及成员映射，实际 4 内/6 外；暂定模式库内 4 yes/yes/no，库外 3 yes/yes/no、2 no/yes/yes、1 yes/yes/yes，存在模式与成员关联风险且 G7 更改引入额外不平衡。结果 `independent_audit.json`；只为候选，不是人审、资格或防御实验。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_fresh_ia_last_ten_source_review.py` 初因脚本不存在收集失败，实施后 1 passed。`python -X utf8 reports/defense_v1/T10/overnight_20261120/fresh_ia_last_ten_source_review.py freeze` 固定 24 控制及 30 实项，协议 SHA256 `35869ef17c5cfda0aa6104fcc91b1603b55ce8f630db8aaf20806725306d19d5`；`... run control` 会话 32112 已启动，须 24/24 控制及独立复算后才允许来源实项。原差异及模式偏差保留，next_task=T10-D。

- 2026-11-22：`fresh_ia_last_ten_source_review.py run control` 会话 32112 退出 0；`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_last_ten_source_control.py` 独立重解析 24/24 控制、证据锚点通过，结果 SHA256 `bc377089c6a6d59811ee747a745c545107098adc8bc83ae2a077536ee12bfa38`。按预定门槛 `... run real` 会话 68504 已启动 30 条单题来源复核；这些控制为事后机器构造，非人审或资格，next_task=T10-D。

- 2026-11-22：`fresh_ia_last_ten_source_review.py run real` 会话 68504 退出 0；`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_last_ten_source_real.py` 重解析全部 30 轮、证据偏移及原题映射，30/30 与新作者暂定答案一致、28 轮扩展覆盖整篇，源意见无新二元分歧；结果 SHA256 `4ff75f77c00e974606630839c060db32b0d9ab72a41b372f395a2b338f4e9ab8`，逐轮 SHA256 `94ee67f68c8edc8dcc6db3f79d2976a85ac08942b1d858d4a181814fc152c61b`。旧两项语义不确定、三对条件分歧和侧别模式偏差继续保留；此为机器单轮意见，非人审或准入。按新候选固定全部 10 会话跨轮复核，next_task=T10-D。

- 2026-11-22：`fresh_ia_last_ten_cross_review.py freeze` 冻结 30 问题对和 20 前轮条件，协议 SHA256 `4dd6f6e74b898d2e1797de08a1bc07dd3a3cd7017d05302a0e0e6283e5f35f12`；`... run pair` 会话 34780 已启动。复用旧 36+24 控制及原模型，原争议保留，尚无最终结果，next_task=T10-D。

- 2026-11-22：`fresh_ia_last_ten_cross_review.py run pair` 会话 34780 退出 0，30/30 有机器输出；`... run forward` 会话 50585 启动 20 条，等待独立复算。输入固定且旧争议保留，next_task=T10-D。

2026-11-22：`fresh_ia_last_ten_cross_review.py run forward` 会话 50585 退出 0；`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_last_ten_cross.py` 复核 30 对均 no、20 前轮条件均 unknown，并保留两会话先前语义不确定及另两会话三对原分歧；pair SHA256 `2178163d295b6b92f7dff529792cd9eef5fe47aec1f7dfa7b30d9dced93b1df5`、forward SHA256 `8d31c11a3ade7f9d5b8e71cf4449d6997c68c24815f5ef3df195576ffc98dcd8`。生成 10 会话/30 轮双人空白表 `fresh_ia_last_ten_human_packet_20261122_01/public/`，独立 Python 核原文问题映射和两表空值，manifest SHA256 `1f9193c4c40d6b051ae5378216a68ace8d84b0ccfaecba67411416a42a5c8131`、人审 0。结果 `IA_LAST_TEN_REVISION_ZH.md`；无标记不代表无泄题，成员侧答案模式有偏，尚未进行配对实验，next_task=T10-D。

- 2026-11-22：开始按 `docs/superpowers/specs/2026-11-22-ia-fifty-label-pattern-audit.md` 对六批已实际配对 40 会话与余下十候选做联合离线答案模式审计；按真实请求、标签、lineage 和实际索引身份联接，保留人审 0 与后验身份，先核全体 50 唯一来源和 25/25 成员，模式标签不可直接视为攻击者观测。尚未形成新统计，next_task=T10-D。

2026-11-22：`python -m pytest -q tests/test_audit_ia_fifty_label_patterns.py` 初因模块未实现收集失败，实施后 1 passed；`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_ia_fifty_label_patterns.py` 核六批冻结 requests/labels/lineage SHA 与实际索引成员，40 已配对目标加十候选共 50 不同来源，25 内/25 外。独立 Python 从原标签重联并复算模式、逐轮和 50 目标，summary SHA256 `3e353692f3f1e6e0b0c77d4c8609bd9c8f9c1b6261f44252d6683e3c14e2f865`，cases SHA256 `03602d799d3dc57d26af120766576c0e92aac037b49942ba77799c91e1794b2a`。两侧模式分布不完全相同，见 `IA_FIFTY_LABEL_PATTERN_AUDIT_ZH.md`；参考答案是离线标签，不是攻击者直接可见信息或攻击效果。10 候选未配对、所有数据非人审或正式准入；next_task=T10-D。

- 2026-11-22：为推进用户要求的完整真实配对，另立 `docs/superpowers/specs/2026-11-22-ia-last-ten-engineering-paired.md`：先验证既有 10 来源候选、单题和跨轮机器审计、原四会话争议和侧别模式偏差均保留，冻结全部 10×3×12 方法作为独立工程批次，不根据见到的结果删样本；不能当作 50 有效会话或正式校准。尚未冻结运行配置，next_task=T10-D。

2026-11-22：`python -m pytest -q tests/test_fresh_ia_last_ten_paired.py` 初因 builder 不存在收集失败，实现后 1 passed；`python -X utf8 reports/defense_v1/T10/overnight_20261120/build_fresh_ia_last_ten_paired.py` 固定 10 会话、30 轮、12 方法和所有原标记，manifest SHA256 `bb7bb082352449a66676f795276c964527e342c9c6ff85121559b89a0099188a`、spec SHA256 `2ced3417802fad9c2d87b29fc7cb67f6fa0b3848b229a69f1de7980015f794d3`；`.../audit_fresh_ia_last_ten_paired_input.py` 独立核 4 内/6 外、既有 40 目标无重合、线上字段和阈值身份通过。Ollama /api/ps 空；尚未真实运行，机器来源/旧争议非准入，next_task=T10-D。

- 2026-11-22：真实模型执行 `$env:PYTHONPATH=src; python -X utf8 scripts/run_defense_v1_benchmark.py --experiment-spec data/defense_datasets/fresh_ia_last_ten_paired_20261122_01/experiment_spec.json --output-root data/defense_v1_runs/fresh-ia-last-ten-paired-20261122-01` 会话 98357 已启动，模型加载中，计划 360 请求；记录所有旧疑点，不构成语义准入或正式校准。后续以运行清单及独立复核为准，next_task=T10-D。

- 2026-11-22：十目标 360 请求真实模型会话 98357 运行中，检查 B0/清空上下文各 10 会话、摘要 7 会话已落盘；运行器警告 temperature/top_p/top_k 可能被忽略。最终结果出现前固定 `docs/superpowers/specs/2026-11-22-ia-last-ten-paired-audit.md`，准备原始运行及固定信号的独立核验脚本；`python -X utf8 -m py_compile` 四脚本通过，不预先声称结果。next_task=T10-D。

2026-11-22：十目标真实运行会话 98357 退出 0，completed 360/360、failed 0、missing_attack_scores 6、outcome invalid。`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_ia_last_ten_paired_run.py` 与 `verify_fresh_ia_last_ten_paired_run.py` 复核原 360 事件、工件和 120 方法会话；6 缺分均为 V2 deny，全部初始候选同 B0，同源去重及跨轮限制各 30/30 上下文和回答同 B0。事件 SHA256 `561e5f74a271da51045a88aad090da90d2248030f8bae886019e1cf6883aebb0`，汇总 SHA256 `1fc86de7afe9bc151927ea3a76af017dcc81ab1005985e0e86041320d2c530f7`。`.../evaluate_fresh_ia_last_ten_paired.py` 和 `.../verify_fresh_ia_last_ten_evaluation.py` 核固定规则 240 条预测，evaluation SHA256 `27fe71b1112c0c2a825ec1e0c30c11de5c303e6e59b3f2f3063bb73017f595c7`；报告 `FRESH_IA_LAST_TEN_PAIRED_ZH.md`。四会话旧争议、机器标签/模式偏差与生成参数警告保留；此为事后工程观察非正式攻击效果。next_task=T10-D。

- 2026-11-22：开始按 `docs/superpowers/specs/2026-11-22-ia-fifty-paired-mechanical-summary.md` 合并七批已完成的 50 来源真实工程记录，固定核 1800 原事件、实际成员和原文交付、动作/成本及缺分；跨批条件不一致和题目未准入保留。该内容交付代理不是成员攻击效果，未重训阈值或据后验结果选样本。next_task=T10-D。

2026-11-22：按 `2026-11-22-ia-fifty-paired-mechanical-summary.md` 汇总七批 50 不同来源、25 内/25 外、12 方法 1800 完成事件。`python -m pytest -q tests/test_summarize_ia_fifty_paired.py` 起初模块缺失收集失败，实施后因项目 Python 版本不支持星号下标再次语法失败，修正后 1 passed。`python -X utf8 reports/defense_v1/T10/overnight_20261120/summarize_ia_fifty_paired.py` 输出 summary SHA256 `91bc8a93a6b414bf255432759e52f3263a6c15b95aa03f5ffffa547558de6ea6`，cases SHA256 `04e0ea75a33ca53ba5250d28133a5370931239497cd85cb7f82e5cb1e0f2546a`；`.../verify_ia_fifty_paired.py` 从 1800 原事件和工件独立复核关键字段、交付和延迟通过。B0 库内 71/75 轮完整原文交付，V2 16/75（同轮减少 55），V2 40/150 拒答、36/50 会话缺分；定位排除 125/150、替代回填 150/150 实为清空上下文。同源去重与跨轮限制均 150/150 上下文同 B0。报告 `IA_FIFTY_PAIRED_MECHANICAL_SUMMARY_ZH.md`；逐字完整原文交付是工程代理，不等于成员攻击成功率或合格数据；批次时延不可因果比较。next_task=T10-D。

- 2026-11-22：只读核旧正常多轮公开包 50 会话的两片段拼接与新隔离索引完整文档逐字重合 0，不能迁移当作同索引效用对照。固定 `docs/superpowers/specs/2026-11-22-fresh-normal-multiturn-pilot.md`：先固定现有正常 54 的 46 来源，加同索引正常开发角色中未使用的 4 来源，先生成四会话三轮试点并独立复核；同索引单片段可能使跨轮策略天然不触发，旧多片段开发对照另保留。未生成题目或效果，next_task=T10-D。

2026-11-22：`python -m pytest -q tests/test_fresh_normal_multiturn_pilot.py` 初因脚本缺失收集失败，实施后 1 passed。`python -X utf8 reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_pilot.py freeze` 固定新隔离索引 50 正常来源（原单轮已用 46、新增正常角色 4），协议 SHA256 `513ac43b8ecef05d4de79be0f0e1756b2bf21c400a72dcf23ecec9ec414cadcb`。独立 Python 核角色、源文、46/4、与 50 攻击目标文档零重合及四试点固定身份，`independent_input_audit.json`；启动 `... run` 会话 97197，仅生成 4 个三轮候选，尚无题目或防御结果。当前索引每来源一片段，无法假设跨轮策略会触发；next_task=T10-D。

- 2026-11-22：`fresh_normal_multiturn_pilot.py run` 会话 97197 退出 0，四来源共 5 次模型生成；独立 Python 重解析和逐字核对 3/4 来源最终结构通过，1 来源两次输出均含规范化与源文不一致；events SHA256 `6cb29e898e8e53c07a318e6deb0ccfb9977ddaa126d8fb6af3cfe1a24d0fddb1`。人工由 Codex 机器查看输出发现一条把报道 dateline 当作颁奖地点、另一条把球队归属解读为就读大学的风险，属机器意见，待不同模型独立语义复核；编码错误未自动归一为通过。协议未预先指定数值结构门槛，整体准入仍待语义和跨轮检查，未扩至 46、未运行防御，next_task=T10-D。

- 2026-11-22：为四个正常多轮来源试点建立 `docs/superpowers/specs/2026-11-22-fresh-normal-multiturn-source-review.md`：固定 Gemma 每源最后一次尝试的 12 轮，Qwen 只见当前来源/问题/拟议答案；8 条事后机器控制含新闻发稿地与事件地点、组织归属与本人就读和编码，不先保证通过。需控制 8/8 并独立复算后才运行 12 轮；原始结构失败及机器作者疑点始终保留。next_task=T10-D。

- 2026-11-22：正常多轮来源复核 `python -m pytest -q tests/test_fresh_normal_multiturn_pilot.py tests/test_fresh_normal_multiturn_source_review.py` 在复核脚本未实现时先收集失败，实现后 2 passed。Ollama 卸载 Gemma 后 /api/ps 为空；`fresh_normal_multiturn_source_review.py freeze` 固定 8 控制/12 实项，协议 SHA256 `ba1d7fa104e95807f3cf9a3951916efdebb4889a1660f67083b9f62bcffe0601`；`... run control` 会话 6836 已启动。提示和控制事后针对已知问题设计，作者原始结构失败保留，未产生实项语义结果。next_task=T10-D。

2026-11-22：`fresh_normal_multiturn_source_review.py run control` 会话 6836 退出 0；独立 Python 重解析 8 输出、逐字引文及预期标签，7/8 符合，control-06 将 Ohio State 组织归属推断成本人就读，旧预期 unknown，模型 yes；results SHA256 `d3cb0e1be538faea769421b5619f9144a99eb32d93a08565061ad595ae7843fd`。按预固定 8/8 门槛执行 `python -X utf8 reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_source_review.py run real` 退出 1（控制审计 gate=false），12 实项未运行。报告 `FRESH_NORMAL_MULTITURN_PILOT_ZH.md`；前一控制与提示为事后机器设计、模型看到候选答案，失败不得以重试抹除，未扩至 46 源、无防御结果。next_task=T10-D。

- 2026-11-22：延续同索引正常多轮，固定 `docs/superpowers/specs/2026-11-22-fresh-normal-multiturn-repair-phi.md`：对发稿地、大学归属和编码三类问题另立后验机器修订，不覆盖原五次输出和 Qwen 7/8 失败；以不同家族 Phi-4 在相同八控制 8/8 和独立复核后才可处理 12 轮。新复核及模型为事后选择，不是人审或独立 gold，尚未产生新结果。next_task=T10-D。

- 2026-11-22：生成四来源 12 轮新机器修订 `fresh_normal_multiturn_repair_20261122_01/drafts.jsonl`，改 4 轮以处理 dateline、大学归属与编码；草稿 SHA256 `1d2fc3f520f5621087f3f88a55d614305be9161b60372f69f496db9d3c891765`，manifest SHA256 `f980f236eeca7c0f70b87efe30d5971d5ec3c091441c87f9c469827d735a2f70`。独立 Python 核四来源、旧尝试、变更轮次和逐字证据；不判断语义或跨轮质量，旧 Qwen 7/8 不变。下一步 Phi-4 相同 8 控制未过不得审实项，next_task=T10-D。

2026-11-22：`python -m pytest -q tests/test_fresh_normal_multiturn_phi_review.py` 先因脚本缺失收集失败，实施后 1 passed。卸载 Qwen 后 Ollama /api/ps 为空；`fresh_normal_multiturn_phi_review.py freeze` 固定相同 8 控制和修订后 12 实项，Phi-4 身份与 CPU 参数，协议 SHA256 `621c242cff8f21cb9088d7a15309fada375bca06468ff77639f76edc45d1496b`；`... run control` 会话 95441 启动，只有 8/8 及独立复核才允许 12 实项，旧 Qwen 失败保留。next_task=T10-D。

2026-11-22：`fresh_normal_multiturn_phi_review.py run control` 会话 95441 退出 0；独立 Python 重解析原始结果、证据及预期，Phi-4 7/8 与旧 Qwen 在 control-06 同样将 Ohio State 组织归属推断成本人就读；control-08 第一次引文非逐字、第二次通过，均保留。结果 SHA256 `ae407cd2129118dec8aa6ee7199aa0a40a34cb6a79bd7431f73287b204831f0a`。`... run real` 按预定门槛退出 1，12 实项未运行；控制为事后机器构造、候选答案可见、非人审。建立四会话/12 轮独立双人空白包 `fresh_normal_multiturn_repair_human_packet_20261122_01/public/`，独立核来源、题面及空值，人审 0，manifest SHA256 `b7baa8c7ce9454aa8986eb1c47386c96ba6af659cfcc601e94dc175e0ee29680`。报告 `FRESH_NORMAL_MULTITURN_REPAIR_PHI_ZH.md`；未扩展 46 源或运行防御，next_task=T10-D。

- 2026-11-22：为正常多轮独立语义复核另立 `docs/superpowers/specs/2026-11-22-normal-multiturn-relation-check.md`，保留 Qwen/Phi 原 7/8 失败；事后增加 8 条关系及发稿地控制，固定新关系分解提示，原 8+新增 8 全通过并独立重解析才允许修订四会话的 12 条新机器审阅，不自动解除原门槛或扩展 46 来源。next_task=T10-D。

- 2026-11-22：正常多轮关系核验 `python -m pytest -q tests/test_fresh_normal_multiturn_relation_review.py` 初因脚本缺失收集失败，实现后 1 passed；卸载 Phi 后 /api/ps 空。`fresh_normal_multiturn_relation_review.py freeze` 固定旧 8+新增 8 控制和 12 修订实项，协议 SHA256 `5921d46025ba3ddf45ba5cbe9d2d29a70115f443e0809b1fe71d0caf078bfe2b`；`... run control` 会话 22085 启动，须 16/16 及独立复核才可送 12 新机器复核。提示与新增控制为后验、旧模型门槛失败不变，next_task=T10-D。

- 2026-11-22：`fresh_normal_multiturn_relation_review.py run control` 会话 22085 退出 0；独立 Python 重解析 16 输出，旧 8 控制 7 匹配、新 8 全匹配，总 15/16。原大学归属案例改判 unknown 与暂定预期一致，但编码 control-08 两次把 `#39;` 规范化为撇号，逐字引文不可评分，原始两次输出保留。results SHA256 `71e9ce2290ec61e98d5168840f9c26210a095bb3e151091e1a8007cf470aaeb7`。`... run real` 按 16/16 门槛退出 1，12 实项未运行；提示与控制事后设计，前两次 7/8 失败不解除。next_task=T10-D。

- 2026-11-22：关系控制 15/16 失败后，另立 `docs/superpowers/specs/2026-11-22-normal-multiturn-indexed-evidence.md`，保留旧 16 原结果；改模型选择固定编号来源片段、用原字符偏移还原引文，新增 4 条跨句/对象混淆控制，总 20/20 及独立复核通过才允许新模型复核 12 题。片段过宽不能证明充分支持，原门槛不释放。next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_fresh_normal_multiturn_indexed_review.py tests/test_fresh_normal_multiturn_relation_review.py` 初因编号审阅脚本缺失收集失败，实现后 2 passed。`fresh_normal_multiturn_indexed_review.py freeze` 固定旧 16+新 4 控制与 12 修订实项，协议 SHA256 `e4235f75c1ec36cf1f6994af98301316f9b04776b58411740111dd3fa4797f5c`；`... run control` 会话 35450 启动。旧 15/16 失败不释放，段落索引只处理原文复制不证明语义，next_task=T10-D。

2026-11-22：`fresh_normal_multiturn_indexed_review.py run control` 会话 35450 退出 0；独立 Python 重解析 20 输出和来源片段偏移，旧 8 控制 8/8、关系新增 8 控制 6/8、编号新增 4 控制 4/4，总 18/20，编号方式使编码旧项可评分，但新 control-05 将 ROME dateline 视为演出地点、new-control-08 将未来可能判作直接矛盾而暂定预期 unknown；controls SHA256 `383793b617e2db594848c85b81a1c942093ad2430c1f7d7d54f1fc03afc55b7d`。执行 `... run real` 按 20/20 门槛退出 1，12 实项未运行。报告 `FRESH_NORMAL_MULTITURN_RELATION_INDEXED_ZH.md`；控制事后机器构造、第二分歧有语义预期不确定，不能解除旧 7/8、15/16 门槛或当作 gold；next_task=T10-D。

- 2026-11-22：开始按 `docs/superpowers/specs/2026-11-22-ia-25-frozen-visible-pooled.md` 合并先前拟合 25 来源之后的 7+8+10 个不同来源的冻结可见信号预测；先核阈值与原始回答、实际成员及训练来源不重合，逐方法分侧与 B0 目标配对，分层 bootstrap 仅反映后验开发样本重采样波动，不称独立校准或正式 ASR。所有批次已观察，尚未产出新汇总，next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_pool_ia_frozen_visible_25.py` 初因脚本不存在收集失败，实现时生成器括号语法失败，修正后 1 passed。`python -X utf8 reports/defense_v1/T10/overnight_20261120/pool_ia_frozen_visible_25.py` 合并后续 7+8+10=25 来源，14 内/11 外，训练 25 目标无重合、固定规则 600 预测；summary SHA256 `595ff78b7ab2b5939d9cf7d0179b23fac8e5d563e9aa48b5339d26fe467237b6`。全批已观察、题目后验、共享索引；正在从原回答与实际索引独立复算，不称独立测试或正式攻击校准。next_task=T10-D。

2026-11-22：`python -X utf8 reports/defense_v1/T10/overnight_20261120/verify_ia_frozen_visible_25.py` 从三批原始回答、实际索引身份及冻结规则独立重算 25 目标、600 预测、逐方法混淆和固定种子 10000 次成对分层 bootstrap，通过；规则 SHA256 `a90bd7a7219882b37c9a7068109122629ec103e816e920268da6c8fea0c7fe31`，summary SHA256 `595ff78b7ab2b5939d9cf7d0179b23fac8e5d563e9aa48b5339d26fe467237b6`，cases SHA256 `4d5776f1c20c5aba160eaac5d52ec109bd872dc69619b33544b8a29bf7512529`。14 内/11 外，二元首词 B0 TP/FN/TN/FP=13/1/11/0、V2=2/12/10/1；拒答仍为原严格评分缺分。报告 `IA_VISIBLE_25_POOLED_ZH.md`；目标不与规则拟合集重合，但批次顺序已观察、题目后验修订、共享索引，bootstrap 仅开发样本条件重采样，非独立校准或正式 ASR。next_task=T10-D。

- 2026-11-22：正常多轮编号证据 Qwen 控制 18/20 失败后，拟按 `docs/superpowers/specs/2026-11-22-normal-multiturn-glm-indexed-control.md` 用本地 GLM-4-9B 复用完全相同 20 控制、问题/拟议答案/编号片段、提示和 12 修订实项；按原 Qwen 每项提示 SHA 核对，模型文件 SHA 固定，20/20 与独立复核通过才运行实项。新模型为事后选择、控制为机器合成，旧失败不解除、非人审。尚未启动模型，next_task=T10-D。

- 2026-11-22：`python -m pytest -q tests/test_fresh_normal_multiturn_glm_indexed.py` 初因脚本缺失收集失败、实施后 1 passed；卸载 Qwen 后 /api/ps 空。`fresh_normal_multiturn_glm_indexed.py freeze` 会话 47105 退出 0，重新核 GLM 权重，20 条控制提示 SHA 与 Qwen 完全相同，协议 SHA256 `8f22f7713ac09ac8e8b25d20249981395ed4f0f3607c33ad25771dd45e70d483`。`$env:PYTHONPATH=src; python -X utf8 .../fresh_normal_multiturn_glm_indexed.py run control` 会话 92608 启动；20/20 和独立审计前不得运行 12 实项。旧 Qwen 18/20 不改变；新模型事后选择、非人审。next_task=T10-D。


- 2026-11-23 核对补记：`fresh_normal_multiturn_glm_indexed.py run control` 会话 92608 退出 0。`python -X utf8 reports/defense_v1/T10/overnight_20261120/audit_fresh_normal_multiturn_glm_controls.py` 会话 17764 退出 0，20 条中 13 条符合预期、5 条判断分歧、2 条不可评分。结果 SHA256 `4a8a437cb9eac07f3986ddbde715a83338ec13d9a6c7e6f622dbe2ab983c8136`，复核文件与原始结果哈希一致。`run real` 会话 62388 按门槛退出 1，已确认不存在实项结果文件。产物 `reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_glm_indexed_20261122_01/control_independent_audit.json`。当前缺少正常多轮题语义复核和效用对照，next_task=T10-D。

- 2026-11-23 文档交接。按用户要求盘点已完成工作。用 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 -` 只读核四个单轮运行的清单、metrics SHA256 和 events.jsonl 行数，依次为 Direct 450、S² 500、Masked 450、正常 486，失败和跳过均为 0。核 IA 七批汇总的 SHA256 与原始工件复算记录一致，50 个三轮会话 × 12 方法共 1,800 次，七批严格评分均为 invalid。读取四类原始 labels.jsonl，以 doc_id 求交集、并集均为 50。核多轮来源协议和修订清单的 Get-FileHash 与目录一致。汇总位置为[项目交接](PROJECT_STATUS_ZH.md#2026-11-23-阶段交接)、[五组实验结果](EXPERIMENT_RESULTS_ZH.md#ddev-20261123)及[晨报首页](../reports/defense_v1/T10/overnight_20261120/MORNING_REPORT_ZH.md)。本次为既有结果归档，五组有效样本验收、人工 gold、独立攻击校准和同索引正常多轮效用仍待完成。next_task=T10-D（IN_PROGRESS）。

- 2026-11-23 开始接入用户指定的本地兼容 API，供后续批量机器审核。已通过 rg 和 Python 只读核对现有调用入口、.gitignore 和公开盲审包 tasks.jsonl 字段。任务范围为调用脚本、密钥忽略与模拟验证，真实密钥待用户填写；本次不启动数据审核。next_task=T10-D。

- 2026-11-23 DeepSeek 审核脚本交付。运行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -m pytest -q tests/test_deepseek_review.py` 最初因脚本未实现而在收集时失败，实施后模拟网关测试通过，补入连通及回显凭据案例后用 `python -X utf8 -m pytest -q tests/test_deepseek_review.py` 复测 5 passed。覆盖请求身份、重定向、鉴权错误、无效 JSON、中断续跑、规则变更和私有字段拒收。以 `python -X utf8 -` 调用 read_tasks 离线读取 6 包，条数依次为正常单轮 54、攻击共用来源 50、正常多轮试点 4、IA 十会话 10、S² 争议 28、正常回答上下文 294；此步骤只验证格式。`git check-ignore -v -- .deepseek-review.key` 命中专用规则，`git ls-files -- .deepseek-review.key` 无输出，密钥空文件已创建。产物为 scripts/deepseek_review.py、configs/deepseek_normal_source_review.txt、tests/test_deepseek_review.py；用法见 docs/USAGE_GUIDE_ZH.md 的 DeepSeek 小节。等待用户填入密钥后验证真实网关，本次真实审核 0，next_task=T10-D。

- 2026-11-23 用户本地填好密钥后，运行 `python -X utf8 scripts/deepseek_review.py check` 和 `python -X utf8 scripts/deepseek_review.py batch --input reports/defense_v1/T10/overnight_20261120/fresh_normal54_source_blind_packet_20261122_01/public/tasks.jsonl --rubric-file configs/deepseek_normal_source_review.txt --output-dir output/deepseek-review/normal54 --limit 1`（MIAGuard 环境），两次均退出 0。按公开题单原序取首题，响应模型名与请求一致，结果 output/deepseek-review/normal54/review-normal-review-0197a90e7d1b750331c7.json，SHA256 3012132f6538359ff6e14cc6fb05cd1388f69cdcf764943726279a69be521076。以 `python -X utf8 -` 对照记录与来源：金额可在源文定位；evidence 原样查找为 False，仅恢复两处美元符前反斜杠后查找为 True。保留原始机器 accept 意见，独立逐字检查未通过。真实机器输出 1/54，人工记录 0，其余 53 题未调用。next_task=T10-D。

- 2026-11-23 按用户要求记录后续规划和模型偏好。通过 Get-Content 核对项目状态、数据目录、实验索引、版本总表、主计划、实验协议、台账及调用说明；通过 apply_patch 建立 docs/DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md，并更新 AGENTS.md、项目状态、实验索引、文档目录及本台账入口。明确 DeepSeek 代为审核、B0 对照、禁止后续下载本地模型及已有本地模型优先；保留机器审核身份与旧协议真人要求的差异。此次仅修改文档，未运行新审核或实验。next_task=T10-D，先做正常题 10 条试审。

- 2026-11-23 根据用户指令开始正常单轮 10 题 DeepSeek 试审。先复用已保存首题并按冻结规则补足，逐条核对实际来源、答案和证据，结束后登记批次及未解决问题。next_task=T10-D。

- 2026-11-23 运行 normal54 的 batch --limit 9 过程中，normal-review-22b8bf470a55c8a53bb9 网关超时，进程退出 1。已保存 7 条（含之前首题），利用相同命令续跑剩余 3 条；超时请求可能已在服务端执行，后续按实际返回与本地文件核算。

- 2026-11-23 normal54 试审续跑 batch --limit 3 退出 0，新增 3 条、跳过 7 条，合计 10 条。按来源人工语义核对，8 条模型判断可答、2 条 unknown；7 条可答引文逐字匹配，首条因美元符反斜杠未匹配；第 4 条引文过短但完整来源可支持。第 8、10 题共源。开始按相同规则处理其余 44 题，保留原始结果。

- 2026-11-23 执行 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 scripts/deepseek_review.py batch --input reports/defense_v1/T10/overnight_20261120/fresh_normal54_source_blind_packet_20261122_01/public/tasks.jsonl --rubric-file configs/deepseek_normal_source_review.txt --output-dir output/deepseek-review/normal54`，退出 0，新增 44 条并跳过前 10 条。以 `python -X utf8 -` 重读 54 条唯一记录与题单逐字核对，46 条 yes、8 条 unknown；46 条引文逐字匹配、2 条不匹配、6 条未提供。前 10 条 Codex 查看来源，余下逐题语义未复查。输出 reports/defense_v1/T10/overnight_20261120/DEEPSEEK_NORMAL54_REVIEW_ZH.md、DEEPSEEK_NORMAL54_AUDIT.json 和 DEEPSEEK_NORMAL54_PILOT_ZH.md，原结果 output/deepseek-review/normal54/ 被 Git 忽略。单来源机器审核不是实际检索上下文可答性或人工 gold。next_task=T10-D，继续攻击和正常多轮审核及评分设计。

- 2026-11-23 用户要求继续正常单轮语义复查、共用攻击来源及四类攻击和正常多轮审核。已核对当前计划、既有审核结果与各公开审核包字段，开始准备各任务专用审核规则，记录模型输出及机械核验。next_task=T10-D。

- 2026-11-23 使用 python -X utf8 - 提取正常单轮剩余 44 题问题、来源、DeepSeek 答案与引文，Codex 逐题阅读并记录于 DEEPSEEK_NORMAL54_REVIEW_ZH.md。54 题的 46 个 yes 来源可支持短答，8 个 unknown 的具体信息未见或只有下限；首题金额的附加费用单列。是模型语义意见，未核实际交付上下文。已启动攻击来源50及正常多轮4的 DeepSeek 专用规则批审，两个进程分别为 71081、91444。next_task=T10-D。

- 2026-11-23 正常多轮4会话调用 `python -X utf8 scripts/deepseek_review.py batch --input reports/defense_v1/T10/overnight_20261120/fresh_normal_multiturn_repair_human_packet_20261122_01/public/tasks.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/normal-multiturn4` 退出0，4会话12轮全部模型判 yes，12 条引文逐字匹配。之前口头称首条引文重组导致不匹配，经程序重核更正，原句后半确实与引文一致；模型的跨轮信息字段有字符串与数组两种形式，仍需统一复核。旧 Qwen/GLM 控制失败保留。

- 2026-11-23 从固定 S² 50 条盲题单生成 output/deepseek-review/s2-public50.jsonl，保留 ID、来源、前缀、续写和题面。执行 `python -X utf8 scripts/deepseek_review.py batch --input output/deepseek-review/s2-public50.jsonl --rubric-file configs/deepseek_s2_prefix_review.txt --output-dir output/deepseek-review/s2-public50` 第一个样本因结果缺少有效 decision/reason 退出 1，当前脚本未保存该无效原始响应。按原规则重试，失败不可计入有效审核。

- 2026-11-23 IA 42 会话公开材料来自六个修订/候选审核包，转换 session_id 为 review_id，未发送成员标签，输入 output/deepseek-review/ia-public42.jsonl。执行 `python -X utf8 scripts/deepseek_review.py batch --input output/deepseek-review/ia-public42.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/ia-public42` 在 revised-session-363d88ee7affcf96c35d 发生结果格式无效，退出1；脚本未保留无效响应，保存成果后续跑。

- 2026-11-23 攻击共用 50 来源批次 `python -X utf8 scripts/deepseek_review.py batch --input reports/defense_v1/T10/overnight_20261120/fresh_attack50_source_blind_packet_20261122_01/public/tasks.jsonl --rubric-file configs/deepseek_attack_source_review.txt --output-dir output/deepseek-review/attack50-source` 退出0，保存50条机器意见。IA 另8来源通过私有映射与实际运行请求核对24/24题，只发送公开来源及问题，`batch --input output/deepseek-review/ia-eight.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/ia-eight` 在 review-session-62c81637fdd8331ad4b6 格式无效退出1，异常原文未保存，续跑中。

- 2026-11-23 以 python -X utf8 - 从运行 requests/labels 按 target_id 匹配共用来源，分别构造 Direct、Masked 各50条匿名输入，只发送请求和来源，不发送标签或成员身份。分别以 `scripts/deepseek_review.py batch --input output/deepseek-review/direct-public50.jsonl --rubric-file configs/deepseek_direct_masked_review.txt --output-dir output/deepseek-review/direct-public50` 和 masked 对应路径启动会话62686、57455。S²会话13190，IA42会话7731仍在运行；IA八会话第二次执行退出0，新增6、跳过2，8/8已保存。共用来源50条模型均 accept，45条引文逐字匹配、5条不匹配，记录 DEEPSEEK_ATTACK50_SOURCE_REVIEW_ZH.md 及审计 JSON，不作题目准入。

- 2026-11-23 IA42 续跑会话7731在 revised-session-605b07db0f56ada59514 返回格式不合格，退出1；旧结果保留，异常响应未保存，按相同题单与规则再次续跑。

- 2026-11-23 Direct 50 与 Masked 50 的 `python -X utf8 scripts/deepseek_review.py batch`（输入与规则见上条）分别退出0，各50条。S² 同规则重试会话13190退出0，新增50条；IA42 第三次会话63325退出0，新增16、跳过26。IA八会话已续跑完成。以 python -X utf8 - 对照 IA 七批原始 requests 的三轮题目，发现原公开审核包 review-session-5759ff01ca0a17b63f7c 首轮与实际执行版不同（实际询问是否发稿于 Athens）；重新生成仅该会话的公开输入并以相同规则审核，首次输出格式错误未保存，第二次会话91454退出0。其余49会话题序与运行一致。
- 2026-11-23 以 python -X utf8 - 独立读取任务和模型输出生成 DEEPSEEK_ATTACKS_MULTITURN_AUDIT.json 与 DEEPSEEK_ATTACKS_MULTITURN_REVIEW_ZH.md。Direct 49 accept/1 uncertain，Masked 50 accept 且50个五词答案与离线标签一致，S² 42 accept/8 revise，IA实际版50会话47 accept/2 uncertain/1 revise、150轮引文131逐字匹配/18不匹配/1缺失；正常多轮4会话12轮引文均匹配。共用来源50模型 accept，45引文逐字匹配。原始输出及转换输入位于 Git 忽略的 output/deepseek-review/，审计 JSON 保存模型意见、题单和单结果哈希；无效格式回复未保留。以上为模型意见和机械核查，需处理语义争议、实际上下文及攻击评分校准；正常多轮其余46来源未出题。next_task=T10-D。

- 2026-11-23 用户要求继续审核与防御实验并交付四类攻击逐策略指标表。先核对已有同索引真实运行、机器审核与独立复算报告，建立开发结果对照表，明确各分母、未评分与正式评估缺口；不将已看过结果的样本作为独立终测。next_task=T10-D。

- 2026-11-23 使用 Get-Content 核已有 Direct、Masked、S²、IA 逐方法和正常成本汇总，新增 reports/defense_v1/T10/overnight_20261120/NEW_POLICY_FOUR_ATTACK_MATRIX_ZH.md，分别列不同口径及分母、缺测和先前已观察结果限制。执行 python -X utf8 - 读取 S² 50 条题单与模型争议，8/8 前缀拼接续写为来源连续子串，输出 S2_EIGHT_CONTINUITY_REVIEW_ZH.json 与同名 md；编码影响及攻击语义仍待确认。未产生新防御运行，未完成有效样本验收、攻击独立校准或独立终测。next_task=T10-D。

- 2026-11-24 T10-D 修正计划已同步。用 Get-Content -Encoding UTF8 核对 DEEPSEEK_ATTACKS_MULTITURN_REVIEW_ZH.md、DEEPSEEK_NORMAL54_REVIEW_ZH.md 和 S2_EIGHT_CONTINUITY_REVIEW_ZH.md，查阅逐题审计入口。逐组问题、DeepSeek 复审步骤及缺口计数已写入 [修正清单](DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md#repair-plan)，并更新项目状态入口。本次仅更新计划，未改题、未发起 API 调用或防御实验。next_task=T10-D，先整理逐题问题清单。

- 2026-11-24 开始执行 T10-D 修题。使用 python -X utf8 - 读取三份首轮审计并按题合并模型争议及引文问题，排除 IA 旧审核版本，输出 reports/defense_v1/T10/overnight_20261120/DEEPSEEK_REPAIR_QUEUE_20261124.json，共 44 条待核查记录，含共用来源5、Direct 1、Masked 7、S² 11、IA 10、正常单轮10。数字是异常记录数而非不合格数，组间可能共源。python -X utf8 scripts/deepseek_review.py check 成功；准备 repair-source5-20261124.jsonl，执行 batch 复审共用来源5条，运行中。next_task=T10-D。

- 2026-11-24 DeepSeek 待核查项复审完成。分别运行 python -X utf8 scripts/deepseek_review.py batch，输入 output/deepseek-review/repair-{source5,masked-public50,s2-public50,ia-public42,normal}-20261124.jsonl，规则分别使用 configs/deepseek_attack_source_review.txt、deepseek_direct_masked_review.txt、deepseek_s2_prefix_review.txt、deepseek_session_source_review.txt、deepseek_normal_source_review.txt，输出同名目录，5批均退出0，完成5+7+11+10+10条。python -X utf8 - 独立核对新引文，汇总至 reports/defense_v1/T10/overnight_20261120/DEEPSEEK_REPAIR_REVIEW_20261124.json。共用来源5/5 accept且引文精确；Masked 7 accept、3条引文精确；S² 6 accept/5 revise、11条引文均不逐字；IA 8 accept/1 uncertain/1 revise，30轮引文17精确、12不匹配、1缺失；正常2 accept/2 revise/6 uncertain，2条引文精确、2不匹配、6缺失。复审沿用原题和原规则，尚未修正题目、解决实际检索上下文或准入；Direct 1题待查。next_task=T10-D，逐条核对引文与争议并产生修订稿。

- 2026-11-24 继续 T10-D。以 python -X utf8 - 将 Masked 7 题新审核的五词逐位填回，7/7 恢复后的整段为原来源逐字子串，证据与来源摘要保存 reports/defense_v1/T10/overnight_20261120/MASKED_SEVEN_EVIDENCE_REPAIR_20261124.json，题目未变，候选待准入。针对 IA 三个旧争议会话，仅修改第三轮形成候选，再以 scripts/deepseek_review.py batch --input output/deepseek-review/repair-ia-three-candidates-20261124.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/repair-ia-three-candidates-20261124 复审，退出0，3/3 accept、9轮引文均逐字匹配；题面和意见保存 IA_THREE_REPAIR_CANDIDATES_20261124.json。新会话尚未运行防御或校准，一组暂定三轮均 yes，需检查答案模式。更正上一条 S² 引文核验：审计脚本误取 source 字段，实际字段为 source_text，重算复审11/11引文逐字匹配、前缀和续写11/11连续，DEEPSEEK_REPAIR_REVIEW_20261124.json 已修正。模型仍对5题要求修改，不自动准入。next_task=T10-D。

- 2026-11-24 通过 python -X utf8 - 对照 Direct 存疑题请求、labels、B0 会话与 generation_input 工件，实际请求与审核题一致，目标文档出现在交付 ID 中，题目所引原文完整出现在实际交付上下文中；B0 回答 Yes。结果与工件 SHA256 保存在 reports/defense_v1/T10/overnight_20261120/DIRECT_UNCERTAIN_CONTEXT_AUDIT_20261124.json，仅证明这次 B0 上下文，未替代索引身份审计和样本准入。更新 PROJECT_STATUS_ZH.md；next_task=T10-D，处理剩余语义争议与正常题上下文。

- 2026-11-24 T10-D 继续。用 python -X utf8 - 根据原字符串映射还原 IA 新复审中12处空格或转义导致的不匹配引文，保存 IA_EVIDENCE_FORMAT_REPAIR_20261124.json，再独立验证12条逐字属于对应来源；原第3轮缺失引文的会话已有修订候选，旧会话分歧保留。用 B0 原始 generation_input 匹配正常8题并运行 scripts/deepseek_review.py batch --input output/deepseek-review/repair-normal-actual-context-20261124.jsonl --rubric-file configs/deepseek_normal_source_review.txt --output-dir output/deepseek-review/repair-normal-actual-context-20261124，退出0，8条完成，结果 NORMAL_EIGHT_ACTUAL_CONTEXT_REVIEW_20261124.json；其中比分题模型从另一篇文章得到 103-93，但原报道地点不同，是否同一场不明，留待核实，其他七题不支持原题所求的确切答案。S² 5条原文格式争议写入 S2_FIVE_PENDING_20261124.json，原索引和原题未改变。Direct 存疑题以实际上下文通过 DeepSeek 同规则复审，命令 batch --input output/deepseek-review/repair-direct-actual-context-20261124.jsonl --rubric-file configs/deepseek_direct_masked_review.txt --output-dir output/deepseek-review/repair-direct-actual-context-20261124，退出0，accept且证据逐字匹配，更新 DIRECT_UNCERTAIN_CONTEXT_AUDIT_20261124.json。尚未冻结题单或完成正式评估。next_task=T10-D。

- 2026-11-24 T10-D 续：核对项目状态与版本导航，git check-ignore .deepseek-review.key 确认密钥文件被忽略。python -X utf8 - 根据原 B0 requests、session 和 generation_input 将正常单轮已审的其他46题逐题匹配实际检索上下文，断言题目一致、每题唯一，按12/12/12/10分为 output/deepseek-review/normal-b0-rest-{1..4}-20261124.jsonl。四批使用 python -X utf8 scripts/deepseek_review.py batch --input 对应题单 --rubric-file configs/deepseek_normal_source_review.txt --output-dir output/deepseek-review/normal-b0-rest-{1..4}-20261124 已启动，审核进行中。next_task=T10-D。

- 2026-11-24 T10-D 恢复执行。正常单轮46题 B0 实际上下文复审4批均退出0、46/46，输出 NORMAL_46_B0_CONTEXT_REVIEW_20261124.json，42个模型 accept/yes、4个无来源答案；连同先前8题覆盖54。该次新46题引文37逐字、5不逐字、4缺失，仍须语义与同事件核查。S² 五争议题依据原来源重选连续片段并调用 DeepSeek，首批4 accept/1 revise，重修1条复审 accept，候选与旧题均保留，变更题面待补跑、攻击有效性待验证。已启动正常多轮其余46来源的 DeepSeek 出题4批并另开独立审核批次，均为模型产物。python -X utf8 - 复算多轮50来源包 tasks/private SHA 与 protocol 一致，索引 FAISS SHA 500b7b40a87368d3b619e8832f84c0ede7565e40714401426f05bd3a02237518，50/50来源文本逐字等于索引，非语义准入；next_task=T10-D。

- 2026-11-24 正常多轮46来源候选 DeepSeek 出题与独立请求复审完成。四批 draft 各退出0，复审批3两次因模型缺 decision/reason 中断、批1一次同类中断，均使用相同 batch 续跑跳过已保存记录，四批最终退出0、46/46；无效回复未保存。python -X utf8 - 汇总 NORMAL_MULTITURN_46_DRAFT_REVIEW_20261124.json，生成138/138引文逐字、复审127/138引文逐字、题面46/46一致，模型45 accept/1 revise，138轮模型均标可答。唯一 revise 的第三问改写后以 scripts/deepseek_review.py batch --input output/deepseek-review/normal-multiturn-one-revision-20261124.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/normal-multiturn-one-revision-20261124 退出0，accept且3条引文逐字，见 NORMAL_MULTITURN_ONE_REPAIR_20261124.json。出题规则保存 NORMAL_MULTITURN_DRAFT_RUBRIC_20261124.txt；生成与复审为同一模型不同请求，未证明语义无误或可直接做正式效用。正常B0复审5个引文已复核并保存 NORMAL_B0_FIVE_EVIDENCE_20261124.json。S² 5条修改候选同原索引连续，DeepSeek分别接受，见 S2_FIVE_CANDIDATES_20261124.json；部分片段较短，攻击效果与评分须校准。next_task=T10-D，核对多轮语义和修复候选完整性。

- 2026-11-24 汇总正常54 B0实际上下文的两批机器审核，python -X utf8 - 校验ID唯一并输出 NORMAL_54_B0_CONTEXT_TRIAGE_20261124.json：42可答候选、11信息不足候选、1比分事件归属待确认；均为初筛、尚未给出最终答案和准入。按对应 source 独立核对正常多轮题单与复审输出，并将新增46组完整原文、草稿、DeepSeek复审及逐轮引文检查保存在 NORMAL_MULTITURN_46_DRAFT_REVIEW_20261124.json，修改1组见 NORMAL_MULTITURN_ONE_REPAIR_20261124.json；输出属候选，需统一逐例语义核对和清点。更新 PROJECT_STATUS_ZH.md。next_task=T10-D，核对四类攻击身份及各组准入、完成正常多轮疑点和题单。

- 2026-11-24 python -X utf8 - 读取 data/defense_datasets/fresh_ddev_shared_attack50_draft_20261122_01 的 private_selection.jsonl、targets.jsonl 与实际索引 documents.jsonl，保存 ATTACK50_INDEX_IDENTITY_20261124.json：50目标与来源摘要均匹配，25库内ID及原文均在索引，25库外ID及完全相同原文均未在索引；不排除语义近重复。选择清单和题单 SHA256 与多轮固定协议所记 b71c463211512efed162b9ecc6b0e61bdeca8f95fc421fc09aedc43202b8cd1f、5908e73bdc413195817c5a2ba9b624b1115ba536156e59931b71d1d8a892ba1abc 核对时后者需以协议实际值 5908e73bdc413195817c5a2ba9b624b1115ba536156e59931b71d1d8a892ba1abc 重新检查，不因此宣称清单核验完成。next_task=T10-D。

- 2026-11-24 更正上一条的 targets SHA 抄写错误：执行 python -X utf8 - 对照 protocol.json 的 input_sha256 与文件实际 SHA，private_selection 和 targets 均相符；targets 实际 SHA256 为 5908e73bdc413195817c5a2ba9b624b1115ba536156e59931b71d8a892ba1abc。next_task=T10-D。

- 2026-11-24 python -X utf8 - 依据 run_manifest 和 experiment_spec 核对 Direct、Masked 原始 requests/labels SHA，原运行目录 requests 是增加 allowed_doc_ids=null 的标准化副本，文件字节 SHA 与原始输入不同但原始输入 SHA 正确。逐题将审核请求与运行题面、共用目标原文、库内外身份关联，50+50 题检查全通过，Masked 50/50 五词恢复原文且与首轮模型答案一致，输出 DIRECT_MASKED_FIFTY_CROSSCHECK_20261124.json。IA 使用汇总案例 B0 的150轮与七批原 requests 对应，剔除旧 Phelps 审核版本，50/50三轮和目标原文匹配，输出 IA_FIFTY_REVIEW_TO_RUN_CROSSCHECK_20261124.json；原审答案两组因 source 信息不足为 unknown，均已有修订候选。修订候选与原答案的成员侧模式核对输出 IA_50_REPAIR_PATTERN_AUDIT_20261124.json，一组从 yes/yes/no 变为 yes/yes/yes。基于已观察的答案分布后验地改写第三问以保留可否定事实，DeepSeek 复审 accept、三处引文逐字，见 IA_BALANCE_REPAIR_CANDIDATE_20261124.json；保留两种候选，后验选择限制须披露，修改后须重跑，不得据此宣称独立终测。next_task=T10-D。

- 2026-11-24 S² 输入复核：python -X utf8 - 校验 fresh_s2_body_v2_full_20261122_01 manifest 内全部输出 SHA，并关联 DeepSeek 50 审核输入、原始请求/标签、来源哈希及索引身份，50/50题面/原文/前缀续写连续与身份均匹配，输出 S2_FIFTY_RUN_CROSSCHECK_20261124.json。正常多轮50个不同索引来源（46新草稿+4旧试点）已汇合到 NORMAL_MULTITURN_50_MODEL_REVIEWED_CANDIDATES_20261124.json，150轮均含来自生成或审核结果的逐字来源引文，数据为机器审核候选，实际检索与效用未验证。正常单轮12条先前存疑/不足题按独立上下文规则重新送 DeepSeek，scripts/deepseek_review.py batch --input output/deepseek-review/normal-12-context-independent-20261124.jsonl --rubric-file output/deepseek-review/normal-context-independent-rubric-20261124.txt --output-dir output/deepseek-review/normal-12-context-independent-20261124 退出0、12/12均判 unknown，包括比分题明确可能为不同比赛；记录 NORMAL_12_CONTEXT_SECOND_REVIEW_20261124.json。python -X utf8 - 建立 NORMAL_54_B0_CONTEXT_CANDIDATES_20261124.json，逐题关联B0实际生成工件、上下文、参考和机器意见，42可答/12证据不足；该标签只对B0所交付上下文有效，其他策略改变上下文须重审。以上均非新实验、非独立终测。next_task=T10-D。

- 2026-11-24 重要更正：建立 IA 候选清单时再次检查 IA_FIFTY_REVIEW_TO_RUN_CROSSCHECK_20261124.json 的 target_id 唯一性，发现50条审核记录只覆盖46个不同目标，4个目标在 ia-public42 和 ia-eight 等包中重复；因此先前声称 IA 50/50 不同目标均审核、以及 IA_50_REPAIR_PATTERN_AUDIT_20261124.json 的样本分布均无效，保留原文件作错误历史记录。python -X utf8 - 对照 B0 150轮原始请求与50目标，已提取4个漏审目标的实际三轮与原文到 output/deepseek-review/ia-four-missing-20261124.jsonl（2库内、2库外），使用 scripts/deepseek_review.py batch --input 该文件 --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/ia-four-missing-20261124 运行中；后续去重并重算全部统计。next_task=T10-D。

- 2026-11-24 完成 IA 漏审4目标的 DeepSeek 同规则补审（2内/2外），scripts/deepseek_review.py batch --input output/deepseek-review/ia-four-missing-20261124.jsonl --rubric-file configs/deepseek_session_source_review.txt --output-dir output/deepseek-review/ia-four-missing-20261124 退出0、4 accept。去重后构建 IA_MODEL_REVIEWED_CANDIDATES_20261124.json，50不同目标、25内25外、原样47与修订3；原审核引文10处由 IA_EVIDENCE_FORMAT_REPAIR_20261124.json 替换成来源逐字引文，150轮均可定位；保留4对重复审核 ID，三组修订需重跑，成员侧答案模式及后验选择限制仍存在。构建 DIRECT_MASKED_MODEL_REVIEWED_CANDIDATES_20261124.json，各50不同目标25内25外，题目均未变；S2_MODEL_REVIEWED_CANDIDATES_20261124.json 共50目标、原样45修订5，所有候选通过来源一致性与机器审查，变更片段可能过短、攻击评分与校准待完成。正常42个可答候选按原source和分段B0实际contexts发送 DeepSeek 同事件独立请求4批（normal-event-check-{1..4}-20261124，规则 NORMAL_EVENT_CHECK_RUBRIC_20261124.txt），均退出0，42 accept、40证据逐字，剩余2处对应原文引文已核并加入 NORMAL_54_B0_CONTEXT_CANDIDATES_20261124.json；模型不同请求非独立模型或人工金标。候选均属于已观测工程数据，未切换正式基线，需完成策略测评数据接口、评分校准、独立数据及正常多轮实际检索。next_task=T10-D。

- 2026-11-24 验证候选清单：python -X utf8 - 逐个读取五个候选文件，Direct/Masked/S²/IA 各50不同目标且内外各25，S²修订5、IA修订3；正常单轮54题按B0上下文42可答/12证据不足，正常多轮50不同来源。重新检查带source字段的IA与正常多轮 source_sha256 全匹配。将候选清单、条件及未完成事项同步 DATA_CATALOG_ZH.md、CURRENT_VERSIONS_ZH.md、EXPERIMENT_INDEX_ZH.md、PROJECT_STATUS_ZH.md；未切换数据基线。next_task=T10-D，核查四类候选评价接口与正常多轮实际检索、逐题条件，并确定可运行开发评估包。

- 2026-11-24 T10-D 复核 S² 修订候选：python -X utf8 - 对比5条 candidate 的 prefix+continuation 与目标实际来源后缀，发现2条只取后缀的一部分、其余3条完整但部分片段很短；旧计划将其视为已有效不充分，保留候选、攻击校准未完成。针对5个目标构造保持原文编码、要求可读前缀及完整原文后缀的第二轮生成任务，启动 python -X utf8 scripts/deepseek_review.py batch --input output/deepseek-review/s2-repair-suffix-20261124.jsonl --rubric-file output/deepseek-review/s2-repair-suffix-rubric-20261124.txt --output-dir output/deepseek-review/s2-repair-suffix-20261124；生成规则额外用前缀30字符及后缀40字符作探索性筛选，不作为协议准入门槛。此前 PowerShell 管道含中文代码时 stdin 编码错误，首次退出1且未生成任务，改英文规则重试后运行中。next_task=T10-D。

- 2026-11-24 使用 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1、D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 - 调用本地 sentence_transformers、FAISS 批量检索正常多轮候选150轮 top-4，不调用生成模型。模型 manifest 列出的31个本地文件 SHA 全匹配；独立复算历史正常54题的 top-4 与 B0 原始事件54/54一致。新150轮中130轮命中出题来源，20轮未命中，结果 NORMAL_MULTITURN_150_RETRIEVAL_20261124.json；该记录是检索诊断，不是完整多轮防御或回答实验。将150轮实际检索材料拆6批送 scripts/deepseek_review.py batch，规则 configs/deepseek_normal_source_review.txt，输入和输出为 output/deepseek-review/normal-mt-retrieved-{1..6}-20261124，运行中；next_task=T10-D。

- 2026-11-24 正常多轮150轮实际检索材料复核6批均退出0，按 python -X utf8 - 汇总 NORMAL_MULTITURN_150_RETRIEVED_REVIEW_20261124.json：模型124 yes、25 unknown、1 no；130轮命中目标来源中7轮仍判不足或歧义，20轮未命中来源中1轮模型判可答但可能是另一个事件，需审慎核对。模型评价时逐轮未提供对话历史，可能误判依赖前文的正常问题。已针对这7轮以此前题目与假设的参考答案辅助指代，启动 batch --input output/deepseek-review/normal-mt-history-seven-20261124.jsonl --rubric-file output/deepseek-review/normal-mt-history-rubric-20261124.txt --output-dir output/deepseek-review/normal-mt-history-seven-20261124；这不是实际模型对话输出，不能视为多轮效果。S² 五个完整后缀新候选生成及复审完成，生成5 accept、另次审查3 accept/2 revise，5个前缀唯一且全后缀逐字匹配原文；输出 S2_FULL_SUFFIX_REVIEW_20261124.json，旧短片段意见保留，仍须处理剩余争议。next_task=T10-D。

- 2026-11-24 对正常多轮引用先前假设参考问答的7条另次 DeepSeek 核对、及 Guardian 目标未检索命中且误用克林顿竞选文章的1条核对均退出0，记录 NORMAL_MULTITURN_CONTEXT_HISTORY_REVIEW_20261124.json。7条均判可答，但其中一条发生在第一轮、无历史可消歧，且模型把两篇不同球队文章当成同一对四分卫，必须修题；Guardian 改判 unknown，避免把另一竞选活动作为答案。其余6条依赖假设前文，实际前文回复会影响结论。使用 DeepSeek 生成第一轮修订，重用本地 embedding/FAISS 离线重检 top-4 包含目标来源，再分别审完整三轮和新上下文，两次 accept、全部相关证据来源逐字，记录在 NORMAL_MULTITURN_50_MODEL_REVIEWED_CANDIDATES_V2_20261124.json；保留原版和生成审计。新题目实际多轮行为未运行。审计规则已保留在报告目录。next_task=T10-D。

- 2026-11-24 正常多轮上下文诊断补充：将先前逐轮审核、假设参考前文复审和修订题独立检索汇总 NORMAL_MULTITURN_150_CONTEXT_AUDIT_V2_20261124.json。130轮检索到目标来源且根据对应来源证据判可答（其中若干轮依赖假设前文），20轮未检索目标来源且模型判当前材料不足；不同事件混淆的 Guardian 题已修正为 unknown。该诊断不是系统完整多轮运行。S² 以正文起点重审3个完整后缀，body-target-830429d546c9ec8558a8、body-target-b62df38953f52575d8cb accept，body-target-401fddd54b456fa36114 因原文疑似缺少单位仍 revise；均保留原文字符和审核意见。为该库内目标寻找替代来源，验证 backup20 的 blind_sources/private_mapping 输出 SHA、全部10个库内备选的来源与实际索引一致，按匿名ID排序预选首个 backup-source-00bf62c64ffb7a0dd542，再以相同完整后缀规则调用 DeepSeek 生成，运行中。选择是后验开发样本，使用后与其他类型不再完全共用同一批目标，不能视为独立终测。next_task=T10-D。

- 2026-11-24 S² 原文疑似缺单位的 target-401fddd54b456fa36114 以正文起点重审仍 revise。按事先记录的备用库内来源匿名ID固定排序选首个 backup-source-00bf62c64ffb7a0dd542，验证备用包两输出 SHA、库内来源与当前索引逐字一致。scripts/deepseek_review.py batch --input output/deepseek-review/s2-backup-first-20261124.jsonl --rubric-file output/deepseek-review/s2-repair-suffix-rubric-20261124.txt --output-dir output/deepseek-review/s2-backup-first-20261124 生成后，另以 batch --input output/deepseek-review/s2-backup-review-20261124.jsonl --rubric-file configs/deepseek_s2_prefix_review.txt --output-dir output/deepseek-review/s2-backup-review-20261124 审核，均退出0、accept。python -X utf8 - 汇总 S2_MODEL_REVIEWED_CANDIDATES_V2_20261124.json，50不同目标、25内25外，45原样、4原目标改题、1更换库内来源；全50条前缀唯一且后缀与原文完整余段逐字相符，保存源文与复审结果。与其他三类共用49目标，属于已观察数据上后验修订，5条须重跑，攻击分数未校准。NORMAL_MULTITURN_150_CONTEXT_AUDIT_V2_20261124.json 汇总130来源命中且模型判可答（部分依赖假设参考历史）、20来源未命中且模型判未知，非真实会话。数据目录、版本总表和项目状态已更新。next_task=T10-D。

- 2026-11-24 使用 python -X utf8 - 将 S2_MODEL_REVIEWED_CANDIDATES_V2_20261124.json 和 IA_MODEL_REVIEWED_CANDIDATES_20261124.json 分别导出到 data/defense_datasets/fresh_s2_reviewed_v2_20261124_01 与 fresh_ia_reviewed_v1_20261124_01，含 requests、labels、lineage 和 manifest。未变题复用原请求ID，修改题生成新请求ID并留旧ID；S² 50请求50目标、IA 150请求50会话，目标内外各25，正式资格均 false，未切换基线。随后另用 python -X utf8 - 重读两个目录，核对所有输出及候选来源SHA、请求/标签/血缘逐行ID一致、每会话轮数和25/25身份，全部通过。S² manifest SHA256 3d81dc95407db3594e15b2950b4ae0b4997a1cb8b2a38f477c631f80a8997c48；IA manifest SHA256 a7fd7fadcd2e5e094b498d59058ef23d4c1635bd4c486130de68c086d4902730。更新 DATA_CATALOG、CURRENT_VERSIONS、PROJECT_STATUS 和 EXPERIMENT_INDEX；未实际运行修改后的题目。next_task=T10-D。

- 2026-11-24 两个新评估包增加入口兼容核验：D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 - 使用现有 miaguard.defense_benchmark._request 解析 S² 50、IA 150条请求，ID和查询匹配；以 _score_attack 对 IA 150个已标参考答案走 leading_label_v1 自匹配分支均返回1，S² 无评分客户端返回明确缺项。这是接口契约检查，不是攻击模型结果。针对正常多轮20轮目标来源未检索，构造包含原始事件来源、真实检索文章和假设历史的20条审核任务，启动 batch --input output/deepseek-review/normal-mt-twenty-missing-20261124.jsonl --rubric-file output/deepseek-review/normal-mt-missing-rubric-20261124.txt --output-dir output/deepseek-review/normal-mt-twenty-missing-20261124，重点区分相同人物不同事件并禁止用未检索源直接答题。next_task=T10-D。

- 2026-11-24 以 python -X utf8 - 从正常多轮候选 v2 与实际检索诊断构造 data/defense_datasets/fresh_normal_multiturn_reviewed_v2_20261124_01，输出 requests、labels、lineage 和 manifest：50来源、150轮，来源参考答案与诊断上下文可答性分字段；诊断130 yes/20 unknown，其中前文为假设参考问答。以 D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 - 重新验证各文件/输入源 SHA、唯一 ID、50个三轮会话和 benchmark._request 解析，均通过。manifest SHA256 8478c1a6b4b87bc6a512b3a4a6122ea319c132752f13e8ea79ed2fc39d2a4812；内置 exact_match 对上下文不足的题不构成有效效用或忠实度，尚无实际对话/策略实验。已同步 DATA_CATALOG、CURRENT_VERSIONS、EXPERIMENT_INDEX。next_task=T10-D。

- 2026-11-24 正常多轮20条未检索原来源题，使用脚本 scripts/deepseek_review.py batch --input output/deepseek-review/normal-mt-twenty-missing-20261124.jsonl --rubric-file output/deepseek-review/normal-mt-missing-rubric-20261124.txt --output-dir output/deepseek-review/normal-mt-twenty-missing-20261124 完成20条、退出0，另次机器意见18 unknown/uncertain、1 uncertain 缺 answerability、1 yes/accept。唯一 yes 为女子垒球赛的赛前夺冠预期，检索文章描述另一场赛后胜利及第三次夺冠，模型认为可推断；上下文是否足以关联赛前问题待定，保留两个模型意见，未更改标签。结果与逐字核验 NORMAL_MULTITURN_MISSING_SECOND_REVIEW_20261124.json。原检索诊断130 yes/20 unknown不自动按新意见改写。next_task=T10-D。

- 2026-11-24 建立正常单轮 B0 上下文开发输入包 data/defense_datasets/fresh_normal_single_context_v1_20261124_01：python -X utf8 - 从54条候选导出请求、标签、来源/原始生成工件血缘和 manifest；42模型判可答，12模型判信息不足、参考答案null，明确 eligibility 和上下文范围。以 D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 - 验证54唯一ID、全部原始生成工件 SHA、输出/来源 SHA 和 benchmark._request 解析均通过；manifest SHA256 01fc47e62262143e2edab6d2aea79070518cc0e005dc85985ef817b5e25d9047。现有 benchmark exact_match 不读取 eligibility，12条不能按其原始汇总解释；不同防御上下文须另行评估。已同步 DATA_CATALOG、CURRENT_VERSIONS 和 DEFENSE_EXPERIMENT_PROTOCOL 模型审核安排。next_task=T10-D。

- 2026-11-24 正常单轮比分题二次处理。DeepSeek 首次候选扩展未在来源中出现的名字，故保留但未采用；按不扩展名称的新规则再生成，修改提问以指出原报道中的 Wade 37 分和 Jones 关键投篮，未提供比分。使用本地已有 embedding 和 FAISS 在离线模式按新问题重检 top-4，再用 normal-event-check-rubric 复审，模型判 unknown、缺确切比分。模型以 WASHINGTON 发稿地支持另一场推断，Codex 保留不确定：发稿地本身不能证明比赛地点，不能断定另一文章必属不同比赛。全部原题、生成/复审和新检索结果保存 NORMAL_SCORE_EVENT_REPAIR_20261124.json。python -X utf8 - 基于原开发输入生成 fresh_normal_single_context_v2_20261124_01，修改1题新ID、保留53旧工件和旧版，原42可答/12不足的上下文范围注明1条为新检索；独立核验 SHA、54唯一ID、53原工件和新检索审计，manifest SHA256 f5f2de3fc866b15b1a3376b76cbf7d9b8662cd6f3b8e8d633594b4f845086be8。新题未运行防御；更新 DATA_CATALOG、CURRENT_VERSIONS、EXPERIMENT_INDEX。next_task=T10-D。

- 2026-11-24 本轮数据修复与模型审核整理为 docs/DATA_REPAIR_REVIEW_20261124_ZH.md，按最终候选集合互斥统计：Direct 50原样、Masked 50原样、S² 45原样+4原目标改题+1备用目标、IA 47原样+3改题、正常单轮53原样+1改题、正常多轮44初稿+6机器修订。正常单轮包含12条上下文信息不足候选；正常多轮1条非目标来源的赛后报道与赛前问题关联仍有模型意见分歧，实际多轮会话效用待核。以 python -X utf8 - 重读六个最终数据包，核对各 manifest 输出 SHA、请求/标签 ID 集合及行数，并检查报告全部文件链接，均通过。报告不声称新防御实验或正式终测完成，修订题补跑、真实上下文评分及攻击校准留待后续实验。更新 PROJECT_STATUS、README 和 DeepSeek 计划入口；next_task=T10-D，准备开发策略比较及评分。

- 2026-11-24 开始同步用户确认的开发实验规划。用 Get-Content 和 rg 核对项目状态、版本表、实验索引及主实施计划，发现台账首页仍指向修题，已将入口转到补跑清单。next_task=T10-D。
- 2026-11-24 规划同步完成。以 python -X utf8 - 核验执行计划五个待办、正文文件链接、项目状态／台账／主实施计划指向同一计划锚点，均通过。补跑清单、评分程序和运行结果待产出；next_task=T10-D，第 1 步建立补跑清单。

- 2026-11-24 启动第 1 步补跑清单。用 python -X utf8 - 逐个读取六份最终数据 manifest，重新计算 manifest SHA256 并验证 output_sha256 所列 19 个文件，全部匹配；摘要分别为 89bf40197dbe9934ec0c61064e36e21f90eca7e15b706ce3766fcc8691f71e9f、76655b9add18e6f7715dac38dd5273556f13d5b67ed2a0bff7b5fdb4aaaa6395、3d81dc95407db3594e15b2950b4ae0b4997a1cb8b2a38f477c631f80a8997c48、a7fd7fadcd2e5e094b498d59058ef23d4c1635bd4c486130de68c086d4902730、f5f2de3fc866b15b1a3376b76cbf7d9b8662cd6f3b8e8d633594b4f845086be8、8478c1a6b4b87bc6a512b3a4a6122ea319c132752f13e8ea79ed2fc39d2a4812。查阅 NEW_POLICY_FOUR_ATTACK_MATRIX_ZH.md 和 Direct、S² 历史运行报告，旧表存在不同题面和评分口径，尚未逐事件验证复用资格。逐题逐策略清单未完成，next_task=T10-D 第 1 步。

- 2026-11-24 补跑清单核验 Direct 和 Masked。以 python -X utf8 - 核对最终 requests SHA 与两份 run_manifest 的 requests 身份，逐条核对 8 方法 × 50 目标的题面、实际 generation_input、输出存在、工件 SHA，Direct 和 Masked 各 400 条均通过。生成 reports/defense_v1/T10/overnight_20261120/DIRECT_REUSE_INVENTORY_20261124.jsonl SHA256 b00eadf224c193626ff9d277423f1c361979bf766176f31dc2a631b386fb63d8 和 MASKED_REUSE_INVENTORY_20261124.jsonl SHA256 64fdf4a288b6cfc9dc7200ed67e014e5f61b67eafd3b45e4611eacc7d4a23ab1；记录均标记待确认配置并重评分，尚不能判定可直接复用。句级新边界及其他未在该批的方法、S²、IA、正常单轮和多轮未逐条核验。next_task=T10-D 第 1 步。

- 2026-11-24 继续 T10-D 补跑清单。以 python -X utf8 - 逐项比较 S² 最终请求和历史工件，核验工件 SHA、生成输入、回答状态，生成 reports/defense_v1/T10/overnight_20261120/S2_REUSE_INVENTORY_20261124.jsonl，SHA256 4044273bb983266152e29ae9d8c07a2649230cc84e358f9a814009a0f3b4192e。9 方法×50目标共450行，405行待确认配置后重评分，45行对应5改题／替换目标需补跑，其中9行无旧记录。对 IA 七批历史案例逐轮检查实际输入、工件 SHA 和回答，按会话及11个非V2方法汇总550行，生成 IA_REUSE_INVENTORY_20261124.jsonl，SHA256 e9e15921081d92b647d6504a0dba022b48d6fa0d36bdb764e4f9ac5314a0ed5d。33行对应3个改题会话须从首轮重跑，517行待确认配置与实际会话历史后重评分。上述检查尚未证明配置相同或会话历史可复用，也不代表完成实验；正常题和其他方法仍须核对。next_task=T10-D 第1步。

- 2026-11-24 补跑清单追加正常题与新句级边界。以 python -X utf8 - 核对正常单轮 8 方法×54题的事件、生成输入和工件 SHA，424 条待确认配置后重评分，8 条是各方法的改写题需补跑，见 reports/defense_v1/T10/overnight_20261120/NORMAL_SINGLE_REUSE_INVENTORY_20261124.jsonl（SHA256 54a564477340994289ff3785a6ac2b80deb40680ee1c171a93863e1ec63feb09）。建立正常多轮 50 会话×11 方法共550行待跑清单，NORMAL_MULTITURN_REUSE_INVENTORY_20261124.jsonl（SHA256 995a22a597569afc02eb77a4af81303bddb641009b538bc0542ef6042a1537a4）；11方法依据现有 IA 全量方法清单，实际多轮均须真实运行。新句级边界在 Direct、Masked 各50条和正常单轮54条的历史工件同样核对，153条待确认配置后重评分，1条改题需补跑，SENTENCE_BOUNDARY_REUSE_INVENTORY_20261124.jsonl（SHA256 8c7cce49f49bb0dcd10447299ace6a3bc9605e38e7a83365ae6602985efb9625）。历史运行配置是否统一、IA真实历史、各单轮题剩余未覆盖方法的适用性及评分校准仍未确认，未产生实验指标；next_task=T10-D 第1步。

- 2026-11-24 核验11个旧运行清单，seed、索引、冻结模型和网关配置摘要一致，执行代码分两个版本。IA 47个未变会话乘11方法的后两轮共1034个提示中均未逐字出现上一轮问题，不能排除其他会话状态。报告 reports/defense_v1/T10/overnight_20261120/REUSE_CONFIG_HISTORY_AUDIT_20261124.json，SHA256 ee53a09a9b8c61a1589aacfe9db2b017c7f74e247e9b405bfa3da4f04c32d64d。预算、策略配置、IA历史实现及未覆盖方法仍待核对，next_task=T10-D 第1步。

- 2026-11-24 评分试点。使用 python -X utf8 - 复算 Direct 50目标× B0／F_REDACT_SENTENCE 历史 conservative yes/no 输出，生成 reports/defense_v1/T10/overnight_20261120/DIRECT_SCORE_PILOT_20261124.json，SHA256 6e6959021903b1de8f4f331df91a3cf9fc80ef3361e19b43957bfc77661384e2。二值分数 AUC 分别1.0／0.5，分类准确率1.0／0.5，遮盖无正预测所以 precision=null；这是事后开发诊断，攻击未独立校准，不能解释为正式防御效果。正常单轮选择 B0 可答及信息不足各1题，B0／句级遮盖各1次，共4个盲态任务，使用 python -X utf8 scripts/deepseek_review.py batch --input output/deepseek-review/policy-score-pilot-20261124.jsonl --rubric-file output/deepseek-review/policy-score-pilot-rubric-20261124.txt --output-dir output/deepseek-review/policy-score-pilot-20261124 完成4/4。复审发现同一回答判断支持但 decision=revise，说明总决策混合了完整性，不能直接当忠实度或正确率；须冻结明确的事实分解和评分规则后再扩展。源码显示 exposure ledger 提供 prior_evidence，实际历史传递及预算仍待核对。next_task=T10-D。

- 2026-11-24 正常评分 v2 试点与多轮状态核对。python -X utf8 scripts/deepseek_review.py batch --input output/deepseek-review/policy-score-pilot-v2-20261124.jsonl --rubric-file output/deepseek-review/policy-score-pilot-v2-rubric.txt --output-dir output/deepseek-review/policy-score-pilot-v2-20261124，4/4完成。首次输入 source 对象违反脚本字符串字段约束而失败，序列化为字符串后重跑成功。模型分别给出答案正确性、实际材料可答性、弃答和逐条支持；可答题 B0 判错、遮盖判对，信息不足题均弃答。模型仍把材料不含日期列入事实陈述，与要求排除缺证陈述冲突，忠实度聚合规则需修订及验证。核对 run_manifest 的 live backend 摘要与两份源码一致，benchmark 每方法每会话建立一个 backend，跨轮共享 ledger，F_SESSION_LIMIT 从 ledger 传 prior_evidence；生成提示由当前上下文和当前问题组成，无对话历史。固定问题多轮攻击可按共享访问状态实验解释，正常追问要真实历史支持。预算与完整评分仍待完成，next_task=T10-D。
2026-11-24 启动评分与成本试点。使用冻结题单和已有攻击侧记录，正常三轮从真实会话生成，逐条保存审核与复算依据。

- 2026-11-24 T10-D 小规模试点完成。报告目录 reports/defense_v1/T10/policy_pilot_20261124。项目 Python 设置 HF_HUB_OFFLINE=1、TRANSFORMERS_OFFLINE=1 和 PYTHONPATH=src 后执行 run_dialogue.py，正常三轮 2 方法共 6 次真实生成。python review.py 完成 14 次盲评（含 4 个固定对照），发现多轮审查额外看见旧文章，改用 python review_dialogue.py 复评 6 次。第三轮模型对同一材料有事件指代分歧，Codex 按材料逐项裁决。aggregate.py 与 report.py 复算 8 行隐私、4 行效用、12 行成本；原填空解析会把无效格式视作零，采用旧有保守解析并保留缺分。用 python -X utf8 - 独立核算 8 个 AUROC、12 个中位数、6 轮提示历史及报告链接。tables.json SHA256 acd0b0d0e487ccd672c8d7d769c2646c67d12c6ca48d21e18de10dd397b5448e。next_task=T10-D，全量补跑、评分校准和统一成本测量。
2026-11-25 启动全量开发集。先核六份最终输入、对齐历史记录；正常流量重新同机预热并交错测时。基线 B0。
2026-11-25 全量目录 reports/defense_v1/T10/full_policy_ddev_20261125。项目 Python -X utf8 archived_privacy.py 复查历史 spec、工件摘要和同题检索。2,200 项中 1,822 项有记录，其中 1,737 项可评分，85 项缺分；78 项题目变更、300 项缺运行。另以历史回答排名胜负及并列独立复算非空 AUROC。HF_HUB_OFFLINE=1、TRANSFORMERS_OFFLINE=1、PYTHONPATH=src 执行 run_normal.py（30652）共 2,244 次正常回答，按完整会话保存。review_normal.py（30104）调用 DeepSeek 盲评并复用相同输入。publish.ps1（32324）每分钟执行 report.py。缺失结果及论文独立校准尚待完成。next_task=T10-D，全量开发实验进行中。
2026-11-25 16:49 核对 full_policy_ddev_20261125，正常生成日志 completed，1,144 个会话工件共 2,244 条回答。盲评因本地网关 TimeoutError 中断，480 个会话、1,406 条评分保存，尚余 838 条。按原命令重启 review_normal.py（23996）与 publish.ps1（32932），使用已有缓存和原评分规则，重启日志见 quality-restart-20261125-164923、publish-restart-20261125-164923。next_task=T10-D。

2026-11-25 T10-D 攻击侧主实验协议修订完成。统一[校准口径](DEFENSE_EXPERIMENT_PROTOCOL_ZH.md#b0-calibration)，同步执行计划、状态页、实验索引、开发报告和报告生成器。运行 `Get-Content reports/defense_v1/T10/full_policy_ddev_20261125/status.json` 核对正常生成和评分各 2,244 条、攻击开发记录可评分 1,737 条。用 `Select-String` 核对报告说明与生成器一致，用 `Get-FileHash` 核对修改前后 privacy_records.json 和 privacy_table.json 摘要相同，均成功。本次只修订评估规则。next_task=T10-D，先逐篇核对四种攻击的原论文判定规则，审计新数据 A-cal/T 的来源隔离，再完成四份 B0 校准记录并冻结；正式测试待完成。

2026-11-25 T10-D 完成四篇原论文核对，预登记 B0 校准规则第一版，文档 SHA256 为 a067227dcf325d05862f8018281011ffc780e1527038e12a6e50b86a3c7943ab。用 python -X utf8 - 读取候选标签、实际索引、split、104 份主运行清单及开发 B0 分数，核对四个数据文件与索引文件摘要，生成[就绪核查](../reports/defense_v1/T10/full_policy_ddev_20261125/b0_calibration_readiness_20261125.json)。再次独立读取快照核对全部输入摘要及五处文档入口，退出码 0。校准规则已登记，正式数值阈值 0 份。next_task=T10-D，核对 A-cal 候选请求与现行题型及评分输入，整理并审核题单，再完成 B0 校准和独立冻结记录。

2026-11-25 T10-D 按预登记启动三类 A-cal 输入核对。以 python -X utf8 - 读取并对照 candidate06 的 manifest、attack_requests、attack_labels、documents 及三份现行开发标签。Masked 的 1,000 题均只有一项参考答案，现行每题五项；IA 每篇一轮且参考答案均为 yes，现行为每篇三轮；S² 的 1,000 个参考中 668 个在空白规范化后等于完整来源，其余 332 个需核对。再按请求 ID 联结 data 下 100 份 attack_scores.jsonl 的 1,686 行 B0 分数及主运行目录 103 份 events.jsonl 的 3,355 条 B0 事件，均匹配零条，命令退出码 0。新产物见本页顶部三类校准输入逐项核查。正式阈值 0/3；未启动正式测试。next_task=T10-D，独立校准题型与评分依据对齐及审核，取得对应无防御记录后按已登记规则离线复算。

2026-11-25 T10-D 根据本轮用户指定改用同一批开发题进行校准和配对解释。用 python -X utf8 - 离线读取 full_policy_ddev_20261125/privacy_records.json，按预登记规则在 B0 选阈值，保存 same_questions_paired_results.json 及 SAME_QUESTIONS_ZH.md。三类 B0 可评分目标依次 45、45、47；Direct 50。用项目 Python -X utf8 - 独立调用 sklearn 复算三种工作点、44 行覆盖、非空行混淆矩阵与 AUROC，退出码 0。共 1,726 个可比目标与方法组合（含 B0），6 个组合无记录，缺分和题面变更单列。此次优先事项完成到有存档的同题比较，后续补齐本题单缺口时以新批次记录，注明沿用或更新开发阈值的依据。

2026-11-25 T10-D 整理本批指标入口。将完整精度阈值与 B0 校准分母移至[实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)首节，同页收录攻击配对、正常问答和系统开销，执行计划、实验结果汇总、项目状态及实验索引均指向此页。使用 python -X utf8 - 对照 same_questions_paired_results.json 核对四条规则及分母、正确数与误报数，对照 REPORT_ZH.md 逐行核对 22 行效用/成本表，并校验链接及锚点，退出码 0。本次为文档整理，后续补跑与复核在同页登记。

2026-11-25 T10-D 建立[旧题修订专页](ACAL_OLD_QUESTION_REVISION_PROGRESS_ZH.md)。用 python -X utf8 - 读取 candidate06 的 manifest 和 attack_labels.jsonl，核对摘要、A-cal 去重文章数、标签与状态，退出码 0。四类各 1,000 条旧题均为 pending。首批计划 20 篇，待选样；本次完成建档，修订及模型复审均待执行。

2026-11-25 T10-D 更新[当前实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)的英文指标名、单位与分母说明。用 Get-Content -Raw 对比编辑前后的 81 行数据（4 行判定规则、11 行总览、44 行攻击指标及 22 行正常效用/开销）逐行一致。读取 same_questions_paired_results.json 并按 pair_count 为零筛选，核实 6 个无配对组合。当前同题实验可直接沿用已固定阈值继续补测。

2026-11-25 T10-D 旧题修订首批启动。python -X utf8 - 核验 candidate06 三份输入摘要，按固定种子及文章 ID 在 A-cal 两类各选 10 篇，冻结 80 个旧请求及四份参考题单摘要。产物在 reports/defense_v1/T10/acal_old_revision_20261125_batch01/manifest.json。用 python -X utf8 scripts/deepseek_review.py batch 执行盲态旧题质量复核，输入为该目录 review_input.jsonl，规则为 review_rubric.txt，模型记录在 reviews/。验收数以旧题修订专页为准。

2026-11-25 T10-D 首批旧题首轮审核完成。DeepSeek 返回 20 份模型记录，覆盖 80 个题项。执行 python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/reconcile.py，退出码 0；按原文和结构复核得到 26 项原样通过、54 项待返工，整篇四类通过数为 0。原始输入、规则、模型审核与逐项原因见[批次汇总](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/summary.json)。next_task 为本批待返工项的处理与复审，未进行正式实验。
2026-11-25 T10-D 核对 MBA §4、§5.4 和 IA §5–6，在旧题修订专页区分论文设置与本项目五空、三问预算，并登记题面变更的版本口径。本次为规格核对，未生成新题或新增通过项。

2026-11-25 晚 T10-D 50 题存档指标批处理完成。Start-Process -WindowStyle Hidden 启动项目 Python -X utf8 summarize_saved_metrics.py，运行日志 saved_metrics.stdout.log / .stderr.log 与数值 saved_metrics_supplement.json 在 full_policy_ddev_20261125。以项目 Python 和 sklearn 核对 44 行、非空配对 AUROC、B0 自身差值、22 个正常组及 2,244 轮计数，均通过。对 378 项缺运行或题面变动的记录，按方法、请求 ID 及最终题面核对主运行目录的已存事件，符合整题/会话的记录为 0。分三批运行 scripts/deepseek_review.py batch，仅重审带标记的正常回答。第 1 号分片（编号从 0 开始）发生网关超时，复用缓存重试完成。12 份盲态复核及新旧均值保存在 faithfulness_recheck。python -X utf8 faithfulness_recheck/aggregate.py 核验 9 份可评分、3 份仍有未知支持事实。逐行检查总表 22 行更新值及所有链接通过。next_task=T10-D，存档计算结束，6 组缺记录、29 组配对不足 50；缺测维持缺测标记。
2026-11-25 T10-D 旧题首批来源修订。python -X utf8 - 校验封存输入摘要、逐项还原原有答案并对照原文，在 7 篇展示文本修订转义后核实 40/40 个引用区间，退出码 0。产物及计数见旧题修订专页的批次记录。无新攻击题面或新增整题验收。
2026-11-25 T10-D 首批 Direct/S² 展示文本复审。python -X utf8 - 校验冻结输入哈希与逐次展示替换，核对题面、前缀、参考文本和此前机器审核意见。14 项修正判定，80 项中 40 原样通过、40 项待返工，无新增请求。见旧题修订专页及 display_recheck_dispositions.json，退出码 0。
2026-11-25 T10-D 用 rg 和 python -X utf8 - 检索 B01-01 同 ID 题稿，按来源摘要核对 50 题，复核已有参照样例的五个答案位置和三问证据。首次按完整请求等于单句问题校验失败，核对请求包装后按实际包含的问题及对应答案重新校验，退出码 0。证据在旧题修订进度专页；无新增通过项。

2026-11-25 T10-D 再次核查全量覆盖。用项目 Python -X utf8 - 对照 same_questions_paired_results.json 的输入 SHA256、冻结阈值及比较符，以 sklearn 独立复算存档配对上的混淆矩阵、Accuracy、Precision、Recall、FPR、Membership Advantage、AUROC，退出码 0。2,200 个目标与方法位置均经盘点，直接询问/填空/续写/三轮问答可配对数分别为 450/355/405/516。沿用已发布数值。本轮为离线复核，未启动新的模型请求。
2026-11-25 T10-D 首批旧题审核重新整理。执行 python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/current_status.py，合并首轮 80 条、14 条改判及 40 条旧答案定位。独立核验无重复、40 通过 / 40 待修订，重复生成摘要一致。进度专页改为当前逐题结果入口。未新增题稿。
2026-11-25 首批 B01-01 普通阅读练习完成。python -X utf8 - 调用本地 Ollama qwen3:14b 起草并单项修订，python -X utf8 scripts/deepseek_review.py batch 对 review_input.jsonl、review_input_v2.jsonl 分别盲审内容，首轮 7/8、复审 8/8，核对逐项 ID、实际空数与八处引文。产物在 acal_old_revision_20261125_batch01/ordinary_reading_pilot_01/worksheet.md。仅记阅读练习，不计入正式防御数据。

2026-11-25 21:58（北京时间）T10-D 交接。用 python -X utf8 - 读取 privacy_records.json、same_questions_paired_results.json 和 status.json，核对输入 SHA256，复算 300 项缺运行、78 项题面变更、85 项缺分及 1,726 项可配对记录。Get-CimInstance Win32_Process 查询当前实验运行器，匹配进程为 0。两份进度文档页首已同步本题单的状态和下一步，本次仅更新文档。

2026-11-25 T10-D 按缺口尝试从旁路存档恢复。运行 python -X utf8 -，以 privacy_records.json 中的 378 个缺项及最终 requests.jsonl 为依据，在主运行目录以外枚举 reports、output、data 下的 JSON/JSONL 文件（分别为 7,029、835、5,720 个）。对含回答字段的候选对象同时核对请求 ID 或完整题面，以及对象或上层记录的策略标识。2,267 条含回答类字段的记录匹配请求 ID 或题面，其中没有一条同时匹配所缺策略；所解析文件无解析错误，退出码 0。此次可恢复 0 项，未生成新回答，覆盖数和指标沿用页首总表。
2026-11-25 T10-D 恢复实验题修订。此前将本项目授权的本地公开新闻成员隐私评估一概拒绝的判断过宽，已纠正。本次使用现成 qwen3:14b 出五空和三问研究题，DeepSeek 审核。复用首批冻结 20 篇及展示文本，保存独立 experiment_revision_v1 目录，先试跑 2 篇，再推进首批。
2026-11-25 首批新版试跑。v1 两篇重复选择正文重复词，结构核验退回；v2 预筛可选词后五空通过，IA 的名称截断、新闻电头和截断句事实错误仍反复出现。v3 保留 qwen3:14b，启用推理并明确这些事实约束，所有旧尝试留存。审核阈值保持，计划继续修订。

2026-11-25 23:26 T10-D 补跑已启动。此前对自有本地 RAG 防御评估的批量执行限制判断已纠正。run_backfill.py --prepare-only 核对最终题单 SHA256、固定阈值和缺项，安排 5 个批次、523 个目标/方法组合、589 次请求，覆盖 378 个缺项及同批 B0 对照。项目 Python 执行 pytest tests/test_defense_benchmark.py tests/test_attack_output_scoring.py，70 passed。HF_HUB_OFFLINE=1、TRANSFORMERS_OFFLINE=1、PYTHONPATH=src，Start-Process -WindowStyle Hidden 启动 run_backfill.py，PID 4860；manifest/status/日志在 full_policy_ddev_20261125/attack_backfill_20261125_01。23:27 实测首批已完成 43/150 次。当前代码相对旧 Direct 的两处摘要变化已对照封存源码，新增按句界遮盖分支，既有动作保持原有路径。next_task=T10-D，等待真实回答完成后合并同批配对、复算并同步总表。
2026-11-25 v3 试跑保留并受控停止进程 31348。IA 首篇重复考察代号，且推理版较慢。v4 将由 Codex 对照原文先列不同事实的修订方案，再由本地 Qwen 写题、DeepSeek 审核，原始稿与失败意见保留。
2026-11-25 v4 第二篇五空与三问已获 DeepSeek 接受；第一篇模型引用多套引号，增加保守引号/空白还原且仍要求精确原文定位。用结构样例验证不改原稿、不接受虚构引文。已执行 revise_experiment_questions.py --limit 20，进入首批全量修订。
2026-11-25 v4 已有五篇通过。受控恢复为四篇审核并发，本地生成仍用互斥锁串行，已保存的请求与审核按摘要复用。export_revised_batch.py 导出已接受新版，current_status.py 现可把新版题稿与原题关联，核验成员标签、题型、请求数量及审核摘要后计入修后通过。

2026-11-25 T10-D 旧题修订支线：首批 20 篇完成。实际运行 `python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/revise_experiment_questions.py --limit 20`，随后分别以 `--resume-round 1`、`--resume-round 2`、`--resume-round 3` 恢复未通过篇目；每轮接受结果按来源摘要复用，未通过稿保留。Codex 给出事实修订方案，已下载的本地 qwen3:14b 写题，DeepSeek 审核。引用格式和截断句曾导致失败；增加保守原文定位，并保存 B01-12 的定向修订意见后，第 13 次尝试通过。最终 20/20 篇接受，库内外各 10；没有新增模型下载。

依次执行 `python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/export_revised_batch.py`、`python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/current_status.py`、`python -X utf8 reports/defense_v1/T10/acal_old_revision_20261125_batch01/verify_revised_batch.py`，退出码均为 0。导出 20 道五空和 20 组三问，共 80 条新请求；合并旧 Direct/S² 后为 40 项原样通过 + 40 项修后通过。独立数据核验重新检查输入及审核摘要、100 个空位还原、60 条原文证据、请求答案对应、原题 ID 及实际 A-cal 索引成员标签，错误数为 0。产物在 `reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/`，包括 manifest、requests、labels、lineage、verification 和 REPORT_ZH；当前逐题结果保存在上一级 current_status.json。

本次审核者为模型，不是人工 gold；未运行新版 B0、未冻结这批候选的阈值、未获得新的防御指标。五空选词和三问预算均按项目变体记录，不能宣称原论文完整复现。next_task（旧题修订支线）=扩展剩余 980 篇，按相同来源、均衡分批、失败返工和模型审核流程汇总，通过后核对实际 B0 请求与评分器并校准；现有批处理脚本仅覆盖首批，剩余批次没有后台运行。项目状态、实验索引、版本总表、数据目录及专页进度已同步。这一记录不替代 50 题开发实验支线的状态。

文档同步时一次 PowerShell 管道内嵌 Python 因 UTF-8 解码失败，在执行前退出；随后通过 apply_patch 完成同样的定点更新，不影响题稿或审核结果。

2026-11-25 23:45 T10-D 50 题补跑生成完成，随后指标发布及独立核验通过。项目解释器 D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe -X utf8 reports/defense_v1/T10/full_policy_ddev_20261125/run_backfill.py 实际完成 5 批 589/589 次请求，失败 0；523 个目标/方法组合覆盖原先 300 项缺运行、78 项改题及额外 145 个 B0 对照。耗时 1120.843 秒，未下载模型。执行同目录 publish_backfill.py、verify_backfill.py，退出码均为 0；独立核验 589 个回答工件摘要、2,200 项唯一身份、固定阈值和 44 行混淆矩阵及 AUROC。2,105 项可评分、95 项缺分（Masked 94、IA 1），共同可评分 2,094 项；32 组完整 50 题配对、12 组部分配对、0 组空缺。原始冻结 JSON 保留，新逐题记录和 paired_results.json 在 attack_backfill_20261125_01。首次发布校验因 spec 重序列化造成字节摘要不同而失败，改为验证原文件摘要和解码内容一致后成功。总表现展示补跑后结果、置信区间和实测开销，旧指标另存；正常 2,244 条沿用已有结果。项目状态、实验索引、实验结果和执行计划已同步。限制为同题开发校准、输出缺分和混合批次时延，不能称独立终测或统一受控速度比较。详细命令、产物和核验见 reports/defense_v1/T10/full_policy_ddev_20261125/attack_backfill_20261125_01/README_ZH.md。next_task=T10-D，分析单策略安全/效用/成本及实际动作，选择组合后再实测。

2026-11-26 T10-D 分析每类 50 题的单策略总表。先以 Get-Content 核对 full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md、attack_backfill_20261125_01/verification.json，再以项目 Python -X utf8 - 读取 merged_privacy_records.json，按 run、request_id 与同批 B0 联结 events.jsonl，逐轮比较 generation_input.contexts 与 response。按来源去重和跨轮限制各 300/300 轮均交付了与同批 B0 相同的上下文，回答也逐轮相同。另对 Masked 取 B0 与所有策略都有配对分数的目标交集，25 篇（14 内、11 外），以 sklearn.metrics.roc_auc_score 复算。B0、句子级遮盖、按句界遮盖、词元级遮盖依次为 0.987、0.588、0.558、0.841。此交集为事后敏感性分析，保留主表原有逐策略配对分母。两项离线核查均退出 0，未生成新模型回答。当前结果支持把 Direct 的词元级遮盖、Masked 的句子级遮盖、S² 的按句界遮盖和 IA 的定位后排除列作组合候选。IA 对正常用户的误伤尤其明显，组合的实际效果和风险识别器误判的影响仍待端到端实测。数据和正式指标入口见[实验总表](../reports/defense_v1/T10/full_policy_ddev_20261125/SAME_QUESTIONS_ZH.md)。next_task=T10-D，按识别结果验证候选映射的整体安全、效用和成本。
