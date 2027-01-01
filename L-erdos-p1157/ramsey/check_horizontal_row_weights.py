"""Exact finite checks of clipping, ambient resampling, and endpoint inequalities."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def constants():
    r = Q(1,10**7)
    C = 1/(1-r)
    c = Q(".004998")
    assert Q(".99")*(1+r-r*r)/((1-r)*(1-r*r))+c < Q("1.01")
    assert Q(".5")+c*(1+r*r)*C+2*r**44 < Q(".51")
    assert Q(".51")+c+2*r < Q(".52")
    assert C*(Q(".5")+c*r+2*r*r+Q(".52")*r) < Q(".500001")
    upper = Q("1.000002")*c-Q(".005")+12*r
    assert upper < 0
    assert Q(".000098")*Q(".49")**2 - r**44/4 > Q(".00002")
    print("scaled endpoint",upper)


def clip(top, j, y, b):
    # top[h][z] is the full conditional mark average.
    assert all(sum(a) == y**j*len(a) for a in top)
    t = y**(j-1)/j if y else Q(1)
    v = [[min(Q(1),u/t) for u in row] for row in top]
    d = [sum(a)/len(a) for a in v]
    avg = sum(d)/j
    assert avg >= y
    w = sum(b**i*y**(j-1-i) for i in range(j)) if y>b else Q(0)
    assert y**j-b**j <= w*(avg-b)
    if w:
        assert w<=j*y**(j-1) and w*(1-b)<=1-b**j
    return v,w


def masks():
    tested = 0
    for p,j in [(2,2),(2,3),(3,2),(2,4)]:
        pts = list(product(range(p),repeat=j))
        for size in range(1,len(pts)+1):
            # Scale down a binary row to the nearest lower chosen rational root.
            num = next(i for i in range(12,0,-1) if i**j*len(pts)<=size*12**j)
            y = Q(num,12)
            unit = p*y**j/size
            for S in combinations(pts,size):
                vals = [[0]*p for h in range(j)]
                for z in S:
                    for h in range(j):
                        vals[h][z[h]] += 1
                clip([[k*unit for k in row] for row in vals],j,y,Q(1,p))
                tested += 1
    print("scaled masks",tested)


def samples(p,j):
    rng = Random(p*1024+j)
    V = list(product(range(p), repeat=2))
    Z = list(product(range(p), repeat=j))
    b = Q(1,p)
    det = lambda x,y: (x[0]*y[1]-x[1]*y[0])%p
    lines = {tuple(sorted(((x[0]+a*(y[0]-x[0]))%p,(x[1]+a*(y[1]-x[1]))%p)
                          for a in range(p))) for x,y in combinations(V,2)}
    assert len(lines)==p*(p+1)
    alpha = max(len(S) for k in range(len(V)+1) for S in combinations(V,k)
                if not any(set(l)<=set(S) for l in lines))
    eps = Q(2*alpha+1,2*len(V))
    hits = [0,0,0]
    for i in range(15):
        f, y, U, v, w = {},{},{},{},{}
        for r in V:
            y[r] = Q(rng.randrange(7),6) if i<9 else Q(rng.choice([5,6]),6)
            total = y[r]**j*len(Z)
            values = [min(Q(1),max(Q(0),total-k)) for k in range(len(Z))]
            rng.shuffle(values)
            f[r] = dict(zip(Z,values))
            U[r] = [[sum(f[r][z] for z in Z if z[h]==a)/p**(j-1)
                     for a in range(p)] for h in range(j)]
            v[r], w[r] = clip(U[r],j,y[r],b)
        x = sum(y[r]**j for r in V)/len(V)
        edge = Q(0)
        raw = Q(0)
        price = Q(0)
        for r,s in combinations(V,2):
            diff = det(r,s)
            for h in range(j):
                for a in range(p):
                    k = (a+diff)%p
                    edge += U[r][h][a]*U[s][h][k]
                    cost = min(w[r],w[s])*v[r][h][a]*v[s][h][k]
                    assert cost*b**(j-1)<=j**3*U[r][h][a]*U[s][h][k]
                    price += cost
                # Direct full product of two independently refreshed central lists.
                raw += sum(f[r][z]*f[s][t] for z in Z for t in Z
                           if (t[h]-z[h])%p==diff)
        assert raw == p**(2*j-2)*edge
        den = len(V)*(len(V)-1)*j*p//2
        nu = edge/den
        assert x-b**j <= (1-b**j)*eps+(len(V)-1)*price/(2*den)
        assert (len(V)-1)*j**3*nu >= 2*b**(j-1)*max(0,x-b**j-(1-b**j)*eps)
        hits[0] += x-b**j>(1-b**j)*eps
        for z in (Q(1,2),Q(2,3),Q(5,6)):
            positive = sum(max(0,sum((y[r] for r in l if y[r]>=z),Q(0))/p-b) for l in lines)
            assert j*j*(p-1)*nu*len(lines)>=2*z**(2*j-2)*positive
            high = sum(all(y[r]>=z for r in l) for l in lines)
            assert positive >= high*(z-b)
            hits[1] += high>0
            hits[2] += positive>high*(z-b)
    assert all(hits)
    print("p,j",p,j,"max line-free",alpha,"positive K, positive F, stronger",hits)


if __name__=="__main__":
    constants()
    for p in (2,3):
        for j in (2,3):
            samples(p,j)
    masks()
