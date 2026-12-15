# Quadrature error and exact cancellation on shifted non-matching periodic triangulations

**Research draft for technical review.** Results for a scalar gradient coupling block. The finite portions of the proofs come with exact arithmetic certificates.

## Abstract

We compare exact integration and one solid-cell centroid per triangle for two continuous piecewise affine spaces on the two-dimensional torus. We normalize the defect by both gradient norms. For equal diagonal orientations and at least three cells per side, the two admissible exact phases are alignment and a simultaneous half-step shift. With opposite diagonals the infimum over admissible phases and grid sizes is $3/16$, attained only at two phases on the three-by-three grid. A lower bound for arbitrarily fine grids is strictly larger. Boundary traces change the conclusion. We classify exact phases for any fixed convex combination of six consistent directional traces, including a resonance at a third-step shift. These are discrete operator statements. They do not decide convergence of a coupled fluid–structure problem.

## 1. Background and model

Gradient terms in fictitious-domain coupling can sample derivatives from a different mesh. General quadrature estimates [1] and mortar studies [2] explain why nonsmooth integrands are problematic. We examine the equal-scale case in a translation-invariant setting. Box-spline convolutions [3] underlie the exact overlaps. The Courant hat on the fluid grid corresponds, up to centering, to the directions $e_1,e_2,e_1+e_2$. Differentiation along a coordinate replaces that segment measure by the difference of its endpoint masses, leaving a parallelogram indicator. This explains the edge representation below. Bounds on the single-family $L^2$ Gramian [4, Theorem 3] address a different norm. The comparison requires a second, atomic measure for sampled gradients and a frequency-dependent combination of the two derivative directions.

Let $h=1/N$, $N\ge2$. On $\mathbb R^2/\mathbb Z^2$ take square cells of side $h$ split from southwest to northeast in the fluid grid. The solid grid is translated by $h(a,b)$, $(a,b)\in[0,1)^2$, and split either in the same direction or from northwest to southeast (opposite). Use periodic, continuous, piecewise affine real functions of mean zero in each space. For solid $\lambda$ and fluid $v$, put
$$A(\lambda,v)=\int\nabla\lambda\cdot\nabla v,\quad
Q(\lambda,v)=\sum_{T\ {\rm solid}}|T|\,\nabla\lambda|_T\cdot\nabla v(c_T),\quad
D_N=\sup_{\lambda,v\ne0}\frac{|A-Q|}{\|\nabla\lambda\|_2\|\nabla v\|_2}.$$
Here $c_T$ is the centroid and the map between domains is the identity. In the open model discard centroids on fluid edges, including vertices. With $T_3=\{1/3,2/3\}$ this discards $a$ or $b$ in $T_3$ and additionally $b-a\bmod 1$ in $T_3$ for equal orientations, or $a=b$ for opposite orientations. This follows from the two centroid coordinates in each cell. Section 5 treats separate trace models on all phases. The case $N=1$ has no nonzero test.

## 2. Assembly and Fourier reduction

Work in cell units. The horizontal component of the gradient on a triangle is the horizontal forward difference on its horizontal edge divided by $h$. Each edge supports two half cells. In the fluid grid the support of the horizontal edge based at the origin is
$$0<x<1,\quad -1<y-x<0.$$
It has area one. The solid horizontal support has the parametrization
$$x=a+r,\qquad y=\begin{cases}b+r+t-1 &\text{same},\\ b-r+t&\text{opposite},\end{cases}
\qquad 0<r,t<1.$$
Both Jacobians have absolute value one. A fluid edge has offset $(p,p+q)$ where
$$p=\lfloor a+r\rfloor,\qquad q=\begin{cases}
\lfloor b-a+t\rfloor&\text{same},\\
1+\lfloor b-a-2r+t\rfloor&\text{opposite}.
\end{cases}$$
The vertical construction interchanges the two coordinates. Periodic indices are added when they coincide. The factors $h^{-2}$ from gradients cancel the area scale.

