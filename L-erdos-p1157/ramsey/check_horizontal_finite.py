"""Finite horizontal check. The small group tests identities, not the large-prime theorem."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random


def endpoints():
    r = Q(1,10**7)
    p = 10**7
    C = 1/(1-r)
    c = Q(".0049")
    assert Q(".99")*(1+r-r*r)/((1-r)*(1-r*r))+c < Q("1.01")
    assert Q(".5")+c*(1+r*r)*C+2*r**44 < Q(".51")
    assert (1-r)*(Q(".5")-Q(".51")*r)-C/4 > Q(".24")
    assert (1+C)/2 < Q("1.01")
    assert (C+r)*(Q(".5")+c*r+2*r*r) < Q(".51")
    assert Q(".51") + c + 2*r < Q(".52")
    assert C*(Q(".5")+c*r+2*r*r+Q(".52")*r) < Q(".51")
    assert Q(".51")*(C+C*C/Q(".24")) < 4
    assert (Q(".5")-Q(".51")*r)**2-r-Q(".52")*r-r >= Q(".25")-4*r
    assert Q(".49")+Q("1.01")*r < Q(".50")
    assert Q("1.02")*c-Q(".005")+12*r < 0
    assert 4+Q("1.03")+1+2+2*r**8 < 9
    assert 9+1/Q(".48") < 12
    assert 3*p*16*p**6*r**18 <= r**9
    assert 3*p*24*p**7*r**22 < r*r
    print("scaled final upper bound",Q("1.02")*c-Q(".005")+12*r)


def group():
    """The central coordinate is in the lexicographic exterior basis."""
    p = 3
    rows = list(product(range(p), repeat=4))
    center = list(product(range(p), repeat=6))
    idx = {c:j for j,c in enumerate(center)}
    n = len(rows)*len(center)
    d = len(rows)
    step = d//p
    def wedge(u,v):
        return tuple((u[i]*v[j]-u[j]*v[i])%p for i,j in combinations(range(4),2))
    adds = {}
    for u,v in product(rows, repeat=2):
        w = wedge(u,v)
        if w not in adds:
            adds[w] = [idx[tuple((x+y)%p for x,y in zip(a,w))] for a in center]
    moves = [[(i*len(center), adds[wedge(u,v)]) for i,v in enumerate(rows)] for u in rows]
    def walk(a):
        return [-sum(a[t+perm[z]] for t,perm in m)
                for m in moves for z in range(len(center))]

    rng = Random(24771)
    f = [int(rng.randrange(9)<(1 if i%7 else 5)) for i in range(n)]
    s = sum(f)
    # g0 = n(f-x). Each walk is step*T.
    g0 = [n*t-s for t in f]
    g1 = walk(g0)
    g2 = walk(g1)
    g3 = walk(g2)
    g4 = walk(g3)
    # K and P are extracted by polynomials in T, with no central Fourier code.
    # Common scale for g,D,TD,J,P,K,F,G,TJ.
    unit = 2*(p*p-1)*step**4
    scale = n*unit
    g = [a*unit for a in g0]
    D = [a*(unit//step) for a in g1]
    TD = [a*(unit//step**2) for a in g2]
    K = [2*(p*p*a-step**2*b) for a,b in zip(g4,g2)]
    P = [2*step*(p*p*a-step**2*b) for a,b in zip(g3,g1)]
    F = [(a+b)//2 for a,b in zip(K,P)]
    G = [(a-b)//2 for a,b in zip(K,P)]
    J = [a-b for a,b in zip(P,D)]
    TJ = [a-b for a,b in zip(K,TD)]
    assert walk(F)==[step*a for a in F]
    assert walk(G)==[-step*a for a in G]
    assert walk(J)==[step*a for a in TJ]
    def br(*args):
        if len(args)==2:
            total=sum(a*b for a,b in zip(*args))
        else:
            total=sum(a*b*c for a,b,c in zip(*args))
        return Q(total,s*scale**len(args))
    U,V,nj = br(F,F),br(G,G),br(J,J)
    x,r = Q(s,n),Q(1,p)
    assert min(U,V,nj)>0 and br(J,F)==br(J,G)==0
    assert nj<=r*r*(1-x-U-V) and br(TJ,TJ)==r*r*nj
    q,s3 = br(G,F,F),br(G,G,G)
    e1 = br(D,F,K)+r*br(g,F,P)
    assert e1 == (br(D,F,F)+(1-r)*q+r*br(g,F,F)
                  +br(D,F,G)-(1-r)*q-r*br(g,F,G))
    E = [a+b for a,b in zip(P,J)]
    e2 = (r*br(g,P,K)+r*r*br(g,F,P)
          -br(D,J,K)-r*br(D,G,K)-br(J,J,TD)+br(TJ,D,E))
    # Keep errors of the three product relations separately.
    ej = br(J,P,K)-r*(br(g,P,K)-q+s3)
    et = br(TJ,P,P)+r*r*(br(g,P,P)+q-s3)
    ed = br(D,G,K)-(1-r)*(q-s3)-r*br(g,G,P)
    assert e2 == et-ej-r*ed
    assert e1 and e2
    print("vertices",n,"marks",s,"nonzero finite errors",float(e1),float(e2))


if __name__=="__main__":
    endpoints()
    group()
