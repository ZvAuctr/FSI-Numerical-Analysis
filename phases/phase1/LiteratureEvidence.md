# 文献证据与检索边界

2026-12-06。编号用于逐卡追溯。定理号按下列注明的版本；“全文可得”表示取得全文并核读列出的段落，不表示逐行验算整篇证明。卡片中所有待证命题均为本次拟定。

|编号|书目信息与访问范围|已核实的结果及适用边界|
|---|---|---|
|R1|Giacomo Gigante, Christian Vergara, *On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction*, 2019 技术报告，2021 期刊版。核读报告全文中的算法 1、§3.1–3.3、式 (6)–(10)、命题 1、定理 2。[原文](https://arxiv.org/abs/1905.06593)|小位移、无黏不可压流、线性薄壁，模态质量与结构算子共用正弦基。用特征多项式在 −1 的符号推出一个充分失稳域；固定有限个模态，对充分小步长证明严格根稳定。两个陈述之间仍有逻辑间隙；定理没有给出变 Robin 参数的两步映射。|
|R2|Paola Causin, Jean-Frédéric Gerbeau, Fabio Nobile, *Added-mass effect in the design of partitioned algorithms for fluid–structure problems*, 2005。出版社摘要和引言中对 §4 的说明，未通读证明。[出版社](https://www.sciencedirect.com/science/article/pii/S0045782504005328)|流体消元产生附加质量算子，解释经典分区失稳。不能把特定 Dirichlet–Neumann 离散的结论移用于任意 Robin 历史项。|
|R3|Daniele Boffi, Fabio Credali, Lucia Gastaldi, *Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems*, 2024 初稿，2026 期刊版。全文核读 arXiv v2 的式 (14)–(16)、§7 命题 3–6、§8 和结论。[v2](https://arxiv.org/abs/2406.03981v2) · [期刊](https://doi.org/10.1007/s00211-026-01553-3)|固定映射下，离散稳定性与积分一致性分别证明；梯度耦合误差上界 (50) 含 h_B/h_Ω。上界在固定网格比下未趋零，逻辑上没有给出失收敛下界。试函数为有限元函数，不能用光滑被积函数的精度代替。|
|R4|Daniele Boffi, Fabio Credali, Lucia Gastaldi, *On the stability and conditioning of a fictitious domain formulation for fluid-structure interaction problems*, 2025 初稿，2026 修订。全文核读 v2 定理 4–5、备注 2–4、§7。[v2](https://arxiv.org/abs/2505.05228v2) · [期刊](https://doi.org/10.1137/25M1758817)|在其假设与基函数尺度下给出条件数上界，对很小的相交区域稳定。相当网格尺度时 c₀ 与 c₁ 的上界分别为 O(h⁻⁴)、O(h⁻²)。不是对任意基底的下界。|
|R5|Connor Parrow, Martina Bukač, *Stability and Error Analysis of a Partitioned Robin-Robin Method for Fluid Poroelastic Structure Interaction*, Journal of Scientific Computing 106, 40 (2026)。核读在线正文引言、算法 1 的说明、定理 2 的式 (5.12)–(5.14)、§7、§8。[期刊](https://doi.org/10.1007/s10915-025-03143-1)|三个子问题，一次顺序推进。定理 2 的平方误差右端含 τ/L 乘界面应力时间导数范数平方。作者报告某些参数的实验显示一阶；算法 2 有子迭代及外推。|
|R6|Aashi Dalal, Rebecca Durst, Annalisa Quaini, Ivan Yotov, *A Robin-Robin splitting method for the Stokes-Biot fluid-poroelastic structure interaction model*, 2024 预印本，2025 在线发表。全文核读 v1 式 (3.15)–(3.21)、定理 4.1–4.2、备注 4.1、定理 5.1、§8。[原文](https://arxiv.org/abs/2409.18910v1) · [期刊](https://doi.org/10.1090/mcom/4156)|动态能量稳定；定理 5.1 明确在空间连续、准静态、光滑界面下给出时间一阶。Biot 子问题整体求解。动态压力估计还需控制流体速度时间差分。|
|R7|Wenlong He, Thomas Wick, Xiaohe Yue, Jiwei Zhang, Haibiao Zheng, *An unconditionally stable second-order Robin partitioned method for fluid-poroelastic structure interaction*, 2026 预印本。全文可得，核对定理 4.1、4.2 及文献表。[v1](https://arxiv.org/abs/2609.25350v1)|有全动态模型的一、二阶格式及能量稳定性结果。定理 4.2 有 Robin 参数条件；能量不等式与另一算法的统一误差常数是不同目标。其文献 [18,20,31] 是复查入口，尤其应核对锁定鲁棒性和二阶显式分裂的参数范围。[锁定研究](https://arxiv.org/abs/2604.07033) · [显式分裂](https://arxiv.org/abs/2606.19811)（二者只查到引文）。|
|R8|Cole Gruninger, Boyce E. Griffith, *Composite B-Spline Regularized Delta Functions for the Immersed Boundary Method: Divergence-Free Interpolation and Gradient-Preserving Force Spreading*, 2024 初稿，2025 修订。全文核读 v4 式 (24)、(53)–(57)、§4.2、附录 A 的讨论与 §5。[v4](https://arxiv.org/abs/2408.08280v4) · [期刊](https://doi.org/10.1016/j.jcp.2025.114472)|均匀 MAC 网格的复合核具有导数恒等式；精确积分的常压力跳法向力为离散梯度。有限标记求积引入残差。作者说明自适应推广适用于核支撑不跨粗细接缝的情况。|
|R9|Gábor Tóth, Philip L. Roe, *Divergence- and Curl-Preserving Prolongation and Restriction Formulas*, 2002。作者版首页及摘要，未核读内部模板系数。[作者 PDF](https://websites.umich.edu/~gtoth/Papers/Toth2002_amrct.pdf)|已构造 2:1 层次间保散传递，并讨论用于轨迹的插值函数。只要求粗细通量相容不足以支持新颖性；仍需比较跨缝光滑性、模板与远场核。|
|R10|Luca Formaggia, Fabio Nobile, *Stability analysis of second-order time accurate schemes for ALE–FEM*, 2004。全文可得，核读作者版命题 1–2、备注 4–6、§5。[作者 PDF](https://ws.mate.polimi.it/biblioteca/add/qmox/mox22.pdf)|在其移动域模型中，保持常数的 GCL 与能量稳定性的逻辑关系依时间格式而变。结论部分已排除二者一般等价。本文未把标量抛物方程结论当作完整 FSI 定理。|

## 查重路径和未覆盖范围

检索组合包括 added mass / interface impedance / explicit Robin–Neumann / optimized Schwarz，distributed Lagrange multiplier / mortar / quadrature error / small cut cells，immersed boundary / solenoidal interpolation / force spreading / adaptive prolongation，Stokes–Biot / FPSI / partitioned / loosely coupled，以及 ALE–FEM / geometric conservation law。先查论文和公开预印本，再查同作者后续工作及相近方法。相邻文献还包括 Gigante 与 Vergara 的固定参数优化、以及 Garcke、Nürnberg 与 Zhao 的两相流体积保持方法；这两项只核对检索摘要。[Robin 参数](https://aisberg.unibg.it/handle/10446/183750) · [两相流](https://www.sciencedirect.com/science/article/pii/S0021999123003716)

这是一轮定向检索。尚缺跨数据库完整前向引文追踪、部分期刊终稿与预印本逐条差分，以及按控制理论、样条逼近和算子预条件术语做的优先权检索。因此没有将任何卡片列为文献公认、至今未解的 O1。

## 正文版本指纹

供独立复审者识别本次读取的 PDF；期刊后续排版可能改变页码。

|编号|所读 PDF 的 SHA-256|
|---|---|
|R1|`3f24ca9ed847e26801042764ab32d69bb0088244fe9041811ef28965cc8fbd61`|
|R3|`d7a5351a3d6fc08c896ba834c77edbdd44c79a59c4e60032ac016e77bff3582b`|
|R4|`605ab876612cc41ed8a91857617ced807b3b4c5f9f32718eb2521cf88e23a5f3`|
|R6|`b1ad3837dd5e3017512759e41421337f9f85504aab77867b3f4cefea3e40e2ac`|
|R7|`c7f4cf9861960362d6495d2bb1469c85af7989c573e918bb2752dcb09dc776ed`|
|R8|`e80b41b88ef0291c68631b6ee7b0ccd63bf7b2b8b576ac0c9b1a5efc92045c98`|
|R10|`109c841b67a54052a642cc8424c9d1ecd81a32aa97ef2e4aa55e59428c481f9a`|
