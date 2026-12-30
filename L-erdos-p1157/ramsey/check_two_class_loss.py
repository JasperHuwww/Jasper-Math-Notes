"""Finite audit of the estimates on a label rectangle. Keep cut and sign errors."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from math import sqrt, isqrt
from random import Random

from check_missing_energy import decompose, systems, transpose, norm2
from check_pivot_transfer import projection

TOL = 1.e-6


def avg(seq):
    seq = list(seq)
    return sum(seq)/len(seq)


def opposite(M):
    return [[-x for x in row] for row in transpose(M)]


def heads(M,n):
    m,l = len(M),len(M[0])
    pad = [list(row)+[0]*(n-l) for row in M]+[[0]*n for _ in range(n-m)]
    dec = decompose(pad)
    ans = []
    for r in range(n+1):
        H,tail = projection(dec,r)
        D = [row[:l] for row in H[:m]]
        assert abs(norm2(H)-norm2(D))<TOL
        assert tail**2*(r+1)<=m*l+TOL
        ans.append(D)
    return ans


def masses(M,H):
    vals = []
    for p,q in zip(transpose(M),transpose(H)):
        a = avg(x*x for x in q)
        assert abs(a-avg(x*y for x,y in zip(p,q)))<TOL
        assert abs(1-a-avg((x-y)**2 for x,y in zip(p,q)))<TOL
        vals.append(a)
    return vals


def test(M,P,N,Q,Y,rows,n,m,l,r,k,stats):
    # rows hold the two row indices and the row at which Y is evaluated.
    mp,mq = len(M),len(N)
    a = masses(M,P)
    b = masses(N,Q)
    A = max(0.,avg(x*(1-y) for x,y in zip(a,b)))
    D = [[x-y for x,y in zip(row,head)] for row,head in zip(N,Q)]
    full = second = 0.
    for i,j,s in product(range(mp),range(mq),range(l)):
        v = P[i][s]*D[j][s]/(mp*mq*l)
        full += v*M[i][s]*N[j][s]
        second += v*P[i][s]*D[j][s]
    assert abs(full-A)<TOL and abs(second-A)<TOL
    raw = alt = sq = bad = 0.
    scale = 2/(n*m*l)
    for i,j,u in rows:
        for s in range(l):
            v = P[i][s]*D[j][s]
            raw += scale*v*M[i][s]*N[j][s]
            alt += scale*v*Y[u][s]
            sq += scale*v*v
            bad += scale*(M[i][s]*N[j][s]!=Y[u][s])
    assert sq<=2*A+TOL
    assert (raw-alt)**2<=8*bad*A+TOL
    cost = 2*sqrt(n/m)*sqrt(r/(k+1))
    assert abs(alt)<=cost+TOL
    cut = abs(full-raw)
    assert A<=2*cut+8*bad+2*cost+TOL
    stats['rank and sign estimates'] += 1
    stats['nonzero residual'] += sq>1.e-9
    return A


def audit(n,E,stats,rng):
    I = list(range(n))
    F = {(i,b) for i,b,t in E}
    H = {(t,b) for i,b,t in E}
    assert len(F)==len(H)==len(E)
    def sign(S,i,s):
        return 2*int((i,s) in S)-1
    def d(b,s):
        return sum(sign(F,i,s)*sign(H,t,s) for i,y,t in E if y==b)
    rng.shuffle(I)
    B,L = I[:n//2],I[n//2:]
    R = [[1 if d(b,s)>=d(s,b) else -1 for s in L] for b in B]
    data = {}
    for C in (B,L,I):
        for S in (F,H):
            M = [[sign(S,i,s) for s in C] for i in range(n)]
            data[tuple(C),id(S)] = M,heads(M,n)
    rh = heads(R,n)
    for r,t in ((1,n),(1,max(1,n//2)),(rng.randint(1,n),n)):
        k = isqrt(r*t)
        assert Fr(r,k+1)**2<=Fr(r,t) and Fr(k,t+1)**2<=Fr(r,t)
        first = []
        last = []
        for C,J,A,AH in ((L,B,R,rh[k]),(B,L,opposite(R),opposite(rh[k]))):
            m,l = len(J),len(C)
            for S,T in ((F,H),(H,F)):
                M,projs = data[tuple(C),id(S)]
                Y = data[tuple(C),id(T)][0]
                rows = [(i,J.index(b),u) for i,b,u in E if b in J]
                if S is H:
                    rows = [(u,b,i) for i,b,u in rows]
                if C is L:
                    charge = test(M,projs[r],A,AH,Y,rows,n,m,l,r,k,stats)
                    first.append((masses(M,projs[r]),charge))
                else:
                    charge = test(A,AH,M,projs[t],Y,[(b,i,u) for i,b,u in rows],
                                  n,m,l,k,t,stats)
                    last.append(([1-y for y in masses(M,projs[t])],charge))
        for (a,x),(b,y) in product(first,last):
            root = avg(a)*avg(b)
            direct = avg(a[j]*b[i]*R[i][j]**2
                         for i,j in product(range(len(b)),range(len(a))))
            assert abs(root-direct)<TOL and root<=2*(x+y)+TOL
            stats['two orientations'] += 1
        for S in F,H:
            mass = lambda C,i:norm2(data[tuple(C),id(S)][1][i])/(n*len(C))
            assert mass(I,r)<=sum(len(C)*mass(C,r)/n for C in (B,L))+TOL
            assert mass(I,t)>=sum(len(C)*mass(C,t//2)/n for C in (B,L))-TOL
            stats['whole signs'] += 1
    stats['boards'] += 1


def exact(stats):
    for i,j,k in product(range(13),repeat=3):
        a,b,c = (Fr(v,12) for v in (i,j,k))
        assert a*(1-b)+b*(1-c)-a*(1-c)==a*c*(1-b)+b*(1-a)*(1-c)
        stats['intermediate masses'] += 1
    for i in range(25,76):
        x = Fr(i,100)
        assert 32*(x*x+(1-x)**2)+32*x*(1-x)<=26
    w = Fr(1,50000)
    assert 2*w<Fr(1,10000) and 25*2*w<=Fr(1,1000)
    assert 4/(Fr(1,4)-Fr(1,1000)**2)<17
    assert 26*17*99<50000


if __name__=='__main__':
    stats = Counter()
    rng = Random(610)
    exact(stats)
    for n,E in systems():
        audit(n,E,stats,rng)
    print(dict(stats))

