# 八个待复审的问题

每张卡给出可否定的目标。O2 表示与核读定理之间有可指认的差异，O3 表示仍有较强的一般理论覆盖风险。精确表述中的额外几何限制是本轮选取的研究范围。各卡末尾的文献定位采用 [证据表](LiteratureEvidence.md) 中的版本。

## P1　三子步 Robin 分裂的一阶误差窗口 / First-order accuracy window for a three-way Robin split

**A　命题。** 对 R5 算法 1，固定正材料系数及正结构黏性、阻尼，取二维上下矩形，水平公共界面，外边界流体无滑移、骨架夹紧、孔压排水；允许光滑体源。流体满足瞬态 Stokes，固体满足动量平衡、Darcy 定律和 Biot 储存方程，界面用原文法向通量、应力、切向滑移条件。取光滑相容初值及原文稳定空间。问是否存在与 h、τ 无关的非空闭区间 [L₀,L₁]⊂(0,∞)，使满足 (5.13)–(5.14) 时，定理 2 左端平方能量的平方根 ≤ C(τ+原定理的空间逼近阶)，C 对 L 在此区间一致。空间与时间独立趋零。否定时须用有界光滑解族及充分细空间，展示时间商无界。

**B–C　背景与开放性。** 孔隙固体中，骨架、渗流、自由流各解一次有明显代价优势。最近的是 R5 定理 2；取固定 L 后，其应力迹项只给半阶。直接令 L 随 1/τ 增大又与 (5.14) 冲突。R6 的负范数界面能量值得比较，但它整体求解 Biot。R7 改换了更新律。**O2**，实验提示只针对文中测试数据；需检查不同论文的界面未知量消元后会否产生同一算法。

**D–E　可行性及产出。** 中高难度。需要混合有限元、离散迹对偶和能量估计。可从误差方程 (5.12) 的相邻步应力项查找可累加抵消的部分；若失败，可考虑平界面 Fourier 模态。个人协作可行性中等，可选小矩阵作诊断，普通 CPU 即可。有希望形成误差定理或说明半阶损失真实存在的短文；仅在制造解上观察到一阶不足以成文。

**F　最近来源。** R5 算法 1、定理 2、§7–8；R6 定理 5.1；R7 定理 4.1–4.2。

