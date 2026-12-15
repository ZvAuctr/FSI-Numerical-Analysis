# 文献证据与访问边界

第四阶段定向复核。仅在已看到具体内容时引用公式或定理。可取得 PDF 表示可检索全文，实际核读范围列在各条。延续前期的证据明确标为沿用。下列判断都不构成优先权认定。

## P3

1. **G. Gigante, C. Vergara**. [On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction](https://arxiv.org/abs/1905.06593), 2019，[期刊 DOI](https://doi.org/10.1016/j.camwa.2021.05.012)，Computers & Mathematics with Applications 96 (2021), 109–119。预印本全文可用，复核 §2 的流体、结构和时间层，(3.1)–(3.6) 的速度校正、附加质量和递推，命题 1、定理 2、§3.4 (3.16)–(3.18) 及引理 1。原文的充分失稳条件与翻转支有实质交集，小时间步稳定性及步长与网格的限制已有先例。本文沿用其零外压、正弦模态，另显式规定相容势流初始化。OpenAlex、Semantic Scholar 引用题录和[机构条目](https://hdl.handle.net/11311/1176509)未提供可完成逐页对读的终稿。出版社和机构下载受限。**终稿与预印本的全部差异未知**。
2. **E. Burman, R. Durst, M. A. Fernández, J. Guzmán**. [Fully discrete loosely coupled Robin-Robin scheme for incompressible fluid–structure interaction: stability and error analysis](https://arxiv.org/abs/2007.03846)，2020，[Numerische Mathematik (2022)](https://doi.org/10.1007/s00211-022-01295-y)。本次取得预印本全文，核读引理 3.1、算法 2 相关误差定理 4.5、§5.2。误差上界显式带参数，§5.2 指出一项量级 $(\alpha^{-1}+\alpha)\sqrt{\Delta t}$。其双 Robin 分裂、离散变量和结构推进均不同。把本题的 $\alpha\asymp1/\tau$ 代入该项不会得到消失的界，也不能证明本模型不收敛。
3. **M. A. Fernández, J. Mullaert, M. Vidrascu**. [Generalized Robin–Neumann explicit coupling schemes for incompressible fluid-structure interaction: Stability analysis and numerics](https://doi.org/10.1002/nme.4785)，2014。此次核对题录，沿用第三阶段的摘要及[作者海报](https://project.inria.fr/exifsi/files/2014/04/poster.pdf)算法和定理 1、2。隐式惯性与显式弹性分裂有稳定性理论。未取得论文全文供全定理比对。
4. **J. C. Strikwerda, B. A. Wade**. [A survey of the Kreiss matrix theorem for power bounded families of matrices and its extensions](https://doi.org/10.4064/-38-1-339-360)，1997，339–360。沿用 §1 概述，固定维数中族的一致幂界可用预解式控制。界常数必须一致，单个四阶矩阵严格稳定不足以完成此步。
5. **D. E. Mansour**. [Numerical Analysis of Partial Differential Equations on Evolving Surfaces](https://hdl.handle.net/10900/49925)，2013。沿用第三阶段阅读的 leapfrog CFL 条件 (12.11) 及修正能量片段。其波动问题提示安全余量和交叉项的经典作用。本次未逐章阅读。
6. **P. Brenner, V. Thomée**. [On Rational Approximations of Semigroups](https://doi.org/10.1137/0716051)，SIAM J. Numer. Anal. 16 (1979), 683–694。**M. Kovács**. [On the convergence of rational approximations of semigroups on intermediate spaces](https://doi.org/10.1090/S0025-5718-06-01905-3)，Math. Comp. 76 (2007), 273–286。此次核对 Crossref 及 OpenAlex 题录、摘要。后者 AMS 全文请求返回 403。前者涉及 $r(hA)^n$ 对半群的逼近，后者涉及中间空间和锐性。它们使正则性插值本身的原创性很弱。尚未验证相关推广能否覆盖四状态到两状态的变化、截断依赖启动与临界放大。
7. **G. Gigante, C. Vergara**. [On the Choice of Interface Parameters in Robin–Robin Loosely Coupled Schemes for Fluid–Structure Interaction](https://doi.org/10.3390/fluids6060213)，2021。沿用 §3，另核对题录。选参所优化的迭代缩减因子与一步显式推进的最大严格稳定步长不同。

## P2

8. **D. Boffi, F. Credali, L. Gastaldi**. [Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems](https://arxiv.org/abs/2406.03981v2)，2024 预印本，[2026 期刊记录](https://doi.org/10.1007/s00211-026-01553-3)。预印本全文可用，复核 §7 命题 4 式 (50)、命题 6 式 (62) 和 §10。梯度项界含 $h_B^{1/2}|\log h_{\min}^B|+h_B/h_\Omega$。固定尺度比 1 时该上界不趋零，既允许精确相位也允许正误差。命题 6 另含零阶块。本文没有从局部模型反驳其系统结论。
9. **E. Brivadis, A. Buffa, B. Wohlmuth, L. Wunderlich**. [The Influence of Quadrature Errors on Isogeometric Mortar Methods](https://arxiv.org/abs/1504.05390)，2015。预印本全文可用，沿用 §§3–4 并核对定理 1 的前提。非匹配界面单侧求积与乘子误差有明确先例。该文的迹空间、样条离散与这里的二维体积分和两侧梯度归一化不同。
10. **M. Kim, J. Peters**. [A Practical Box Spline Compendium](https://arxiv.org/abs/2304.04799)，2023。此次取得预印本全文，核读图 4 前后卷积定义、式 (2) 和分片多项式性质。方向矩阵 $(e_1,e_2,e_1+e_2)$ 对应线性三向样条。平行四边形交叠可由两个指示函数卷积计算，精确积分这一半有现成工具。
11. **A. Goujon, J. Campos, M. Unser**. [Stable parameterization of continuous and piecewise-linear functions](https://arxiv.org/abs/2203.05261)，[Appl. Comput. Harmon. Anal. 67 (2023), 101581](https://doi.org/10.1016/j.acha.2023.101581)。此次取得预印本全文，复核 §5.1、定理 3 与 Fourier–Gramian 证明段。线性样条平移族的 $L^2$ Riesz 界与双网格导数交叉项不同。其符号化方法有直接先例。

## 检索边界

实际查阅了早期保存的文章文本、公开预印本、Crossref、OpenAlex 和原算法的部分引用题录。定向组合包括 Robin–Neumann、thin structure、parameter、stability、convergence、leapfrog、low regularity、rational approximation、box spline Gramian、mortar、nonmatching gradient。部分关键词请求返回 HTTP 429，未把这些请求计为有效查新。全文检索未覆盖所有商业数据库、早期会议文集、学位论文或不同语言版本。判别等价性的具体条件见[原创性审查](NoveltyReview.md)。
