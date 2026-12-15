# 文献证据与版本

检索截至 2026-12-07。检索限于第一阶段 P3、P2。以下记录列出实际比对的段落；取到 PDF 表示其中所列段落可查，不代表逐行验算整篇文章。编号供 [原创性审查](NoveltyReview.md) 引用。

## P3　从附加质量到精确根判据

|编号|文献、年份与访问范围|与本题有关的事实|
|---|---|---|
|R1|G. Gigante, C. Vergara, *On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction*, 2019 预印本；2021, *Computers & Mathematics with Applications* 96, 109–119。已取 arXiv 全文并与第一阶段报告版本核对。期刊核到摘要，未逐页比对期刊终稿。[arXiv](https://arxiv.org/abs/1905.06593) · [期刊](https://doi.org/10.1016/j.camwa.2021.05.012)|arXiv (2.4)–(2.5) 是两次串行子步，(3.1)–(3.6) 给出运动学修正、模态谱、递推和四次式。§3.2 命题 1 检验负实根，§3.3 定理 2 给任意固定有限谱的充分小步稳定。§3.4 的 (3.16)–(3.18) **已经分别考察高、低模态**，引理 1 给出与空间尺度有关的上界。§4 还讨论精度及经验选参。|
|R2|G. Gigante, C. Vergara, *On the Choice of Interface Parameters in Robin–Robin Loosely Coupled Schemes for Fluid–Structure Interaction*, 2021, *Fluids* 6, 213。期刊在线正文，重点 §3 定理 1 与对隐式 RN（算法 2）的应用。[原文](https://doi.org/10.3390/fluids6060213)|为显式参数选择构造优化策略，目标函数取自相应**隐式迭代的误差缩减因子**。该优化与给定有限谱的显式时间推进允许多大步长有不同目标函数。|
|R3|F. Renzi, C. Vergara, *A Stable Loosely-Coupled Dirichlet-Neumann Scheme for Fluid-Structure Interaction with Large Added-Mass*, 2025 预印本，2026 期刊版。核对摘要和期刊算法 (13)–(14)、命题 3 证明的公开正文片段；未通读。[预印本](https://arxiv.org/abs/2511.01035) · [期刊](https://doi.org/10.1007/s10915-026-03327-3)|作者已对 LC-DN-α 使用 **Jury 必要充分条件** 检验模态特征多项式 (16)。Robin 原算法在流体步用压力减速度乘 Robin 系数并保留历史结构加速度，LC-DN-α 则采用 DN 耦合及一致性修正。方法上的明确先例；不能把 Jury 用于 FSI 称为新方法。|
|R4|C. Kadapa, *Insights into the performance of loosely-coupled FSI schemes based on Robin boundary conditions*, 2021，arXiv:2105.14831，核对作者摘要。[来源](https://arxiv.org/abs/2105.14831)|研究 Nitsche/Robin 处理及附加阻尼对结构动力响应的影响。仅用作精度与稳定性不同的先例。|
|R5|F. Renzi, S. Pagani, P. F. Antonietti, C. Vergara, *A Neural-Network Approach for the Stability of Loosely-Coupled FSI Simulations in Hemodynamics*, 2026，作者摘要与 MOX 记录。[来源](https://arxiv.org/abs/2610.10943)|研究 LC-DN-α 的稳定选参，任务和原始接口不同。未据摘要排除正文所有可能的附带定理。|
|R6|P. Causin, J.-F. Gerbeau, F. Nobile, *Added-mass effect in the design of partitioned algorithms for fluid–structure problems*, 2005。沿用第一阶段核读的期刊摘要与 §4 的介绍。[出版社](https://www.sciencedirect.com/science/article/pii/S0045782504005328)|附加质量解释分区失稳已有经典分析；改变时间层和接口条件会改变放大多项式。|
|R7|F. R. Gantmacher, *The Theory of Matrices*, vol. II, ch. XV；核对 Hurwitz 判据的章节摘录。[扫描本](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gantmacher1.pdf) · [判据公式](https://encyclopediaofmath.org/wiki/Stability_criterion)|实多项式的 Hurwitz 行列式检验与 Cayley 变换均是经典工具。归档中保留变换后最高项为零的专门分析。|

以 R1 的 DOI 查询 Semantic Scholar 前向引用接口，本次响应列出 24 条引文记录。筛读题名，随后查 R2–R5 的原始来源。不同索引的覆盖范围不同，这只是定位近邻论文的手段。关键词组合包括 explicit/loosely coupled Robin–Neumann、Jury、Schur、Hurwitz、CFL、added mass、worst mode、interface parameter、optimized Schwarz。[查询入口](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016%2Fj.camwa.2021.05.012/citations?fields=title%2Cyear&limit=100)

## P2　从非匹配求积到平移相位

|编号|文献、年份与访问范围|与本题有关的事实|
|---|---|---|
|Q1|D. Boffi, F. Credali, L. Gastaldi, *Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems*, 2024 预印本，2026 期刊版。取到 arXiv v2 正文，核对 (14)–(16)、§7 命题 4 的 (50)、命题 6 的 (62) 与 §10。期刊对照到在线正文片段。[v2](https://arxiv.org/abs/2406.03981v2) · [期刊](https://doi.org/10.1007/s00211-026-01553-3)|对一般几何与网格，将梯度型求积误差估计为含网格比的上界。另证了其离散问题的稳定性。在 $h_B/h_\Omega=1$ 上，该上界没有推出范数的正下界，更没有区分同尺度平移的不同相位。|
|Q2|D. Boffi, F. Credali, L. Gastaldi, *On the interface matrix for fluid–structure interaction problems with fictitious domain approach*, 2022，期刊摘要及介绍装配方法的片段。[出版社](https://www.sciencedirect.com/science/article/pii/S0045782522006053)|比较交网复合积分与直接在固体单元上积分。本文的几何装配用作交叉验证，不能作为新的装配方法。|
|Q3|E. Brivadis, A. Buffa, B. Wohlmuth, L. Wunderlich, *The Influence of Quadrature Errors on Isogeometric Mortar Methods*, arXiv:1504.05390, 2015。取得全文，核读 §3、§4 及参考文献。[原文](https://arxiv.org/abs/1504.05390)|单侧网格求积漏掉另一侧的分片边界，可以导致一致性误差和收敛劣化。对象是 mortar 迹函数和乘子积分。其书目引向 Maday–Rapetti–Wohlmuth (2002), *The Influence of Quadrature Formulas in 2D and 3D Mortar Element Methods*, pp. 203–221；只核到书目及片段。|
|Q4|X. Jiao, M. T. Heath, *Common-refinement-based data transfer between non-matching meshes in multiphysics simulations*, 2004, *International Journal for Numerical Methods in Engineering* 61, 2402–2427。核对作者版的 common refinement 及附录 B 的片段。[作者版](https://www.ams.sunysb.edu/~jiao/papers/datatransfer_ijnme.pdf) · [期刊](https://doi.org/10.1002/nme.1147)|精确相交传递和非精确求积导致质量矩阵病态甚至奇异均有先例。质量投影的奇异性与本研究比较的两个梯度耦合矩阵之差具有不同的数学含义。|
|Q5|A. Goujon, J. Campos, M. Unser, *Stable parameterization of continuous and piecewise-linear functions*, 2023。核对期刊正文中线性 box spline 定义、定理 3 与 Riesz 界的讨论。[期刊](https://doi.org/10.1016/j.acha.2023.101581)|格点平移帽函数及其 Gramian 的 Fourier 表示是成熟方法。该定理给出平移基的 $L^2$ Riesz 界，目标里没有两网梯度乘积的精确积分减两点相关取样。|

检索词还包括 shifted periodic triangulations、cross-grid stiffness matrix、gradient cross Gramian、reduced integration、grid-shift aliasing、linear box spline、non-matching mortar quadrature、common refinement 与 variational crimes。限制在公开可检索来源。有关格点取样恒等式、样条文献和早期 mortar 会议文集仍可能藏有等价结果。

## 可识别的全文版本

- R1 arXiv PDF，SHA-256 为 196f016f7f90c4d16a464dd470d17a08a80de9e5fe3503170733dfce3cb293e7。
- Q1 arXiv v2 PDF，SHA-256 为 d7a5351a3d6fc08c896ba834c77edbdd44c79a59c4e60032ac016e77bff3582b。
- Q3 arXiv PDF，SHA-256 为 ef3c8394202af7b05c6e037da8bc0c7f641d61561f6adc048271e22ce7108bbc。

第三方论文以链接和版本标识提供。论文作者的原始陈述与本轮数学判断可据此分开复核。
