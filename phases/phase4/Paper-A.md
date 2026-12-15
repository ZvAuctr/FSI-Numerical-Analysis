# Exact stability thresholds, modified energy and sharp convergence criteria for an explicit Robin–Neumann FSI scheme

**Research draft for technical review.** Homogeneous linear potential flow, sine truncation and exact sampled histories. No claim of priority or peer review.

## Abstract

We study the explicit time splitting of Gigante and Vergara in a channel. At fixed Robin coefficient the sharp large-cutoff step is proportional to the inverse square of the number of modes. Optimizing the coefficient permits the inverse first power. An endpoint criterion determines when only the lowest and highest modes can obstruct stability. At a fixed fraction of the optimized threshold we exhibit a finite polynomial modified energy and obtain strong convergence for each finite-energy datum. On a weighted scale of data of order $q$, the sharp error exponent with synchronous backward velocity is $\min(1,2q/3)$. At closing safety margins a defective pair near $-1$ changes the result. A necessary and sufficient condition for convergence for every fixed datum distinguishes bounded amplification after weighting from amplification tending to zero. The necessity proof constructs one fixed displacement for each failing cutoff sequence.

## 1. Setting and prior results

Gigante and Vergara [1, §§2–3] derive a displacement recurrence and sufficient instability and small-step stability conditions. Their analysis supplies the algorithm, added mass and mode polynomial. Other splittings treat interface inertia differently [2,3]. Their energy estimates motivate a direct check of the present time levels. Power bounds for fixed-size matrix families are classical [4]. The question here is which bounds persist in the physical variables, and what they imply for convergence when the Robin parameter grows with resolution.

Rates on intermediate data spaces have classical precedents in rational semigroup approximation [5,6]. Here the sampled startup maps two continuous data components to four numerical ones, and the observation map also depends on the time step. We derive the needed modal comparison directly. We make no priority claim for regularity interpolation, the leapfrog phase expansion or the use of a Stein equation. In particular, in dimensional variables the flip test $A<0$ reads
$$m<\frac{\alpha\tau(4a+K\tau^2)}{4\alpha\tau+16a},$$
recovering the sufficient instability test of [1, Proposition 1] upon maximizing the right side over the retained modes.

Take a channel $(0,L)\times(0,H)$ with positive fluid density $\rho$, impermeable bottom, zero pressure at the ends, and a pinned top wall of mass per unit area $m$, tension $\psi$ and restoring coefficient $\beta$, all positive. Use the potential velocity field corresponding to the normal wall data, excluding independent stationary velocity components. The equations are
$$\rho U_t+\nabla p=0,\quad \nabla\cdot U=0,\quad (U\cdot e_y)|_{\rm top}=\eta_t,\qquad
m\eta_{tt}+\beta\eta-\psi\eta_{xx}=p|_{\rm top}.$$
For orthonormal sine modes $k_i=i\pi/L$, the harmonic potential for unit normal velocity is the normalized sine times $\cosh(k_i y)/(k_i\sinh(k_i H))$. Its trace gives $a_i=\rho\coth(k_iH)/k_i$ after multiplication by $\rho$. Green's formula gives fluid kinetic energy $a_i|u_i|^2/2$ for a trace $u_i$. Thus $K_i=\beta+\psi k_i^2$, $p_i=-a_i\dot u_i$, $u_i=\dot\eta_i$ and $(m+a_i)\ddot\eta_i+K_i\eta_i=0$.

