"""Compare exact rational Laurent stencils from triangle clipping and sheared edge supports."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import floor, pi
import cmath

FLUID = (((0,0),(1,0),(1,1)), ((0,0),(1,1),(0,1)))
SOLID = (((0,0),(1,0),(0,1)), ((1,0),(1,1),(0,1)))

def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]
def minus(a,b):
    return a[0]-b[0],a[1]-b[1]
def shift(p,a,b):
    return [(F(x)+a,F(y)+b) for x,y in p]
def edge(p,q,v):
    return cross(minus(q,p),minus(v,p))
def cut(poly,p,q):
    out=[]
    for i,v in enumerate(poly):
        old=poly[i-1]
        a,b=edge(p,q,old),edge(p,q,v)
        if (a>=0)!=(b>=0):
            t=a/(a-b)
            out.append((old[0]+t*(v[0]-old[0]),old[1]+t*(v[1]-old[1])))
        if b>=0:
            out.append(v)
    return out
def area(poly):
    return sum((cross(poly[i-1],v) for i,v in enumerate(poly)),F(0))/2
def gradients(tri):
    assert 2*area(tri)==1
    return [(tri[(i+1)%3][1]-tri[(i+2)%3][1],
             tri[(i+2)%3][0]-tri[(i+1)%3][0]) for i in range(3)]
def clean(d):
    return {k:v for k,v in d.items() if v}

def geometry(a,b):
    exact,sampled=defaultdict(F),defaultdict(F)
    for solid in SOLID:
        st=shift(solid,a,b)
        sg=gradients(st)
        centroid=tuple(sum(v[j] for v in st)/3 for j in range(2))
        total,hits=F(0),0
        for i,j in product(range(2),repeat=2):
            for fluid in FLUID:
                ft=shift(fluid,i,j)
                fg=gradients(ft)
                polygon=st[:]
                for k in range(3):
                    polygon=cut(polygon,ft[k-1],ft[k])
                weight=area(polygon)
                total+=weight
                inside=all(edge(ft[k-1],ft[k],centroid)>0 for k in range(3))
                hits+=inside
                for k,l in product(range(3),repeat=2):
                    index=(int(ft[l][0])-solid[k][0],int(ft[l][1])-solid[k][1])
                    dot=sg[k][0]*fg[l][0]+sg[k][1]*fg[l][1]
                    exact[index]+=weight*dot
                    sampled[index]+=F(inside,2)*dot
        assert (total,hits)==(F(1,2),1)
    return clean(exact),clean(sampled)

def edge_weights(a,b):
    cuts={F(0),F(1),1-a}
    cuts.update(c for k in range(-4,3) if 0<(c:=(b-a-k)/2)<1)
    pts=sorted(cuts)
    exact,sampled=defaultdict(F),defaultdict(F)
    for lo,hi in zip(pts,pts[1:]):
        r=(lo+hi)/2
        p=floor(a+r)
        v=b-a-2*r
        k=floor(v)
        f=v-k
        exact[p,p+1+k]+=(hi-lo)*(1-f)
        exact[p,p+2+k]+=(hi-lo)*f
    for r,t in [(F(1,3),F(2,3)),(F(2,3),F(1,3))]:
        p=floor(a+r)
        sampled[p,p+1+floor(b-a-2*r+t)]+=F(1,2)
    return exact,sampled

def stencil(a,b):
    result=[]
    for xweights,yweights in zip(edge_weights(a,b),edge_weights(b,a)):
        co=defaultdict(F)
        for (i,j),v in xweights.items():
            co[i,j]+=2*v
            co[i-1,j]-=v
            co[i+1,j]-=v
        for (j,i),v in yweights.items():
            co[i,j]+=2*v
            co[i,j-1]-=v
            co[i,j+1]-=v
        result.append(clean(co))
    return tuple(result)
def norm(n,exact,quad):
    roots=[cmath.exp(2j*pi*k/n) for k in range(n)]
    def evaluate(poly,z,w):
        return sum(v*z**i*w**j for (i,j),v in poly.items())
    return max(abs(evaluate(exact,z,w)-evaluate(quad,z,w))/(abs(z-1)**2+abs(w-1)**2)
               for z,w in product(roots,repeat=2) if z!=1 or w!=1)
def modulo_grid(poly,n):
    co=defaultdict(F)
    for (i,j),v in poly.items():
        co[i%n,j%n]+=v
    return clean(co)

if __name__=="__main__":
    shifts=[(F(1,2),F(0)),(F(0),F(1,2)),(F(0),F(1,1000)),(F(1,1000),F(0)),
            (F(1,2),F(501,1000)),(F(501,1000),F(1,2)),(F(2,7),F(3,8)),
            (F(8,9),F(4,5)),(F(1,4),F(5,6))]
    print("shift  rational exact and quadrature stencils  D_2   D_3   D_8 (norms rounded)")
    for a,b in shifts:
        ex,qu=geometry(a,b)
        assert (ex,qu)==stencil(a,b)
        equal2=modulo_grid(ex,2)==modulo_grid(qu,2)
        assert equal2==((a,b) in [(F(1,2),F(0)),(F(0),F(1,2))])
        for n in [3,4,5,8]:
            assert modulo_grid(ex,n)!=modulo_grid(qu,n)
        print(str((str(a),str(b))),"MATCH",*(f"{norm(n,ex,qu):.8f}" for n in [2,3,8]))
