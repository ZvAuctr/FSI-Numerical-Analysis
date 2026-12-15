# Consistency, convergence and a sharp data-space criterion

## The continuous and discrete quantities

For the sine mode $i$, let $\omega_i=(K_i/m)^{1/2}$, $r_i=a_i/m$, $\nu_i=\omega_i/\sqrt{1+r_i}$, with $K_i=\beta+\psi(i\pi/L)^2$, $a_i=\rho\coth(i\pi H/L)/(i\pi/L)$. All physical parameters are fixed and positive. The homogeneous potential-flow/wall problem reduces to $\eta_i''+\nu_i^2\eta_i=0$, $u_i=\eta_i'$, $p_i=-a_i\eta_i''$. Extend this exact oscillator backwards for initialization. Write
$$A_i^2=|\omega_i\eta_i(0)|^2+(1+r_i)|\eta'_i(0)|^2,\qquad
 \|U\|_q^2=\sum_{i\ge1}\omega_i^{2q}A_i^2,\quad q\ge0.$$
The real space $\mathcal H_q$ of initial pairs with finite norm is complete by the isometry to weighted square summable pairs. $m\|U\|_0^2/2$ is the conserved continuous energy for orthonormal modes. Here $\omega_i\asymp i$, $r_i\le R$, and $r_i\omega_i\le B<\infty$. This last property of the channel is used in the regularity estimates.

Take $\tau=2s/\omega_N$, $\alpha=2m\omega_N$, $\gamma=\alpha\tau/m=4s$, and $d_i=\tau\omega_i$. Use exactly the first $N$ modes. At $t_n=n\tau$ the discrete state is $X_n=(x_n,v_n,f_n,w_n)=(\omega\eta_n,(\eta_n-\eta_{n-1})/\tau,\sqrt r\,u_{n-1},v_{n-1})$. Initially use the exact three displacements and the exact flow velocity at $-\tau$ unless indicated otherwise. The main error below compares the first three numerical entries to $(\omega\eta(t_n),\eta'(t_n),\sqrt r\,\eta'(t_{n-1}))$, zero-extending numerical outputs beyond $N$. Comparing flow at $t_n$ instead adds a lag bounded by $C\min(1,d_i)A_i$. The results control the auxiliary velocity history as well, compared to the exact backward difference or to the velocity at its corresponding time. All bounds are uniform over $0\le n\tau\le T$ for fixed $T>0$.

## Residuals at the original substeps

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
For the amplification matrix $G$ defined by (1) in [Paper A](Paper-A.md),
$$ Z_{n+1}-G Z_n=\frac{L_n}{1+r/\gamma}(d,1,\sqrt r/\gamma,0)^\top. \tag{C2}$$
Indeed the wall/Robin difference forces the discrepancy in fluid velocity to be $1/\gamma$ times that in the new structural difference velocity, and the momentum equation gives their sum with weights $1,r$. The change of comparison flow satisfies $|U_n^*-\eta'(t_n)|\le C_\gamma(d+d^2) A_i$. It is used for analysis only. True initial flow remains the exact physical flow: its discrepancy from the lift costs one startup error, not a new error per step.

Since $\|\eta^{(k)}\|_\infty\le C\omega^{k-1}A_i$ for $k\ge1$, central differences give $V_{n+1}-V_n=\tau\eta''(t_n)+O(d^3 A_i)$; $V_n-V_{n-1}=\tau\eta''(t_n)+O(d^2 A_i)$. The extra third difference of $V$ in $U_n^*-U_{n-1}^*$ is at most $C d^3 A_i/\gamma$. The leading terms cancel by $(1+r)\eta''+\omega^2\eta=0$. Thus
$$|L_n|\le C_R[r d^2+(1+r/\gamma)d^3]A_i.                     \tag{C3}$$
These bounds extend uniformly to $s_0\le s\le1$ with $s_0>0$.

## Fixed safety factor

**Theorem C1.** For fixed $0<s<1$, every fixed $U\in\mathcal H_0$ converges in the joint physical output norm on $[0,T]$. For $q>0$ the error is bounded by
$$ C_{T,s,R,B,\omega_1,q}\,[\tau^{\min(1,2q/3)}+\omega_{N+1}^{-q}]\|U\|_q. \tag{C4}$$
In particular $q=3/2$ suffices for first order. The exponent $\min(1,2q/3)$ is sharp for the operator error with the synchronous structural-velocity readout specified above.

*Proof of the bound.* For $e_n=X_n-Z_n$, subtraction gives the exact discrete Duhamel formula
$$ e_n=G^ne_0-\sum_{\ell=0}^{n-1}G^{n-1-\ell}(Z_{\ell+1}-GZ_\ell). $$
The fixed-safety power bound controls each propagator. Equations (C2)–(C3), startup and output lags give a retained-mode bound $C[d+T(r\tau\omega^2+\tau^2\omega^3)]A_i$. Both the numerical and exact histories individually are uniformly bounded by $C A_i$. Using $r\omega\le B$ the error is thus at most $C_T\min(1,\tau\omega+\tau^2\omega^3)A_i$. In the tail $i>N$ the lost physical energy amplitude is bounded by $C A_i$. Summing squares gives (C4) using $\min(1,y)\le y^\theta$ for $0\le\theta\le1$. At $q=0$, finite-support data converge by the modal bound, hence every fixed finite-energy datum converges by density and uniform boundedness. This is strong convergence; a rate uniform over the unweighted unit ball is unavailable.