For unit $z,w$, set $U=zw$, $X=2-z-z^{-1}$, $Y=2-w-w^{-1}$. Let $H_x$ be the integral of $U^p w^q$ over the parameter square, $B_x$ its average at the two reference centroids
$$(r,t)=(1/3,1/3),(2/3,2/3)\ \text{(same)}\quad\text{or}\quad
(1/3,2/3),(2/3,1/3)\ \text{(opposite)}.$$
Write $I_v(w)=w^{\lfloor v\rfloor}(1-\{v\}+\{v\}w)$. Integration gives
$$H_x= I_a(U) I_{b-a}(w)\quad\text{or}\quad
H_x=\int_0^1 U^{\lfloor a+r\rfloor}w I_{b-a-2r}(w)\,dr,$$
respectively. In the latter integral, cutting at $1-a$ and all $(b-a-j)/2$ in $(0,1)$ makes midpoint integration exact on each piece. Set $E_x=H_x-B_x$ and $E_y=E_x(b,a;w,z)$, swapping the trace direction too when applicable.

**Lemma 1.** Let $M=XE_x+YE_y$. Then
$$D_N=\max_{z^N=w^N=1,\ (z,w)\ne(1,1)}
\frac{|M(z,w)|}{X+Y}\le2. \tag{1}$$
As $N\to\infty$ the maximum approaches the supremum over the whole frequency torus uniformly in phase, even for the trace conventions below.

*Proof.* In both grid orientations the self stiffness is the sum of the squared horizontal and vertical differences. Thus it has eigenvalue $X+Y$ on a Fourier mode. The cross stiffness has symbol $XH_x+YH_y$ by the support calculation and the adjoint difference. The sampled one replaces $H$ by $B$. The integral of each nodal hat is $h^2$, so zero mean deletes precisely the constant. The discrete Fourier transform diagonalizes these periodic convolutions, and complexification preserves the real operator norm. Each edge multiplier has modulus at most one. Each defect is the difference of probability polynomials of uniformly bounded support, so it is $O(|1-z|+|1-w|)$ near $(1,1)$, uniformly. The normalized symbol extends by zero there and is equicontinuous away from that point by bounded degree. Approximation by the frequency grids proves the assertion. ∎

A useful interpretation is that the area law and the centroid law need only agree after applying the two directional difference operators and folding the coefficients modulo $N$. Exactness on each individual triangle is a stronger requirement.

## 3. Equal diagonals in the open model

Let $H=\{0,1/2\}$, $Z=\{(0,0),(1/2,1/2)\}$,
$s_N=2\sin(\pi\lfloor N/2\rfloor/N)$ and $g(a)=(\lfloor a+1/3\rfloor+\lfloor a+2/3\rfloor)/2$.
On either orientation the axial frequencies give
$$D_N\ge s_N\max(|a-g(a)|,|b-g(b)|),\quad s_N\ge\sqrt3. \tag{2}$$

**Theorem 1.** For equal diagonals and $N\ge3$, $D_N$ is bounded above and below by positive absolute constants times the torus maximum-norm distance to $Z$. In particular convergence to zero along refining meshes is equivalent to approach to $Z$. For $N=2$ the zero set is $H\times H$.

*Proof.* Equation (2) leaves four possible exact phases. At either point of $Z$ one of the two floors is constant and the other has its exact frequencies under the two samples. At $(1/2,0)$ the vertical defect vanishes while the horizontal defect is $-w^{-1}(U-1)(w-1)/4$ by multiplication of the two affine averages. At $z=w=e^{2\pi i/N}$ this contributes a nonzero defect for $N\ge3$. For $N=2$ each available frequency kills the product after multiplication by $X$. Swap coordinates for the last phase.

