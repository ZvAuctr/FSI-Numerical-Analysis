"""Exact certificate for the exceptional grid sizes. Python standard library only.

A rounded root table selects witnesses. Certificate acceptance uses rational
arithmetic and rigorous rounding allowances. No source files from earlier
phases, interval package, network, or numerical optimization are required.
"""
from fractions import Fraction as F
from itertools import product
from math import floor, factorial
from collections import defaultdict
from math import lcm

Q=F(3,16)
S=10**9
ERR=F(1,S)

def atan_series(x):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(20))

def root_table(n):
    # Machin's identity, checked by tangent addition with angles in (0,pi/2).
    p=16*atan_series(F(1,5))-4*atan_series(F(1,239))
    assert 16*F(1,5)**41/41+4*F(1,239)**41/41<F(1,10**25)
    pi12=F(round(p*10**12),10**12)
    assert 4**37*F(1,factorial(37))<F(1,10**15)
    table=[]
    for k in range(n):
        t=2*pi12*F(k if 2*k<=n else k-n,n)
        assert abs(t)<4
        co=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(19))
        si=sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(18))
        table.append((round(S*co),round(S*si)))
    return table

def tie_floor(x,positive):
    return floor(x)-int(x.denominator==1 and not positive)

def edge_defect(a,b,dx,dy,same):
    """Exact horizontal edge law. At a tie the directional ray chooses the trace."""
    e=defaultdict(F)
    if same:
        v=b-a
        k,f=floor(v),v-floor(v)
        for p,mass in [(0,1-a),(1,a)]:
            e[p,p+k]+=mass*(1-f)
            e[p,p+k+1]+=mass*f
    else:
        cuts=sorted({F(0),F(1),1-a} |
                    {r for j in range(-4,3) if 0<(r:=(b-a-j)/2)<1})
        for left,right in zip(cuts,cuts[1:]):
            r=(left+right)/2
            p=floor(a+r)
            q=b-a-2*r
            k,f=floor(q),q-floor(q)
            e[p,p+1+k]+=(right-left)*(1-f)
            e[p,p+2+k]+=(right-left)*f
    for r in (F(1,3),F(2,3)):
        p=tie_floor(a+r,dx>0)
        q=b-a+r if same else 1+b-a-2*r+(1-r)
        e[p,p+tie_floor(q,dy>dx)]-=F(1,2)
    return e

def stencil(a,b,direction=(1,2),same=False):
    dx,dy=direction
    out=defaultdict(F)
    for (i,j),v in edge_defect(a,b,dx,dy,same).items():
        out[i,j]+=2*v
        out[i+1,j]-=v
        out[i-1,j]-=v
    for (j,i),v in edge_defect(b,a,dy,dx,same).items():
        out[i,j]+=2*v
        out[i,j+1]-=v
        out[i,j-1]-=v
    assert sum(abs(v) for v in out.values())<=16
    return {k:v for k,v in out.items() if v}

def distance_to(value,left,h):
    return max(F(0),left-value,value-left-h)

def certificate(n):
    table=root_table(n)
    modes=[(k,l) for k,l in product(range(n),repeat=2) if k or l]
    denominators={(k,l):4*S-2*table[k][0]-2*table[l][0] for k,l in modes}
    cells=axis=tests=depth_max=0
    def visit(a,b,h,depth):
        nonlocal cells,axis,tests,depth_max
        if a>=b+h:  # admissible half-plane b>a by symmetry
            return
        cells+=1
        depth_max=max(depth_max,depth)
        ac,bc=a+h/2,b+h/2
        def mean(x):
            return F(floor(x+F(1,3))+floor(x+F(2,3)),2)
        if F(17,10)*max(distance_to(mean(ac),a,h),distance_to(mean(bc),b,h))>Q:
            axis+=1
            return
        co=stencil(ac,bc) # if ac==bc use trace b-a -> 0+
        # Use a common denominator for every integer-arithmetic frequency test.
        mult=lcm(*(v.denominator for v in co.values()))
        ints=[(i,j,int(v*mult)) for (i,j),v in co.items()]
        # h/2=max coordinate perturbation. Whole-cell Lipschitz error <= 3 h.
        target=Q+3*h
        for k,l in modes:
            dr=di=0
            for i,j,v in ints:
                x,y=table[(i*k+j*l)%n]
                dr+=v*x
                di+=v*y
            rhs=(target*(denominators[k,l]+4)+32)*mult
            if (dr*dr+di*di)*rhs.denominator**2>rhs.numerator**2:
                tests+=1
                return
        assert depth<13, (n,a,b,h)
        for u,v in product([F(0),h/2],repeat=2):
            visit(a+u,b+v,h/2,depth+1)
    for i,j in product(range(3),repeat=2):
        visit(F(i,3),F(j,3),F(1,3),0)
    return cells,axis,tests,depth_max

