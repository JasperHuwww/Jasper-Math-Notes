"""Finite checks for the two-arm inequality, the product bound and nibble schedules."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import exp, expm1, prod, isclose
from random import Random

stats = Counter()
rng = Random(1449)


def conditional(n):
    rows = range(n)
    # A randomly subselected cyclic table. Symbols are indexed by c.
    T = {(p,y,(p+y)%n) for p in rows for y in rows if rng.randrange(3)}
    G = {(x,c) for x,y,c in T}
    mate = {(y,c):x for x,y,c in T}
    for _ in range(9):
        counts = [rng.randrange(6) for _ in rows]
        if not sum(counts):
            counts[0] = 1
        pi = [Q(k,sum(counts)) for k in counts]
        t = [Q(rng.randrange(7),6) for _ in rows]
        h = [sum(pi[c] for c in rows if (p,c) in G) for p in rows]
        L = sum(x*y for x,y in zip(t,h))/n
        err = joint = 0
        for y,c,z in product(rows, repeat=3):
            p = mate.get((y,c))
            a = mate.get((y,z))
            if p is None or a is None:
                continue
            mass = pi[c]*pi[z]/n
            joint += mass*t[p]*t[a]
            if (p,z) in G and (a,c) in G:
                err += mass
        assert L**2 <= joint <= 2*sum(x*y*(1-y) for x,y in zip(t,h))/n + err
        stats["conditional_inequalities"] += 1


def corners(n):
    # f in [0,1] at lambda=1. Use integer weights scaled by 8.
    r = range(n)
    W = {e:rng.randrange(9) for e in product(r, repeat=3)}
    P = {(a,c):sum(W[a,b,c] for b in r) for a,c in product(r,repeat=2)}
    total = sum(W[a,b,c]*W[p,b,z]*P[p,c]*P[a,z]
                for a,b,c,p,z in product(r,repeat=5))
    assert Q(total,8**4*n**7) >= Q(sum(W.values()),8*n**3)**6
    stats["product_inequalities"] += 1


def actual(n):
    r = range(n)
    cells = [(x,y,(x+y)%n) for x,y in product(r,repeat=2)]
    cells = [e for e in cells if rng.randrange(5)]
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        rec = Counter()
        lookup = {(e[i],e[k]):e for e in cells}
        for e,f in permutations(cells,2):
            if e[j]!=f[j]:
                continue
            g,h=lookup.get((f[i],e[k])),lookup.get((e[i],f[k]))
            if g is None or h is None or g[j]==h[j]:
                continue
            rec[frozenset((e,f,g,h))] += 1
        assert all(len(key)==4 and value==2 for key,value in rec.items())
        brute = {frozenset(key) for key in combinations(cells,4)
                 if all(sorted(Counter(e[x] for e in key).values()) == expected
                        for x,expected in [(i,[2,2]),(j,[1,1,2]),(k,[2,2])])}
        assert set(rec)==brute
        stats["seven_sets"] += len(rec)
        stats["seven_axes"] += 1


# Enumerate true marking paths and compare with the probability of forced
# schedules. The probability computations below use doubles.
edges = [frozenset(t) for t in ((0,1),(2,3,4),(1,2),(3,4),(0,1))]
p = 0.39
initial = {i:x for i,x in enumerate((.33,.26,.41,.62,.21))}


def enumerate_steps(force=None):
    results = Counter()
    def step(real,live,j,prob,accepted):
        if j==2:
            results[accepted] += prob
            return
        E = {i:edges[i] for i in real}
        u = dict(real)
        for v in live:
            pad = 1-sum(w for i,w in real.items() if v in edges[i])
            assert pad >= -1e-12
            if pad>1e-12:
                E[-1-v]=frozenset([v])
                u[-1-v]=pad
        due = set()
        fixed = set()
        if force is not None:
            B = set().union(*(edges[e] for e,jj in force if jj>=j))
            due = {e for e,jj in force if jj==j}
            fixed = {e for e in E if E[e]&B}
            assert due<=fixed
            prob *= exp(-p*sum(u[e] for e in fixed))*prod(expm1(p*u[e]) for e in due)
        free = list(E.keys()-fixed)
        for mask in range(1<<len(free)):
            marks = due.copy()
            z = prob
            for i,e in enumerate(free):
                if mask>>i & 1:
                    z *= -expm1(-p*u[e])
                    marks.add(e)
                else:
                    z *= exp(-p*u[e])
            killed = set().union(*(E[e] for e in marks))
            moved = frozenset((e,j) for e in marks if e>=0 and
                              all(f==e or not E[f]&E[e] for f in marks))
            boost = {i:w*exp(p*(len(E[i])-1)) for i,w in real.items() if not E[i]&killed}
            d = {v:sum(w for i,w in boost.items() if v in E[i]) for v in live-killed}
            trim = {i:w/prod(max(1,d[v]) for v in E[i]) for i,w in boost.items()}
            if any(d0>1 for d0 in d.values()):
                stats["trimming_histories"] += 1
            step(trim,live-killed,j+1,z,accepted | moved)
    step(initial,set(range(5)),0,1.0,frozenset())
    return results


def scheduled():
    truth=enumerate_steps()
    assert isclose(sum(truth.values()),1,abs_tol=1e-12)
    for k in (1,2):
        for A in combinations(range(len(edges)),k):
            if any(edges[e]&edges[f] for e,f in combinations(A,2)):
                continue
            for rounds in product(range(2),repeat=k):
                force=frozenset(zip(A,rounds))
                test=enumerate_steps(force)
                assert all(force<=key for key in test)
                a=sum(v for key,v in truth.items() if force<=key)
                b=sum(test.values())
                assert isclose(a,b,abs_tol=1e-12,rel_tol=1e-12)
                stats["schedules"]+=1


if __name__ == "__main__":
    for n in range(2,7):
        for _ in range(15):
            conditional(n)
            corners(n)
        if n<=5:
            for _ in range(6):
                actual(n)
    scheduled()
    print(dict(stats))
