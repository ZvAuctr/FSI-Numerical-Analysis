"""Exact checks of the state reduction, defect direction and energy table."""
from pathlib import Path
import json
import sympy as sp
x,v,u,w,tau,m,K,a,alpha,omega=sp.symbols('x v u w tau m K a alpha omega',positive=True)
d,g,r,z,t,h=sp.symbols('d g r z t h',positive=True)
V=sp.Matrix([x,v,u,w])
eta=x/omega
prev=eta-tau*v
older=prev-tau*w
U,P,Next=sp.symbols('U P Next')
raw=[P+a*(U-u)/tau,
     P-alpha*U+alpha*(eta-prev)/tau-m*(eta-2*prev+older)/tau**2-K*eta,
     m*(Next-2*eta+prev)/tau**2+K*eta-P]
sol=sp.solve(raw,(U,P,Next))
out=sp.Matrix([omega*Next,(Next-eta)/tau,U,v]).subs(sol)
out=out.subs({K:m*omega**2,alpha:g*m/tau,a:r*m}).subs(omega,d/tau)
G=out.jacobian(V).applyfunc(sp.cancel)
F=z**2*(z-1)**2+d**2*z**3+r*z*(z-1)**2+r/g*(z-1)**4
assert sp.cancel((1+r/g)*(z*sp.eye(4)-G).det()-F)==0
assert sp.cancel((1-h)**4*F.subs(z,(1+h)/(1-h))-
    ((4-4*r-d**2+16*r/g)*h**4+(8-2*d**2)*h**3+4*(1+r)*h**2+2*d**2*h+d**2))==0
R=sp.diag(1,1,t,1)
G0=(R*G.subs({d:2,g:4,r:t**2})*R.inv()).applyfunc(sp.cancel)
J=(G0+sp.eye(4))*(G0**2+t**2/4*(G0-sp.eye(4))**2)/(1+t**2)
assert all(sp.cancel(a)==0 for a in J-sp.Matrix([1,1,0,-1])*sp.Matrix([[-2,2-t*t,2*t,-t*t]])/(1+t*t))
print("Substeps -> characteristic quartic, Cayley transform, scaled Jordan coefficient PASS")
b=sp.symbols('b')
u1=v+(b-2*v+w)/g
L=b-v+d*x+r*(u1-u)
assert all(sp.cancel(a)==0 for a in sp.Matrix([x+d*b,b,u1,v])-G*V-
           L*sp.Matrix([d,1,1/g,0])/(1+r/g))
print("Lift defect identity (C2) in raw coordinates for arbitrary new V PASS")
table=json.loads(Path(__file__).with_name("energy_coefficients.json").read_text())["upper"]
H=sp.zeros(4)
for ij,terms in table.items():
    i,j=map(int,ij)
    H[i,j]=H[j,i]=sum(c*r**ir*g**ig*d**id_ for ir,ig,id_,c in terms)
D=r*d*d*x*x+r*(u-v)**2+(w-(1-d*d)*v-d*x)**2
loss=g**2*(g-d*d)*(g*(4-d*d)+4*r*(4-g))*D
B=(G*(r+g)).applyfunc(sp.cancel)
assert sp.expand(((r+g)**2*((V.T*H*V)[0]-loss)-(V.T*B.T*H*B*V)[0]))==0
print("Exported integer table versus raw substeps, exact scalar balance PASS")