Near either exact diagonal point, work in a local lift of the torus. Integer changes of phase only reindex the grid. Centroid indices are constant, and $I_v$ is 2-Lipschitz in $v$. The horizontal change is at most $2(|\Delta a|+|\Delta b-\Delta a|)$, with the corresponding vertical bound. Equation (2) supplies the reverse estimate. Away from those neighborhoods the upper bound follows from (1). If a sequence there had vanishing defect, (2) would force a limit in $H\times H$ since neither one-sided limit at a third equals the corresponding coordinate. Both mixed points are open phases. For bounded $N$ take a constant subsequence, and for unbounded $N$ use Lemma 1 and the nonzero cubic-root frequency. Both give a contradiction. ∎

On the admissible diagonal $D_N(t,t)=s_N|t-g(t)|$ since the normalized symbol is $(t-g(t))(U-1)$. Directional constants already differ at the origin. For phase $\epsilon(\xi,\eta)$, $\epsilon\downarrow0$, put $L_b(v)=|b|(v^{\operatorname{sgn}b}-1)$. The first-order multiplier is
$$\frac{X[L_\xi(U)+L_{\eta-\xi}(w)]+Y[L_\eta(U)+L_{\xi-\eta}(z)]}{X+Y}.$$
This follows by expanding the two affine factors on the chosen rays. The product remainder is $O(\epsilon^2)$ uniformly for bounded directions, preserved by taking maximum modulus. On the full torus the coefficient for $(1,1)$ is 2, while for $(1,0)$ a primitive cubic root in both variables yields $\sqrt{21}/2$.

## 4. Opposite diagonals and the optimal uniform lower bound

**Theorem 2.** In the opposite open model
$$\inf_{N\ge3,\ (a,b)\ {\rm admissible}}D_N(a,b)=3/16.$$
Only $N=3$ with $(0,1/2)$ or $(1/2,0)$ attains it. Any minimizing sequence eventually has $N=3$ and approaches this two-point set. Moreover
$$\liminf_{N\to\infty}\inf_{(a,b)\ {\rm admissible}}D_N(a,b)\ \ge\ 1/(3\sqrt3)>3/16.$$
For $N=2$ precisely the two mixed half shifts are exact.

*Proof, a frequency slice.* By coordinate interchange let $0<\delta=b-a<1$. Take $z=w^{-1}$, $w=e^{2\pi i j/N}$. The factor $U$ is one. The two sampled $q$ values are 0 and 1. Reflection $(r,t)\mapsto(1-r,1-t)$ takes the index for the reversed shift to $-q$ almost everywhere and exchanges the centroids, so the vertical multiplier equals the horizontal one. The extreme values of $q$ are $-1,2$ with probabilities $(1-\delta)^2/4,\delta^2/4$ by triangular areas. Rotate the defect by $e^{-\pi i j/N}$ and take its real part. Both middle terms then have cosine $\cos(\pi j/N)$ and both outer terms have cosine $\cos(3\pi j/N)$. Taking absolute values gives
$$D_N\ge [1+4(\delta-1/2)^2]f(j/N),\qquad
f(x)=\tfrac12\sin^2(\pi x)\cos(\pi x),\quad 1\le j\le N/2. \tag{3}$$
The continuous maximum at $\cos(\pi x)=1/\sqrt3$ proves the refinement claim. Now $f(1/3)=3/16$ and $f(x)>3/16$ on $[2/7,1/3)$. Indeed $1/2<c=\cos(\pi x)<(\sqrt{13}-1)/4$ implies $c(1-c^2)>3/8$. The upper endpoint for $c$ follows from $\cos(2\pi/7)<0.64$ by the degree-four cosine upper bound. The interval $[2N/7,N/3]$ has length at least one for $N\ge21$. Integer testing for $3\le N\le20$ leaves only $4,5,8,11$. The eighth roots include the fourth roots.

*Proof, rigorous finite coverage.* We give the complete finite decision procedure for $N=4,5,11$. The [rational certificate](experiments/p2_phase4.py) implements it. Split $[0,1]^2$ into nine third-size squares and keep their portions with $b>a$. Each has a single open centroid stencil. For a square of side $\ell$ use its center, with the positive $\delta$ trace if on the diagonal. At every frequency the change in the normalized multiplier within that portion is at most $3\ell$. The moving $p$ floor affects a strip of width $|\Delta a|$, and the $I$ factor is 2-Lipschitz. This gives $2(|\Delta a|+|\Delta b-\Delta a|)\le3\ell$. The vertical expression satisfies the same bound and the normalization is a convex combination.

