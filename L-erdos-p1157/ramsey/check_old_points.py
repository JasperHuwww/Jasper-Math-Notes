"""Independent finite checks for old-points and shadow-simplex."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from fractions import Fraction as Q
from random import Random

stats = Counter()
rng = Random(1470)


def parts(vertices, linked):
    todo = set(vertices)
    while todo:
        comp = [todo.pop()]
        for x in comp:
            adj = {y for y in todo if linked(x, y)}
            todo.difference_update(adj)
            comp.extend(sorted(adj))
        yield comp


def test_order(H, t, K, C, start):
    r = len(H[0])
    S = set().union(*K)
    order = list(start)
    a, b = start
    T = {e: (H[a] & H[b]) | {rng.choice(sorted(H[e] - (H[a] & H[b])))}
         for e in start}
    old = H[a] | H[b]
    while len(order) < len(S):
        # Even a different eligible order should satisfy the bound.
        x = rng.choice([e for e in sorted(S - set(order)) if len(H[e] & old) >= t])
        T[x] = H[x] & old
        assert len(T[x]) == t
        old = old | H[x]
        order.append(x)
    ordinary = {a for a in K if H[a[0]] & H[a[1]] <= T[a[0]] & T[a[1]]}
    exc = set(K) - ordinary
    assert len(exc) <= t * (len(S)-2)
    groups = 0
    charge = Counter()
    for e in S:
        nbr = {sum(a) - e for a in ordinary if e in a}
        label = {d: next(iter(T[d] - H[e])) for d in nbr}
        counts = Counter(label.values())
        groups += len(counts)
        assert max(counts.values(), default=0) <= t
        for d, f in combinations(sorted(nbr, key=order.index), 2):
            Z = (H[d] & H[f]) - H[e]
            if not Z or label[d] == label[f]:
                continue
            key = tuple(sorted((d, f)))
            assert key in exc
            charge[key] += 1
            q = H[d] & H[f]
            assert Z == q - T[d] and len(Z) == 1
            candidates = [(q-Z) | (T[f]-q) | {x} for x in T[d]-(q-Z)]
            assert len(candidates) == 2 and T[e] in candidates
    assert max(charge.values(), default=0) <= 2
    assert C >= groups - sum(charge.values()) - 2 * len(exc) * (r - t)
    assert 2*len(K) <= t*(3+2*t*(r-t+1))*C - 4*t*(1+t*(r-t+1))
    stats["orders"] += 1
    stats["exceptional"] += len(exc)
    stats["charges"] += sum(charge.values())
    stats["two"] += sum(z == 2 for z in charge.values())


def simplices(H, t, n):
    r = len(H[0])
    faces = {frozenset(f):i for i, B in enumerate(H) for f in combinations(B,t)}
    assert len(faces) == len(H)*comb(r,t)
    count = Counter()
    for W in combinations(range(n),t+1):
        ids = [faces.get(frozenset(f)) for f in combinations(W,t)]
        if None in ids:
            continue
        if len(set(ids)) == 1:
            count["internal"] += 1
            continue
        assert len(set(ids)) == t+1
        stats["proper"] += 1
        for k in range(3,t+2):
            for I in combinations(ids,k):
                chosen = [H[i] for i in I]
                assert len(frozenset.intersection(*chosen)) == t+1-k
                assert len(frozenset.union(*chosen)) == t+1+k*(r-t)
                assert {x for a,b in combinations(chosen,2) for x in a&b} == set(W)
                count[tuple(sorted(I))] += 1
                stats["selected"] += 1
    assert count.pop("internal", 0) == len(H)*comb(r,t+1)
    assert max(count.values(),default=0)<=1


def audit(n,t,H,full=True):
    r = len(H[0])
    l = r - t
    m = len(H)
    assert all(len(e) == r for e in H)
    assert all(len(e & f) < t for e, f in combinations(H, 2))
    angles = {a for a in combinations(range(m), 2) if len(H[a[0]] & H[a[1]]) == t-1}
    def linked(a,b):
        for e in set(a) & set(b):
            if (H[sum(a)-e] & H[sum(b)-e]) - H[e]:
                return True
        return False
    flags = set()
    sizes = {}
    for K in parts(angles, linked):
        S = set().union(*K)
        span = len(frozenset.union(*(H[e] for e in S)))
        slack = l*len(S)+t+1-span
        assert slack >= 0
        sizes.update({a:(len(S),slack) for a in K})
        C = 0
        f = set()
        for e in S:
            row = {sum(a)-e:H[sum(a)-e]-H[e] for a in K if e in a}
            C += len(list(parts(row,lambda i,j: row[i]&row[j])))
            f.update((e,z) for z in frozenset.union(*row.values()))
        assert not f & flags
        flags.update(f)
        if slack:
            continue
        assert C == len(S)
        assert len(f) == 2*l*len(K) + C
        for a in rng.sample(K,min(len(K),6)):
            test_order(H,t,K,C,a)
        stats["tight"] += 1
    stats["hosts"] += 1
    if not full:
        return
    simplices(H,t,n)
    for k in range(3,m+2):
        N = 0
        covered = set()
        for I in combinations(range(m), k):
            if len(frozenset.union(*(H[e] for e in I))) <= l*k+t+1:
                covered.update(combinations(I, 2))
                N += 1
        rem = {a for a,(j,h) in sizes.items() if (h or j>=k) and a not in covered}
        assert max(Counter(e for a in rem for e in a).values(),default=0) <= k-2
        B = comb(r,t-1)
        b = min(k-2,t*(3+2*t*(l+1)))
        d = Q(m*comb(r,t),comb(n,t))
        rhs = m*(B*((n-t+1)*d/(l+1)-1)-(k-2)-Q((n-r)*b,l*b+1))
        assert k*(k-1)*N >= rhs
        stats["finite"] += 1
        stats["unglued"] += len(rem)


def run():
    for t,l in [(2,1),(3,1),(3,2),(4,1),(4,2),(5,1),(5,3),(6,2)]:
        r = l+t
        for j in range(20):
            n = r+5+j%3
            cand = [frozenset(a) for a in combinations(range(n),r)]
            rng.shuffle(cand)
            H = []
            for B in cand:
                if all(len(B&A)<t for A in H):
                    H.append(B)
                    if len(H)>=8+j%5:
                        break
            audit(n,t,H)
        # Tight growth, allowing multiple components on a single family.
        for j in range(50):
            H=[frozenset(range(r)),frozenset(range(t-1))|frozenset(range(r,r+l+1))]
            n = r+l+1
            for _ in range(18):
                e = rng.choice(H)
                used = list(range(n))
                rng.shuffle(used)
                T = frozenset(rng.sample(sorted(e),t-1))
                x = next((x for x in used if x not in e and
                          not any(T|{x}<=a for a in H)), None)
                if x is None:
                    break
                H.append(T | {x} | frozenset(range(n,n+l)))
                n += l
            audit(n,t,H,False)
        # A pencil and one transversal, with a shared (t-2)-set.
        core = frozenset(range(t-2))
        H = [core | frozenset(range(t-2,r))]
        n = r+1
        for x in range(t-2,r):
            H.append(core | {r,x} | frozenset(range(n,n+l)))
            n += l
        for _ in range(6):
            audit(n,t,H,False)
    for t in range(2,7):
        n = 2*t+2
        H = [frozenset(set(range(t+1))-{i}|{t+1+i}) for i in range(t+1)]
        audit(n,t,H)
    assert min(stats["charges"],stats["two"],stats["proper"]) > 0
    print(stats)


if __name__ == "__main__":
    run()
