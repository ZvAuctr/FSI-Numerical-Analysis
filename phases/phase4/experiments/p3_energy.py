"""Exact four-state Stein certificate in the raw velocity coordinates.
Optionally write the sparse polynomial numerators with --export FILE.
"""
import argparse
import json
from itertools import combinations_with_replacement
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix

r,g,d = sp.symbols("r g d")
x,v,u,w = sp.symbols("x v u w")
pairs = list(combinations_with_replacement(range(4), 2))
xv = sp.Matrix([x,v,u,w])
new_u = (r*u+(g-1)*v+w-d*x)/(r+g)
new_v = v-d*x+r*(u-new_u)
G = sp.Matrix([x+d*new_v,new_v,new_u,v]).jacobian(xv)
B = (G*(r+g)).applyfunc(sp.cancel)
K = g**2*(g-d**2)*(g*(4-d**2)+4*r*(4-g))
def outer(a):
    a=sp.Matrix(a)
    return a*a.T
loss_x = r*d**2*outer([1,0,0,0])
loss_all = loss_x+r*outer([0,-1,1,0])+outer([-d,d**2-1,0,1])
def coeffs():
    vals=sp.symbols("h:10")
    H=sp.zeros(4)
    for (i,j),val in zip(pairs,vals):
        H[i,j]=H[j,i]=val
    images=(r+g)**2*H-B.T*H*B
    A,_=sp.linear_eq_to_matrix([images[i,j] for i,j in pairs],vals)
    return A
def solve(A,Q):
    rhs=sp.Matrix([(r+g)**2*Q[i,j] for i,j in pairs])
    A,rhs=DomainMatrix.from_Matrix(A).unify(DomainMatrix.from_Matrix(rhs))
    y,den=A.solve_den(rhs)
    matrix=sp.zeros(4)
    for (i,j),value in zip(pairs,y.to_Matrix()):
        p=sp.cancel(K*value/A.domain.to_sympy(den))
        polynomial=sp.Poly(p,r,g,d,domain=sp.ZZ)
        if i==2 or j==2:
            assert polynomial.rem(sp.Poly(r,r,g,d))==0
        matrix[i,j]=matrix[j,i]=polynomial.as_expr()
    # Verification is by polynomial multiplication, independent of the linear solver.
    assert all(sp.expand(z)==0 for z in (r+g)**2*matrix-B.T*matrix*B-(r+g)**2*K*Q)
    return matrix
def certify(export):
    A=coeffs()
    H0=solve(A,loss_x)
    H=solve(A,loss_all)
    def quadratic(mat,X):
        return (X.T*mat*X)[0]
    at_zero=sp.Matrix([x,v,v,v])
    assert sp.factor(quadratic(H0.subs(d,0),at_zero)
                     -K.subs(d,0)*(1+r)**2*(x*x+(1+r)*v*v)/2)==0
    at_vacuum=sp.Matrix([x,v,0,(1-d**2)*v+d*x])
    assert sp.factor(quadratic(H0.subs(r,0),at_vacuum)
                     - K.subs(r,0)*2*g*(x*x+v*v-d*x*v)/((g-d**2)*(4-d**2)))==0
    if export:
        table={f"{i}{j}":[[*monomial,int(coef)] for monomial,coef in
                            sp.Poly(H[i,j],r,g,d).terms()] for i,j in pairs}
        obj={"coordinates":["omega*eta","v","u","w"],"variables":["r","gamma","d"],
             "terms":"[power_r,power_gamma,power_d,integer_coefficient]",
             "matrix":"upper triangle of K*H in raw velocity coordinates",
             "K":"gamma^2*(gamma-d^2)*(gamma*(4-d^2)+4*r*(4-gamma))",
             "upper":table}
        Path(export).write_text(json.dumps(obj,separators=(",",":"))+"\n")
    print("Integer polynomial identities: 10+10 symmetric entries PASS.")
    print("Cancellation of apparent zero-mass and zero-frequency poles: PASS.")
    print("Both boundary slow-space energy identities: PASS.")
    print("Full energy numerator nonzero terms:",sum(len(sp.Poly(H[i,j],r,g,d).terms()) for i,j in pairs))
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--export")
    certify(parser.parse_args().export)
