"""Independent polygon assembly in physical grid coordinates. Python 3.9+."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from p2_phase4 import DIRECTIONS, CANDIDATES, stencil

def side(P,Q,A):
    return (Q[0]-P[0])*(A[1]-P[1])-(Q[1]-P[1])*(A[0]-P[0])

def edges(P):
    return zip(P,P[1:]+P[:1])

def area_inside(S,T):
    for P,Q in edges(T):
        cut = []
        for A,B in edges(S):
            x,y = side(P,Q,A),side(P,Q,B)
            if x>=0:
                cut.append(A)
            if x*y<0:
                cut.append(tuple(a+(b-a)*x/(x-y) for a,b in zip(A,B)))
        S = cut
    return abs(sum((side((0,0),A,B) for A,B in edges(S)),F(0)))/2

def triangles(a,b,up):
    A,B,C,D = (a,b),(a+1,b),(a+1,b+1),(a,b+1)
    return [[A,B,C],[A,C,D]] if up else [[A,B,D],[B,C,D]]

def edges0(T):
    return [tuple(min(x,y) for x,y in zip(A,B))
            for k in [1,0] for A,B in edges(T) if A[k]==B[k]]

def add(table,S,T,amount):
    for k,(p,q) in enumerate(zip(edges0(S),edges0(T))):
        i,j=(int(y-x) for x,y in zip(p,q))
        table[i,j]+=2*amount
        for sign in (-1,1):
            table[i+(k==0)*sign,j+(k==1)*sign]-=amount

def test(a,b,up):
    # Use local solid indices, translate the triangle for its physical position.
    flow=[T for i,j in product(range(-1,3),repeat=2) for T in triangles(i,j,True)]
    exact=defaultdict(F)
    contacts=[]
    for S in triangles(0,0,up):
        U=[(x+a,y+b) for x,y in S]
        centroid=[sum(t)/3 for t in zip(*U)]
        parts=[area_inside(U,T) for T in flow]
        assert sum(parts)==F(1,2)
        for T,area in zip(flow,parts):
            if area: add(exact,S,T,area)
        contacts.append((S,centroid))
    for ray in DIRECTIONS:
        out=exact.copy()
        for S,centroid in contacts:
            point=[v+F(d,10000) for v,d in zip(centroid,ray)]
            T,=[T for T in flow if all(side(P,Q,point)>0 for P,Q in edges(T))]
            add(out,S,T,-F(1,2))
        assert {p:v for p,v in out.items() if v}==stencil(a,b,ray,up)

if __name__=="__main__":
    pairs=list(product(CANDIDATES,repeat=2))+[(F(1,7),F(5,11)),(F(7,9),F(2,9)),(F(1,9),F(1,9))]
    for (a,b),up in product(pairs,[False,True]):
        test(a,b,up)
    print(2*len(pairs)*len(DIRECTIONS),"exact polygon-vs-edge stencil comparisons PASS")
