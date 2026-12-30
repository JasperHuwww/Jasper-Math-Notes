"""Independent finite tests for raw-slot-count.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random
from functools import reduce
from operator import xor

rng = Random(11571076)


def check_constants():
    for t, bound in ((F(1, 3), 48), (F(1, 4), 64)):
        assert (F(79, 200)**3)*t < F(1, bound)
        assert F(4, 25)*(t/5 + F(1, 25)) < F(1, bound)
        assert F(1, 8)*(t/2) == F(1, bound)
    assert 3*F(79, 200) > 2*F(79, 100)-F(2, 5) > F(7, 6)
    cases = []
    for q in range(2, 6):
        for a,b,c in product(range(1, q), repeat=3):
            if a+b+c <= q+1 and min(a,b,c)*100 > 29*q and min(b,c)*200 > 79*q:
                cases.append((q,a,b,c))
    assert cases == [(2,1,1,1), (5,2,2,2)]
    for A,B in product(combinations(range(5), 2), repeat=2):
        law = Counter((a-b) % 5 for a,b in product(A,B))
        assert max(law.values()) <= 2 and list(law.values()).count(2) <= 1
    print("rational branches and quotient-five differences", cases, 100)


def bits(mask, m):
    return [j for j in range(m) if mask >> j & 1]


def sumset(U, V, m):
    return {(x+y) % m for x in U for y in V}


def check_single_support():
    # In a homogeneous bounded system the two directed sets can be identical
    # across spokes. Test every pair and every candidate difference size.
    n = 0
    for m in range(2, 13):
        pool = {mask: bits(mask, m) for mask in range(1, 1 << m)
                if mask & 1 and bin(mask).count("1") <= m//2}
        # Translate each set to contain zero independently.
        sums = {mask: sumset(A,A,m) for mask, A in pool.items()}
        for i,A in pool.items():
            if len(sumset(A,sums[i],m)) == m:
                continue
            for j,B in pool.items():
                if len(sumset(A,sums[j],m)) == m:
                    continue
                differences = Counter((a-b) % m for a,b in product(A,B))
                # Any index-two supports force the common restricted test.
                two = m % 2 == 0 and all(x % 2 == 0 for x in A+B) and (
                    min(2*len(A), 2*len(B)) > m/2)
                limit = m//(8 if two else 4)
                size = sum(sorted(differences.values(), reverse=True)[:limit])
                assert 64*len(A)*len(B)*size <= m**4, (m,A,B,size)
                n += 1
    print("cyclic directed support pairs, modulo separate translations", n)


def check_orientations():
    n = passed = 0
    for m in range(2, 10):
        for mask in range(1, 1 << m):
            T = bits(mask, m)
            pos = [{(a+j) % m for a in T} for j in range(m)]
            neg = [{(-a+j) % m for a in T} for j in range(m)]
            for coeff in product(range(m), repeat=3):
                # Translate all offsets by the same element to set beta_0=0.
                tri = [pos[-v] for v in coeff]
                first = [len(tri[i] & tri[j]) for i,j in combinations(range(3), 2)]
                others = [len(pos[0] & neg[-v]) for v in coeff]
                copies = [pos[v] for v in coeff]
                assert first == [len(copies[i] & copies[j])
                                 for i,j in combinations(range(3), 2)]
                assert others == [len(neg[0] & U) for U in copies]
                if not any(first+others):
                    assert 4*len(T) <= m
                    passed += 1
                n += 1
    print("signed four-copy tests and disjoint examples", n, passed)


def check_origins():
    n = 0
    for m in (3, 4, 5, 6, 8, 10, 11, 12, 17):
        for _ in range(350):
            T = [None] + [bits(rng.randrange(1,1 << m), m) for i in range(3)]
            beta = [rng.randrange(m) for _ in range(4)]
            du, dv = [[0]+[rng.randrange(m) for i in range(3)] for _ in range(2)]
            d = [sum(du[1:])] + [
                du[i]+sum(dv)-dv[i] for i in range(1,4)]
            T1 = [None] + [[(t-du[i]+dv[i]) % m for t in T[i]] for i in range(1,4)]
            common = rng.randrange(m)
            beta1 = [(b-c+common) % m for b,c in zip(beta,d)]
            def errors(table, offsets, omit):
                if not omit:
                    spec = [(j,1,j) for j in range(1,4)]
                else:
                    j,k = sorted({1,2,3}-{omit})
                    spec = [(omit,1,0),(k,-1,j),(j,-1,k)]
                sets = [{(sign*x-offsets[v]) % m for x in table[i]}
                        for i,sign,v in spec]
                return [len(a & b) for a,b in combinations(sets,2)]
            for omit in range(4):
                assert errors(T, beta, omit) == errors(T1, beta1, omit)
                n += 3
    print("origin changes with signs", n)


def check_binary64():
    # Use raw slot = two low A bits, one high L bit. At p, Y_p(w) contains
    # A_p(p XOR w). All six ordered projections must recover the same table.
    V = range(1, 8)
    bases = sorted({tuple(sorted((p,q,p^q))) for p,q in combinations(V,2)})
    def row(ell, i):
        x,y = ell & 3, ell >> 2
        return (x,y,x^y)[i]
    def selected(B, C, mask):
        result = {p: {} for p in B}
        for j,(p,q) in enumerate(combinations(B,2)):
            a = (mask >> (2*j)) & 3
            result[p][p^q] = a
            result[q][p^q] = a ^ (C & 3)
        for i,p in enumerate(B):
            for j,w in enumerate(sorted(set(B)-{p})):
                result[p][w] |= ((row(C >> 2, i) >> j) & 1) << 2
        return result
    def directed(C,p,w):
        B = sorted((p,w,p^w))
        j = sorted(set(B)-{p}).index(w)
        return (row(C >> 2, B.index(p)) >> j) & 1
    def vec(B, R, p):
        return tuple(R[p][w] for w in sorted(set(B)-{p}))
    n = ns = nc = 0
    for B in bases:
        proj = {(p,q): {} for p,q in permutations(B,2)}
        for C, mask in product(range(64), repeat=2):
            R = selected(B,C,mask)
            for p,q in permutations(B,2):
                k = vec(B,R,p)+vec(B,R,q)
                assert k not in proj[p,q]
                assert R[p][p^q] & 3 ^ (R[q][p^q] & 3) == C & 3
                assert R[p][q] >> 2 == directed(C,p,q)
                proj[p,q][k] = C
                n += 1
        for d in proj.values():
            assert len(d) == 4096 and set(Counter(d.values()).values()) == {64}
    for h in V:
        lifts = [B for B in bases if h not in B]
        for C in range(64):
            for B in lifts:
                target = 1 ^ reduce(xor, (directed(C,p,h) for p in B))
                for u,v in product((0,1), repeat=2):
                    assert [u,v,target^u^v] != [directed(C,p,h) for p in B]
                    ns += 1
            for labels in permutations(range(4)):
                for i,j in combinations(range(4),2):
                    z, = set(lifts[i]) & set(lifts[j])
                    x,y = set(lifts[i]) - {z}
                    assert {x^h,y^h} == set(lifts[j]) - {z}
                    for a,b,s in product(range(4), repeat=3):
                        c,d = labels[i]^s^a, labels[j]^s^b
                        assert not (a^b == (C & 3) == c^d)
                        nc += 1
    print("binary64 input projections, sails and two crosses", n,ns,nc)


if __name__ == "__main__":
    check_constants()
    check_single_support()
    check_orientations()
    check_origins()
    check_binary64()