def grid_witnesses():
    exceptional=[n for n in range(3,21) if not any(F(2,7)<=F(j,n)<=F(1,3) for j in range(n))]
    assert exceptional==[4,5,8,11]
    print("Analytic exceptions:",exceptional,"; N=8 contains all N=4 frequencies.")
    for n in [4,5,11]:
        print("N,visited,axis leaves,Fourier leaves,max depth:",n,*certificate(n),flush=True)

DIRECTIONS=[(2,1),(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1)]
HALF=F(1,2)
THIRDS={F(1,3):F(2,3),F(2,3):F(1,3)}
CANDIDATES=[F(0),F(1,3),HALF,F(2,3)]
SUM=[1,1,1,1,1,1]
PX=[1,1,0,0,0,1]
PY_=[1,1,1,0,0,0]
PD=[0,1,1,1,0,0]
def diffrow(i,j):
    return [int(k==i)-int(k==j) for k in range(6)]

def claimed_rows(n,a,b,same):
    """Table statements written as linear equalities on six sector masses."""
    rows=[SUM+[1]]
    if n==2:
        if a in THIRDS:
            rows.append(PX+[THIRDS[a]])
        if b in THIRDS:
            rows.append(PY_+[THIRDS[b]])
        if same:
            if a in THIRDS and b==HALF or b in THIRDS and a==HALF:
                return None
            if a in THIRDS and b==0:
                rows.append(diffrow(1,4)+[0])
            if b in THIRDS and a==0:
                rows.append(diffrow(0,3)+[0])
            if a in THIRDS and b in THIRDS and a!=b:
                rows.append(diffrow(1,4)+[THIRDS[a]-THIRDS[b]])
        return rows
    if a!=b:
        return None
    if a in [0,HALF]:
        return rows if same else rows+[PD+[HALF]]
    if same:
        return rows+[PX+[THIRDS[a]],PY_+[THIRDS[a]]]
    # lambda(2/3) is opposite-sector reversal of lambda(1/3).
    base=[4,4,4,1,1,4]
    span=[-1,1,0,-1,1,0]
    if a==F(2,3):
        base=base[3:]+base[:3]
        span=span[3:]+span[:3]
    for j in range(1,6):
        rows.append([span[0]*int(k==j)-span[j]*int(k==0) for k in range(6)]
                    +[F(span[0]*base[j]-span[j]*base[0],18)])
    if n>=4:
        rows.append([1,0,0,0,0,0]+[F(base[0],18)])
    return rows

def row_basis(rows):
    mat=[list(map(F,row)) for row in rows]
    step=0
    for col in range(7):
        p=next((j for j in range(step,len(mat)) if mat[j][col]),None)
        if p is None:
            continue
        mat[p],mat[step]=mat[step],mat[p]
        mat[step]=[v/mat[step][col] for v in mat[step]]
        for j,row in enumerate(mat):
            if j!=step and row[col]:
                mat[j]=[x-row[col]*y for x,y in zip(row,mat[step])]
        step+=1
    return mat[:step]

def check_boundary():
    for n,same,a,b in product([2,3,4],[False,True],CANDIDATES,CANDIDATES):
        columns=[]
        for direction in DIRECTIONS:
            folded=defaultdict(F)
            for (i,j),value in stencil(a,b,direction,same).items():
                assert -1<=i<=2 and -1<=j<=2
                folded[i%n,j%n]+=value
            columns.append(folded)
        keys=sorted(set().union(*columns))
        actual=row_basis([SUM+[1]]+[[col[key] for col in columns]+[0] for key in keys])
        claimed=claimed_rows(n,a,b,same)
        if claimed is None:
            assert any((not any(r[:6]) and r[6]) or
                       (sum(x!=0 for x in r[:6])==1 and r[6]<0) for r in actual)
        else:
            assert actual==row_basis(claimed),(n,same,a,b,actual,claimed)
    print("Boundary algebra: 96 exact row-space/positivity checks PASS; N>=4 has no further aliasing.")
    # Normalized cubic-root mode at (t,1/2+t); the two coefficients are quadratic for 0<=t<1/6.
    for t in [F(0),F(1,24),F(1,12)]:
        co=stencil(t,t+HALF)
        c=[sum(v for (i,j),v in co.items() if (i+j)%3==k)/6 for k in range(3)]
        assert c[0]-c[2]==-3*t*t-t/2-F(3,16) and c[1]-c[2]==-3*t*t+t/2-F(3,16)
    print("Three exact interpolation identities for the N=3 equality case PASS.")

if __name__=="__main__":
    grid_witnesses()
    check_boundary()