First test (2) using $17/10$ for the lower bound on $s_N$ and the distance of each constant $g$ to the corresponding coordinate interval. If this does not certify strict excess over $3/16$, form the center Laurent coefficients of $M$ by Section 2. In increasing lexicographic order test the nonzero frequency indices. Accept a leaf if one normalized modulus strictly exceeds $3/16+3\ell$. Subdivide unaccepted squares into four equal squares, again discarding empty portions. The exact counts are

| $N$ | Visited | Axial leaves | Other leaves | Maximum depth |
|---:|---:|---:|---:|---:|
|4|383|61|226|5|
|5|775|77|504|6|
|11|415|61|250|5|

For reproducibility, enclose $\pi$ by $16\arctan(1/5)-4\arctan(1/239)$ with twenty alternating terms each (error below $10^{-25}$). Round to $10^{-12}$ and evaluate sine and cosine on reduced arguments in $[-\pi,\pi]$ by Taylor polynomials through degree 36. The truncation bound $4^{37}/37!<10^{-15}$ plus the argument error and rounding to the nearest $10^{-9}$ give component error less than $e=10^{-9}$. Evaluate each monomial by its single reduced root index. The absolute coefficient sum of $M$ is at most 16, since each directional difference stencil has mass in absolute value four and each law difference at most two. The numerator modulus error is thus less than $32e$, the denominator error at most $4e$. Test the squared approximate numerator against the square of
$$(3/16+3\ell)(\widehat{X+Y}+4e)+32e$$
in exact rational arithmetic. Every leaf passes one of the two strict tests. Finitely many leaves give a positive gap for each exceptional size. This argument is a finite certificate over continuous phase regions.

*Proof, equality and limiting sequences.* At $N=3$ equation (3) forces $\delta=1/2$ if $D_3\le3/16$. From (2), interchange, simultaneous inversion and integer reindexing reduce the phase to $(t,1/2+t)$ with $0\le t\le\sqrt3/16<1/6$. At $z=w=\zeta=e^{2\pi i/3}$ the normalized multiplier is $A+B\zeta$ with
$$A=-3t^2-t/2-3/16,\qquad B=-3t^2+t/2-3/16.$$
To check this identity, the fixed cuts are $1/4,3/4$ and each moving cut remains in a single interval. Thus both coefficients have degree at most two. Substitution in Section 2 at $t=0,1/24,1/12$ gives the displayed values, also checked in the certificate. Consequently
$$|A+B\zeta|^2-(3/16)^2=3t^2(24t^2+5)/8.$$
Only $t=0$ remains. At $(1/2,0)$ integration yields $E_x=-(1+z)Y/16$ and $E_y=-(1+z)X/16$. The normalized modulus is $XY|1+z|/[8(X+Y)]$. Its maximum on cubic roots is $3/16$, and on second roots it vanishes. Equation (2) excludes every other open phase at $N=2$ except the swapped point.

The remaining sizes either have a strict witness in $[2/7,1/3)$ or contain all cubic roots. For multiples of three larger than three, $D_N\ge D_3$ and the mixed point allows $X=3,Y>3$, giving strict excess. In a minimizing sequence (3) excludes unbounded sizes. On a fixed multiple of three, approaching equality forces $\delta\to1/2$ and (2) keeps phase limits off the excluded lines. Continuity there forces a mixed point by the cubic calculation, where the extra frequency excludes all larger multiples. This proves the asserted near-minimizer classification. ∎

## 5. Traces on edges and vertices