- Connor Parrow, Martina Bukač, *Stability and Error Analysis of a Partitioned Robin-Robin Method for Fluid Poroelastic Structure Interaction*, Journal of Scientific Computing 106, 40 (2026)。核读在线正文引言、算法 1 的说明、定理 2 的式 (5.12)–(5.14)、§7、§8。[期刊](https://doi.org/10.1007/s10915-025-03143-1)
- Aashi Dalal, Rebecca Durst, Annalisa Quaini, Ivan Yotov, *A Robin-Robin splitting method for the Stokes-Biot fluid-poroelastic structure interaction model*, 2024 预印本，2025 在线发表。全文核读 v1 式 (3.15)–(3.21)、定理 4.1–4.2、备注 4.1、定理 5.1、§8。[原文](https://arxiv.org/abs/2409.18910v1) · [期刊](https://doi.org/10.1090/mcom/4156)
- Wenlong He, Thomas Wick, Xiaohe Yue, Jiwei Zhang, Haibiao Zheng, *An unconditionally stable second-order Robin partitioned method for fluid-poroelastic structure interaction*, 2026 预印本。全文可得，核对定理 4.1、4.2 及文献表。[v1](https://arxiv.org/abs/2609.25350v1)

## P2　同尺度错位网格的梯度耦合误差 / Sharp gradient-coupling defect on shifted equal-scale meshes

**A　命题。** 用二维平坦单位环面隔离分布乘子 FSI 体耦合块；映射为恒等，流、固 P1 周期均匀方格三角剖分（同向对角线），步长 h=1/N，固网平移 hθ，θ∈[0,1)²。取零均值标量分量 v、μ，分别在流、固网上。每个固三角形对 ∇μ·∇v 用单个重心点求积 Q。令 D_N(θ) 为精确积分与 Q 之差的绝对值对 |μ|₁=|v|₁=1 的上确界。排除重心恰落在流网边上的 θ。刻画使 liminf D_N(θ)>0 的相位，并给出趋近对齐时的量级或说明单一量级不成立。该局部模型对应 R3 式 (16d) 的梯度块，不要求试函数满足 Stokes 解方程。

**B–C。** 这是离散约束可感知的最坏耦合偏差，关系到同尺度网格上能否跳过相交积分。R3 式 (50) 中出现网格比，在本设置不能推出非零下界。逐单元误差非零也可能在全局装配后抵消。周期平移允许与非匹配 Galerkin、移位格点混叠的现成符号分析比较。**O2**。

**D–E。** 中等难度，可行性较高。可研究两种装配的周期符号、刚度归一化及极限频率，再比较例外相位。小尺寸 Fourier 矩阵可辅助判断，不需流场仿真。可能产出相位分类或不一致性反例；若只找到单个试函数且该例已有，短文价值有限。该目标不宣称某个光滑物理解不收敛。

**F。** R3 §7 命题 4、6；R4 定理 2–3 区分离散稳定与近似。

- Daniele Boffi, Fabio Credali, Lucia Gastaldi, *Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems*, 2024 初稿，2026 期刊版。全文核读 arXiv v2 的式 (14)–(16)、§7 命题 3–6、§8 和结论。[v2](https://arxiv.org/abs/2406.03981v2) · [期刊](https://doi.org/10.1007/s00211-026-01553-3)
- Daniele Boffi, Fabio Credali, Lucia Gastaldi, *On the stability and conditioning of a fictitious domain formulation for fluid-structure interaction problems*, 2025 初稿，2026 修订。全文核读 v2 定理 4–5、备注 2–4、§7。[v2](https://arxiv.org/abs/2505.05228v2) · [期刊](https://doi.org/10.1137/25M1758817)

## P3　显式 Robin–Neumann 的最坏模态步长 / Sharp first loss of modal stability for explicit Robin–Neumann coupling

**A　命题。** 采用 R1 算法 1 的线性无黏通道。长度 L、深度 H，底部不可穿透、两端零压、顶端薄壁位移两端固定。流体 ρu_t+∇p=0、div u=0；壁满足 mη_tt+βη−ψη_xx=p，u·n=η_t。令 k_i=iπ/L，a_i=ρ coth(k_i H)/k_i，K_i=β+ψk_i²，所有物理参数及 α 正。对 i≤N 的位移递推，式 (10) 等价于特征方程
[
m z^2(z-1)^2+K_i t^2 z^3+a_i z(z-1)^2+(a_i m/(αt))(z-1)^4=0.
]
令 t_N 为从 0 起所有模态严格 Schur 稳定的最大开区间右端。在固定参数下求 t_N 随 N→∞ 的锐渐近（含主常数），并判定首次触达单位圆的模态与根。若常见的“最高模、−1 根”判据失效，给出参数区间。只讨论模态根稳定，不据此推出统一能量稳定。

**B–C。** 壁质量和流体附加质量共同限制显式推进。R1 命题 1 以 z=−1 导出充分失稳；定理 2 对固定谱截断保证小步稳定。R2 给出消元背景。一般 Jury 检验可以处理单个四次多项式；不能仅以改写 Jury 不等式作为新结果。这里要求跨模态的极值和细化极限。**O2**。

**D–E。** 中等难度，适合个人研究。可用双线性变换、Hurwitz 行列式和高频渐近识别模态竞争，边界重根要单独处理。可选高精度求根，耗费很小。短文潜力取决于能否给出可解释的最坏模态/步长律，优先查同算法后续稳定域分析。

**F。** R1 §2.2、式 (7)–(10)、命题 1、定理 2；R2 §4。

- Giacomo Gigante, Christian Vergara, *On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction*, 2019 技术报告，2021 期刊版。核读报告全文中的算法 1、§3.1–3.3、式 (6)–(10)、命题 1、定理 2。[原文](https://arxiv.org/abs/1905.06593)
- Paola Causin, Jean-Frédéric Gerbeau, Fabio Nobile, *Added-mass effect in the design of partitioned algorithms for fluid–structure problems*, 2005。出版社摘要和引言中对 §4 的说明，未通读证明。[出版社](https://www.sciencedirect.com/science/article/pii/S0045782504005328)

## P4　交替 Robin 系数的两步失稳 / Period-two instability under alternating Robin impedances

**A　命题。** 在 P3 相同通道、边界与时间步 t 内固定一个正弦模态。R1 算法 1 的流体 Robin 系数按 α₁,α₂>0 周期交替。取共同状态 (上一步流体法向速度、当前及前两步位移)，由式 (4a)、(5) 定义同坐标的一步矩阵 G(α)。是否存在物理参数使 ρ(G(α₁)),ρ(G(α₂))<1 而 ρ(G(α₂)G(α₁))>1？提供严格反例，或证明在这个物理矩阵族内不可能。

**B–C。** 单步参数调节可能引入历史失配。R1 的常参数消元用到了上一时刻的系数；先消元再把 α 换成 α_n 可能得到另一种算法。通用的稳定矩阵乘积反例没有此处的物理参数约束。优化 Schwarz 的固定点迭代收缩也需与无子迭代的时间推进区分。**O3**。

**D–E。** 中等，个人可行性中高。共同二次能量给出可能的稳定性证明路线，两周期乘积的特征值可用有理区间证明。允许小矩阵试算，主要风险是现成被动系统储能定理覆盖全族。若有鲁棒参数开集或共同能量，可能成短文；仅给两个任意矩阵没有 FSI 贡献。

**F。** R1 算法 1、式 (6)、§3；另见证据表末的参数优化工作（仅摘要）。

- Giacomo Gigante, Christian Vergara, *On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction*, 2019 技术报告，2021 期刊版。核读报告全文中的算法 1、§3.1–3.3、式 (6)–(10)、命题 1、定理 2。[原文](https://arxiv.org/abs/1905.06593)

## P5　分布乘子块的最坏条件数是否达阶 / Sharp worst-case conditioning for distributed multipliers

**A　命题。** 固定二维正方形 Ω，内置较小正方形 B，固定双 Lipschitz 平移映射使固体留在流体内部。取 R3 式 (16) 的时间离散线性系统，外壁零速度，压力零均值，自然固体边界。取 R4 问题 5 的精确积分 c₀、同尺度准均匀稳定元、原文自由度尺度（P1-iso-P2/P1 流速/压力元，固位移与乘子用连续 P1），压力零均值约束在系数子空间用欧氏正交坐标实现。固定正质量、黏性和弹性系数及时间步。问是否存在满足同一形状正则常数的网格和平移族，使欧氏奇异值条件数 κ₂(A_h)≥c h⁻⁴；否则求该类的更小一致上界。

**B–C。** 解线性鞍点系统时，薄切割与细网格是不同的病态来源。R4 定理 5 及备注 2 给同尺度 O(h⁻⁴)；定理 4 的下界涉及另待估的连续性和 inf-sup 常数比。**O3**，已有 Schur 补与混合元的负范数等价可能已经足够，需先检查。

**D–E。** 中等难度。尝试用乘子高频测试向量和固体逆刚度块构造小奇异值；须排除压力耦合消除该方向。无需计算，允许稀疏小矩阵作尺度诊断。个人可行性中等，若仅是标准块估计的一个例子，更适合作技术注记。

**F。** R4 §5 定理 4–5、备注 2–4；R3 式 (16)。

- Daniele Boffi, Fabio Credali, Lucia Gastaldi, *On the stability and conditioning of a fictitious domain formulation for fluid-structure interaction problems*, 2025 初稿，2026 修订。全文核读 v2 定理 4–5、备注 2–4、§7。[v2](https://arxiv.org/abs/2505.05228v2) · [期刊](https://doi.org/10.1137/25M1758817)
- Daniele Boffi, Fabio Credali, Lucia Gastaldi, *Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems*, 2024 初稿，2026 期刊版。全文核读 arXiv v2 的式 (14)–(16)、§7 命题 3–6、§8 和结论。[v2](https://arxiv.org/abs/2406.03981v2) · [期刊](https://doi.org/10.1007/s00211-026-01553-3)

## P6　圆膜压力跳的离散伪流界 / Phase-uniform spurious velocity from a discretized circular pressure jump

**A　命题。** 单位二维周期盒内半径 R<1/4 的圆膜，内外压力差 1、静止均衡。均匀 MAC 网 h=1/N，采用 R8 的 BS₄BS₃ 复合核和精确圆法向，沿圆取 M 个等弧长点，用周期梯形法传播法向力得 f。求解零均值稳态离散 Stokes，右端取 f 的零均值部分，黏度为 1。令 V(h,M) 为速度离散 L² 范数对圆心网格相位及第一个标记角的上确界。确定 M 与 h 同时细化（先取 M=N 及 M=N² 两族）时 V 的锐上、下阶，或识别阻止单幂律的子序列。

**B–C。** 精确平衡应给零流速。R8 式 (53)–(57) 给精确积分的梯度结构，§4.2 查了离散旋度、涡量与求积误差。固定 h 的周期梯形公式估计含随 h 变化的核导数；Stokes 逆还会滤去梯度并抑制高频，旋度图不能确定速度最坏阶。**O2**，须比对附录 A 对不同核的尺度估计。

**D–E。** 中高难度，个人可行性中等。可用 Fourier 投影和圆周求积混叠，难点为投影后的匹配下界；可先做一个固定核和一种细化。可选小型 FFT，无需耦合瞬态仿真。若有双参数分辨率准则，有短文潜力。精确法向是为了单独研究力求积；未主张处理任意弹性膜变形。

**F。** R8 §3 式 (53)–(57)、§4.2、§5、附录 A。

- Cole Gruninger, Boyce E. Griffith, *Composite B-Spline Regularized Delta Functions for the Immersed Boundary Method: Divergence-Free Interpolation and Gradient-Preserving Force Spreading*, 2024 初稿，2025 修订。全文核读 v4 式 (24)、(53)–(57)、§4.2、附录 A 的讨论与 §5。[v4](https://arxiv.org/abs/2408.08280v4) · [期刊](https://doi.org/10.1016/j.jcp.2025.114472)

## P7　2:1 粗细接缝的紧支撑保散核 / Compact solenoidal immersed-boundary kernels across a 2:1 seam

**A　命题。** 二维无限直角 MAC 网在 x=0 处由 h 切换至 h/2，大面的通量等于两个小面通量之和。用有限体积通量定义 D，标记代表 Stokes 流体中闭弹性线上的材料点。是否存在与 h 无关的固定模板半径 Ch 的线性插值 J，使 (i) 任意 D u=0 给出全域 C¹ 且散度为零的 Ju，(ii) 对面平均采样的仿射无散速度精确，(iii) 离接缝 Ch 外恰等于各层的 BS₄BS₃，(iv) 插值权重绝对值和一致有界？力传播取相对于面双体积和标记弧长权重的伴随。可给构造或同时满足条件的不可能性证明。在无穷远取紧支撑测试场；仿射再现作为局部矩条件。

**B–C。** 界面穿越细化边界时要同时维持连续流量和功交换。R8 式 (57) 后专门限定核支撑位置；R9 已给保散延拓和插值。以细网虚拟填充后合成核可能已经满足多数条件，尤其须核对粗侧远场精确拼接与 C¹。**O3**。

**D–E。** 中高难度。需要 MAC 离散复形、样条细化关系及边界基。可在接缝单位胞建立有限系数方程；有限模板失败不能否定所有 C。无需大型网格。个人协作可行性中等，若已有延拓直接满足四条则归入淘汰项；若需真正的新模板，则有独立方法价值。

**F。** R8 式 (24)、(57) 后讨论；R9 首页及摘要。

- Cole Gruninger, Boyce E. Griffith, *Composite B-Spline Regularized Delta Functions for the Immersed Boundary Method: Divergence-Free Interpolation and Gradient-Preserving Force Spreading*, 2024 初稿，2025 修订。全文核读 v4 式 (24)、(53)–(57)、§4.2、附录 A 的讨论与 §5。[v4](https://arxiv.org/abs/2408.08280v4) · [期刊](https://doi.org/10.1016/j.jcp.2025.114472)
- Gábor Tóth, Philip L. Roe, *Divergence- and Curl-Preserving Prolongation and Restriction Formulas*, 2002。作者版首页及摘要，未核读内部模板系数。[作者 PDF](https://websites.umich.edu/~gtoth/Papers/Toth2002_amrct.pdf)

## P8　趋于准静态时的界面应力误差 / Interface-traction error uniform in vanishing inertia

**A　命题。** 用 R6 空间连续 Robin–Robin 算法，保留 Biot 整体子步。固定正渗透率、弹性、储存、Robin 系数，在其动量方程分别把流体密度与骨架惯性系数乘 ε∈(0,1]；Darcy 阻力不变。两矩形公共平界面，外壁零流速、骨架夹紧、外部孔压为零，传输条件与 R6 式 (3.3)–(3.6) 相同。取满足连续和初始传输条件、时间三阶及空间足够光滑且相应范数对 ε 有界的解族，并用精确初始 Robin 数据。设 μ 为原文法/切向 Robin 数据。能否证明 maxₙ∥μ(tₙ)−μⁿ∥_{H⁻¹ᐟ²(Γ)}≤C_T τ，C_T 与 ε、τ 无关？若不能，给出相同准备条件下违反该界的族。μ 含应力和速度项，目标是其组合的误差。

**B–C。** 在低惯性极限，界面载荷精度关系到骨架受力。R6 备注 4.1 指出动态压力额外需要控制时间差分。定理 5.1 在 ε=0 用负范数；从端点定理得不到 (0,1] 上统一常数。R7 动态能量结果和参考文献中的锁定鲁棒性是潜在覆盖来源。**O3**。

**D–E。** 偏难。可追踪时间差分的 ε 权及界面提升算子；初始层和压力迹可能导致阶数下降。可先查现有参数鲁棒的混合估计，几乎无需计算。个人协作可行性中低；若能给出统一界或揭示初始数据还缺何种匹配条件，具有研究价值。

**F。** R6 定理 4.1、备注 4.1、§5 式 (5.12)；R7 §4。

- Aashi Dalal, Rebecca Durst, Annalisa Quaini, Ivan Yotov, *A Robin-Robin splitting method for the Stokes-Biot fluid-poroelastic structure interaction model*, 2024 预印本，2025 在线发表。全文核读 v1 式 (3.15)–(3.21)、定理 4.1–4.2、备注 4.1、定理 5.1、§8。[原文](https://arxiv.org/abs/2409.18910v1) · [期刊](https://doi.org/10.1090/mcom/4156)
- Wenlong He, Thomas Wick, Xiaohe Yue, Jiwei Zhang, Haibiao Zheng, *An unconditionally stable second-order Robin partitioned method for fluid-poroelastic structure interaction*, 2026 预印本。全文可得，核对定理 4.1、4.2 及文献表。[v1](https://arxiv.org/abs/2609.25350v1)
