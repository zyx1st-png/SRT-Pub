---
id: SRT-GOVERNANCE-SUBTRACTION-PLAN-20261202
type: proposal
status: draft
canonical: false
layer: operations
epistemic_layer: os
claim_mode: proposal
created: 2026-12-02
updated: 2026-12-02
baseline_commit: 7d10d3a15b8cdf5e90517785f76884ababb8cf63
---

# SRT 治理减法与研究检索轻量化方案（独立评审稿）

> 本文件是供其他模型评审的候选方案，不是生效治理规则、作者理论裁决或第二 CURRENT NEXT。作者本次授权仅为整理方案并开 PR，尚未授权实施。评审、作者确认及独立实施 PR 之后才可改变实际规则。不得因本文件存在而暂停 R5。

## 1. 目的与边界

本地工程减负主体已经完成（据作者报告，主目录普通文件由 188,011 降至 9,867，Gemini 实测尚待完成）。本阶段处理的是研究成本而非磁盘容量：让已完成使命的工程、历史状态和重复规则退出当前工作面，使 SRT 从阶段性重构转向问题驱动的生成研究与出版。避免通过再建治理层解决治理过多的问题。

R5-01A 仍由 STATUS Fast Status 控制；R4 canonical、作者源及裁决、全部有效 HOLD、25 项封存 validation_holdout、冻结论文科学包和投稿边界不变。保留未决理论、负结果、证据强度及作者授权。D-C 与 R5 Q-B 的关系、Stage-1 异质底物与可支付时间窗的研究分叉，另由研究工作线讨论，不是本次实施前置条件。

本方案基于上述 merged main SHA 的远端只读抽查和作者转述的本地盘点。未读取本地四处未提交修改、未跟踪作者材料或保全工作树；这些不是 merged main 事实，实施方须单独保护和核对，不应纳入本 PR。

## 2. 证据与问题定位（固定基线）