*Sharpness.* Choose a retained $i=i(N)$ with $\omega_i\sim b\tau^{-2/3}$, $b>0$, which exists by the channel spectrum. Let the exact initial state be a pure displacement with $A_i=1$. Compare the scheme to $y_n^L=\cos(n\theta)/\omega_i$, $\theta=2\arcsin(\tau\nu_i/2)$. This comparison oscillator satisfies $(1+r)(V_{n+1}^L-V_n^L)+d\omega_i y_n^L=0$ exactly. In its lift the remaining defect is $r$ times the difference of two consecutive first differences of $V^L$, plus $r/\gamma$ times a third difference. Both together are $O(r d^2)$ since here $d\to0$. Its first three sampled displacements give initial difference velocities within $O(d)$ of the physical start, and both initial flows differ by $O(d)$ (initial displacement agrees). Duhamel gives a difference bounded by $C(d+T r\tau\omega_i^2)=o(1)$. The two-component readout of the comparison oscillator is $(\cos n\theta,-\sin(n\theta)/\sqrt{1+r})+O(d)$, uniformly in $n$. At $n=\lfloor T/\tau\rfloor$ its phase relative to the exact orbit approaches $Tb^3/24$ since $\theta-\tau\nu_i=(\tau\nu_i)^3/24+O((\tau\nu_i)^5)$ and $r_i\to0$. Choose $b$ so this limit is $\pi$. The physical output discrepancy stays bounded below. Rescaling to a unit $\mathcal H_q$ input yields a lower bound of order $\tau^{2q/3}$. For $q\ge3/2$ a fixed pure-displacement mode already has a nonzero order-$\tau$ synchronous velocity difference at $n=0$ by Taylor's formula. This last obstruction concerns the stated readout and exact sampled startup, not a midpoint or postprocessed displacement-only error. ∎

**Other starts.** A perturbation $\xi_{i,N}$ of the four initial entries adds at most $C(s,R)\|\xi_N\|_{\ell^2}$ at fixed safety. Hence (C4) persists when this term has the required order. Independent perturbations specified in displacements must first be differenced and divided by $\tau$ in the history norm. No consistency claim for arbitrary unconstrained history follows.

## Closing safety margins and one fixed initial condition

**Theorem C2.** Suppose $s_N\to1$ from below, use exact sampled starts, and let
$$ M_N=1+\min(\lfloor T/\tau_N\rfloor,(1-s_N)^{-1/2}),\qquad T>0. $$
For each $q\ge0$, convergence for **every fixed** $U\in\mathcal H_q$ in the physical energy amplitude, uniformly over the time grid in $[0,T]$, holds if and only if
$$ \sup_N M_N\,\omega_N^{-q}<\infty.                         \tag{C5}$$
If (C5) fails there exists a single real initial condition in $\mathcal H_q$ whose numerical wall potential-energy amplitude is unbounded on a subsequence, while its continuous energy stays finite. For each prescribed closing safety sequence there is a fixed finite-energy datum that fails (it may depend on the sequence). Every fixed $\mathcal H_1$ datum converges for every such sequence. For $1-s_N\asymp N^{-p}$, $p>0$, the precise threshold for this universal strong-convergence assertion is $q\ge\min(p/2,1)$, including equality.

*Proof.* For $d_i\le1$, the compact subfamily stays away from the critical corner $s=1,d=2$; the preceding uniform-stability proof gives a bound independent of $N$. Equations (C2)–(C3) apply there with uniform constants, guaranteeing fixed-mode convergence. For $d_i>1$, $\omega_i\asymp\omega_N$ and the finite-time power bound gives output at most $C M_N A_i$, using the bounded exact start. Beyond $N$ the numerical output vanishes. Thus the maps of exact input to numerical output are uniformly bounded from $\mathcal H_q$ under (C5). To use a common output space, extend numerical states by keeping the latest grid value on $[0,T]$, obtaining bounded functions to the unweighted modal $\ell^2$ space. Lagging the exact velocities by one time step has a vanishing strong error for each fixed finite-energy datum, by finite-mode approximation and the unitary oscillator bounds. Density of finite support in $\mathcal H_q$ now proves strong convergence. Equivalently this argument can be carried out directly with maxima on the individual time grids.

Conversely, the compatible pure-displacement top-mode test of the uniform-stability theorem has wall amplitude at least $c M_N$ somewhere before $T$, for all sufficiently large $N$. Choose strictly increasing $N_j$ with $M_{N_j}\omega_{N_j}^{-q}\ge j^3$. Prescribe a single infinite initial sequence with $A_{N_j}=1/(j\omega_{N_j}^q)$ in pure displacement, all other entries zero. Its $\mathcal H_q$ norm is finite because $\sum j^{-2}<\infty$. At cutoffs $N_j$ the observed top component has size at least $c j^2$; other orthogonal modes cannot cancel it. This is an explicit subsequence construction, and it also explains the uniform boundedness principle on the complete common domain. The smooth-data and power-law statements follow from $M_N\lesssim N$ and $\omega_N\asymp N$. ∎

**Quantitative distinction.** For $q>0$ one has the operator upper bound $C[\tau^{\min(1,2q/3)}+(1+M_N)\omega_N^{-q}]$. On the high band use its data-space weight, not a global Duhamel estimate with the worst amplification at every frequency. Thus operator-norm convergence holds precisely if $M_N\omega_N^{-q}\to0$: when this condition fails the single top-mode test at each cutoff gives a matching obstruction after subtracting the bounded exact output. At the equality case of (C5), all fixed data can converge without convergence uniformly on the unit ball. With additional arbitrary startup error use $C M_N\|\xi_N\|_{\ell^2}$, or the more precise bandwise estimate. Constants may depend on fixed physical parameters and $T$; neither infinite-time convergence nor stability for unbounded mass ratio is asserted.
