# A finite modal energy with three physical loss terms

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
where $A_{ij}(b)$ replaces the indicated column by $b$. Use the polynomial continuation on boundary faces. This determinant expression specifies the cross terms without a long list. The supplied sparse table contains the expanded coefficients of $P$ in the physical raw variables; it is directly evaluable without any determinant. Raw $u$ is only used for this polynomial representation. The uniform norm uses $\sqrt r\,u$.

**Proof and finite algebra certificate.** In the open stable region the Stein map is invertible, since products of eigenvalues of $G$ have modulus less than one. Cramer's formula gives the balance by multiplication. The following polynomial identities are used to verify pole cancellation and positivity at boundary faces. They provide a finite reproducible algebra step and also an alternative way to check the bound without estimating eigenvector conditioning.

1. Use the same formula for $P_0$ with the single loss $Q_0=r d^2e_1 e_1^\top$. Both $P,P_0$ have integer polynomial entries. Every entry involving coordinate $u$ is divisible by $r$. In particular the matrices in $X$ coordinates are continuous functions of $\sqrt r,d$ down to $r=d=0$, for fixed $g>0$.
2. Write $Y_0=(x,v,v,v)$, $Y_v=(x,v,0,(1-d^2)v+dx)$. The restrictions of $P_0/K_0$ satisfy
$$Y_0^\top (P_0/K_0)|_{d=0}Y_0=\tfrac12(1+r)^2[x^2+(1+r)v^2],$$
$$Y_v^\top(P_0/K_0)|_{r=0}Y_v=
 {2g\over(g-d^2)(4-d^2)}(x^2+v^2-dxv).$$
For clarity, these identities can be reproduced by forming the ten columns above, doing fraction-free elimination for $Q,Q_0$, and cancelling the common scalar denominator *before* setting $d$ or $r$ to zero. Verify each candidate by expanding $(r+g)^2P-B^\top P B-(r+g)^2K_0Q$; all coefficients vanish. Repeat with $P_0$, substitute the two vectors, and expand after clearing the displayed positive denominators. The exact script performs these operations over integer/rational polynomial rings, including the entry divisibility checks. No numerical positivity test is used.

3. On the strict interior the usual telescoping identity and decay of $G^j$ give $P\ge P_0\ge0$ and $P\ge K_0 Q$. These inequalities persist at both faces by continuity in the scaled coordinates. $K_0$ is bounded above and below by positive constants at fixed $s,R$, since $4s^2<4s<4$. In the interior a vector in the nullspace of $P$ must have zero loss at steps 0 and 1. Step 0 gives $x=0,\ u=v,\ w=(1-d^2)v$; at step 1 the same conditions give $x'=v'=w'=0$ (use $x'=dv'$), hence $v=w'=0$. At $d=0$, zero loss implies $f=\sqrt r\,v,w=v$. The first restriction in step 2 is positive definite on this plane. At $r=0$, zero loss implies $f=0,w=(1-d^2)v+dx$; the second restriction is positive there since $d<2$. At their intersection the same argument applies. Compactness gives both uniform equivalence constants. ∎

**Physical-space scope.** For the specified simultaneously diagonalizable channel this is a polynomial modal construction. It yields the sum of explicitly computable modal energies. The symbol $r_i$ represents the fluid added-mass operator, which is nonlocal in wall coordinates. Strict physical-space locality has not been established. The compact balance (E1) is simpler than its storage matrix, which has 227 nonzero monomials across the ten entries after clearing denominators. We have not obtained a three- or four-cross-term physical-space energy. Even a diagonal positive sum of the four physical squares cannot be a general replacement: on the vacuum oscillator's invariant plane the nonincreasing energy would have to be invariant (unit-modulus roots); the invariant form in $x,v$ is proportional to $x^2+v^2-dxv$. For $0<d<1$ the inherited cross term from a positive multiple of $w^2=((1-d^2)v+dx)^2$ has the opposite sign. This obstruction concerns that diagonal ansatz only.
