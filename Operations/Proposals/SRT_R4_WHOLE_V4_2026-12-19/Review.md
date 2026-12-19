---
id: SRT-R4-WHOLE-V4-REVIEW-20261219
type: research_memo
status: draft
date: 2026-12-19
updated: 2026-12-19
layer: operations
epistemic_layer: os
claim_mode: candidate
canonical: false
ai_do_not_use_for_definition: true
research_mode: U
baseline_commit: d8c678d95d21ca2e988abff4585ce246dfc1b431
---

# 交叉复核｜能利用的差异何时算新生成？

[返回候选正文](SRT-R4-Whole-v4.md)。以下链接固定到评审时各稿提交。前五稿按文稿和实验记录对读，本次独立执行了 [Gemini 第二轮脚本](https://github.com/zyx1st-png/SRT-Pub/blob/62da2cdfca9dd96113d221003e3fe156817db96c/Operations/Proposals/SRT_R4_REVERSE_CROSS_DEEPENING_GEMINI_2026-12-19/scripts/verify_r4_reverse_cross_deepening.py)，输出与[提交的 JSON](https://github.com/zyx1st-png/SRT-Pub/blob/62da2cdfca9dd96113d221003e3fe156817db96c/Operations/Proposals/SRT_R4_REVERSE_CROSS_DEEPENING_GEMINI_2026-12-19/results/verification_results.json)逐字节相同。另做了下述冻结对照。对话摘要的不同参数未作为这次复现依据。

## 一　最影响结论的对照

四个二值输入对依次为 00、01、10、11，任务是判别两者是否不同。[形式稿](https://github.com/zyx1st-png/SRT-Pub/blob/62da2cdfca9dd96113d221003e3fe156817db96c/Operations/Proposals/SRT_R4_REVERSE_CROSS_DEEPENING_GEMINI_2026-12-19/03_FORMAL_MODELS_AND_COUNTERPROBES.md)比较了只看常数和两列输入的表 B，及加入训练所得中介列 m 的表。这里混合了两个变化，增加一列和训练这一列。固定架构后再比较，默认种子得到下表。

| 可给读出层使用的列 | 秩（容差 0.0001） | m 在原空间外的分量范数 | 重新拟合读出层，四例命中 |
|---|---:|---:|---:|
| B | 3 | 不适用 | 2/4 |
| B 加随机初始化后冻结的 m | 4 | 0.047257 | 4/4 |
| B 加训练 1200 步的 m | 4 | 8.0489 | 4/4 |

两次扩表都用原程序的 400 步读出训练。冻结时，原网络直接输出的概率约为 0.505、0.470、0.449、0.437，按 0.5 切分仅中 1/4。重新拟合后四个分数为 −0.108、0.077、0.092、−0.060。故初始网络尚未直接解决任务，但随机特征已足以供另一个线性读出利用。种子 0–99 中 96 个初始扩表秩为 4，未据此推断全部都能在相同步数内学会。

**两处数学边界。** 与 B 正交的是中心化标签 y−0.5。标签本身与常数列内积为 2。零初始化下 B 的梯度为零，程序停在 50%。按 x₁+x₂≥0.5 则能答对三例，四例全对要求两条对角线的中点同时落在分界两侧，故仿射分类上限为 75%。四行满秩也意味着可以插值任意四个标签。范数还会随缩放改变，不能按增长倍数推算生成能力。

**保留的结果。** 在指定目标和非线性通道下，训练能让直接输出稳定区分异同。把已学二元关系用在三点环的每条边，再由实验者取最大值，全同组最大值 0.0215，非全同组最小最大值 0.985。组合规则由实验者给定。尚未检验系统能否自行决定该比较哪种关系。

### 可复跑的冻结对照

在上述提交的研究目录运行，环境同原脚本。零步直接调用原函数会触发末端迁移断言，故逐行重建初始化，保留正式训练的原断言。

```python
import numpy as np
from scripts.verify_r4_reverse_cross_deepening import sigmoid, fit_linear_intake, nucleate_relational_mediator
X = np.array([[0,0],[0,1],[1,0],[1,1]], float)
y = np.array([0,1,1,0.])
B = np.column_stack([np.ones(4), X])
def initial(seed):
    rng = np.random.default_rng(seed)
    W = rng.normal(0,.8,(2,2))
    b = rng.normal(0,.2,2)
    w = rng.normal(0,.8,2)
    m = sigmoid(X@W+b)@w
    F = np.column_stack([B,m])
    if seed == 20261219:
        print(sigmoid(m), fit_linear_intake(F,y,lr=.8,epochs=400)[0]@F.T)
    return (np.linalg.matrix_rank(F,tol=1e-4),
            np.linalg.norm(m-B@np.linalg.lstsq(B,m,rcond=None)[0]),
            fit_linear_intake(F,y,lr=.8,epochs=400)[1])
print(fit_linear_intake(B,y,lr=.8,epochs=400)[1])
print(initial(20261219), nucleate_relational_mediator(X,y))
print(sum(initial(i)[0]==4 for i in range(100)))
print(np.mean((X.sum(axis=1)>=.5)==y))
```

## 二　其余结果怎样改变正文

- [#1230](https://github.com/zyx1st-png/SRT-Pub/blob/6b7315536be31ab5d29100e6ce4e5d8739b44736/Operations/Proposals/SRT_R4_SYNTHESIS_2026-12-16/Contact-Round1.md) 的十二点环在指定单调规则和充分遍历下走向全连通，区分数依次见 336、350、346、0。[#1235](https://github.com/zyx1st-png/SRT-Pub/blob/62da2cdfca9dd96113d221003e3fe156817db96c/Operations/Proposals/SRT_R4_REVERSE_CROSS_DEEPENING_GEMINI_2026-12-19/01_REVERSE_CROSS_REVIEW_AND_REVISIONS.md) 的 CP3 允许联系衰减和淘汰，上限 4，第 5、20、50 轮均为 21 边、338 区分。它反驳无条件外推，保留原条件命题。摘要的上限 3、17 边、358 区分属于另一描述。两个断开的 K₃,₃ 仍可有 360 个区分，单看此数会奖励隔绝。
- [#1231](https://github.com/zyx1st-png/SRT-Pub/blob/b1f480dce2ad07b7a7e516a6e71bc0ce010feb08/Operations/Proposals/SRT_R4_SYNTHESIS_2026-12-16/Contact-Round2.md) 的额外接触 10–8 使 10–9 可让给 11。改变占用就能传递影响。[#1232](https://github.com/zyx1st-png/SRT-Pub/blob/f75937c68c0edf69dc258b6c76457ba5740a36c2/Operations/Proposals/SRT_R4_SYNTHESIS_2026-12-16/Contact-Round3.md) 的预留与接替协议是另一条具体实现。729 个案例合计少绕行 547，代价是多切换 405 次。两者均需追查谁承担代价、谁可改规则。无显式消息仍须有可感的占用变化。
- [#1233](https://github.com/zyx1st-png/SRT-Pub/blob/c6130a5fab95654849762e523841682da1d64d18/Operations/Proposals/SRT_R4_DEEP_GENERATIVE_GEMINI_2026-12-18/01_CORE_THEORY_RECONSTRUCTION.md) 与 [#1234](https://github.com/zyx1st-png/SRT-Pub/blob/679e275df3e36af87789265b6750a4b45d73f101/Operations/Proposals/SRT_R4_CROSS_REVIEW_2026-12-19/Synthesis.md) 的分歧要按冲击条件分解。保留负担的旧对照曾以 72 人次退出换得 70.64°。第二轮 CP1 将感应与继承分开，强冲击主种子有无继承为 70.48° / 66.09°，弱冲击为 41.56° / 0°，弱冲击无继承的 101 个种子均为零。继承可使反复弱差异越过此模型阈值。当期强关系也能直接起作用。
- CP2 固定探针，第二变量从 0 动态到 1.147341，回应了手填终值的批评。变量与写入通道仍已提供。模型 IV 有六个位置，初期潜在位置上升压力为零，换环境峰值 0.5682。持续把位置 0 的 y 固定为零后 z 衰减到 0.00033。这是特定依赖关系的演示，不能从中读出阴阳同生的必然性或瞬间同时消失。
- 模型 V 提交版为 G1–G4 四种配置、五项干预。允许改表等能力按配置赋予。可以诊断表演式开放，无法由此证明四种配置必然按阶演化。[理论稿](https://github.com/zyx1st-png/SRT-Pub/blob/62da2cdfca9dd96113d221003e3fe156817db96c/Operations/Proposals/SRT_R4_REVERSE_CROSS_DEEPENING_GEMINI_2026-12-19/02_ORIGINAL_ONTOLOGY_BYM_BVG.md)提出的多切面可用于相互追问。阴面、历史余留、受抑、背景等可能描述同一关系的不同方面，暂不立互斥分类。
- [#1237](https://github.com/zyx1st-png/SRT-Pub/blob/e1ebc8bfa681e55de741d664cad77d431982c277/Operations/Proposals/SRT_PRACTICAL_POSSIBILITY_SCAFFOLDING_2026-12-19.md) 提醒，撤除中介失败也可能因为中介已成为共同活动的必要条件。应另换等效载体、保留协调能力再撤独占裁决权。[#1236](https://github.com/zyx1st-png/SRT-Pub/blob/ea2cced3c6a418f6e2a73984c2426783edbd05da/Operations/Proposals/SRT_CONSTRAINED_ENTROPY_MAXIMIZATION_INDEPENDENT_STUDY_GEMINI_2026-12-19.md) 的独立研究保留独立边界，不从统计结果推出方向的来源。

## 三　下一项区分实验

同一初始资源、相遇序列和反馈预算，分别冻结中介只学读出、允许改耦合但固定受理规则、允许参与者改变什么差异能影响下一轮。三组都允许重复试错，记录谁提出改动、被否决的变化能否改变下次合奏，以及撤掉提议者的独占权限后如何继续。加入打乱反馈和等量随机特征对照。在未见过的节奏与角色对调上分别测。若冻结组也能完成，先归已有能力调用。若仅改耦合组完成，保留关系学习。若须改受理规则，回放旧规则验证必要性，再检查新规则是否由实验者预列。即使全部通过，结论也限定在所声明的初始能力和参照层级。