Suppress $i$. With $D^-$ the backward difference divided by $\tau$ and $D_c^2$ the centered second difference divided by $\tau^2$, the two substeps are
$$p_n=-aD^-u_n,\qquad p_n-\alpha u_n=-\alpha D^-\eta_n+m(D^-)^2\eta_n+K\eta_n,\qquad
mD_c^2\eta_n+K\eta_n=p_n.$$
Here $\alpha>0$ has units of mass per area per time. Put $\omega=\sqrt{K/m}$, $r=a/m$, $d=\omega\tau$, $g=\gamma=\alpha\tau/m$. The last three are dimensionless. The extended state $X=(x,v,f,w)=(\omega\eta_n,D^-\eta_n,\sqrt r\,u_{n-1},D^-\eta_{n-1})$ has velocity units. In this state $G X=X'$ is given by
$$f'=\frac{r f+\sqrt r[(g-1)v+w-dx]}{r+g},\qquad
v'=v-dx+\sqrt r(f-f'),\qquad x'=x+dv',\qquad w'=v. \tag{1}$$
These follow by solving the first two equations and inserting the pressure into the third. In particular $u_n=v+(v'-2v+w)/g$. The stored history is relevant even if only the first three outputs are observed. The physical output alone cannot control arbitrary initial histories since $(0,0,0,w)$ can generate nonzero outputs in one step.

## 2. Exact thresholds

**Proposition 1.** For $r,d,g>0$, strict Schur stability is equivalent to
$$A=4-4r-d^2+16r/g>0,\qquad d^2<4,\qquad d^2<g.$$

*Proof.* Substituting the velocity identity into the fluid equation, or expanding $(1+r/g)\det(zI-G)$, gives
$$F(z)=z^2(z-1)^2+d^2z^3+rz(z-1)^2+(r/g)(z-1)^4.$$
Its constant and leading coefficients are nonzero. $F(1)=d^2$ and $F(-1)=A$. With $z=(1+y)/(1-y)$ the transformed polynomial $(1-y)^4 F(z)$ has descending coefficients
$$A,\quad B=8-2d^2,\quad C=4(1+r),\quad D=2d^2,\quad E=d^2.$$
The change maps the open disk to the left half-plane. A stable polynomial requires $A>0$ (positive constant and real Hurwitz factors). The quartic Hurwitz determinants after $B$ are $\Delta_2=BC-AD$, $\Delta_3=D\Delta_2-B^2E=64d^2r(1-d^2/g)$ and $E\Delta_3$. Positivity of $\Delta_3$ forces $\Delta_2>0$. This proves both directions. At degree loss $A=0$ the omitted point $-1$ is a root. ∎

**First boundary.** Write $t_c=2/\omega$, $t_R=\alpha/K$, $t_0=4m/\alpha$ and let $t_\pi$ denote the unique positive zero of $A(\tau)$, strictly decreasing from positive infinity to negative infinity. Since $t_R t_0=t_c^2$ and $A=4-d^2-4r(1-t_0/\tau)$, the following cases exhaust the first loss of strict stability.

* If $\alpha<2m\omega$, then $t_R<t_c<t_\pi$. At $t_R$ the factorization is $[(z-1)^2+d^2z][z^2+(r/d^2)(z-1)^2]$. The first factor gives a simple unit pair, the second has roots of modulus $\sqrt{r/(r+d^2)}<1$.
* If $\alpha>2m\omega$, then $t_0<t_\pi<t_c<t_R$. At $t_\pi$ the transformed cubic is Hurwitz since $B,C,D,E>0$ and $CD-BE>0$. The lost fourth degree gives a simple $-1$.
* Equality makes all four times coincide. The factorization above has a double root at $-1$. Its geometric multiplicity is one by the explicit nilpotent below.

All three inequalities are upper step restrictions. There is no re-entry. Simple unit roots allow bounded powers at a fixed parameter. The double root at the optimum does not.

**Proposition 2.** Among modes $1,\ldots,N$ of this channel only the endpoints can lose strict stability first. If $K_N\ge\alpha^2/(4m)$ the highest mode alone attains the threshold $\tau_N=\alpha/K_N$. Otherwise $\tau_N=\min(t_{\pi,1},t_{\pi,N})$. For $N=1$ there is just one endpoint.

*Proof.* In the first case the top time is at most $t_0$. Every lower mode then satisfies all three strict inequalities, and the strict inequalities persist at earlier times. In the second case every first loss is a flip, at $\tau>t_0$ with
$$\tau^2K_i+4(1-t_0/\tau)a_i=4m.$$
The left hand side increases strictly with $\tau$. At fixed $\tau>t_0$ it is strictly convex in $k_i$ since $1/k$ and $\coth(kH)$ are positive, decreasing and convex, and $K$ is strictly convex. This excludes the interior. ∎

For $m=1,\alpha=16,L=\pi,H=(\log 2)/2,\rho=1/2,\beta=1,\psi=1/4,N=2$, the two values of $A(1)$ are $-7/4,3/4$. The lowest mode loses stability first. As $\rho\downarrow0$ the flip thresholds approach $2/\omega_i$ in the opposite order, so a tie occurs at a positive density. At fixed $\alpha$ the exact formula eventually yields $\tau_N\sim\alpha L^2/(\psi\pi^2 N^2)$. Maximization over $\alpha$ gives the unique maximizer $\alpha_N=2m\omega_N$ and threshold $2/\omega_N\sim2L\sqrt{m/\psi}/(\pi N)$. Indeed the top mode alone bounds the step strictly below this value at every other coefficient.

**Discrete variant.** Assume the same recurrence in a common orthonormal eigenbasis, scalar wall mass, strictly increasing $K_i$, decreasing (possibly nonstrict) positive $a_i$ with $a_1>a_N$. An endpoint always attains the first threshold for every $m,\alpha>0$ iff each interior point $(K_i,a_i)$ lies on or below the endpoint chord. Only endpoints can attain it for all these parameters iff the inequalities are strict. Sufficiency follows from the affine flip test and the first case of Proposition 2. For necessity set $\lambda=(K_N-K_1)/(a_1-a_N)$, choose $t>0$ with $\lambda t^2<4$, and put $t_0=t(1-\lambda t^2/4)$, $m=t^2(K_1+\lambda a_1)/4$, $\alpha=4m/t_0$. Now $\alpha^2/(4m)>K_N$ and both endpoints attain the flip equation at $t$. Points on the chord tie, and points above it fail earlier. For example $K=(1,2,3)$, $a=(3,5/2,1)$, $m=1,\alpha=16/3$ gives a strictly earlier interior failure. The argument requires simultaneous diagonalization.

## 3. Uniform stability at fixed safety

In the sequel $\alpha=\alpha_N$, $\tau=2s/\omega_N$, $0<s<1$, so $g=4s$ and $0<d\le2s$. The energy below gives a bound on every power of (1) independent of $i,N$ at fixed $s$ and $0<r\le R$. The bound also holds on $s_0\le s\le1,\ 0\le d\le\min(2s,2-\delta)$ for $s_0,\delta>0$. Indeed the same proof applies on this compact set because $g-d^2$ and $4-d^2$ are bounded away from zero, and interior positive $r,d$ remain strictly stable even at $s=1$ away from $d=2$.

### A finite modal energy with three physical loss terms

Use $g=\gamma=4s$, $d=\tau\omega$, $r=a/m$. In the energy-scaled coordinates $X=(x,v,\sqrt r\,u,w)$, let
$$\mathcal D(X)=r d^2 x^2+r(u-v)^2+[w-(1-d^2)v-dx]^2. \tag{E1}$$
The second term measures interface slip between the stored time layers. The third is the defect in the previous *vacuum* wall momentum balance $v-w=-d(x-dv)$. The first measures the displacement of an added-mass-bearing oscillator, scaled by its grid frequency. These are the losses of a **modified numerical energy**, not physical viscous dissipation.

**Theorem E.** For fixed $0<s<1$, $0<r\le R$ and $0<d\le2s$, the following explicit symmetric quadratic form obeys an exact balance:
$$ \mathcal E(Y)=\tfrac m2 Y^\top P(r,g,d)Y,\qquad
 \mathcal E(Y')-\mathcal E(Y)=-\tfrac m2 K_0\,\mathcal D(X),\quad Y=(x,v,u,w),$$
$$K_0=g^2(g-d^2)\,[g(4-d^2)+4r(4-g)].$$
There exist constants $c,C>0$ depending on $s,R$ such that $cm\|X\|^2\le\mathcal E(Y)\le Cm\|X\|^2$. The matrix $P$ is polynomial in $(r,g,d)$; neither spectral projections nor an infinite series are required to evaluate it. Exact coefficients are provided with the code. With the factor $K_0$ removed from both energy and loss, the equivalence still holds. No estimate uniform as $s\to1$ is asserted.

**Compact specification of all coefficients.** In raw velocity coordinates write $B=(r+g)G_{\rm raw}$, using the following four scalar assignments:
$$ u'=[ru+(g-1)v+w-dx]/(r+g),\quad
 v'=v-dx+r(u-u'),\quad x'=x+dv',\quad w'=v.$$
Let $E^{ij}$ be the symmetric unit matrix with ones at $(i,j),(j,i)$ (one on the diagonal); order pairs lexicographically $1\le i\le j\le4$. Define the $10$ by $10$ polynomial matrix $A$ by columns, taking the upper triangular entries of $(r+g)^2 E^{ij}-B^\top E^{ij}B$. If $Q$ represents (E1) on $Y$, put $b=(r+g)^2\operatorname{upper}(Q)$. Then
$$P_{ij}=K_0\,\det A_{ij}(b)/\det A,$$
where $A_{ij}(b)$ replaces the indicated column by $b$. Use the polynomial continuation on boundary faces. This determinant expression specifies the cross terms without a long list. The [supplied sparse table](experiments/energy_coefficients.json) contains the expanded coefficients of $P$ in the physical raw variables; it is directly evaluable without any determinant. Raw $u$ is only used for this polynomial representation. The uniform norm uses $\sqrt r\,u$.

**Proof and finite algebra certificate.** In the open stable region the Stein map is invertible, since products of eigenvalues of $G$ have modulus less than one. Cramer's formula gives the balance by multiplication. The following polynomial identities are used to verify pole cancellation and positivity at boundary faces. They provide a finite reproducible algebra step and also an alternative way to check the bound without estimating eigenvector conditioning.

1. Use the same formula for $P_0$ with the single loss $Q_0=r d^2e_1 e_1^\top$. Both $P,P_0$ have integer polynomial entries. Every entry involving coordinate $u$ is divisible by $r$. In particular the matrices in $X$ coordinates are continuous functions of $\sqrt r,d$ down to $r=d=0$, for fixed $g>0$.
2. Write $Y_0=(x,v,v,v)$, $Y_v=(x,v,0,(1-d^2)v+dx)$. The restrictions of $P_0/K_0$ satisfy
$$Y_0^\top (P_0/K_0)|_{d=0}Y_0=\tfrac12(1+r)^2[x^2+(1+r)v^2],$$
$$Y_v^\top(P_0/K_0)|_{r=0}Y_v=
 {2g\over(g-d^2)(4-d^2)}(x^2+v^2-dxv).$$
For clarity, these identities can be reproduced by forming the ten columns above, doing fraction-free elimination for $Q,Q_0$, and cancelling the common scalar denominator *before* setting $d$ or $r$ to zero. Verify each candidate by expanding $(r+g)^2P-B^\top P B-(r+g)^2K_0Q$; all coefficients vanish. Repeat with $P_0$, substitute the two vectors, and expand after clearing the displayed positive denominators. The [exact script](experiments/p3_energy.py) performs these operations over integer/rational polynomial rings, including the entry divisibility checks. No numerical positivity test is used.

3. On the strict interior the usual telescoping identity and decay of $G^j$ give $P\ge P_0\ge0$ and $P\ge K_0 Q$. These inequalities persist at both faces by continuity in the scaled coordinates. $K_0$ is bounded above and below by positive constants at fixed $s,R$, since $4s^2<4s<4$. In the interior a vector in the nullspace of $P$ must have zero loss at steps 0 and 1. Step 0 gives $x=0,\ u=v,\ w=(1-d^2)v$; at step 1 the same conditions give $x'=v'=w'=0$ (use $x'=dv'$), hence $v=w'=0$. At $d=0$, zero loss implies $f=\sqrt r\,v,w=v$. The first restriction in step 2 is positive definite on this plane. At $r=0$, zero loss implies $f=0,w=(1-d^2)v+dx$; the second restriction is positive there since $d<2$. At their intersection the same argument applies. Compactness gives both uniform equivalence constants. ∎

**Physical-space scope.** For the specified simultaneously diagonalizable channel this is a polynomial modal construction. It yields the sum of explicitly computable modal energies. The symbol $r_i$ represents the fluid added-mass operator, which is nonlocal in wall coordinates. Strict physical-space locality has not been established. The compact balance (E1) is simpler than its storage matrix, which has 227 nonzero monomials across the ten entries after clearing denominators. We have not obtained a three- or four-cross-term physical-space energy. Even a diagonal positive sum of the four physical squares cannot be a general replacement: on the vacuum oscillator's invariant plane the nonincreasing energy would have to be invariant (unit-modulus roots); the invariant form in $x,v$ is proportional to $x^2+v^2-dxv$. For $0<d<1$ the inherited cross term from a positive multiple of $w^2=((1-d^2)v+dx)^2$ has the opposite sign. This obstruction concerns that diagonal ansatz only.

## 4. Critical transient growth

**Proposition 3.** Write $\varepsilon=1-s$, $\kappa(r)=\sqrt{(8+4r)/(1+r)}$, and let $G_*$ be (1) at $d=2,g=4$. In the scaled Euclidean norm, on the top mode $d=2s$,
$$z_\pm=-1\pm i\kappa(r)\sqrt{\varepsilon}+O(\varepsilon),\qquad
\sqrt{\varepsilon}\sup_{j\ge0}\|G^j\|_2=\frac{\|J_r\|_2}{\kappa(r)}+o(1),$$
uniformly for $0\le r\le R$, where
$$J_r=\frac{1}{1+r}(1,1,0,-1)^\top(-2,\ 2-r,\ 2\sqrt r,\ -r).$$
For all retained modes and $s_0\le s<1$ the bound is
$$\|G^j\|_2\le C_{R,s_0}(1+\min(j,\varepsilon^{-1/2})). \tag{2}$$

*Proof.* At the corner $F=(z+1)^2 Q$, $Q=z^2+(r/4)(z-1)^2$. The fast roots have modulus $\sqrt{r/(4+r)}$. With $P_*$ the spectral projection of the double cluster, polynomial multiplication in (1) gives
$$(G_*+I)P_*=(G_*+I)Q(G_*)/(1+r)=J_r.$$
The first equality follows by restriction to the two primary spaces since $Q(-1)=1+r$. Thus $J_r^2=0$ and $J_r\ne0$. At $r=0$ this uses the continuous extension of (1).

Put $h=2-d\ge2\varepsilon$. In a small neighborhood the two clusters stay separated uniformly by compactness. The slow spectral projection $P$ varies smoothly in $(\sqrt r,d,s)$ by the contour integral of the resolvent on a fixed small circle about $-1$. The fast powers are uniformly bounded using a circle centered at zero with radius strictly between the limiting fast radius bound and one, staying inside the slow roots. Both resolvent bounds follow from the continuous adjugate formula on compact contours. The monic slow factor in $y=z+1$ has smooth coefficients by taking traces of $G P$ and $G^2 P$. Its linear coefficient is $O(h)$ and its constant coefficient is
$$\frac{4-d^2+4r(1/s-1)}{1+r+O(h)}\asymp h.$$
Indeed the denominator evaluates the remaining factor of $F$ at $-1$, retaining its leading coefficient. On the top mode the quotient is $\kappa(r)^2\varepsilon+O(\varepsilon^2)$. The quadratic formula gives the stated expansion and $\Im z_+\asymp\sqrt h$. Write $\lambda=z_+=|\lambda|e^{i\phi}$. The two individual spectral projections have norm asymptotic on the top mode to $\|J_r\|_2/(2\kappa(r)\sqrt\varepsilon)$ by $(G-\bar\lambda I)P/(2i\Im\lambda)$ and conjugation. For the powers,
$$G^jP=|\lambda|^j\left(\cos(j\phi)P+
 \frac{\sin(j\phi)}{\Im\lambda}(G-\Re\lambda I)P\right).$$
The roots have modulus at most one, including the vacuum limit by continuity. Use $|\sin(j\phi)|\le\min(1,j|\sin\phi|)$ and Section 3 away from the corner to prove (2). For the top mode $(G-\Re\lambda I)P=J_r+o(1)$. The upper asymptotic follows at once. Take $j$ nearest to $\pi/[2(\pi-\phi)]$ for the lower bound. Then $|\lambda|^j\to1$ because $|\lambda|=1+O(\varepsilon)$ and $j=O(\varepsilon^{-1/2})$. The sine tends to one in modulus. All estimates are uniform on the stated mass interval. ∎

**Compatible physical excitation.** Let $N\to\infty$, $s_N\uparrow1$ (monotonicity unnecessary), $T>0$. On the top mode choose $\eta(t)=\omega_N^{-1}\cos(\omega_N t/\sqrt{1+r_N})$ and $u(t)=\eta'(t)$. Using exact displacements at $0,-\tau,-2\tau$ and exact flow at $-\tau$ gives, with $\xi=d/\sqrt{1+r_N}$,
$$X_0=(1,(1-\cos\xi)/d,\sqrt{r_N/(1+r_N)}\sin\xi,(\cos\xi-\cos2\xi)/d).$$
Its norm is bounded, and $(J_{r_N}X_0)_1\to-1-\cos2\ne0$ since $r_N\to0$. Take the smaller of $\lfloor T/\tau\rfloor$ and $\lfloor\pi/[2(\pi-\phi)]\rfloor$. This step $j$ diverges, $|\lambda|^j\to1$, and $|\sin(j\phi)|\ge2j(\pi-\phi)/\pi$. The first component of the second term in the power formula has magnitude at least $c j$, with bounded other terms. Consequently
$$\max_{0\le j\tau\le T}|x_j|\asymp 1+\min(\lfloor T/\tau\rfloor,\varepsilon^{-1/2}). \tag{3}$$
This is a wall potential-energy amplitude. Scaling the historical velocity alone cannot remove this effect.

## 5. Consistency, convergence and a sharp data-space criterion

### The continuous and discrete quantities

For the sine mode $i$, let $\omega_i=(K_i/m)^{1/2}$, $r_i=a_i/m$, $\nu_i=\omega_i/\sqrt{1+r_i}$, with $K_i=\beta+\psi(i\pi/L)^2$, $a_i=\rho\coth(i\pi H/L)/(i\pi/L)$. All physical parameters are fixed and positive. The homogeneous potential-flow/wall problem reduces to $\eta_i''+\nu_i^2\eta_i=0$, $u_i=\eta_i'$, $p_i=-a_i\eta_i''$. Extend this exact oscillator backwards for initialization. Write
$$A_i^2=|\omega_i\eta_i(0)|^2+(1+r_i)|\eta'_i(0)|^2,\qquad
 \|U\|_q^2=\sum_{i\ge1}\omega_i^{2q}A_i^2,\quad q\ge0.$$
The real space $\mathcal H_q$ of initial pairs with finite norm is complete by the isometry to weighted square summable pairs. $m\|U\|_0^2/2$ is the conserved continuous energy for orthonormal modes. Here $\omega_i\asymp i$, $r_i\le R$, and $r_i\omega_i\le B<\infty$. This last property of the channel is used in the regularity estimates.

Take $\tau=2s/\omega_N$, $\alpha=2m\omega_N$, $\gamma=\alpha\tau/m=4s$, and $d_i=\tau\omega_i$. Use exactly the first $N$ modes. At $t_n=n\tau$ the discrete state is $X_n=(x_n,v_n,f_n,w_n)=(\omega\eta_n,(\eta_n-\eta_{n-1})/\tau,\sqrt r\,u_{n-1},v_{n-1})$. Initially use the exact three displacements and the exact flow velocity at $-\tau$ unless indicated otherwise. The main error below compares the first three numerical entries to $(\omega\eta(t_n),\eta'(t_n),\sqrt r\,\eta'(t_{n-1}))$, zero-extending numerical outputs beyond $N$. Comparing flow at $t_n$ instead adds a lag bounded by $C\min(1,d_i)A_i$. The results control the auxiliary velocity history as well, compared to the exact backward difference or to the velocity at its corresponding time. All bounds are uniform over $0\le n\tau\le T$ for fixed $T>0$.

### Residuals at the original substeps

Suppress the mode index, set $D^-y_n=(y_n-y_{n-1})/\tau$, $D_c^2y_n=(y_{n+1}-2y_n+y_{n-1})/\tau^2$, $y_n=\eta(t_n)$. Direct insertion of exact physical traces gives the three residuals, with derivative suprema taken on the stencil:
$$
\begin{aligned}
 |p(t_n)+aD^-\eta'(t_n)|&\le a\tau\|\eta'''\|_\infty/2,\\
 |mD_c^2 y_n+Ky_n-p(t_n)|&\le m\tau^2\|\eta^{(4)}\|_\infty/12,\\
 |p(t_n)-\alpha\eta'(t_n)+\alpha D^-y_n-m(D^-)^2y_n-Ky_n|
 &\le \alpha\tau\|\eta''\|_\infty/2+m\tau\|\eta'''\|_\infty.
\end{aligned}                                                    \tag{C1}
$$
These follow by integrating differences against constant or triangular kernels. In particular the unscaled Robin trace residual can have a nonzero fixed-mode limit since $\alpha\tau=4sm$. Accumulating its absolute value at every step would give a spurious inconsistency.

**Comparison lift.** Set $V_n=D^-y_n$ and
$$U_n^*=V_n+(V_{n+1}-2V_n+V_{n-1})/\gamma,\qquad
 Z_n=(\omega y_n,V_n,\sqrt r\,U_{n-1}^*,V_{n-1}).$$
This enforces the exact discrete Robin/structure difference identity $u_n=v_n+(v_{n+1}-2v_n+v_{n-1})/\gamma$. The pressure $m D_c^2 y_n+Ky_n$ satisfies the structure equation and the Robin equation *simultaneously*. The remaining fluid/momentum defect in velocity units is
$$
 L_n=(V_{n+1}-V_n)+d\,\omega y_n+r(U_n^*-U_{n-1}^*).
$$
For the amplification matrix $G$ defined by (1),
$$ Z_{n+1}-G Z_n=\frac{L_n}{1+r/\gamma}(d,1,\sqrt r/\gamma,0)^\top. \tag{C2}$$
Indeed the wall/Robin difference forces the discrepancy in fluid velocity to be $1/\gamma$ times that in the new structural difference velocity, and the momentum equation gives their sum with weights $1,r$. The change of comparison flow satisfies $|U_n^*-\eta'(t_n)|\le C_\gamma(d+d^2) A_i$. It is used for analysis only. True initial flow remains the exact physical flow: its discrepancy from the lift costs one startup error, not a new error per step.

Since $\|\eta^{(k)}\|_\infty\le C\omega^{k-1}A_i$ for $k\ge1$, central differences give $V_{n+1}-V_n=\tau\eta''(t_n)+O(d^3 A_i)$; $V_n-V_{n-1}=\tau\eta''(t_n)+O(d^2 A_i)$. The extra third difference of $V$ in $U_n^*-U_{n-1}^*$ is at most $C d^3 A_i/\gamma$. The leading terms cancel by $(1+r)\eta''+\omega^2\eta=0$. Thus
$$|L_n|\le C_R[r d^2+(1+r/\gamma)d^3]A_i.                     \tag{C3}$$
These bounds extend uniformly to $s_0\le s\le1$ with $s_0>0$.

### Fixed safety factor

**Theorem C1.** For fixed $0<s<1$, every fixed $U\in\mathcal H_0$ converges in the joint physical output norm on $[0,T]$. For $q>0$ the error is bounded by
$$ C_{T,s,R,B,\omega_1,q}\,[\tau^{\min(1,2q/3)}+\omega_{N+1}^{-q}]\|U\|_q. \tag{C4}$$
In particular $q=3/2$ suffices for first order. The exponent $\min(1,2q/3)$ is sharp for the operator error with the synchronous structural-velocity readout specified above.

*Proof of the bound.* For $e_n=X_n-Z_n$, subtraction gives the exact discrete Duhamel formula
$$ e_n=G^ne_0-\sum_{\ell=0}^{n-1}G^{n-1-\ell}(Z_{\ell+1}-GZ_\ell). $$
The fixed-safety power bound controls each propagator. Equations (C2)–(C3), startup and output lags give a retained-mode bound $C[d+T(r\tau\omega^2+\tau^2\omega^3)]A_i$. Both the numerical and exact histories individually are uniformly bounded by $C A_i$. Using $r\omega\le B$ the error is thus at most $C_T\min(1,\tau\omega+\tau^2\omega^3)A_i$. In the tail $i>N$ the lost physical energy amplitude is bounded by $C A_i$. Summing squares gives (C4) using $\min(1,y)\le y^\theta$ for $0\le\theta\le1$. At $q=0$, finite-support data converge by the modal bound, hence every fixed finite-energy datum converges by density and uniform boundedness. This is strong convergence; a rate uniform over the unweighted unit ball is unavailable.

*Sharpness.* Choose a retained $i=i(N)$ with $\omega_i\sim b\tau^{-2/3}$, $b>0$, which exists by the channel spectrum. Let the exact initial state be a pure displacement with $A_i=1$. Compare the scheme to $y_n^L=\cos(n\theta)/\omega_i$, $\theta=2\arcsin(\tau\nu_i/2)$. This comparison oscillator satisfies $(1+r)(V_{n+1}^L-V_n^L)+d\omega_i y_n^L=0$ exactly. In its lift the remaining defect is $r$ times the difference of two consecutive first differences of $V^L$, plus $r/\gamma$ times a third difference. Both together are $O(r d^2)$ since here $d\to0$. Its first three sampled displacements give initial difference velocities within $O(d)$ of the physical start, and both initial flows differ by $O(d)$ (initial displacement agrees). Duhamel gives a difference bounded by $C(d+T r\tau\omega_i^2)=o(1)$. The two-component readout of the comparison oscillator is $(\cos n\theta,-\sin(n\theta)/\sqrt{1+r})+O(d)$, uniformly in $n$. At $n=\lfloor T/\tau\rfloor$ its phase relative to the exact orbit approaches $Tb^3/24$ since $\theta-\tau\nu_i=(\tau\nu_i)^3/24+O((\tau\nu_i)^5)$ and $r_i\to0$. Choose $b$ so this limit is $\pi$. The physical output discrepancy stays bounded below. Rescaling to a unit $\mathcal H_q$ input yields a lower bound of order $\tau^{2q/3}$. For $q\ge3/2$ a fixed pure-displacement mode already has a nonzero order-$\tau$ synchronous velocity difference at $n=0$ by Taylor's formula. This last obstruction concerns the stated readout and exact sampled startup, not a midpoint or postprocessed displacement-only error. ∎

**Other starts.** A perturbation $\xi_{i,N}$ of the four initial entries adds at most $C(s,R)\|\xi_N\|_{\ell^2}$ at fixed safety. Hence (C4) persists when this term has the required order. Independent perturbations specified in displacements must first be differenced and divided by $\tau$ in the history norm. No consistency claim for arbitrary unconstrained history follows.

### Closing safety margins and one fixed initial condition

**Theorem C2.** Suppose $s_N\to1$ from below, use exact sampled starts, and let
$$ M_N=1+\min(\lfloor T/\tau_N\rfloor,(1-s_N)^{-1/2}),\qquad T>0. $$
For each $q\ge0$, convergence for **every fixed** $U\in\mathcal H_q$ in the physical energy amplitude, uniformly over the time grid in $[0,T]$, holds if and only if
$$ \sup_N M_N\,\omega_N^{-q}<\infty.                         \tag{C5}$$
If (C5) fails there exists a single real initial condition in $\mathcal H_q$ whose numerical wall potential-energy amplitude is unbounded on a subsequence, while its continuous energy stays finite. For each prescribed closing safety sequence there is a fixed finite-energy datum that fails (it may depend on the sequence). Every fixed $\mathcal H_1$ datum converges for every such sequence. For $1-s_N\asymp N^{-p}$, $p>0$, the precise threshold for this universal strong-convergence assertion is $q\ge\min(p/2,1)$, including equality.

*Proof.* For $d_i\le1$, the compact subfamily stays away from the critical corner $s=1,d=2$; the preceding uniform-stability proof gives a bound independent of $N$. Equations (C2)–(C3) apply there with uniform constants, guaranteeing fixed-mode convergence. For $d_i>1$, $\omega_i\asymp\omega_N$ and the finite-time power bound gives output at most $C M_N A_i$, using the bounded exact start. Beyond $N$ the numerical output vanishes. Thus the maps of exact input to numerical output are uniformly bounded from $\mathcal H_q$ under (C5). To use a common output space, extend numerical states by keeping the latest grid value on $[0,T]$, obtaining bounded functions to the unweighted modal $\ell^2$ space. Lagging the exact velocities by one time step has a vanishing strong error for each fixed finite-energy datum, by finite-mode approximation and the unitary oscillator bounds. Density of finite support in $\mathcal H_q$ now proves strong convergence. Equivalently this argument can be carried out directly with maxima on the individual time grids.

Conversely, the compatible pure-displacement top-mode test in (3) has wall amplitude at least $c M_N$ somewhere before $T$, for all sufficiently large $N$. Choose strictly increasing $N_j$ with $M_{N_j}\omega_{N_j}^{-q}\ge j^3$. Prescribe a single infinite initial sequence with $A_{N_j}=1/(j\omega_{N_j}^q)$ in pure displacement, all other entries zero. Its $\mathcal H_q$ norm is finite because $\sum j^{-2}<\infty$. At cutoffs $N_j$ the observed top component has size at least $c j^2$; other orthogonal modes cannot cancel it. This is an explicit subsequence construction, and it also explains the uniform boundedness principle on the complete common domain. The smooth-data and power-law statements follow from $M_N\lesssim N$ and $\omega_N\asymp N$. ∎

**Quantitative distinction.** For $q>0$ one has the operator upper bound $C[\tau^{\min(1,2q/3)}+(1+M_N)\omega_N^{-q}]$. On the high band use its data-space weight, not a global Duhamel estimate with the worst amplification at every frequency. Thus operator-norm convergence holds precisely if $M_N\omega_N^{-q}\to0$: when this condition fails the single top-mode test at each cutoff gives a matching obstruction after subtracting the bounded exact output. At the equality case of (C5), all fixed data can converge without convergence uniformly on the unit ball. With additional arbitrary startup error use $C M_N\|\xi_N\|_{\ell^2}$, or the more precise bandwise estimate. Constants may depend on fixed physical parameters and $T$; neither infinite-time convergence nor stability for unbounded mass ratio is asserted.

## 6. Reproduction and limitations

The [substep experiment](experiments/p3_convergence.py) solves the two original substeps in physical variables and powers only four-by-four matrices at 70 decimal digits. Take $L=\pi$ and $m,\rho,\beta,\psi,H,T$ all one. At $s=0.8$ the mode nearest $\omega=(24\pi)^{1/3}\tau^{-2/3}$ gives physical errors 1.906 and 1.998 at cutoffs $2^{12}$ and $2^{30}$. For $s_N=1-N^{-2}$, take one displacement series on $N_j=2^{3j}$ with $A_{N_j}=1/(j\omega_{N_j}^q)$. At $j=8$ the numerical top displacement in energy units at the last grid time is approximately $427605$ for $q=0$ and $0.02549$ for $q=1$. These finite examples illustrate the quantifiers. The lower bounds follow from the proofs. The [reproduction notes](experiments/README.md) describe the separate exact algebra checks.

The proof uses the linear channel spectrum, no external forcing, exact modal truncation, and the specified initialization. It does not give an error estimate for general finite elements, noncommuting operators, a different startup or nonlinear moving domains. A practical startup without negative-time solution values, a short local energy and optimal postprocessed velocity error remain to be investigated. The regularity criterion concerns all data in a space. It does not classify the convergence of each individual series outside that space.

## References

1. G. Gigante and C. Vergara, [On the stability of a loosely-coupled scheme based on a Robin interface condition for fluid-structure interaction](https://arxiv.org/abs/1905.06593), 2019 preprint, [Computers & Mathematics with Applications 96 (2021), 109–119](https://doi.org/10.1016/j.camwa.2021.05.012). Equation references follow the preprint. The final journal text has not been compared line by line.
2. M. A. Fernández, J. Mullaert and M. Vidrascu, [Generalized Robin–Neumann explicit coupling schemes for incompressible fluid-structure interaction: Stability analysis and numerics](https://doi.org/10.1002/nme.4785), 2014.
3. E. Burman, R. Durst, M. A. Fernández and J. Guzmán, [Fully discrete loosely coupled Robin-Robin scheme for incompressible fluid–structure interaction: stability and error analysis](https://arxiv.org/abs/2007.03846), 2020 preprint, Theorem 4.5 and §5.2, [journal record](https://doi.org/10.1007/s00211-022-01295-y).
4. J. C. Strikwerda and B. A. Wade, [A survey of the Kreiss matrix theorem for power bounded families of matrices and its extensions](https://doi.org/10.4064/-38-1-339-360), Banach Center Publications 38 (1997), 339–360.

5. P. Brenner and V. Thomée, [On Rational Approximations of Semigroups](https://doi.org/10.1137/0716051), SIAM J. Numer. Anal. 16 (1979), 683–694.
6. M. Kovács, [On the convergence of rational approximations of semigroups on intermediate spaces](https://doi.org/10.1090/S0025-5718-06-01905-3), Math. Comp. 76 (2007), 273–286.

The comparison to [5,6] uses abstracts and bibliographic records only. See the [evidence log](LiteratureEvidence.md) for access limits.

**AI disclosure.** A human organizer set the research objectives and review limits. ChatGPT contributed questions and preliminary checks. Codex performed mathematical derivations, programming, literature checks and drafting. The results require independent human assessment. No AI system is listed as an accountable author.
