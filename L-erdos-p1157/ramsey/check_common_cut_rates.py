"""Two-label stability checks, finite errors retained. See common-cut-rates.md."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from random import Random

from check_missing_energy import systems


def audit(n,E,S,stats):
    stats['cell markings'] += 1
    Y = range(n)
    rows,cols = [[{} for _ in Y] for j in range(2)]
    G = {}
    for i,b,t in E:
        sign = 1 if (i,b,t) in S else -1
        assert (i,t) not in G and i not in rows[b] and t not in cols[b]
        rows[b][i]=cols[b][t]=sign
        G[i,t]=(b,sign)
    bad = []
    J = set()
    for b in Y:
        if all(8*sum(a==sgn for a in rows[b].values())>=n for sgn in (-1,1)):
            J.add(b)
        err = set()
        M = total = same = 0
        for (i,t),(s,sgn) in G.items():
            if i not in rows[b] or t not in cols[b]:
                continue
            act = rows[b][i]*cols[b][t]
            total += sgn>0
            same += act>0
            M += act<0 and sgn>0
            if act!=sgn:
                err.add((i,t))
        assert len(err)==same-total+2*M
        bad.append(err)
    total = diag = paid = 0
    for b,s in product(J, repeat=2):
        X = rows[b].keys() & rows[s].keys()
        Z = cols[b].keys() & cols[s].keys()
        r = {i:rows[b][i]*rows[s][i] for i in X}
        l = {t:cols[b][t]*cols[s][t] for t in Z}
        wrong = {(i,t) for i in X for t in Z if r[i]!=l[t]}
        assert (wrong & G.keys()) <= (bad[b]|bad[s])
        sink = {(i,t) for i,t in product(X,Z) if G.get((i,t))==(b,-1)}
        marked = sink & wrong
        assert (sink-marked) <= bad[s]
        # An unequal support may cost at most the difference in the two sizes.
        assert 2*len(wrong)>=min(len(X),len(Z))*(len(marked)-abs(len(X)-len(Z)))
        cut = abs(2*len(wrong&G.keys())-len(wrong))
        assert len(wrong)<=2*(len(bad[b])+len(bad[s]))+cut
        total += len(sink)
        diag += len(marked)
        paid += len(sink-marked)
        stats['common supports'] += 1
    assert total==diag+paid and paid<=sum(len(bad[s]) for s in J)
    stats['sink tests'] += total
    stats['matching disagreements'] += diag
    stats['second label errors'] += paid


def exact(stats):
    for m in range(1,75):
        for a,b in product(range(m+1),repeat=2):
            cap = min(a,b)+min(m-a,m-b)
            assert cap==m-abs(a-b)
            assert 2*(a*b+(m-a)*(m-b))>=m*cap
            stats['matching capacities'] += 1
    for j in range(501):
        x = Fr(j,2000)
        if x>=Fr(1,8):
            assert (Fr(1,4)-x)**2<=x*(Fr(1,4)-x)
        else:
            assert x<=16*x*(Fr(1,4)-x)/2
    z = Fr(1,10000)
    A = 24+Fr(64,30)
    assert 32*A*z<1 and A/(1-32*A*z)<30
    assert Fr(30,4)+8*z+4<=12
    for d,eps,m in [(51200,Fr(1,10**7),5000),(100000,Fr(1,10**5),1200)]:
        lo,hi = Fr(0),Fr(1)
        for _ in range(60):
            mid = (lo+hi)/2
            if d*mid**2<Fr('2.867')**2:
                lo = mid
            else:
                hi = mid
        assert hi**2*d>=Fr('2.867')**2 and hi<Fr(1,75)
        ans = (Fr(1,75)-hi)/(2*(Fr('1.60')-hi))-48*eps-2*eps**2
        assert ans>Fr(1,m)
        print(d,'certified margin above',Fr(1,m),float(ans-Fr(1,m)))


if __name__=='__main__':
    stats = Counter()
    rng = Random(606)
    exact(stats)
    for n,E in systems():
        E = set(E)
        for S in ({e for e in sorted(E) if rng.getrandbits(1)},
                  {e for e in E if e[1]*2<n},
                  {e for e in E if (e[0]*2<n)==(e[2]*2<n)}):
            audit(n,E,S,stats)
        stats['boards'] += 1
    print(dict(stats))