The following models fill the excluded phases. The one-sided model evaluates at an infinitesimal shift of all centroids in one direction transverse to the fluid edges. The arithmetic model averages the two incident triangles on an open edge and the six incident triangles at a vertex. More generally take common nonnegative weights $\lambda_1,\ldots,\lambda_6$ of sum one on the directional traces
$$(2,1),(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1)$$
in this order. A unit mass gives the one-sided model, equal masses the arithmetic one. The direction is shared across both components and all centroids. This restriction matters at multiple simultaneous contacts.

Put $p_x=\lambda_1+\lambda_2+\lambda_6$, $p_y=\lambda_1+\lambda_2+\lambda_3$, $q_d=\lambda_2+\lambda_3+\lambda_4$. These are the positive trace weights for $x,y,y-x$. Let $h_3(1/3)=2/3$, $h_3(2/3)=1/3$, and
$$C_j=H\cup\{t\in T_3:p_j=h_3(t)\},\quad j=x,y.$$
Write $\sigma$ for interchange of the first and last groups of three weights,
$L=(4,4,4,1,1,4)/18$ and $V=(-1,1,0,-1,1,0)/18$.

**Theorem 3.** For $N\ge3$ all exact phases are of the form $(t,t)$. The following list is necessary and sufficient.

* For $t\in H$ equal diagonals are exact for every weight. Opposite diagonals are exact iff $q_d=1/2$.
* For $t\in T_3$ equal diagonals require and suffice that $p_x=p_y=h_3(t)$. For opposite diagonals set $\mu=\lambda$ at $1/3$ and $\mu=\sigma\lambda$ at $2/3$. Exactness requires and suffices that $\mu=L$ for $N\ge4$, or $\mu=L+uV$ with $-1\le u\le1$ for $N=3$.

For $N=2$, the opposite zero set is $C_x\times C_y$. Equal diagonals require membership in this product and the following additional tests. Both coordinates in $H$ or equal coordinates in $T_3$ pass. A third paired with a half fails. For $a\in T_3,b=0$ require $\lambda_2=\lambda_5$. For $a=0,b\in T_3$ require $\lambda_1=\lambda_4$. For two different thirds require $\lambda_2-\lambda_5=h_3(a)-h_3(b)$.

*Proof.* At $a=1/3,2/3$ the right-cell sample masses become $p_x/2,(1+p_x)/2$, respectively. Equating them to $a$ in the axial test and doing the same vertically gives $C_x\times C_y$. This reduces the classification to sixteen rational pairs before weight restrictions.

Here is an exact elimination proof with [executable details](experiments/p2_phase4.py). For each direction $j$ form $M_j$ by Section 2. At an integer tie in the horizontal sampler replace the floor by that integer minus one when the corresponding directional component $d_x$ or $d_y-d_x$ is negative. In the vertical sampler interchange coordinates. The equations are
$$\sum_j\lambda_j=1,\qquad
\sum_j\lambda_j\sum_{(i,k)\equiv(u,v)\bmod N}[z^iw^k]M_j=0 \quad(0\le u,v<N).$$
They are equivalent to exactness by finite Fourier inversion, since the missing constant frequency is automatically zero. For these sixteen pairs the nonzero Laurent coefficients have both exponents in $\{-1,0,1,2\}$, verified before folding. Only $N=2,3,4$ need be checked. For each orientation, pair and size, reduce the augmented rows over the rationals, dividing by each first nonzero pivot and clearing that column in all other rows. The 96 reductions either give an inconsistent row or a forced negative weight for excluded cases, or precisely the row space of the listed equations. To encode the line $L+uV$ eliminate $u$ by $V_1(\mu_j-L_j)=V_j(\mu_1-L_1)$ for $j>1$. For $N\ge4$ add $\mu_1=L_1$. In particular at the opposite $N=3$ first third, the reduced constraints can be written as
$$18\lambda_3=18\lambda_6=4,\quad 18(\lambda_1+\lambda_5)=5,\quad
18(\lambda_2-\lambda_5)=3,\quad 18(\lambda_4+\lambda_5)=2.$$
Nonnegativity gives exactly the stated interval. The certificate compares the augmented row spaces directly for all cases. ∎

