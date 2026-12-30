"""Finite checks for the transport, weighted incidence and rectangle estimates."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random


def bits(x):
    return bin(x).count("1")


def example(k, rng, perturbed, cut, exact):
    # All rows in one ball about zero. The other two parts are the same
    # cube. Give their consecutive coordinates the weight of three bits.
    Y = {u:sum(((u >> b) & 1)*(7 << (3*b)) for b in range(k))
         for u in range(2**k)}
    Z = Y.copy()
    X = {b:7 << (3*b) for b in range(k)}
    # Optionally change one bit at the outputs of selected coordinate flips.
    if not exact:
        for i in Z:
            if rng.randrange(3):
                Z[i] ^= 1 << rng.randrange(3*k)
    marker = 1 << (3*k)
    if perturbed:
        # Splitting off one unit of the weight of a bit permits both the
        # shared coordinate and a true separation slack.
        X = {b:v^marker for b,v in X.items()}
    tab = [(b,t,t^(1<<b)) for b in X for t in Y if rng.randrange(5)>=cut]
    def weight(x):
        if perturbed:
            return Q(100000*bits(x & ~marker)+bits(x & marker),100001)
        return Q(bits(x))
    return tab, X, Y, Z, weight, Q(6,100001) if perturbed else Q()


def rectangles(tab):
    P = {(x,y):z for x,y,z in tab}
    rows = {x for x,y,z in tab}
    cols = {y for x,y,z in tab}
    mult = Counter()
    for x,b in product(rows,repeat=2):
        good = [(P[x,y],P[b,y]) for y in cols if (x,y) in P and (b,y) in P]
        mult.update(product(good,repeat=2))
    return sum(t*t for t in mult.values())


def verify(tab,X,Y,Z,wt,rho,rng,stats):
    n = len(Y)
    assert all(wt(X[x]^Y[t]^Z[r])<=1 for x,t,r in tab)
    assert all(wt(X[x]^X[b])>=6-rho for x,b in permutations(X,2))
    for x in X:
        assert wt(X[x])<=3
    for x,b in permutations(X,2):
        assert 2*wt(X[x]&X[b]) <= rho
    P = {(x,t):r for x,t,r in tab}
    A = {(x,r):t for x,t,r in tab}
    R = {(t,r):x for x,t,r in tab}
    deg = Counter(x for x,t,r in tab)
    assert len(tab)==len(R)==len(A)==len(P)
    maxrow = 0
    for b in X:
        row = deg[b]
        for x in X:
            if x==b:
                continue
            src,dst = set(),set()
            for t in Y:
                if (b,t) not in P or (x,t) not in P:
                    continue
                r,s=P[b,t],P[x,t]
                assert r not in src and s not in dst
                src.add(r)
                dst.add(s)
                D = Z[r]^Z[s]
                assert wt(D^X[b]^X[x])<=2
                assert wt(D)<=8 and wt(D&X[x])>=1-rho
                row += 1
                stats['common neighbours'] += 1
            assert len(src)==len(dst)
        assert row==sum(sum((x,t) in P for x in X) for t in Y if (b,t) in P)
        maxrow=max(maxrow,row)
    # Use the actual maximum row bound instead of the large theorem constant.
    K=Q(maxrow,n)
    assert sum(d*d for d in deg.values()) <= K*n*n
    tips=Counter()
    for x,t,r in tab:
        for d in Z:
            c=A.get((x,d))
            if (c,r) not in R:
                continue
            h=R[c,r]
            assert wt(X[h]^Y[t]^Z[d])<=3
            w=Q(rng.randrange(9),8)
            if w:
                tips[h,t,d]+=w
            stats['representations']+=1
    if not tips:
        return
    total=sum(tips.values())
    moment=sum(m*m for m in tips.values())
    assert sum(deg[h]**2 for h,t,d in tips) <= K*n**4
    assert sum(tips[h,t,d]/deg[h] for h,t,d in tips) <= n**2
    assert total**4<=K*n**8*moment
    for j in range(3):
        slots=Counter()
        for tip,m in tips.items():
            slots[tip[:j]+tip[j+1:]]+=m
        assert max(slots.values())<=n
        for limit in [Q(1,2),1,2,3,7]:
            mass=sum(m for m in tips.values() if m<=limit)
            assert mass**3<=K*limit*n**8
            kept=Counter(tip[:j]+tip[j+1:] for tip,m in tips.items() if m>limit)
            assert all(v*limit<=n for v in kept.values())
        cells=[(e[j-2],e[j-1],e[j]) for e in tab]
        ordinary=rectangles(cells)
        assert moment**2 <= n**3*ordinary
        assert total**8<=K**2*n**19*ordinary
        stats['orientations']+=1
    stats['weighted tips']+=len(tips)


def main():
    stats=Counter()
    rng=Random(384)
    assert 4*9*Q(17,2*8192) < Q(1,5)**2
    assert 1-Q(1,8192)-Q(3,8)>Q(3,5)
    assert 260*(Q(9,64)-Q(9,2*8192))>=36
    assert 2080*Q(3,2)**2<8192
    for k in range(2,7):
        for partial,cut,exact in product(range(2), range(4), range(2)):
            verify(*example(k,rng,partial,cut,exact),rng,stats)
            stats['tables']+=1
    print(dict(stats))


if __name__=="__main__":
    main()
