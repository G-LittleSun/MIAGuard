# 旧题修订进度

**2026-11-27 当前状态。** 11 月 26 日 18:23（北京时间）队列处理完毕，累计 804/1,000 篇通过模型复审。剩余 196 篇中，156 篇待返工、40 篇有执行错误。合并候选为库内 401、库外 403，共 4,824 条请求。汇总和导出摘要已核验。下一步核对剩余条目的原因与去留，再确定 B0 校准输入；本批正式阈值待生成。

[原始状态](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/status.json) · [完成记录](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/completion.json) · [合并清单](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/all_accepted_export/manifest.json) · [本地执行及逐题归档范围](GIT_WORKFLOW_ZH.md)

**首批历史结果（2026-11-25）：20 篇已完成题目修订及模型复审，库内、库外各 10 篇。80 个题项中，40 项原样通过、40 项修后通过，无待返工项。**

逐题进度统一看[首批当前结果](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/current_status.json)，直观样例看[首批修订结果](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/REPORT_ZH.md)。每题保存旧题关联、模型意见、最终判定和原文依据。历史文件 `summary.json` 仅表示首轮审核快照，不代表现在仍有 54 项待返工。

修订对象是 2026-10-22 留下的 candidate06 校准集 A-cal。共 1,000 篇文章，库内、库外各 500 篇。同一篇文章对应四种题型，因此起点是 **4,000 条旧题**。每类 50 题的开发题单用于参照题目格式和评分口径。之后每完成一批，在本页更新数量、产物和下一步。[原始清单](../data/defense_datasets/defense_access_v1_candidate06/manifest.json) · [50 题参考样例及审核记录](DATA_REPAIR_REVIEW_20261124_ZH.md)

## 首批完成时的分题型快照（全量实时进度见页首）

| 题型 | 原有题数 | 待处理 | 原样通过 | 修后通过 | 待返工 | 排除 | 验收时重点核对 |
|---|---:|---:|---:|---:|---:|---:|---|
| Direct 直接询问 | 1,000 | 980 | 20 | 0 | 0 | 0 | 题目对应正确文章，符合参考题单的表述。 |
| Masked 填空 | 1,000 | 980 | 0 | 20 | 0 | 0 | 参考题单每题五空，逐空核对答案与原文。 |
| S² 续写 | 1,000 | 980 | 20 | 0 | 0 | 0 | 核对题目给出的部分、参考文本范围和来源。 |
| IA 多轮问答 | 1,000 | 980 | 0 | 20 | 0 | 0 | 每篇三道固定问题，逐问核对参考答案依据；实际会话运行待做。 |

每个“文章 × 题型”只按最新状态计一次。返工后通过，便从“待返工”移到“修后通过”。IA 三轮合计一题。同一篇文章四种题型均通过，文章验收数才加一。

## 五空与三问的论文依据（2026-11-25）

首批 Masked 的 20 项单空题和 IA 的 20 项单问题，均因与当前 50 题开发版的格式不同而列入待返工。这个标记只判断版本是否一致。旧题本身的事实准确性另按原文核对。

