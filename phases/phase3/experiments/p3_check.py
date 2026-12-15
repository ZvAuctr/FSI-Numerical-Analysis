"""New phase-3 checks. Original Robin/structure substeps versus weighted-state analysis."""
import mpmath as mp
import sympy as sp

def raw_column(state, tau, alpha, omega, r):
    x, v, f, w = state
    eta = x/omega
    prev = eta-tau*v
    older = prev-tau*w
    u_old = f/mp.sqrt(r)
    rhs = -alpha*(eta-prev)/tau + (eta-2*prev+older)/tau**2 + omega**2*eta
    u = (r*u_old/tau-rhs)/(alpha+r/tau)
    pressure = -r*(u-u_old)/tau
    following = 2*eta-prev+tau**2*(pressure-omega**2*eta)
    return [following*omega, (following-eta)/tau, mp.sqrt(r)*u, v]

def raw_matrix(s, omega, top, r):
    tau, alpha = 2*s/top, 2*top
    cols = [raw_column(mp.eye(4)[:,k],tau,alpha,omega,r) for k in range(4)]
    return mp.matrix(cols).T

def weighted_matrix(s, d, t):
    x, v, f, w = sp.symbols('x v f w')
    new_f = (t*t*f+t*((4*s-1)*v+w-d*x))/(t*t+4*s)
    new_v = v-d*x+t*(f-new_f)
    return sp.Matrix([x+d*new_v,new_v,new_f,v]).jacobian([x,v,f,w])

def exact_checks():
    t, s = sp.symbols("t s", positive=True)
    r, ident = t*t, sp.eye(4)
    g = weighted_matrix(1,2,t)
    fast = g*g+r/4*(g-ident)**2
    jordan = sp.Matrix([1,1,0,-1])*sp.Matrix([[-2,2-r,2*t,-r]])/(1+r)
    assert all(sp.factor(e)==0 for e in (g+ident)*fast/(1+r)-jordan)
    assert jordan*jordan == sp.zeros(4) or all(sp.factor(e)==0 for e in jordan*jordan)
    assert all(sp.factor(e)==0 for e in (g+ident)*jordan)
    assert sp.factor((4-4*s*s+4*r*(1/s-1)).diff(s).subs(s,1) + 8 + 4*r)==0
    m,alpha=sp.Integer(1),sp.Rational(16,3)
    vals=[4*m-4*a-k+16*a*m/alpha for k,a in [(1,3),(2,sp.Rational(5,2)),(3,1)]]
    assert vals==[0,-sp.Rational(1,2),0]
    print('Exact critical Jordan identity, nilpotency, splitting coefficient and interior-mode example: PASS')

def opnorm(a):
    return mp.svd(a,compute_uv=False)[0]

def study():
    mp.mp.dps=65
    print('mpmath',mp.__version__,'dps',mp.mp.dps,'SymPy',sp.__version__)
    # Numerical weighted update only enters as an independent comparator of the raw matrix.
    t,d,s=sp.symbols('t d s',positive=True)
    form=sp.lambdify((s,d,t),weighted_matrix(s,d,t),"mpmath")
    print('fixed safety: N, mode i, finite sampled maximum over indicated step indices')
    for n,i in [(8,1),(256,1),(256,70),(256,256)]:
        s0=mp.mpf('0.8')
        omega,top=mp.sqrt(1+i*i),mp.sqrt(1+n*n)
        r=mp.coth(i)/i
        g=raw_matrix(s0,omega,top,r)
        assert mp.norm(g-form(s0,2*s0*omega/top,mp.sqrt(r)))<mp.mpf('1e-50')
        sample=max(opnorm(g**k) for k in [0,1,5,25,100,500,2000])
        print(n,i,mp.nstr(sample,11))
    print('top mode r=0.5: epsilon, test step, scaled operator norm, predicted limiting constant')
    r=mp.mpf('0.5')
    kappa=mp.sqrt((8+4*r)/(1+r))
    target=mp.sqrt(3*(4+(2-r)**2+4*r+r*r))/(1+r)/kappa
    for exponent in [2,4,8]:
        eps=mp.mpf(10)**-exponent
        j=int(mp.nint(mp.pi/(2*kappa*mp.sqrt(eps))))
        g=raw_matrix(1-eps,mp.mpf(12),mp.mpf(12),r)
        observed=mp.sqrt(eps)*opnorm(g**j)
        print(mp.nstr(eps,3),j,mp.nstr(observed,14),mp.nstr(target,14))
    assert abs(observed-target)<mp.mpf('0.001')
    print('exact continuous histories, T=1: N, epsilon, elapsed time, |x_j|, predicted leading scale')
    for n in [64,512,4096]:
        r=mp.coth(n)/n
        eps=mp.mpf(1)/n**2
        s0=1-eps
        top=mp.sqrt(1+n*n)
        tau=2*s0/top
        kappa=mp.sqrt((8+4*r)/(1+r))
        j=min(int(mp.floor(1/tau)),int(mp.floor(mp.pi/(2*kappa*mp.sqrt(eps)))))
        d=2*s0
        xi=d/mp.sqrt(1+r)
        initial=mp.matrix([1,(1-mp.cos(xi))/d,mp.sqrt(r/(1+r))*mp.sin(xi),
                           (mp.cos(xi)-mp.cos(2*xi))/d])
        x=abs((raw_matrix(s0,top,top,r)**j*initial)[0])
        prediction=abs(-1-mp.cos(2))*abs(mp.sin(j*kappa*mp.sqrt(eps)))/(kappa*mp.sqrt(eps))
        print(n,mp.nstr(eps,5),mp.nstr(j*tau,9),mp.nstr(x,12),mp.nstr(prediction,12))
    assert abs(x/prediction-1)<mp.mpf('0.005')

if __name__=="__main__":
    exact_checks()
    study()
