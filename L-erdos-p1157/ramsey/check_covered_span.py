"""Finite checks for the weighted stages and the binary example in covered-span.md."""
from collections import Counter
from itertools import combinations
from random import Random

rng = Random(2152026)
stats = Counter()


def vertices(blocks):
    return frozenset().union(*blocks)


def check_old(T, pair):
    V = vertices(T)
    assert len(V) == 6
    for old in combinations(V, 4):
        for seeds in combinations(old, 3):
            closed = set(seeds)
            for _ in range(3):
                for a, b in combinations(sorted(closed), 2):
                    B = pair.get((a,b))
                    if B in T:
                        closed.update(B)
            if closed == V:
                break
        else:
            raise AssertionError((T,old))
        stats['old_four'] += 1


def encoding(U, triangles):
    k = len(U)
    inside = [T for T in triangles if T <= U]
    rng.shuffle(inside)
    assert frozenset().union(*inside) == U
    degrees = Counter(v for B in U for v in B)
    heavy = {v for v in degrees if degrees[v]**3 >= k*k}
    H = {B for B in U if B & heavy}
    P = set().union(*(T-H for T in inside if len(T & H) == 2))
    stats['H'] += len(H)
    stats['P'] += len(P)
    old = H | P
    groups = []
    for size in (3,2):
        new = []
        chosen = set()
        for T in inside:
            if len(T-old) == size and not (T-old) & chosen:
                chosen.update(T-old)
                new.append(T-old)
        assert len(chosen) == size*len(new)
        if size == 2:
            for a in new:
                assert any(a < T and T-a <= old for T in inside)
        old.update(chosen)
        assert all(len(T-old) < size for T in inside)
        groups.append(new)
        stats['stage_'+str(size)] += len(new)
    for B in U-old:
        a,b = next(T-{B} for T in inside if B in T)
        assert a in old and b in old and not (a & b & heavy)
    stats['stage_1'] += len(U-old)
    # Weight is a monomial in x. Check its exponent in two within-stage orders.
    stages = [[{B} for B in H],[{B} for B in P],*groups,[{B} for B in U-old]]
    for _ in range(2):
        known = set(heavy)
        exponent = len(known)
        blocks = set()
        for stage in stages:
            rng.shuffle(stage)
            for addition in stage:
                assert not blocks & addition
                fresh = vertices(addition)-known
                exponent += len(fresh)
                known.update(fresh)
                blocks.update(addition)
        assert blocks == U and exponent == len(vertices(U))
        stats['orders'] += 1


def test_encodings(m):
    # The binary Steiner system is not assumed tripartite.
    E = sorted({frozenset((i,j,i^j)) for i,j in combinations(range(1,2**m),2)},
               key=sorted)
    pair = {p:B for B in E for p in combinations(sorted(B),2)}
    assert len(pair) == 3*len(E)
    tri = [frozenset((a,b,c)) for a,b,c in combinations(E,3)
           if a&b and b&c and a&c and not a&b&c]
    for T in tri:
        check_old(T,pair)
    if m == 3:
        for j in range(3,len(E)+1):
            for subset in combinations(E,j):
                U = frozenset(subset)
                if U == frozenset().union(*(T for T in tri if T <= U)):
                    encoding(U,tri)
    else:
        for _ in range(350):
            encoding(frozenset().union(*rng.sample(tri,rng.randint(1,22))),tri)
        for t in range(1,2**m):
            selected = [T for T in tri if sum(t in B for B in T) == 2]
            for j in range(3,8):
                encoding(frozenset().union(*rng.sample(selected,j)),tri)


def test_examples():
    n,L = 2048,64
    def cell(i,j):
        return frozenset((n+i,2*n+j,3*n+(i^j)))
    def tri(i,j,t):
        return frozenset((cell(i,j),cell(i,t^i),cell(j^t,j)))
    def good(T):
        # Use the same class throughout. Exclude symbols divisible by four.
        return all(max(B)%4 for B in T)
    def fresh(forbid,anchor=None):
        for _ in range(2000):
            i = rng.randrange(n) if anchor is None else anchor-n
            j,t = rng.randrange(n), rng.randrange(n)
            T = tri(i,j,t)
            if len(T) == 3 and not vertices(T) & forbid and good(T):
                return T
        raise AssertionError('no fresh triangle')
    table = {cell(i,j):tri(i,j,1) for i in range(L) for j in range(L)
             if (i^j)!=1 and good(tri(i,j,1))}
    witness = {}
    for C,T in table.items():
        for v in vertices(T):
            witness.setdefault(v,T)
        for arm in T-{C}:
            witness.setdefault(arm,T)
    fixed = set(witness.values())
    U0 = frozenset().union(*fixed)
    V0 = vertices(U0)
    pool = sorted(table.keys()-U0,key=sorted)
    assert len(V0) <= 3*L and len(U0) <= 12*L
    assert all(vertices([C]) <= V0 and table[C]-{C} <= U0 for C in pool)
    for k in range(1000,1012):
        for v in (k+3, k-100, k+100):
            u = next(a for a in range(6) if (v-len(V0)-11*a)%6 == 0)
            b = (v-len(V0)-11*u)//6
            q = k-3*b-6*u
            assert b>0 and 0 < q-len(U0) <= len(pool)
            used = set(V0)
            padding = []
            for _ in range(u):
                A = fresh(used)
                z = min(vertices(A))
                B = fresh((used|vertices(A))-{z},z)
                assert vertices(A) & vertices(B) == {z}
                padding.extend([A,B])
                used.update(vertices(A|B))
            for _ in range(b):
                A = fresh(used)
                padding.append(A)
                used.update(vertices(A))
            crosses = set(rng.sample(pool,q-len(U0)))
            union = frozenset().union(U0,crosses,*padding)
            assert len(union) == k and len(vertices(union)) == v
            assert {B for B in union if B <= V0}-U0 == crosses
            assert all(len(T) == 3 and len(vertices(T)) == 6 and good(T)
                       for T in [*fixed,*padding,*(table[C] for C in crosses)])
            assert all(min(B)^max(B) in B for B in union)
            stats['residue_'+str(u)] += 1
            stats['exact_binary'] += int(v == k+3)
            stats['binary_crosses'] += len(crosses)


if __name__ == '__main__':
    test_encodings(3)
    test_encodings(4)
    test_examples()
    print(dict(stats))
