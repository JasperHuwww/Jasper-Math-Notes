"""Finite checks for partial-faces.md. All angles here are unordered."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as choose, product
from math import comb, factorial

from check_old_nonmerger import comps

stats = Counter()
prices = Counter()


def subsets(p, k):
    return [frozenset(x) for x in choose(p, k)]


def local_rule():
    for h in range(2, 6):
        j = 2*h-2
        y = set(range(j+1))
        sides = (y-{0}, y-{1})
        x = set(range(j+1, j+h))
        z = x | {j+h}
        initial = {a for w in sides for a in subsets(w, h-1)}
        assert len(initial) == 2*comb(j, h-1)-comb(j-1, h-1)
        known = {a | x for a in initial}
        for l in range(h-1, 0, -1):
            for side in sides:
                for u in subsets(side, j-l+1):
                    for v in subsets(x, l):
                        faces = subsets(u | v, j)
                        assert len(known.intersection(faces)) >= h
                        known.update(faces)
                        stats["descents"] += 1
        assert all(frozenset(w) in known for w in sides)
        seen = {next(iter(initial))}
        for _ in range(len(initial)-1):
            a, b = next((a, b) for a in seen for b in initial-seen
                        if len(a & b) == h-2)
            seen.add(b)
            assert len((a | z) & (b | z)) == j
            for t in (a, b):
                assert len([f for f in subsets(t | z, j) if f >= t]) == h
            stats["tree edges"] += 1

    roles = [set(u+v) for u in ('afc', 'afd') for v in ('xy', 'xz', 'yz')]
    roles.extend(set(u+'xyz') for u in ('af', 'ac', 'fc', 'ad', 'fd'))
    assigned = {frozenset(u+v) for u in ('afc', 'afd') for v in 'xyz'}
    holes = {f for w in roles for f in subsets(w, 4)} - assigned
    assert len(roles) == 11 and len(holes) == 19
    for q in range(2, 9):
        records = set()
        for a, b, c in product(range(q), repeat=3):
            e = int(a == 0)
            if max(Counter([e,e,a,b,c]).values()) > 2:
                continue
            assert b != e and c != e and (b != a or c != a)
            records.add((a,0,b) if b != a else (a,1,c))
            stats["admissible pair records"] += 1
        assert len(records) <= 2*q*(q-2)
        assert bool(records) == (q > 2)


def price(H):
    m = len(H)
    K,V,F = next(t for t in comps(H,4,range(m)) if (0,1) in t[0])
    if len(V) != m:
        return None
    marks = {}
    for i,j,k in choose(range(m),3):
        if not {(i,j),(i,k),(j,k)} <= K:
            continue
        W = frozenset((H[i]&H[j]) | (H[i]&H[k]) | (H[j]&H[k]))
        if len(W) != 5 or any(len(W&H[z]) != 4 for z in (i,j,k)):
            continue
        ids = [z for z in V if len(W&H[z]) == 4]
        assert set(choose(sorted(ids),2)) <= K
        marks[W] = len(ids)
    dist = Counter(marks.values())
    A = len(K)
    C = len(F)-2*A
    assert C >= m
    assert dist[3]+3*dist[4] <= 5*(2*C-A)
    assert 3*dist[3]+6*dist[4] <= 4*A
    prices[m,A,C,dist[3],dist[4]] += 1
    return (A,C,dist[3],dist[4])


def grow(H):
    # Every tight component can be ordered from an initial angle,
    # adding exactly one point per step. Prefixes retain connectivity.
    if price(H) is None or len(H) == 5:
        return
    n = len(H)+5
    for X in choose(range(n),4):
        B = set(X) | {n}
        if all(len(B&A) <= 3 for A in H):
            grow(H+[B])


def arithmetic():
    for t in range(4,10):
        for l in range(1,70):
            r = t+l
            a = l+1
            d = Q(a,comb(r,t-1))/(l+Q(1,t))
            z = 2*l+Q(2,t)
            H = comb(t+1,2)
            assert d == Q(a*a*(t+1),H*comb(r,t))/z
            assert 1/d == Q(comb(r,t)*(t*l+1),a*a)
            assert 0 < d <= Q(4,25)
            for m in range(2,t+2):
                A = comb(m,2)-(m==t+1)
                assert 2*A <= (t-Q(2,t+1))*m
                stats["slack tests"] += 1
    for t in (4,5):
        cases = []
        for l in range(t-2, factorial(t-1)*(t-1)):
            q = Q(comb(l+t,t)*(t*l+1),(l+1)**2)
            if q.denominator == 1:
                cases.append((l,int(q)))
        assert cases == ([(2,15)] if t==4 else [(3,56),(5,182)])
    for t,l,q in [(5,1,9),(7,1,16),(6,4,210)]:
        assert q*(l+1)**2 == comb(t+l,t)*(t*l+1)


if __name__ == "__main__":
    assert __debug__
    local_rule()
    arithmetic()
    for example, target in [
        ("01234 01256 12467 12578 12459",(9,5,5,0)),
        ("01234 01256 24567 12468 12459",(9,5,2,1))]:
        H = [set(map(int,w)) for w in example.split()]
        assert all(len(a&b) <= 3 for a,b in choose(H,2))
        assert price(H) == target
        faces = {f for e in H for f in subsets(e,4)}
        histogram = Counter(len(faces.intersection(subsets(u,4)))
                            for u in subsets(range(10),5))
        assert (histogram[3],histogram[4]) == target[2:]
    prices.clear()
    grow([set(range(5)),{0,1,2,5,6}])
    print(dict(stats))
    print("connected orders", sum(prices.values()), "types", len(prices))
    print("tight price cases", {k:n for k,n in prices.items()
                                if k[3]+3*k[4] == 5*(2*k[2]-k[1])})
