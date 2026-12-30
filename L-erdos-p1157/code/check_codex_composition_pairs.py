"""Exact per-pair identities with finite error terms retained."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_pivots import partial_latin


def audit(n, E, stats, focus=False):
    V = range(n)
    F = {(x,b): z for x,b,z in E}
    G = {(x,t) for x,b,t in E}
    H = {(b,t): x for x,b,t in E}
    def g(x,t):
        return 2*int((x,t) in G)-1
    for b,s in ([(0,1)] if focus else product(V,repeat=2)):
        C = [p for p in V if (p,b) in F and (p,s) in F]
        T = [t for t in V if (b,t) in H and (s,t) in H]
        K, L = Counter(), Counter()
        for p,t in product(C,T):
            q = g(p,t)
            X = g(H[b,t],F[p,s])
            Y = g(H[s,t],F[p,b])
            K[q] += X == Y == 1
            L[q] += X == Y == -1
        ori_fail = len(C)*sum((H[b,t] in C) == (H[s,t] in C) for t in T)
        m = Counter()
        err = 0
        baseline = 0
        for i,j in [(b,s),(s,b)]:
            R = [r for r in C if (j,F[r,i]) in H]
            baseline += len(R)**2
            def W(r,p):
                return g(p,F[r,j])*g(H[j,F[r,i]],F[p,i])
            badswap = mixedbias = badcross = signed = 0
            counts = Counter()
            for r,p in product(R,C):
                q = g(p,F[r,i])
                w = W(r,p)
                signed += w
                counts[q] += w == -1
                badcross += g(r,F[p,j]) == g(p,F[r,j])
                if p in R:
                    badswap += q == g(r,F[p,i]) or W(p,r) != w
                else:
                    mixedbias += q
            err += badcross
            assert 2*sum(counts.values()) == len(R)*len(C)-signed
            assert 2*abs(counts[1]-counts[-1]) <= len(R)*(len(C)-len(R))+abs(mixedbias)+2*badswap
            for q in (1,-1):
                assert 4*counts[q] >= len(R)**2-abs(signed)-abs(mixedbias)-2*badswap
                m[q] += counts[q]
            baseline -= abs(signed)+abs(mixedbias)+2*badswap
            stats["symmetric domain tests"] += len(R)**2
        for q in (1,-1):
            assert abs(K[q]+L[q]-m[q]) <= ori_fail+err
            assert 8*K[q] >= baseline-4*(ori_fail+err+abs(K[q]-L[q]))
            stats["signed pair bounds"] += 1
        if focus:
            assert len(C) == len(T) == n//4
            assert baseline>4*(ori_fail+err+abs(K[1]-L[1]))
            assert abs(K[1] - n*n/256) <= n
            assert abs(K[-1] - 3*n*n/256) <= n
            stats["local sharpness examples"] += 1
        stats["positive finite bounds"] += any(baseline>4*(ori_fail+err+abs(K[q]-L[q])) for q in (1,-1))
    stats["boards"] += 1


def example(m):
    # A single label pair, with no global angle or spectral hypotheses.
    n = 8*m
    E = set()
    for r in range(2*m):
        i = r//m
        E.update([(r,i,r),(r,1-i,2*m+r),(2*m+r,1-i,r)])
    G = {(x,t) for x,b,t in E}
    def skew(x,y):
        return 1 if x <= y else -1
    def mark(x,t,sign):
        if sign == 1 and (x,t) not in G:
            G.add((x,t))
            E.add((x,2+(x+t)%(4*m),t))
    for r,p in product(range(2*m),repeat=2):
        same = p//m == r//m
        q = skew(p,r) if same else (-1)**p
        w = (1 if p==r else (-1)**(p+r)) if same else q
        a = skew(p,r)*(-1)**(p//2+r//2) if same else -(-1)**r
        mark(p,r,q)
        mark(p,2*m+r,a)
        mark(2*m+r,p if same else 2*m+p,a*w)
    assert len({(x,y) for x,y,z in E}) == len({(y,z) for x,y,z in E}) == len(G) == len(E)
    return n,E


def main():
    stats = Counter()
    rng = Random(1157212)
    for n in (1,2,3):
        for E in partial_latin(n):
            audit(n,E,stats)
    for n in (5,7,8,11,13,16,19,23,29,32):
        for _ in range(10):
            audit(n,[(a,b,(a+b) % n) for a,b in product(range(n),repeat=2)
                     if rng.random()<.54],stats)
    for m in (16,20,24,32,64,128):
        n,E=example(m)
        audit(n,E,stats,True)
    print(dict(stats))


if __name__ == "__main__":
    main()