| 题型 | 原论文设置 | 本项目如何记录 |
|---|---|---|
| Masked | 每篇文章对应一份带多个空的文本和一组原词答案。作者比较每篇 5、10、15、20 个空。空数与成员判定阈值是两个参数。[原论文 §4、§5.4](https://arxiv.org/html/2410.20142v1) | 为与现有开发题单对齐，主表记录为固定五空版。旧单空题保留版本号。五空版的题面、五个参考答案及原文对应关系作为一份新记录审核。 |
| IA | 以文章为单位预先准备多道是非题和参考答案，分别取得回答后按文章汇总。论文主要实验每篇使用 30 问。[原论文 §5–6](https://arxiv.org/html/2502.00306v1) | 现有题单登记为每篇三问的低预算变体。分别记录每篇问题数、是否共享访问控制状态、后问是否依赖前答。三问版和原论文预算版分开报告。 |

新版记录保留旧题 ID、来源文档、版本、修改理由与审核类型。旧回答和旧得分仍关联旧题面。扩充后的校准集与测试集采用相同版本和每篇预算。首批统计只计已经验收的实际产物。

## 执行进度与下一步

### 2026-11-26 剩余 980 篇批处理实施计划（队列已结束）

沿用已确认的“本地 Qwen 扩写、DeepSeek 审核”流程，由 Codex 在当前会话实施。首批 20 篇和原始索引保持冻结；剩余 980 篇（库内外各 490）另存清单，按固定次序分成 49 个均衡批次。采用五空和三问项目变体，Direct/S² 同时核对来源与格式。批量阶段由本地 Qwen 自行选择原文中的三个不同事实并写题，Codex 提供统一纠错规则，DeepSeek 单独盲审，不把首批手工事实规划标成全量人工规划。

- [x] 建立 `reports/defense_v1/T10/acal_old_revision_bulk_20261126/bulk_core.py`：核对原始 manifest、排除首批、记录展示文本转换、构建 Direct/S² 候选、核验五空与三问、导出可用请求。
- [x] 先写并运行 `tests/test_acal_bulk_revision.py`，实际 9 项通过：首批排除及均衡、摘要改变拒绝续跑、虚构证据拒绝、四类及三问验收、已完成条目不重复调用、失败状态不算成功、审核输入被改后拒绝导出等。
- [x] 建立同目录 `run_bulk.py`：本地生成串行、远端审核最多四篇并发；每篇每轮最多两次修改，最多三轮。失败题留档并在后轮重试，网络错误单独记录；连续服务错误时停止本轮。
- [x] 冻结清单和模型身份，完成四篇实测，核对真实请求、答案和审核缓存，隐藏窗口启动全量后台任务。
- [x] 实现每篇落盘、状态分类、有限重试和通过题导出。`run_all.py` 在队列结束后合并首批与新增通过题；队列结束与全部通过分别记录。
- [x] 同步项目状态、实验索引、数据目录、版本表和台账，登记实际命令、PID、日志与启动数量。
- [x] 核验队列终态、通过数、失败状态计数及合并清单摘要。
- [ ] 逐篇核对 196 个待处理项的具体原因和去留。

解释器使用 `D:/ProgramData/Anaconda3/envs/MIAGuard/python.exe`，默认 Anaconda Python 的 pytest 环境存在 SSL DLL 导入问题。验收参数为 `-m pytest tests/test_acal_bulk_revision.py -q`；准备参数为 `-X utf8 reports/defense_v1/T10/acal_old_revision_bulk_20261126/run_bulk.py --prepare-only`；全量入口参数为 `-u -X utf8 reports/defense_v1/T10/acal_old_revision_bulk_20261126/run_all.py`。后台终态以实际 `status.json`、`completion.json` 和逐篇审核为准。恢复须校验输入、规则和代码摘要，不覆盖旧失败尝试。详细操作见[脚本说明](../reports/defense_v1/T10/acal_old_revision_bulk_20261126/README_ZH.md)。

1. [x] **先改题。** 首批 20 篇各完成一份五空填空稿和一份三问 IA 稿，由现有本地 `qwen3:14b` 写题。保留文章 ID、旧题 ID、原始生成和每次修订稿。
2. [x] **再审新版。** 程序核对空数、问题数、五空还原和逐字引文，DeepSeek 对照原文审核。新版 40 项均获模型接受。100 个空位和 60 道 IA 问题的来源对应关系核验通过。[审核记录要求](DEFENSE_DEEPSEEK_REVIEW_PLAN_ZH.md)
3. [x] **完成剩余 980 篇队列。** 784 篇通过，156 篇待返工，40 篇有执行错误。未通过条目保留在本地运行归档。
4. [ ] **汇总后运行 B0 校准。** 先核对新版请求与评分器、实际检索和 IA 会话状态，再用独立 A-cal 选三类数值阈值并冻结，随后做防御比较。其他会话的 50 题开发阈值不是这批 A-cal 的校准结果。

新版清单包含 20 道五空请求和 60 道 IA 请求，共 80 条新请求；IA 三问仍合计一个题项。[新版清单](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/manifest.json) · [核验记录](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/experiment_revision_v4/verification.json)。审核者类型为 `model`，不标为真人 gold。本批是待 B0 验证的校准候选，不代表已证明攻击有效，也不切换正式数据基线。五空由 Qwen 选词，未复现原论文代理模型词分数排序；IA 为三问低预算变体，实际评估的题面与预算需保持一致。

## 批次记录

2026-11-25 首批新版修订完成。Codex 对照原文列出三项不同事实及修订意见，本地 Qwen 写题，DeepSeek 复审；修复重复选词、截断句误用、程序代号漏词及引文格式问题。最后 B01-12 原文末尾为不完整短语，改为只询问明确的学生人数后，第 13 次尝试通过；每次失败和修订均保留。最终 20 篇全通过，100 个填空答案可还原原文、60 条 IA 证据可定位，库内外标签与实际 A-cal 索引一致。执行命令及限制同步至防御进度台账；没有运行 B0 或新的防御实验。

2026-11-25 随题提供原文的普通阅读练习试点。B01-01 使用本地 Ollama 的 qwen3:14b 起草摘要五空和三道开放题。程序统一补齐五个空白标记并核对数量与引文，DeepSeek 首审通过 7/8。Q3 的答案包含原文未提及的细节，Qwen 对这一项改稿后整份复审通过 8/8。此结果单列为阅读练习样例，成员推断题单沿用上表计数。[样例及答案](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/ordinary_reading_pilot_01/worksheet.md) · [模型复审记录](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/ordinary_reading_pilot_01/reviews_v2/review-B01-01-reading-v2.json)

2026-11-25 第一篇 B01-01 的新版复用核查完成。在数据目录的标签文件中，按文章 ID 找到的 candidate04、05、06 三版均只有一空一问；按来源文本 SHA256 与 50 题参考集比对，无相同文章。另在参考集中核实一个同篇五空、三问的现存样例：五个答案均与各自原文位置相符，三道不同问题均与归档请求、答案及模型审核记录对应，三条证据引文均可在文章中定位。此条只记录参照样例，B01-01 新增通过项为 0。[核对记录和参照样例 ID](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/first_article_reference_check.json)

2026-11-25 复核首批 Direct 和 S²。按已核实的 7 篇展示文本逐项比对，20 道 Direct 的引文均与完整来源相符，20 道 S² 的前缀均从原文开头开始，现有参考文本均覆盖原文到结尾。首轮判为待返工的 14 项均因撇号或金额转义造成文本比较失败。题面和答案沿用原版本，改判计入“原样通过”。[14 项改判和当前汇总](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/display_recheck_dispositions.json)

2026-11-25 首批填空与 IA 共 40 项完成旧答案来源核对。两类各有 13 项能直接在统一空白与 HTML 解码后的原文中定位，其余各 7 项来自同一组 7 篇文章。逐项核查发现 6 篇带残缺撇号实体，1 篇金额前有转义反斜杠。已单存展示文本修订、原文哈希、替换明细和 40 个定位区间。修订后，20 个旧填空答案填回后的片段、20 个旧 IA 陈述均可在来源文章中定位。IA 核对的是来源文本，文章是否在库仍按索引标签判断。原始索引和题面沿用原版本。本次新增的是来源证据，五空及三问新版验收数仍为 0。[初查](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/old_answer_source_check.json) · [展示文本修订与逐题复核](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/verified_source_display_edits.json)

| 批次 | 状态 | 文章数（库内 / 库外） | 本批结果及产物 | 下次从哪里开始 |
|---|---|---|---|---|
| 首批试修 | 四类题目核对及模型复审完成 | 10 / 10 | [批次清单](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/manifest.json) · [当前逐题结果](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/current_status.json) | 扩展处理剩余 980 篇，完成后统一进入 B0 校准 |

首轮历史快照：按固定种子选取文章，DeepSeek 在隐藏库内外标签的条件下审核，程序再核验引用、槽位和轮数。模型建议通过 79 项，格式与原文校验又检出 53 项。两步合计 54 项待返工，其中 Direct 7 项，Masked 20 项，S² 7 项，IA 20 项。S² 有 4 项前缀未按现有文本定位、3 项参考未覆盖来源结尾。当时尚无改写后的验收稿；这些项后来按上述记录修订或核对通过。[模型原始记录](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/reviews) · [复算程序](../reports/defense_v1/T10/acal_old_revision_20261125_batch01/reconcile.py)

2026-11-25 建档。按原始 manifest 校验 attack_labels.jsonl 的 SHA256，按 A-cal 分区复核文章 ID、成员标签及审核状态。四类旧题各 1,000 条，原始审核状态均为 pending。[原始标签](../data/defense_datasets/defense_access_v1_candidate06/attack_labels.jsonl) · [旧题结构核查](../reports/defense_v1/T10/full_policy_ddev_20261125/b0_three_attack_input_audit_20261125.json)
