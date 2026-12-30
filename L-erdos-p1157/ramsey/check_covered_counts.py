"""Check the minimal-cover encoding for covered-counts.md, including r > 3."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(260429)
stats = Counter()


def family(p, r):
    # r projections of affine functions on a prime field.
    E = [frozenset((i, (x+i*y) % p) for i in range(r))
         for x in range(p) for y in range(p)]
    tri = []
    for a, b, c in combinations(range(len(E)), 3):
        av, bv, cv = E[a], E[b], E[c]
        assert len(av & bv) <= 1
        if not av & bv or not av & cv or not bv & cv or av & bv & cv:
            continue
        tri.append(frozenset((a,b,c)))
    tables = Counter(x for T in tri for x in combinations(sorted(T), 2))
    assert max(tables.values()) <= (r-1)**2
    return E, tri


def audit(E, tri, pick, threshold, r):
    heavy = {v for v, d in Counter(x for i in pick for x in E[i]).items()
             if d >= threshold}
    H = frozenset(i for i in pick if E[i] & heavy)
    P = set()
    inside = []
    for T in tri:
        if T <= pick:
            inside.append(T)
            if len(T & H) == 2:
                P.update(T-H)
    P = frozenset(P)
    S = pick-H-P
    pool = [T for T in inside if T & S]
    rng.shuffle(pool)
    loads = Counter(i for T in pool for i in T & S)
    keep = []
    for T in pool:
        if min(loads[i] for i in T & S) == 1:
            keep.append(T)
        else:
            loads.subtract(T & S)
    shared = frozenset(i for i in S if loads[i] >= 2)
    old = H | P | shared
    u = Counter()
    by_type = defaultdict(set)
    for T in keep:
        assert all(loads[i] == 1 for i in T-old)
        k = len(T-old)
        assert k in (1, 2, 3)
        if k == 1:
            a, b = T & old
            assert not E[a] & E[b] & heavy
        u[k] += 1
        by_type[k].add(T)
        stats['type_'+str(k)] += 1
    assert len(S) == len(shared)+u[1]+2*u[2]+3*u[3]
    assert 2*len(shared) <= 2*u[1]+u[2] and len(S) <= 3*len(keep)
    assert old.union(*keep) == pick
    assert all(any(e in T and len(T & H) == 2 for T in inside) for e in P)
    stats['h'] += len(H)
    stats['p'] += len(P)
    stats['shared'] += len(shared)
    stats['covers'] += 1
    return (H,P,shared,tuple(frozenset(by_type[k]) for k in (1,2,3)))


def two_thresholds(E, tri, pick):
    k = len(pick)
    degree = Counter(v for i in pick for v in E[i])
    X = {v for v in degree if degree[v]**3 >= k}
    Y = {v for v in degree if degree[v]**3 >= k*k}
    H = {i for i in pick if E[i] & X}
    H1 = {i for i in pick if E[i] & Y}
    P0, P1 = set(), set()
    for T in tri:
        if T <= pick and len(T & H) == 2:
            a,b = T & H
            if E[a] & E[b] & Y:
                assert a in H1 and b in H1
                P1.update(T-H)
            else:
                P0.update(T-H)
    P0 -= P1
    dH = Counter(v for i in H for v in E[i])
    pairs = sum(d*(d-1)//2 for v,d in dH.items() if v not in Y)
    assert (2*pairs)**3 <= (len(E[0])*len(H))**3*k*k
    assert len(P0) <= (len(E[0])-1)**2 * pairs
    assert len(P1) <= (len(E[0])-1)**2 * len(H1)*(len(H1)-1)//2
    stats['two_thresholds'] += 1
    stats['P0'] += len(P0)
    stats['P1'] += len(P1)
    # Construct every component by additions along triangles.
    pool = {T for T in tri if T <= pick}
    remaining = set(pick)
    while remaining:
        component = set(next(T for T in pool if T <= remaining))
        while True:
            T = next((T for T in pool if T & component and T-component), None)
            if T is None:
                break
            assert T <= remaining and len(T-component) in (1,2)
            stats['add_'+str(len(T-component))] += 1
            component.update(T)
        remaining -= component
        if len(component) >= 4:
            j = len(component)
            assert 4*(j-3) >= j and 300*(j-3) >= 14*j
        stats['components'] += 1


def main():
    for p,r in ((3,3), (5,3), (5,4), (7,5)):
        E, tri = family(p,r)
        if p == 3:
            sets = [frozenset(i for i in range(len(E)) if mask >> i & 1)
                    for mask in range(1,1 << len(E))]
            sets = [B for B in sets if B == frozenset().union(*(T for T in tri if T <= B))]
        else:
            sets = [frozenset().union(*rng.sample(tri, rng.randint(1,12))) for _ in range(150)]
        for pick in sets:
            two_thresholds(E, tri, pick)
        for threshold in range(2, p+2):
            data = {}
            for pick in sets:
                key = audit(E,tri,pick,threshold,r)
                assert data.setdefault(key,pick) == pick
    # Multiply the power bound after dividing by k^k by 3d at kappa = 1/d.
    for den in (6,7,9,13,101):
        for a in range(21):
            for b in range(21):
                for c in range(11):
                    for z in range(a+b//2+1):
                        s = z+a+2*b+3*c
                        exponent = (2*den-6)*z-2*den*a-(2*den+3)*b-9*c
                        assert exponent <= -s
                        stats['power_bounds'] += 1
                        # In (8) after dividing by R^s, compare the powers
                        # of n and k separately, clearing thirds.
                        power_n = 2*z+b+3*c-s
                        power_k3 = -3*z+a-3*c+s
                        assert power_n == z-a-b <= 0
                        assert power_k3 == -2*power_n
    print(dict(stats))


if __name__ == '__main__':
    main()
