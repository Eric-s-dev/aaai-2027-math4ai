# 已有结果与证据索引 · 2026-11-24

以下为 11 月 24 日研究交接时的历史索引。AAAI 稿的现行主例、固定传感器判据和两次观测结论见[当前论文](short-paper/one-bad-tolerance.pdf)。

研究对象是联合答案与查询分配。原始研究快照 [f7e5d68](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/tree/f7e5d6852ec964b1201206145a25366568bb0e12)。P2 支付稿是独立项目。

| 结果 | 已建立的范围 | workshop 用途 |
| --- | --- | --- |
| T5 有理答案失去全部正信息值 | 单位费用、单位方差、一个通道、静态参考点 u=0。所有有理答案都取零值，唯一无理最优答案取严格正值。 | 主例。排除所有有理网格。整个实例的在线可学习性尚未核实。 |
| P6 无理最优解 | 即使输入有理，最优答案也可唯一且无理。 | 与 T5 区分。仅有无理最优解时，有理数仍可能逼近最优值。 |
| T1 带噪观测的停止障碍 | 每个观测等价类都有共同正确答案，但在指定均值处，统一 δ 正确的策略在 δ<1/2 时不能保证几乎必然停止。 | 备用讨论。无限精度高斯观测仍含噪声。T1 与 T5 使用不同实例。 |
| T2、T3 | 置信集投影给出安全证书。经验证的统计量下界与可求和的求解失败概率可保护停止规则。 | 基线。 |
| P1–P5、T4、T6、T7 | 固定次数或固定通道数时，联合静态判定已有实量词消去解。T6 用低信息子水平集的目标振幅消去显式答案变量。 | 保留严格替代集、空集值和代数答案约定。两个维度可共同增长时的统一多项式算法或模型内下界仍待研究。 |
| 历史 CPU 核验 | 前序项目有 17 项基础测试。本项目上一轮为推导和文献核查。 | 前序计数不能当作 T5 验证或性能证据。 |

**T5 的可核对构造。** 在 [-1,1] 取 ε=1/4，α=√2/10，g(x)=x(x²+2x−1)(x²+3x+1/4)。区间内三个零点为 0、r₁=√2−1、r₂=√2−3/2。使 f(0)=0，f(1)=1，f 在 r₁ 处以 α+ε 取严格局部极大，在 r₂ 处以 α−ε 取严格局部极小。连同二次共轭点的值与导数，用 Hermite 插值可得到次数至多 13 的有理多项式。a<α 时 r₁ 是零信息严格错误状态，a>α 时 r₂ 是。a=α 时三个零点都与严格错误集的闭包分离，且该集非空，因而信息值为正。

**归因。** Poiani、Bernasconi、Celli 已讨论离散化可能移除所有局部可辨识答案。我们现有的差别是有理多项式标量实例及其精确证明。一般警告、标量答案选择、固定维数可计算性均已有来源。全项目尚无通过新颖性核查的主会核心结果。

[原始模型及静态证明](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/blob/d363cb3e755bb18dc9064473c2f7dba41ddb379f/DERIVATION_PACKAGE.md) · [T1–T7 全部推导](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/blob/d363cb3e755bb18dc9064473c2f7dba41ddb379f/audits/2026-10-30-residual-directions/THEORY_OBSTRUCTIONS.md) · [文献覆盖矩阵](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/blob/d363cb3e755bb18dc9064473c2f7dba41ddb379f/audits/2026-10-30-residual-directions/SOURCE_COVERAGE.md) · [原独立审查](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/blob/d363cb3e755bb18dc9064473c2f7dba41ddb379f/audits/2026-10-30-residual-directions/INDEPENDENT_REVIEW_zh.md) · [论文附录 F.1](https://arxiv.org/html/2505.22473v2) · [AISTATS 2026 发表版本](https://proceedings.mlr.press/v300/poiani26a.html)