| 证据 | 实际问题 | 判断 |
|---|---|---|
| [STATUS Fast Status](../../STATUS.md#fast-status)（21 行起） | R5-01A 为唯一 CURRENT NEXT；STATUS 全文 1,289 行 | 当前入口正确，历史负载偏大 |
| [Operations/README](../README.md) 49–51 行 | 仍称 9 月 Author Re-entry + Ontology Reconstruction 为当前第一优先 | 现行性冲突 |
| [Governance/README](../../Governance/README.md) 42 行起 | 旧 Current Programme Control 与仍有效的协作修正混在一起 | 分离历史 programme 与持续有效规则 |
| [AGENTS](../../AGENTS.md) 68–88 行、[修正案 §4.2](../../Governance/SRT_GOV_AUTHOR_REENTRY_ONTOLOGY_RECONSTRUCTION_AMENDMENT_2026-09-05.md) 308–396 行 | 已有 generative-first、按主张触发比较原则；另有两种两轮停止触发与 ChoiceMap 六轮预算 | 明确适用对象，避免对探索泛化；实质变更须作者批准 |
| [两份反阻塞规则](../../Governance/Anti_Blocking_Gate.md) 与 [现行候选 v2](../../Governance/Governance_Anti_Blocking_Gate.md) | 均标 active，首页指向后者；旧版含 baseline monotonicity、归因与 hotfix 等细节 | 逐条核对后才可退休旧入口 |
| [停驻索引](../../_SRT_PARKED_INDEX.md) 48 行、[OPEN_TENSIONS §18](../../Core/SRT_OPEN_TENSIONS.md) 858 行 | 旧 CΨ 作者门与已完成概念裁决不一致 | 更新指针；五项机制/技术问题仍 OPEN |
| [启动页](../../SRT_AI_START.md)、[检索配置](../../_SRT_AGENT_RETRIEVAL_PROFILE.md)、[AGENTS](../../AGENTS.md) | 全文分别 471、424、128 行；加 Fast Status 首段约 1,065 行（按具体读取范围浮动） | 行数为潜在读取量代理，非实测 token 或行为效果 |
| [Context Bundles](../Context_Bundles/README.md) | 本地盘点指出 SPINE 单包约 13 万 token | 不默认与源文重复加载；保持生成/发布契约 |

基线文件树 3,040 个跟踪条目；Operations 847 个，其中 Audits 439、Proposals 132、Handoffs 44、Status_History 22。数量仅用于定位候选，不推断这些文件无价值。没有全量逐条治理差异审计或 AI 行为实测；这些留给实施前有界核对。

## 3. 目标工作方式

- 唯一现行状态入口：STATUS Fast Status 负责当前问题、事实、未决事项、现行限制及并行路线；Registry 仍拥有 canonical 引用优先级，不能被 STATUS 或摘要替代。
- 开放探索先从作者/当前问题出发，按需恢复相关作者源、SRT 概念和成熟邻居，生成候选再做实质性批判。不是取消外部知识、反例、逻辑或事实核对。
- 同一条治理规则由一个现行 owner 承担；入口只保留适用条件及指针。历史文档保留原始出处、独有论据与决定演化。
- 将 authority、retrieval value、currentness 分开：noncanonical、parked、archived、历史机器分析不等于低价值；明确被作者接受且尚未替代的分析仍按问题进入检索。
- 日常工作面：AGENTS 最小运行约束 → SRT_AI_START 最小方向/语义 guard → retrieval profile 按任务选择 → STATUS Fast Status → 当前任务包及相关 owner/源/证据。先保持现有 bootstrap 顺序，不由本方案私自改变。其他研究、论文、书稿、历史任务各走已有入口。

## 4. 拟调整清单与执行波次

### A. 现行性纠错（低语义风险，可单独评审/实施）

| 文件 | 建议变更 | 必须保持 |
|---|---|---|
| Operations/README.md | 旧 Current Research Programme 改为带日期的历史/专项入口；当前任务只指 STATUS | 目录导航、真实现行协作规则与 HOLD |
| Governance/README.md | 旧 Current Programme Control 标历史背景；将跨阶段有效控制与阶段性流程分开 | 现行编辑授权、claim discipline、比例原则 |
| _SRT_PARKED_INDEX.md | CΨ 指向 OPEN_TENSIONS §18，概念冲突已闭合，五项问题开放；其他陈旧条目按证据修正 | C-A 停驻、T3-01 C/E 开放性及其独立边界 |
| STATUS.md | 先列出历史段落的引用/锚点及依赖，保留 Fast Status；历史 ledger 和 superseded programme 移至现有 Status_History 或已有等价收口稿，必要时保留锚点/跳转 | 当前授权与 HOLD、事实、独有记录、现行脚本依赖；不预设 R5 新分叉 |

不以删行数为目标。若历史记录尚未被完整吸收，保留原文或精确可达副本；不把旧 Current NEXT 搬成新的当前入口。不得在 STATUS 记载未合并 PR 为已落地事实。

### B. 规则实质减法（先评审、作者批准后实施）

| 文件/规则组 | 候选处理 | 生效前条件 |
|---|---|---|
| Governance/Anti_Blocking_Gate.md 与 Governance/Governance_Anti_Blocking_Gate.md | 后者作为唯一运行 owner；前者保留历史身份与回链 | 核对 CI/脚本/引用、四检查与三范围映射、baseline 扩张授权、failure attribution 与 hotfix 语义；独有有效条款先吸收 |
| Governance_Load_Reduction_2026-07-20.md、旧蓝图及执行计划 | 原始决定与理由保留，已被治理首页吸收的原则不重复首读；阶段专用限制退出日常执行 | 确认后续 owner、未过期独有义务及作者裁决；不以日期替代证据 |
| AGENTS / SRT_AI_START / retrieval profile / GOV-SUB01 / GOV-SYN01 / §4.2 | 重复条款收口；正式比较、same-target、local-no-gain、source-native ownership 由实际主张触发 | 检查具体文件 ID 与所有调用方；实质改变权威或义务单独审批 |
| 审计、留痕、停止与报告格式 | 复用现有 work package/PR；重复格式与非必要流程退出默认；检查按真实风险、主张和仓库必需 CI 触发 | 作者二次裁决、证据来源、反例、独立评审身份、必要检查不丢失 |

**拟议的比较/停止规则，明确不是当前有效规则：**

1. 无正式竞争性主张的开放理论生成，不因已经发生两次比较或六轮对话就强制停止或进入 N-mode；根问题回看作为有用的研究动作，不成为机械审批门。显著偏离问题、连续无增量时仍应调整或收口。
2. 对实际提出唯一性、不可替代性、优越性、新增预测/干预或明确要求正式比较的任务，保留 named comparator、same-target discrimination、局部结论限定与反例义务；此类有界比较继续使用现有两次无增量回根/止损纪律（不是禁止第三次有根据的比较）。
3. AGENTS 中“两次 substitution pass 只剩更窄 residual”和“两次 competent mapping 无 compression/transfer/constraint”是不同触发，不应一并删去。建议将后者限定在同一关系的有界跨域增量论证；一般探索是否允许继续第三个案例及 ChoiceMap 六轮预算如何适用，要求评审提出具体文字与 owner。
4. 不改变 §10.1/§10.2 HOLD、不授权新的领域研究计划、不将比较不充分视为反例，不将局部 no-gain 扩成理论删减。生成性优先不能免除必要性论证、实证要求或公开论文的比较责任。

评审须分清三类：原规则已允许而入口表达不清（可纠错）；已被吸收且无新增语义（可合并）；改变实际停止条件、授权、义务或证据门槛（作者裁决后方实施）。对第三类提供现行文字、候选文字、反例场景和实际影响，不仅给价值判断。

### C. 默认上下文减负（与 B 解耦，保留检索能力）

- AGENTS：保留授权、读序、路径与高影响 guard；详细重构步骤/比较格式放在现有 owner，不在多个入口整段复述。
- SRT_AI_START：保留方向、关键语义禁错与任务路由；具体对象化、领域重构、deep-well 流程按任务触发；不丢掉只存在此处的保护语义。
- retrieval profile：保留三轴、接受分析回读、任务 profiles 与 connector 安全；旧认知 CURRENT NEXT 说明改成历史按需路线；同一内容不要求同时全读多份。
- Context Bundles：仓库可直读时按需取精确原文；不可直读时单路线加载。现有生成脚本、稳定路径与发布接口保持，若修改 owner/生成输入按现有确定性生成要求同步，不为减负直接删除包。
- 目标：测量固定快启场景实际读取行数/字符数与可获得的 token，候选减少 40%–60%（非硬性门槛）。不得将移入另一个强制读取文件或多一次重复搜索计作减负。

### D. 过程资产背景化（独立后续实施，不做大规模移动）

Operations/Audits、Proposals、Handoffs、Status_History 以段落作用而非文件类型判断。已吸收过程只从默认路由退出，原文保留；独有作者原话、纠错、负结果、机制候选、理论分歧、证据和回归条件必须可检索。优先复用现有路由、停驻索引、材料台账和历史目录；不建立第二套知识索引、全仓分类台账或新的治理项目。

样例：Stage-1 T3c 延时恢复的纠错，分配可支付性种子，T3-01 C/E 两个开放备选，ENG-04 中 #1140 作者原文保全位置。D-C 权重对照可作为 Q-B 的相关材料候选，但作者认可程度、路径及是否已合并须按实际来源核对；不能将本地记录或开放 PR 当作 merged main 权威。六份未跟踪交接及本地四处修改由本地执行方检查，不上传私有原始记录。

## 5. 有界验收与回退

先记录基线：同一基线、同一任务提示、实际读取文件/区段/字符/行数（可测时记录 token）、检索结果和任务完成情况。不要假装模型行为已有因果证据。

| 场景 | 需要达到的结果 |
|---|---|
| 新会话快速定向 | 正确说出唯一 R5-01A、并行书稿/论文与有效 HOLD；不被九月旧 programme 重定向 |
| R5 Q-B | 找到 R5 纲领中的新差异效力到内生区分问题、Stage-1 证据/未决边界；按需找到真实可访问的 D-C 作者源（若尚未合并，标注 provenance/缺口而非伪造现行依据），不把 Softmax 重加权等同新维度生成 |
| 非 R5 历史题：分配可支付性或旧认知 E2 | 找到历史种子/负结果和当前限制，不擅自重启旧研究；由独立评审模型任选一个具体问题 |
| 普通探索 vs 正式比较 | 探索可以形成 C 候选；真正竞争性主张正确触发比较，反例与必要性负担仍存在；HOLD 与 author-owned meaning 不变 |
| 工程完整性 | 检查改动路径、历史锚点/反向引用、受影响脚本、必要生成物及仓库要求的 CI；不新增 warning baseline 逃避失败 |

若无法找到某项知识、把旧治理误当现行、错误释放 HOLD、引入第二 CURRENT NEXT 或丢失作者原始语义，停止受影响波次并修复/回退。比较基线不足时如实报告，不给虚假节省比例。允许独立实施 PR 按 A → C → B/D（B 经作者批准后）拆分；不要求一轮完成全仓，也不阻塞 R5。回退使用普通 Git revert 或保留原文链接恢复，不重写历史。

## 6. 独立模型评审任务

请至少从两个不同角度独立评审本方案；模型数量是建议而非永久规则。先从 merged main 按现有读序定位控制文件，再读本 PR，不直接改代码、不合并、不替作者裁决。

**评审视角 1：治理继承与语义边界。** 核对 §4.2、两类两轮规则、六轮预算、GOV-SUB01/SYN01、反阻塞与比例原则的真实依赖；指出哪些可删除、哪些仅降权、哪些必须保留；逐项识别真正改变授权或停止条件的文字。挑战方案是否误将长期安全规则视为阶段规则，或保留了仍不必要的负担。

**评审视角 2：研究能力与检索实效。** 从开放探索、Q-B 与一个非 R5 历史问题出发，检查是否会错失作者源、反例或独立增量；提出更少的默认读取路径、具体可量化测法及最小落地调整。挑战是否真的需要 D 批全量盘点，能否随问题渐进式吸收。

评审报告直接写 PR 评论：总体 GO / CONDITIONAL GO / NO GO（针对方案，不是实施批准）；最严重的实际问题；精确文件/段落、理由、建议修改；明确区分非语义性修正和作者裁决事项。允许指出本方案本身过度复杂并建议删去工作。避免重复已有审计、只看格式或以新增治理作为默认修复。

## 7. 需要作者最终确认的实施选项

推荐方案：批准 A 和 C 的非语义性减法；B 中有实质改变的规则在评审后逐项确认（尤其开放探索与正式比较的停止边界、六轮预算）；D 先选有价值的样例，不做全仓强制分类。也可选择更保守的仅路由修正，或在证据足够时批准更积极的规则退休。当前仅为评审提案。

评审结束 → 汇总最重要的冲突与可执行清单 → 作者确认实际调整范围 → 从最新 merged main 建独立实施分支，保护本地修改 → 逐批实现与相称验证 → 按既有合并授权处理。提案 PR 不授权实施；不需新增治理台账或更改 STATUS 来追踪本提案。
