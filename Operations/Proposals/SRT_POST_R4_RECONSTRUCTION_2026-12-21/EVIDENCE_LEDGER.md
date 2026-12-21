---
id: SRT-POST-R4-EVIDENCE-LEDGER-20261221
type: research_memo
status: draft
date: 2026-12-21
updated: 2026-12-21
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
