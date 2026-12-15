"""Independent physical-substep check, no characteristic-root fitting."""
import mpmath as mp
mp.mp.dps = 70
M, sin, cos, sqrt, vec = mp.mpf, mp.sin, mp.cos, mp.sqrt, mp.matrix

def mode(N, i, s):
    # m=rho=beta=psi=H=1, L=pi
    om, top = sqrt(1+i*i), sqrt(1+N*N)
    alpha, tau, r = 2*top, 2*s/top, mp.coth(i)/i
    d, g = om*tau, alpha*tau
    phase = d/sqrt(1+r)
    def step(X):
        x,v,f,w = X
        y = x/om
        prev = y-tau*v
        older = prev-tau*w
        u0 = f/sqrt(r)
        rhs = -alpha*(y-prev)/tau+(y-2*prev+older)/tau**2+om**2*y
        u = (r*u0/tau-rhs)/(alpha+r/tau)
        p = -r*(u-u0)/tau
        yn = 2*y-prev+tau**2*(p-om**2*y)
        return vec([om*yn,(yn-y)/tau,sqrt(r)*u,v])
    G = mp.eye(4)
    for j in range(4):
        G[:,j] = step(mp.eye(4)[:,j])
    x = lambda n: cos(n*phase)
    V = lambda n: (x(n)-x(n-1))/d
    U = lambda n: V(n)+(V(n+1)-2*V(n)+V(n-1))/g
    Z = lambda n: vec([x(n),V(n),sqrt(r)*U(n-1),V(n-1)])
    ref = lambda n: vec([x(n),-sin(n*phase)/sqrt(1+r),-sqrt(r/(1+r))*sin((n-1)*phase)])
    n = 3
    defect = V(n+1)-V(n)+d*x(n)+r*(U(n)-U(n-1))
    resid = mp.norm(Z(n+1)-G*Z(n)-defect/(1+r/g)*vec([d,1,sqrt(r)/g,0]))
    assert resid < M("1e-53")
    init = vec([1,V(0),ref(0)[2],V(-1)])
    n = int(1/tau)
    val = (G**n * init)[:3,:]
    return mp.norm(val-ref(n)),abs(val[0]),resid

def main():
    show = lambda *args: print(*(mp.nstr(v,11) for v in args))
    residuals = []
    s = M("0.8")
    print("Fixed safety, T=1. N, i_mid, error(i=1)/tau, error(i_mid)")
    for e in (12,18,24,30):
        N = 2**e
        tau = 2*s/sqrt(1+N*N)
        i = int(mp.nint((24*mp.pi/tau**2)**(M(1)/3)))
        low,_,a = mode(N,1,s)
        mid,_,b = mode(N,i,s)
        residuals.extend([a,b])
        show(N,i,low/tau,mid)
    print("One lacunary series per q. N_j, |x_Nj| for q=0 and q=1, j*|x_Nj|/N_j for q=0")
    for j in range(1,9):
        N = 2**(3*j)
        _,val,resid = mode(N,N,1-M(1)/N**2)
        residuals.append(resid)
        show(N,val/j,val/(j*sqrt(1+N*N)),val/N)
    print("Largest absolute residual in (C2) at 70 digits")
    show(max(residuals))

if __name__ == "__main__":
    main()
