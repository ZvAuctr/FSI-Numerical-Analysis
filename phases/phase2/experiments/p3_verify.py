"""Check modal formulae against the Robin solve and the strict Schur recursion."""
from fractions import Fraction as Q
from itertools import product
import platform
import sympy as sp


def candidate(z, m, a, K, alpha, t):
    b, c = K*t*t, a*m/(alpha*t)
    return m*z**2*(z-1)**2 + b*z**3 + a*z*(z-1)**2 + c*(z-1)**4


def state_matrix(m, a, K, alpha, t):
    """Input [old fluid velocity, current and two previous displacements]."""
    def step(u_old, eta, prev, older):
        robin_rhs = -alpha*(eta-prev)/t + m*(eta-2*prev+older)/t**2 + K*eta
        u = (a*u_old/t - robin_rhs)/(alpha + a/t)
        p = -a*(u-u_old)/t
        following = 2*eta-prev+t*t*(p-K*eta)/m
        return [u, following, eta, prev]

    columns = [sp.Matrix(step(*col)) for col in sp.eye(4).columnspace()]
    return sp.Matrix.hstack(*columns)


def schur_strict(coeff):
    """Real descending coefficients, Schur recursion with exact rationals."""
    while len(coeff) > 1:
        leading, constant = coeff[0], coeff[-1]
        if abs(constant) >= abs(leading):
            return False
        coeff = [leading*x - constant*y for x,y in zip(coeff, reversed(coeff))][:-1]
    return bool(coeff[0])


def inequalities(m, a, K, alpha, t):
    return (K*t*t < 4*m and K*t < alpha and
            4*m-4*a-K*t*t+16*a*m/(alpha*t) > 0)


def compare_rational(values):
    m, a, K, alpha, t = map(Q, values)
    b, c = K*t*t, a*m/(alpha*t)
    descending = [m+c, -2*m+b+a-4*c, m-2*a+6*c, a-4*c, c]
    answer = schur_strict(descending)
    assert answer == inequalities(m, a, K, alpha, t), values
    return answer


def main():
    print("Python", platform.python_version(), "SymPy", sp.__version__)
    z, w = sp.symbols("z w")
    m, a, K, alpha, t = sp.symbols("m a K alpha t", positive=True)
    F = candidate(z, m, a, K, alpha, t)
    b, c = K*t**2, a*m/(alpha*t)
    P = sp.Poly(sp.cancel((1-w)**4*F.subs(z, (1+w)/(1-w))), w)
    A, B, C, D, E = P.all_coeffs()
    assert all(sp.simplify(x-y) == 0 for x,y in zip(P.all_coeffs(), [
        4*m-4*a-b+16*c, 8*m-2*b, 4*(m+a), 2*b, b]))
    assert sp.factor(D*(B*C-A*D)-B**2*E-64*b*(a*m-b*c)) == 0
    step = state_matrix(m, a, K, alpha, t)
    assert sp.cancel(step.charpoly(z).as_expr()-F/(m+c)) == 0
    print("Raw two-solve state matrix: symbolic characteristic identity verified.")
    print("Cayley coefficients and third Hurwitz determinant: symbolic identities verified.")
    cases = list(product([1, 3], [Q(1,3), 1, 4], [1, 3, 9],
                         [Q(1,2), 2, 5, 16], [Q(1,10), Q(1,2), 1, 2, 4]))
    stable = sum(map(compare_rational, cases))
    print(f"Exact Schur recursion vs strict inequalities: {len(cases)} cases, {stable} strictly stable.")
    eps = Q(1,10**12)
    for alpha_val, edge, reason in [(1,1,"pair"),(2,2,"double flip"),(16,1,"simple flip")]:
        near = [compare_rational((1,1,1,alpha_val,Q(edge)+delta)) for delta in [-eps,0,eps]]
        assert near == [True,False,False]
        edge_poly = sp.Poly(candidate(z,*map(sp.Integer,[1,1,1,alpha_val,edge])),z)
        print(f"{reason}, t={edge}: strict below/at/above {near}; factor {sp.factor(edge_poly.as_expr())}")
    def mode_data(i):
        # L=pi, H=log(2)/2, rho=1/2 gives coth(iH)=(2**i+1)/(2**i-1).
        return Q(2**i+1,2*i*(2**i-1)), 1+Q(i*i,4)
    a1,K1 = mode_data(1)
    a2,K2 = mode_data(2)
    assert not compare_rational((1,a1,K1,16,1))
    assert compare_rational((1,a2,K2,16,1))
    print("At t=1 only the low mode is unstable in the 2-mode counterexample.")
    # Here Kcrit=64 and N0=16. Check a mixed-branch and a post-transition truncation.
    for n in [16,18]:
        edge = 16/mode_data(n)[1]
        for delta in [-eps,0,eps]:
            statuses = [compare_rational((1,*mode_data(i),16,edge+delta)) for i in range(1,n+1)]
            assert all(statuses[:-1]) and statuses[-1] == (delta < 0)
        print(f"N={n}: exact high-mode threshold {edge}; other modes strictly stable there.")


if __name__ == "__main__":
    main()