**Consequences and continuity.** At either diagonal half-grid point in the opposite model the two open traces are negatives of each other. Indeed at zero the horizontal area law is $(2+w+w^{-1})/4$ and the two samples are $(1+w^{\pm1})/2$. At the half shift the area law is $(1+z)(1+w)/4$ and the samples are $w(1+z)/2$ and $(1+z)/2$. Interchange the coordinates and the sides for the vertical component. Thus the weighted value has norm $|2q_d-1|D_+$ where $D_+$ is the one-sided limiting norm. A single trace preserves the sharp open lower bound by passage to a limit. Equal averaging produces zero and a jump in the norm for $N\ge3$. The strictly positive nonuniform weights $L$ also make the opposite first third exact, unlike arithmetic averaging. In the equal model along the diagonal, the open one-sided norm limits at $1/3$ are $s_N/3,s_N/6$. When $p_x=p_y=p$ the value at contact is $s_N|1/3-p/2|$. More generally at a boundary point take the convex combination of adjacent one-sided **matrices** before taking the norm. Continuity of the norm holds exactly when the resulting value and all adjacent stratum limits coincide, calculable by (1).

For each fixed weight vector the opposite model on all phases and $N\ge3$ has a uniform positive lower bound iff $q_d\ne1/2$. To see sufficiency, suppose defects tend to zero. Take a convergent phase subsequence on one fixed stratum, with constant $N$ or $N\to\infty$. In the latter case Lemma 1 forces the limiting Laurent polynomial to vanish, hence also to vanish at size four. Open strata are excluded by Theorem 2. For a limit interior to the same stratum, use Theorem 3 and the fact that every listed opposite resonance has $q_d=1/2$. On an open boundary line approaching an intersection, the limiting directional rule is a mixture of at most two adjacent sectors, since displacement along the line precedes the infinitesimal trace. No third-step resonance has this support. At the two diagonal half-grid points only one diagonal contact line is present and the limiting weight remains $q_d$. This excludes all possibilities. Necessity follows from the half-grid points. No lower bound uniform in the weights persists as $q_d\to1/2$.

## 6. Checks, scope and further questions

The [independent assembly](experiments/p2_triangles.py) clips physical triangles by half-planes, integrates polygon areas and locates perturbed centroids. In 228 rational tests the unwrapped defect stencils agree coefficient by coefficient with Section 2. The [reproduction notes](experiments/README.md) separate these checks from the finite certificates used in Theorems 2 and 3.

The asymptotically optimal opposite constant remains unknown. Spatially varying trace weights and unequal grid scales require new arguments. Even an order-one defect over all unit discrete functions may be compatible with small errors on fixed smooth fields. An inference for a full saddle-point system would require stability, approximation and error propagation estimates.

## References

1. D. Boffi, F. Credali and L. Gastaldi, [Quadrature error estimates on non-matching grids in a fictitious domain framework for fluid–structure interaction problems](https://arxiv.org/abs/2406.03981v2), §7, Propositions 4 and 6, [journal record](https://doi.org/10.1007/s00211-026-01553-3).
2. E. Brivadis, A. Buffa, B. Wohlmuth and L. Wunderlich, [The Influence of Quadrature Errors on Isogeometric Mortar Methods](https://arxiv.org/abs/1504.05390), 2015 preprint, §§3–4.
3. M. Kim and J. Peters, [A Practical Box Spline Compendium](https://arxiv.org/abs/2304.04799), 2023 preprint, direction sets and convolution, Figure 4.

4. A. Goujon, J. Campos and M. Unser, [Stable parameterization of continuous and piecewise-linear functions](https://arxiv.org/abs/2203.05261), §5.1 and Theorem 3, [Applied and Computational Harmonic Analysis 67 (2023), 101581](https://doi.org/10.1016/j.acha.2023.101581).

**AI disclosure.** The human organizer set the questions and limits. ChatGPT participated in planning and review. Codex developed proofs, computed the certificates, checked related literature and drafted the manuscript. This is an AI-assisted draft awaiting human technical review. Priority is unconfirmed.
