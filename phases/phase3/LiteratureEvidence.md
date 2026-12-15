# 第三阶段的文献核对

日期 2026-12-07。复用了前期已读取的原算法、非匹配求积估计与引用记录。本次按实际新增定理查找前例，检索限制在公开学术来源。下表所说的正文片段均只据实际看到的部分，不作全文排除性结论。

## P3

|来源与访问层级|与新结果的具体关系|
|---|---|
|G. Gigante, C. Vergara, *On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction*, 预印本 2019；*Computers & Mathematics with Applications* 96 (2021), 109–119。继承已取全文的 arXiv §§2–3；本轮重新检索出版商 PDF 入口、作者机构库及公开索引。[预印本](https://arxiv.org/abs/1905.06593) · [期刊](https://doi.org/10.1016/j.camwa.2021.05.012) · [机构记录](https://hdl.handle.net/11311/1176509)|能核实期刊摘要仍以充分稳定/失稳条件为主，机构将出版版本标为受限访问。没有取得可逐页对读的终稿。因此**不能确认两版全部数学差异，也不能以摘要排除附带定理**。本文对象锁定为可复核的原算法 (2.4)–(2.5)。|
|M. A. Fernández, J. Mullaert, M. Vidrascu, *Explicit Robin–Neumann schemes for the coupling of incompressible fluids with thin-walled structures*, 2013，期刊摘要与方法介绍；同作者 *Generalized Robin–Neumann explicit coupling schemes for incompressible fluid-structure interaction: Stability analysis and numerics*, 2014，期刊记录及作者研究海报的定理 1、2 和算法段落。[薄壁论文](https://www.sciencedirect.com/science/article/pii/S0045782513002478) · [推广论文](https://doi.org/10.1002/nme.4785) · [技术海报](https://project.inria.fr/exifsi/files/2014/04/poster.pdf)|针对流固显式分裂的能量估计和可处理附加质量的算法已有成熟先例。其关键分裂用隐式固体惯性、显式弹性等，海报还讨论质量集中的广义 Robin 算子。未见对象被化为本题的两层错位加速度历史或相同四次放大式。不能把“首次为 Robin–Neumann 建立能量界”作为贡献。|
|J. C. Strikwerda, B. A. Wade, *A survey of the Kreiss matrix theorem for power bounded families of matrices and its extensions*, 1997, Banach Center Publications 38, 339–360。书目信息与正文 §1 的判据概述。[出版记录](https://doi.org/10.4064/-38-1-339-360) · [正文](https://bibliotekanauki.pl/articles/1358693.pdf)|固定维数矩阵族的一致幂有界性、预解式条件及其等价判据是经典理论。谱投影有界或能量等价常数一致是要检查的假设；同一开单位圆根结论本身不给一致性。|
|D. E. Mansour, *Numerical Analysis of Partial Differential Equations on Evolving Surfaces*, 2013，博士论文，核对 leapfrog 分析中 CFL (12.11) 与修正能量的正文片段。[大学存档](https://hdl.handle.net/10900/49925)|有安全余量的 leapfrog 能量估计是先例。对本题的真空二阶子块还可直接写出修正能量，因此单以端点退化或平方根指数申报创新不合适。|
|F. Regazzoni, *Stabilization of loosely coupled schemes for 0D–3D fluid–structure interaction problems with application to cardiovascular modelling*, 2025, *Numerische Mathematik* 157, 249–306。期刊在线正文中关于零稳定、绝对稳定和迭代 Jacobian 的段落。[正文](https://doi.org/10.1007/s00211-025-01452-z)|区分有限时间和长时间及研究 Robin 接口稳定已有先例。其流量/体积耦合的 0D–3D 放大算子与本问题的无黏正弦通道不同。|
|G. Gigante, C. Vergara, *On the Choice of Interface Parameters in Robin–Robin Loosely Coupled Schemes for Fluid–Structure Interaction*, 2021，复用上阶段核对的 §3；F. Renzi, C. Vergara, *A Stable Loosely-Coupled Dirichlet-Neumann Scheme for Fluid-Structure Interaction with Large Added-Mass*, 2026，在线正文中 (15)、命题 3 与 BDF1 的说明。[参数选择](https://doi.org/10.3390/fluids6060213) · [DN 算法](https://doi.org/10.1007/s10915-026-03327-3)|前者在隐式迭代缩减因子上优化参数，后者以 Jury 检验分析另一个低耦合 DN 格式。二者都值得作选参/模态方法先例，但未从已核读处得到原算法的全谱瞬态常数或弦条件逆向构造。|

检索组合含 Robin–Neumann uniform stability、partitioned added mass energy、optimized Robin parameter、power boundedness、non-normality、transient growth、CFL 和 eigenprojection。筛选同名技术时比较的是接口惯性在哪个子步、结构时间层、所优化的算子和对频率的量词。

## P2

|来源与访问层级|与新结果的具体关系|
|---|---|
|D. Boffi, F. Credali, L. Gastaldi, *Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems*, 2024 预印本，2026 期刊版，复用 v2 全文 §7 命题 4、6。[预印本](https://arxiv.org/abs/2406.03981v2) · [期刊](https://doi.org/10.1007/s00211-026-01553-3)|有一般网格比上界。相同网格比下，无法据此推出两种对角方向具有不同零集，也无法推出对任意错位的一致正下界。|
|H. Prautzsch, W. Boehm, *Box Splines*，查作者 PDF 中开头逐次卷积定义与光滑性章节；M. Kim, J. Peters, *A Practical Box Spline Compendium*, arXiv 2023，核对摘要与书目信息。[章节](https://geom.ivd.kit.edu/downloads/pubs/pub-boehm-prautzsch_2002a.pdf) · [综述](https://arxiv.org/abs/2304.04799)|平行四边形指示函数与方向卷积提供本题面积权重的天然表示。它们能机械构造重叠符号。核读范围内没有同时比较固体两点重心分布及离散梯度加权后的消失条件。|
|A. Goujon, J. Campos, M. Unser, *Stable parameterization of continuous and piecewise-linear functions*, 2023，沿用定理 3 及 Fourier–Gramian 段落；E. Brivadis 等，*The Influence of Quadrature Errors on Isogeometric Mortar Methods*, 2015，沿用正文 §§3–4。[线性样条](https://doi.org/10.1016/j.acha.2023.101581) · [mortar](https://arxiv.org/abs/1504.05390)|前者处理平移基的 $L^2$ Riesz 界；后者处理单侧网格对迹函数和乘子积分的影响。其方法启发了这里的优先权检验，所述定理没有现成给出两种剖分的精确相位结论。|

检索组合含 opposite diagonal triangulations、shifted triangular meshes、cross-grid stiffness、barycentric quadrature、box spline derivative correlations、non-matching Galerkin、mortar、linear box spline 与 grid shift。早期非匹配单元会议文集、未公开学位论文和以信号处理术语表述的求积公式未穷尽。两点零集的优先权仍待样条研究者按实际算子核查。
