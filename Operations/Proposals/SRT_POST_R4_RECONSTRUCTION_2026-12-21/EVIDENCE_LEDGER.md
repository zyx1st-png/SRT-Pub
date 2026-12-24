---
id: SRT-POST-R4-EVIDENCE-LEDGER-20261221
type: research_memo
status: draft
date: 2026-12-21
updated: 2026-12-25
layer: operations
epistemic_layer: os
claim_mode: candidate
canonical: false
ai_do_not_use_for_definition: true
research_mode: U
baseline_commit: d8c678d95d21ca2e988abff4585ce246dfc1b431
tags: [PostR4, Reconstruction, Research]
---

# 版本、证据与复核

2026-12-21 09:22 UTC，origin 为 [zyx1st-png/SRT-Pub](https://github.com/zyx1st-png/SRT-Pub)。启动时 [#1243](https://github.com/zyx1st-png/SRT-Pub/pull/1243) 开放，已按作者指令通读该提交的[章程](https://github.com/zyx1st-png/SRT-Pub/blob/acae4b45779c8e5cc12cb8572e1af7277103dca7/Operations/Proposals/SRT_POST_R4_RECONSTRUCTION_2026-12-21/PROJECT_CHARTER.md)及[协议](https://github.com/zyx1st-png/SRT-Pub/blob/acae4b45779c8e5cc12cb8572e1af7277103dca7/Operations/Proposals/SRT_POST_R4_RECONSTRUCTION_2026-12-21/EXECUTION_PROTOCOL.md)。研究基线为 main 合并 #1229 的 d8c678d95d21ca2e988abff4585ce246dfc1b431。原工作树 d331c753e 有未提交和未跟踪文件，原位保留。另建完整工作树 srt-post-r4-1221/SRT-Pub。Darwin 24.6.0 arm64，Git 2.55.0，gh 2.107.0，uv 0.6.12。

隔离前负责人已读章程、协议、作者源目录与部分问答，知道指定争点，属知情审计。分发材料为基线 01_Source_Intuition 中 PRIMORDIAL_DIALOGUE 1–5 各首节问答和 ChatGPT 10 各 AI 原问及作者原话，共 99 组。保留原档问句摘要标记，不提供分析、标题判断、新稿与章程。三份相同文本 SHA-256 为 `9a35d2c3ff013e64a2ad00a4eb5feb517ccda3ac6970274ffbfce18f1f7d05b4`。两路 Codex 全新上下文，一路只读材料，一路另读 R4 基础正文。Antigravity 新建 No Project 会话，界面 Gemini Neon High，限定同一材料。三方先独立解释合奏和自选难例，再交叉。

### 第一批固定范围

[原始版本表](sources.tsv)以 GitHub pulls 接口按创建时间倒序核查，逐一取 `refs/pull/N/head`。该表跨 85 个 PR，67 个已合并的 landing 都可达基线，其中仅 34 个原 head 可达，故不以 head 祖先关系冒充合并状态。#1186 关闭未合，按 #1187–1189 已落地规则工作。#1216–1218 的分叉点为 3400d1ff7，#1230–1243 的分叉点为 d8c678d95。开放稿不使用 GitHub 临时合并 SHA。正文中 #号 对应表中 head，合入后现行定义按基线。文件与差异可直接恢复，例子为 #1240。

```sh
git fetch origin refs/pull/1240/head
git diff --name-status --no-renames d8c678d95d21ca2e988abff4585ce246dfc1b431 7812e18619829b4cd652396589c6f721d03f6098
```

逐行取 merge_base 与 head 执行上式，核得 781 个变更项、465 个路径，含 31 个删除。750 个其余条目按 `git rev-parse HEAD_SHA:路径` 去重得 748 个 blob。两处重用是 #1187 状态历史对 #1171、#1188 旧入口归档对 #1177。不同版本的相同路径不折叠。#1159–1167 核落地关系及相关正文。#1168、1170、1172 为材料入口，本项不以其类比支持本体命题。#1169、1171、1173 核正式工作包，#1174–1177 按现行正文与勘误回查。#1180、1186–1190、1192 只承担工程和索引溯源，改版 README 不作为重复理论证据。#1243 是本项目授权说明。版本表为启动快照，此后差异另记。

### 隔离初判

先在仓外分别保存原稿。独立提出相同判断不计作新增证据。接触史按任务输入、工具可见状态与回报记录，不推断模型内部来源。

| 入口与原稿 | 冻结 SHA-256 | 首次答题范围 |
|---|---|---|
| Codex，空白上下文，Plain.txt | `624e914a1d6ba9c087ad6094c621db064e6c2c8412e709f62ce88788621d4ca0` | 中性包。从制盖与合奏构造竞争解释 |
| Codex，空白上下文，R4.txt | `9047800bbbc4125b8613ce714be92d9b20e61f5efacae510debf1c4d3f1e166a` | 加读 R4 正文，保留方 |
| Antigravity 的 Gemini Neon High，Neon.txt | `8636bce4d94dd29fcee1b4619879a3fd44ad168406c5f8754ef17b7778ba72a7` | 中性包。个人练习、合奏、AI 委托及伪开放反例。文内自报包大小 54,469 有误，实际 UTF-8 为 52,438 字节、428 行 |

### 首轮复算

在基线完整工作树及独立临时目录中使用 `uv run python`，Python 3.13.2，NumPy 2.3.3。按表中 head 导出对应路径，原脚本与结果分开，未动提交版。以下均为构造复核，不接触封存验证集。

- [#1224 六个脚本](../SRT_POST_R4_REVIEW_2026-12-15/reconstruction/)依次运行 `check.py`、`delegation_check.py`、`domains_check.py`、`obstruction_check.py`、`reconsider_check.py`、`renewal_check.py`，断言通过。包括 64 种编码组合仅 4 种保留走法、干预次序 WS/SW 为 4/2、窗口历史 6561。
- #1230–1232 分别在 `Operations/Proposals/SRT_R4_SYNTHESIS_2026-12-16` 运行 `contact_check.py`、`contact_round2_check.py`、`contact_round3_check.py`。饱和扫过 66 边后区分归零，125 条三事件史通过，729 个可行史的交换与绕行从 (1458,2005) 到 (1863,1458)。
- #1233、1235、1240 从各自提案目录运行 `uv run python scripts/verify_r4_deep_generative.py`、`uv run python scripts/verify_r4_reverse_cross_deepening.py`、`uv run python scripts/verify_r4_dc13_models.py`。三次 `cmp` 新旧 `results/verification_results.json` 均逐字节相同。
- 在 #1233 原目录运行 #1234 的 `probe_order.py`，不留跨步残余 66.09°，只保留负担且有退出 70.64°、72 人次。#1238 `Review.md` L41–61 在 #1235 目录以 `uv run python` 执行，冻结残差 0.0472574，拟合后 4/4，96/100 满秩。
- [断链对照](Concern.md)的论证与判负先固定于 `738892fdf11ca5852087753fed5f4e463e1d3235`。在本目录 `uv run python ring_check.py`，结果见正文。种子重复不充当独立样本，保留输入全由脚本构造。

### 核读与取舍

12:31、12:43 UTC 两次核对 main、#1243 和 85 个 PR 的 head、开合及合并状态，无新增差异。首次固定原稿后，另外三路核读因会话用量中断，恢复原任务后才收齐。各路均为 Codex，未把后续工作列作隔离初判。

- [作者与 AI 读源](Dialogues.md)。读源分工全文核对基线 P1–8、G1–10、平行第四轮、专题 A 后记共 20 档 6568 行，另读 G11–15、G13 交接、G14 分析、G15 分析、前篇及三卷合计 12 档 3980 行。G14 有 23 题，22 条回应含一次委托。G15 三卷按 18、21、19 题核对提示和作者引文。负责人按争议回到文件，补读 #1223–1228 另存的作者答复和 7 月、11 月原裁决。G11、12 完整题面，G13 略去的长文，G15 AI 逐字导出缺失。故不以短答认可模型未见的全文，后写校注以校注引用。G13 H L55 与 G15 Analysis L42 对 HP-B 的表述以[现行 L21、80](../../../Philosophy/SRT_HardProblem_Epistemology.md#L21-L80)校正。
- [机制与反证](Mechanisms.md)。保留方固定原稿后按所引行号摘读 #1195–1222，通读列名的整体初版、第三版、两次交叉摘述、Decision、Neon 第三版、两份作者记录及两份 Exchange，第二版核对初版全部改动。两份 Genesis、Coordination 正文选段。负责人补查 #1220 L39–59，#1223 Standing、StandingCross、Inquiry 及 #1224 Reconsider、Empowerment 文内引段，核 #1229 全文。[#1175 决策稿 L94–126](../SRT_ORIGINAL_MISSION_CALIBRATION_CANDIDATE_PROPOSALS_AND_DECISION_PACKET_2026-11-28.md#L94-L126)已撤回以后续写入反定义发生的提议。由此再查 #1174、1176、1177 合入后的现行正文，无须复活原假说。
- 重建方固定原稿后通读 #1230–1232 正文和脚本、#1233 两份正文、#1234 脚本、#1238 Review，按全节检索 v4。其余 #1234–1240 为所引关键段及相关代码选读。负责人另核已引冻结、反馈、时间窗、作者回应、旧编码与重商。计算记录见上一节。未复跑早期 V1–V3 全部旧构造，未核全部附录、科学类比及档案转引的论文。涉及它们只保留文本溯源、可直接审查的构造和条件推论。物理、生命、主观体验没有因此取得实证支持。
- [十四项审计](Audit.md)给出主轴、L0、One、集体、P0-03 和 HP-B 等基线段落及会使判断改变的对照。核对编号和链接，使用固定提交的 Git 对象或基线工作树查路径与行数，并逐档检索 114 处带引号的片段（去格式与空白，含卷三 L116 的模型用语）。这只能检查字面存在，归属和上下文另行核查。

### 互读前的固定材料

第一阶段 [#1244](https://github.com/zyx1st-png/SRT-Pub/pull/1244) 头为 e42f5a9c4434f590f1a6c136e74a74887b02ae9b。差异仅限本目录，预检零失败，远端 governance-preflight 通过。第二阶段以此为比较基线。三方隔离形成的原稿在 [Plain](First/Plain.txt)、[R4](First/R4.txt)、[Neon](First/Neon.txt)。保留当时的推测、数字和归因错误，便于与改判对读。Plain、Neon 各一处本机绝对路径缩为 dialogue.txt，副本 SHA-256 依次为 `47ae4157e98a9bd75cfceb4d3dfb5da2a8e3c2f720b7b936505353c2573b085a`、`fa77e5c43c458b2650de611ab132197e4922b17e21ddd5cd53fdedd06e0b904f`。R4 原样。可用 `uv run python First/recover.py` 从固定 Git 对象重建问答包，已用 cmp 验证与原输入相同。

互读用同一组副本。两路 Codex 分别已接触旧稿或近期稿，Antigravity 由原 Gemini Neon High 会话继续。每方可读其余两稿、#1226 作者补答、G11–15、第十五轮末卷、#1197、#1217、#1227、#1238 及 #1240 相应整稿。交叉问题相同，一次成功的照料让配合更好，却使旁人再也难判断受助者能否接手。分别要求反驳并自改，未分发本轮负责人综合结论。

### 双向评议

12:46 UTC，原 Antigravity 的 Gemini Neon High 会话收到互读材料。23:39 UTC 恢复后核对 #1159–1243、main 无变化，新增本工程 #1244。三份初稿摘要值仍同上。Neon 与 Plain 已落盘，R4 评议因会话用量中断，恢复原任务后另核成稿。以下用各路最终留存的文件，不用中途读到的版本。各行引用均从对应文件开头起算。

| 评阅文本 | 最终 SHA-256 | 改判及范围 |
|---|---|---|
| [Plain](Review/Plain.txt) | `2f1c876eb0b9fbb4c466b7466eb624072e37cd1d397364ec703538ccf9cf634b` | L18–24、28–38、42–52。撤回以留痕为起点的本体含义。输入范围在 L54 |
| [R4](Review/R4.txt) | `a34ff7d14cfbb1e97bb9e0d2dad523502ceb070513deef69570d0fc3b6e5d5c2` | L20–26、30–40。收窄共同参与判断，提出内在价值的强补充。输入范围在 L42 |
| [Neon](Review/Neon.txt) | `be8cdef9538409700e47a35c10baea1b6d80c87ba0de42e60e06a18ed960868a` | L5–11 自报阅读范围及字节数更正，L16–55 撤回 A3 必要性、A4 充要式等。可核实实际字节数，误差成因是模型自述 |

互读材料 G11–15 为上表对应的作者源，IA15 为 #1242 的 AI-Q40-Q58.md，short15 是原答与提示摘录。V1 为 #1197，V2 为 #1217 正稿，Whole3、Whole4、Model13 依次为 #1227、1238、1240 整体候选或主报告。作者补答为 #1226 Author-Open-Comparison。负责人另查 #1226、G10 Q23、G14 Q6–8、15、17、G15 Q30–35、43–51 等原文，按[竞争论证](Competition.md)所引段落核对主张。初稿或互评中的模型标签、事实例子和二手引语，未因原件保留而获得额外确认。

[竞争案第五节](Competition.md#L121-L135)按原文查对八份文献中的邻近解释。读 De Jaegher 与 Di Paolo 关于共同意义生成的段落、Sen 208–209 页、Neacsu 等结构学习与模拟范围、Kiefer 摘要与约束讨论，Denrell 与 March、Lakkaraju 等、Perdomo 等、Armstrong 与 Mindermann 的摘要或导言。其中三种选择效应分属探索偏差、标签可见性、结果本身改变。引用只据原文覆盖的部分，未复跑这些外部研究。

### 第三阶段　判别

23:52 UTC 再查 origin 与 GitHub pulls，main、#1243 和原表诸项未变，新增为本工程 #1244、#1245。三个问题先固定于 69843e888bff00fa0cb2fb4a6bd77e1eb2989478，第三题的传话限制追加于 9194495ec58a83335eb6d44440bb05a65c1827b6。沿用上列环境，在本目录以 Python 3.13.2 标准库分别运行下列命令。原 #1240 的复跑见第一阶段。这里另查 P6 报告 275–285 行和原脚本 257–294 行。计算与[推导原文](Findings.md)相配。

| 命令 | 检查与结果 |
|---|---|
| `uv run python timing.py` | [625 个更新表](timing.py)，390625 对问序，早教 81 种观察分布，晚教 625 种，另检 725 组校准约束。仅在注明条件下提高即时成绩必损旧答还原率 |
| `uv run python authority.py` | [逐步应答](authority.py)和固定类型的 5100 组规划。按节目收益购买的权利可以从未行使，代理可以等效。并列混合情形另由正文推导 |
| `uv run python deadline.py` | [有理数复算](deadline.py)，原固定配对第 11 拍越过初始退让，最低份额 0、1/4、1/2 时个人无调剂保证为 16、14、11 拍。公开的自主停建加串行传话为 14、13、11 拍 |

两轮新上下文 Codex 只读反驳，同模型。第一轮仅给初版 Tests.md，不给负责人结果。补出未知更新表、混合策略、分配下界等。保持、反转、重抽的反例对早教成立，若更新表共用，晚教配对会分清三者，已纠正并扩至有界差异。第二轮给追加后的问题及当时三支脚本，已含边建边传，尚无自主停建计算。独立复跑并发现停建者可用时机传信息，给出提前一拍的策略与下界。负责人独立复算，补入公开停建、只靠时刻的情形与证明。两轮意见为会话反馈，关键推论、反例与采否留在正文和脚本中。

### 整体稿与裁决入口

2026-12-22 00:17 UTC，基线和 #1243 再核无变化。三轮独立复核均用新上下文 Codex。第一路只读[整体稿](Whole.md)引子及前九节初版，指出循环中上一拍的声音可以预告下一拍、预录不妨碍接收者作答、可失之物尚不构成对他人的义务。修改为最后一拍才获消息，并加入信赖、撤回和三种同声结尾。第二路仅读 G11–15、IA15 与 #1226 的 Author-Open-Comparison 七份全文，提出同一处的旧比对、受骗、共同体终结与传承中断四种追问。负责人另留整体感受和共同方向两项。第十四轮 Q23 和第十五轮末问仍为未答。[六问](Questions.md)各节首段的 22 段引号内容逐一与所链原文行段比对。AI 题面、重构长答和作者短答按各段标识分开读。

第三路仅读已入库的 R5-01A 阶段一 C2 代码 47–49、597–733 行、T3c/d 校准快照与留档 130–161 行。独立推出固定点判据、只需改一次初值的证明及第 6001 步的反例。负责人先从终点向前不变区间出发，再由这处反例推出早晚两端的有限步界。以 d0d5341bc 记下从当前到后续的条件问题，首轮代数思路及反例在此提交前已有，随后补齐数值界。原复核人重查不等式，发现旧共同量与新权重需分别估计。已改两处上界并复核方向。

本目录 `uv run python interface_bound.py` 只读已公开的 results_calibrated.json 两组快照，用精确分数核对[推导](Findings.md#L209-L261)。第 6321 步有限输入的信号下界 0.01211216，第 6341 步上确界的上界 0.01195265，T3d 末步之后另有界 0.0066912。均为固定实数方程、注明状态和操作的条件结论。未运行 R5 正式脚本，未动封存验证。共同量、实验中的阈值都不代表完整能力或伦理价值。

另核 [STATUS](../../../STATUS.md#L16-L30) 的三问、[留档的硬反例](../SRT_R5_01A_STAGE1_MECHANISM_RESEARCH_ARCHIVE_2026-11-28.md#L186-L202)、[规范区分](../../../Core_Law/SRT_Theory_Main_Text_CN.md#L487-L497)与能动性约束。第十五轮第 38 问已肯定原初选择经由具体存在能获得能力，据此把第四问收窄至传承消失之后。[第十五轮题面与答复](Dialogues.md#L193-L214)仍按第十轮以来各次问句自身的范围使用。

2026-12-22 08:59 UTC，恢复后核对 main、#1243 及原表 85 个 PR，无版本变化。增量为本项目 #1244、#1245 和开放的 [#1246](https://github.com/zyx1st-png/SRT-Pub/pull/1246)，后者 head 为 874e284a51a391bf745396e8d4bd4b4a7e894a6e，分叉于 d8c678d95。核对 8 项路径，通读[研究补丁](https://github.com/zyx1st-png/SRT-Pub/blob/874e284a51a391bf745396e8d4bd4b4a7e894a6e/Neuroscience/patches/SRT_Neuroscience_PST_Foreground_Continuity_v0_1.md#L20-L77)，摘读[材料卡的证据限度](https://github.com/zyx1st-png/SRT-Pub/blob/874e284a51a391bf745396e8d4bd4b4a7e894a6e/Materials/2026/SRC_2026_12_22_Neuroscience_Tsao_Persistent_Symbols.md#L45-L55)。采用区分等待和改意的反向约束，见判别末段。该稿没有新作者裁决，未执行所提实验。本次不使用预印本定量结果，其余索引、登记与待回写条件不作理论证据。

[第三阶段草稿 #1247](https://github.com/zyx1st-png/SRT-Pub/pull/1247) 的研究正文 381c7a8719ed9beaa84c734689c32fb372f09a93 对 [#1245](https://github.com/zyx1st-png/SRT-Pub/pull/1245) 的 cfff73cc22ce2fb86327a26bff918f98da8f4245，10 个文件。相对 main 累计 24 个文件。两种范围的 git diff --check、变更文头检查、告警基线单调性、分卷元数据核对及严格治理预检均通过。重新生成中性输入，核对六份原稿与互评副本的摘要值，重跑本目录五个判别脚本。未补齐早期对话缺失的逐字资料。远端结果以各 PR 当前提交的检查为准。

### 2026-12-22　作者对话首轮

本次 Codex 会话从作者要求逐题讨论、减少引导起，到要求先开 PR 为止。对照 [#1247](https://github.com/zyx1st-png/SRT-Pub/pull/1247) 头 3c6af2c57dab9d692cc63a33e20a0a841c5c76bc 的[六问](Questions.md)。[01–09](AuthorDialogue.md#L25-L145)回应第一题，[10–13](AuthorDialogue.md#L147-L197)涉及整体感受与第三题，[14–19](AuthorDialogue.md#L199-L283)推进第二题。第 20 问没有理论答复。19 条作者理论答复按会话转录，AI 发言保留设例摘要、问句摘录及最后一组原文。作者说明多次采用建议回复，无法逐条确定措辞来源。进度和产品用法问答从略。未将模型例子当成实证，未新增实验或替作者裁决。

### 2026-12-24　作者对话第二轮

接续 [#1248](https://github.com/zyx1st-png/SRT-Pub/pull/1248) 提交 ab01f2f8d46db54b6434d39e9d196197cd2896da 的[末问](AuthorDialogue.md#L285-L313)。来源为作者在本会话从“追续SRT仓库PR 1248。”到“请先写入仓库，尽量保留更多的对话内容，包含你的分析。”之间的研究对话。日期为整理日，不给单条发言推定时间。

[20–38](AuthorDialogue_20-38.md) 收录 21 条作者发言，含第 30 问的“没太懂”与换例、第 38 问撤例与重提。[39–57](AuthorDialogue_39-57.md) 收录 19 条。[58–75](AuthorDialogue_58-75.md) 收录 17 条及未答第 75 问。共 55 个已回应编号、57 条作者发言，含澄清与纠偏。引文块按会话可见文字转录，仅处理排版及行尾空白，保留重字、短答及前后限定，不推断逐字措辞来源。AI 发言按轮整理，问句以摘录为主，设例、分析、质疑与自我修正有压缩。第 75 问保留完整题面。后加的串读与未决分支在 [STATE](STATE.md) 单列。对话中的类比、假设数字及 AI 推演不构成实验结果。未修改首轮原稿、原六问、整体候选或正式理论。

### 2026-12-24　作者对话第三轮与综合认可

接续 [#1248](https://github.com/zyx1st-png/SRT-Pub/pull/1248) 提交 [9353c42eeac2da539292d92b804a4d03c15e7ffc](https://github.com/zyx1st-png/SRT-Pub/commit/9353c42eeac2da539292d92b804a4d03c15e7ffc)。来源为本次会话，从[作者要求续谈第75问](AuthorDialogue_75-86.md)到[认可整份综合分析并要求入库](AuthorDialogue_75-99_Synthesis.md#confirmation)。日期为整理日。

[75–86](AuthorDialogue_75-86.md) 有 12 条作者答复。[87–99](AuthorDialogue_87-99.md) 有 12 个已答编号，另有第96问核词后的“跳出”。合计 24 个已回应编号、25 条作者理论发言（含更正）。开场要求、转请综合、整体认可以及入库请求单列，不计入理论答复。第99问完整留题，无单独作者答复。作者引文依会话可见文字转录，保留短答、重字和歧义，调整段落、Markdown 和行尾空白。AI 的设例、分析与问题按轮编录，有压缩。

[综合读注](AuthorDialogue_75-99_Synthesis.md)按原论证重整两条生成路径、十六项张力处理、八项问题及处理倾向，保留末段候选原文。作者对综合分析与处理建议作了整体认可。未将其展开为逐项新答、全部备选同时成立或正式理论修订。本轮对照了[摩擦协调记录](../../../01_Source_Intuition/SRT_CHOICEMAP_PROXY_OBJECT_RESIDUAL_FRICTION_CONTINUATION_2026-07-28.md#L37-L66)、[原初对话第四轮](../../../01_Source_Intuition/SRT_AUTHOR_TRACE_DC_PRIMORDIAL_DIALOGUE_ROUND4_2026-11-30.md#L76-L90)与[第五轮](../../../01_Source_Intuition/SRT_AUTHOR_TRACE_DC_PRIMORDIAL_DIALOGUE_ROUND5_2026-12-02.md#L44-L58)、[新地形](../../../01_Source_Intuition/SRT_AUTHOR_TRACE_DC_CHATGPT_ROUND9_2026-12-12.md#L95-L125)、[原初选择最低语义](../../../Core/SRT_Core_21_Minimal_Axioms.md#L59-L85)和[摩擦定义](../../../_SRT_PSI_F_CANONICAL.md#L23-L46)。现行定义与对话表述的差异见[问题二](AuthorDialogue_75-99_Synthesis.md#t2)。设例不充当实证，未新增实验。此前两轮对话正文、原六问、整体候选和正式理论未改。

<a id="three-halls"></a>

### 2026-12-25　三座活动厅与第三轮张力复核

本次从 [#1248 的 4521852d3](https://github.com/zyx1st-png/SRT-Pub/commit/4521852d39969248d0acdfbe367dbb509c7abdcc) 独立分支，承接 #1247 的 3c6af2c57。项目起始基线与 #1243 的章程、执行协议见本页开头。已读第三轮综合稿、作者整体认可和作者转来的 Gemini 评语，按知情复核记录。评语提供反例线索。计数及[本次判断](ThreeHalls.md#audit)由研究者负责，未另获作者逐项确认。

在 macOS 临时工作目录按仓库相对路径放置脚本及已公布的 `Experiments/r5_01a_stage1_mechanisms/results_calibrated.json`。四个既有脚本和该数据与上述提交逐一比对一致。使用 Python 3.9.6，缓存放在临时工作目录。从仓库根目录可按下列命令复算。

```sh
set -e
cd Operations/Proposals/SRT_POST_R4_RECONSTRUCTION_2026-12-21
python3 -m py_compile three_halls.py
for file in three_halls.py timing.py authority.py deadline.py interface_bound.py
do
    uv run --offline --no-project --python /usr/bin/python3 python "$file"
done
```

五个脚本均正常退出。以下数值仅用于核对模型及既有方程。

- [三座活动厅](three_halls.py)有 12 条带标签规则，交换标签后为 6 种实际安排。固定记录最多覆盖 2/3。反馈条件组合中 12 组覆盖 3/3、84 组覆盖 2/3。提前多存一位时两档各 48 组。晚变更时旧档案最多覆盖 1/2，及时否决与实时检测均覆盖 2/2。外部禁用条件下，固定二值编码最多覆盖 8/9，事先知道禁用条件可达 9/9。
- [既有判别](ThreeHalls.md#prior)中，早教与晚教分别得到 81、625 种可见分布。规划检查 5100 例。份额下限为零时总分第 11 拍转正，无调剂时保证双方达标最早为第 16 拍。
- 同一 T3d 路径的第 6321 步见证下界大于 0.012112，第 6341 步上界小于 0.011953，限于只调 p 的首次触发。未重跑 R5 实验，未读取封存验证集。

[下一项比较](ThreeHalls.md#next)只给设计。对话正文、第三轮综合、原六问、整体候选、正式定义与项目外状态均未改动。
