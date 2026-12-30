"""Finite checks for the metric and local counts in binary-six.md §§9-13."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random

from check_codex_matched_paths import grid


def parity(n, cells, stats):
    # Compare every binary sum of cost below one to the diagonal test.
    words = [sum(1 << (i*n+a) for i,a in enumerate(e)) for e in cells]
    got = set()
    for r in range(1,6):
        for selected in combinations(words,r):
            v = 0
            for w in selected:
                v ^= w
            if v < 1<<n and bin(v).count("1") == 2:
                got.add(v)
                assert r == 4
            stats["short sums"] += 1
    H = {(t,d):x for x,t,d in cells}
    expect = set()
    for t,u in combinations(range(n),2):
        for d,v in combinations(range(n),2):
            pos = [(t,d),(u,v),(t,v),(u,d)]
            if all(a in H for a in pos):
                p,q,r,s = [H[a] for a in pos]
                if (p==q) != (r==s):
                    expect.add((1<<p) ^ (1<<q) ^ (1<<r) ^ (1<<s))
    assert got == expect
    stats["rectangular boundaries"] += len(got)


def metric(n,cells,rng,stats):
    lab = [[rng.randrange(64) for v in range(n)] for i in range(3)]
    def wt(v):
        return bin(v).count("1")
    err = {(i,j,k):lab[0][i]^lab[1][j]^lab[2][k] for i,j,k in cells}
    eps = max(map(wt,err.values()),default=0)
    for axes in ((0,1,2),(1,2,0),(2,0,1)):
        I,J,K = [lab[i] for i in axes]
        tab = [tuple(e[i] for i in axes) for e in cells]
        P,T,H,_ = grid(n,tab)
        for group in (set(range(n)),{i for i in range(n) if rng.randrange(2)}):
            if not group:
                continue
            u = I[min(group)]
            radius = max(wt(I[i]^u) for i in group)
            deg = Counter(z for i,t,z in tab if i in group)
            total = 0
            for a in range(n):
                paths = Counter()
                for i,t,z in tab:
                    l = H.get((a,z))
                    if i not in group or l not in group:
                        continue
                    assert wt(K[z]^u^J[a]) <= radius+eps
                    assert wt(J[t]^J[a]) <= 2*(radius+eps)
                    paths[t] += 1
                assert sum(paths.values()) <= len(group)**2
                assert sum(v*v for v in paths.values()) <= len(group)**3
                total += sum(paths.values())
                stats["two-step centres"] += 1
            assert total == sum(d*d for d in deg.values())
    P,T,H,_ = grid(n,cells)
    X,Y,Z = lab
    for (x,t),r in P.items():
        for d in range(n):
            if (x,d) not in T:
                continue
            c = T[x,d]
            if (c,r) in H:
                h = H[c,r]
                a,b,e = err[x,t,r],err[x,c,d],err[h,c,r]
                val = X[h]^Y[t]^Z[d]
                assert val == a^b^e
                assert wt(val)+2*wt(a&b&e) <= wt(a)+wt(b)+wt(e)
                stats["triangle errors"] += 1
            for j in range(n):
                if (j,t) not in P or (j,d) not in T:
                    continue
                y,s = T[j,d],P[j,t]
                a,b,e,f = err[x,t,r],err[j,t,s],err[x,c,d],err[j,y,d]
                val = Y[y]^Y[c]^Z[r]^Z[s]
                assert val == a^b^e^f
                assert wt(val)+3*wt(a&b&e&f) <= sum(map(wt,(a,b,e,f)))
                stats["path errors"] += 1
    for bit in (1,2,4,8,16,32):
        a,b,c = [sum(1 for v in L if v & bit) for L in lab]
        cnt = sum(sum(bool(lab[k][v] & bit) for k,v in enumerate(w)) >= 2
                  for w in cells)
        assert cnt <= a*b+b*c+c*a
        stats["rare co-occurrences"] += 1


def nonabelian(stats):
    S = list(permutations(range(3)))
    def mul(*args):
        r = (0,1,2)
        for x in args:
            r = tuple(r[i] for i in x)
        return r
    def inv(x):
        return tuple(x.index(i) for i in range(3))
    for x,b,t,c in product(S,repeat=4):
        r,s,d = mul(x,t),mul(b,t),mul(x,c)
        y = mul(inv(b),d)
        assert mul(x,t,inv(d),x) == mul(r,inv(c))
        assert mul(inv(b),r,inv(s),b,c) == y
        stats["product centres"] += 1


def mean_bound(stats):
    for q in range(2,7):
        for m in range(1,13):
            for cuts in combinations(range(1,m+q),q-1):
                ends = (0,)+cuts+(m+q,)
                a = [y-x-1 for x,y in zip(ends,ends[1:])]
                d = 1-sum(Q(v*v,m*m) for v in a)
                r = min(1-Q(a[0],m),1-Q(1,q))
                assert d <= 2*r-Q(q,q-1)*r*r
                stats["distance comparisons"] += 1


def main():
    stats = Counter()
    rng = Random(380)
    for n in range(2,8):
        for add in ([lambda x,y:(x+y)%n,lambda x,y:x^y] if n in (2,4)
                    else [lambda x,y:(x+y)%n]):
            for h in range(6):
                cells = [(x,y,add(x,y)) for x,y in product(range(n), repeat=2)
                         if h==0 or rng.randrange(4)]
                metric(n,cells,rng,stats)
                if n <= 4:
                    parity(n,cells,stats)
                stats["boards"] += 1
    nonabelian(stats)
    mean_bound(stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
