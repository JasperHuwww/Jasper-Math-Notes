"""Finite checks for the return orders, common boxes and detours.
Each experiment targets a stated subargument, not the incidence theorem.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb
from random import Random


def powers():
    # Coordinates are independent exponents of X or k, X bounded below.
    for X, k in [(1, 0), (0, 1)]:
        w, n, R = 3*X+4*k, 9*X+11*k, X+k
        H, I, T = w+Q(X, 2), n+w, Q(2, 5)*n
        assert H == Q(2, 3)*n - Q(5, 6)*w
        assert k-2*X == Q(31*k-2*n, 9)
        assert 2*k-R == Q(20*k-n, 9)
        assert 6*w == 2*n+2*k
        assert n+3*R+I-2*w-k == 6*w-4*k
        assert I+w+R == 2*n-2*R
        assert n+I+w+2*R-3*w-k-6*w == -X-5*k
        assert n+I+w+k+2*R-3*w-k-6*w == -X-4*k
        assert I+H+w-k-Q(X, 2) == 2*n
        assert 4*(Q(X, 8)+Q(k, 2)) == Q(X, 2)+2*k
        assert Q(X, 8)+Q(k, 2) >= n*Q(1, 72)
        d = 3*w+k-2*R
        assert d == 7*X+11*k
        assert 2*d-n == 5*X+11*k
        assert T+2*R < 2*w+k
        assert T+2*k < 4*X+8*k
        assert H-R == Q(5, 2)*X+3*k
        r = w+k-2*R
        assert max(H-R-r, 2*(H-R)-3*r, 3*(H-R)-Q(11, 2)*r) <= 2*X
        for ell in [Q(1), Q(3, 2), Q(2), Q(3)]:
            B = (4-ell)*k/3
            L = 2*w-R+ell*k
            assert max(4*X+8*k, T) <= L
            assert 3*B+L+n == 2*d


def quarters():
    cases = 0
    for N in range(80, 600):
        blocks = [(N*i//16, N*(i+1)//16) for i in range(16)]
        assert all(N/32 <= b-a < N//4 for a, b in blocks)
        for start in range(N):
            assert any((a-start) % N + (b-a) <= N//4 for a, b in blocks)
            cases += 1
    return cases


def filters(rng):
    # All other supports meet the fixed support at most twice.
    total = 0
    for _ in range(400):
        m, n = rng.randint(8, 41), rng.randint(5, 30)
        masses = [rng.randint(1, 100) for _ in range(n)]
        price = [0]*m
        for a in masses:
            for z in rng.sample(range(m), rng.randrange(3)):
                price[z] += a
        B = rng.randint(5, 100)
        bad = {z for z in range(m) if price[z] > B}
        assert B*len(bad) <= 2*sum(masses)
        assert len(bad | {(z-1) % m for z in bad}) <= 2*len(bad)
        total += len(bad)
    return total


def common_majorant(rng):
    # Each representative's measure has 24 atoms of unit mass.
    # An atom spoils at most K rows and K columns, never its own.
    K, total, used = 2, 0, 0
    for _ in range(80):
        n = 30
        pairs = [(i, j) for i in range(n) for j in range(n) if rng.random() < .6]
        def law(i, j):
            rows = [a for a in range(n) if a != i]
            cols = [b for b in range(n) if b != j]
            return [(set(rng.sample(rows[:rng.choice([4,n])], K)),
                     set(rng.sample(cols[:rng.choice([4,n])], K))) for _ in range(24)]
        pool = []
        first = law(*pairs[0])
        pool.append(first)
        exceptional = []
        for ax in [0, 1]:
            high = [v for v in range(n) if sum(v in t[ax] for t in first) > 6]
            assert len(high) <= 4*K
            for v in high:
                row = [p for p in pairs if p[ax] == v]
                if not row:
                    continue
                new = law(*row[0])
                pool.append(new)
                bad = [p for p in row if sum(p[1-ax] in t[1-ax] for t in new) > 12]
                assert len(bad) <= 2*K
                exceptional += bad
        pool.extend(law(*p) for p in exceptional)
        assert len(pool) <= 1+8*K*(1+2*K)
        for i,j in pairs:
            assert any(sum(i not in r and j not in c for r,c in rep) >= 12 for rep in pool)
        total += len(pairs)
        used += len(pool)
    return total, used


def arrays(rng):
    total = 0
    for _ in range(140):
        d, e, n = [rng.randint(4, 9) for _ in range(3)]
        layers = [{(a,b) for a,b in product(range(d),range(e))
                   if rng.random() < .76} for _ in range(n)]
        sigma = Q(sum(map(len, layers)), n*d*e)
        for r in range(1, min(4,n)+1):
            sizes = [len(set.intersection(*(layers[i] for i in ix)))
                     for ix in combinations(range(n),r)]
            mu = Q(sum(sizes),comb(n,r))
            expected = sum(comb(sum(p in layer for layer in layers),r)
                           for p in product(range(d),range(e)))
            assert sum(sizes) == expected
            if r <= sigma*n/4:
                assert mu >= (sigma/2)*(sigma/4)**r * d*e
            total += len(sizes)
    return total


def obstruction():
    tested = 0
    for b in range(2, 6):
        for q in range(2, 6):
            # Two entries per index group on each of the first axes.
            seq = [(x,y,(x//2)*q + y//2) for x,y in product(range(2*b),range(2*q))]
            for i,j,k in product(range(1,2*b),range(1,2*q),range(1,b*q)):
                cells = {(x<i,y<j,z<k) for x,y,z in seq}
                assert len(cells) < 8
                tested += 1
    return tested


def cycles(rng):
    # Actual rational clone splitting, oriented inequalities, and
    # one directed veto. The scaled variables include tied positions.
    count = 0
    for _ in range(130):
        n = rng.randint(3, 7)
        A = [[Q(rng.randrange(7),6) for _ in range(n)] for _ in range(n)]
        M = sum(map(sum, A))
        D = M/n
        left = [max(1,ceil(sum(row)/D)) for row in A]
        right = [max(1,ceil(sum(col)/D)) for col in zip(*A)]
        rows = [i for i in range(n) for _ in range(left[i])]
        cols = [j for j in range(n) for _ in range(right[j])]
        assert max(len(rows), len(cols)) <= 2*n
        B = [[A[i][j]/left[i]/right[j] for j in cols] for i in rows]
        assert sum(map(sum,B)) == M
        assert max(map(sum,B)) <= D and max(map(sum,zip(*B))) <= D
        a = range(len(rows))
        b = range(len(cols))
        order = [[rng.randrange(4) for _ in b] for _ in a]
        walk, wedge, veto = 0, 0, 0
        # Veto the adjacent choice of one original right label
        # at each first edge. The budget at a shared clone is <= 1.
        ban = [[rng.randrange(n) for _ in b] for _ in a]
        for j,l in product(b, repeat=2):
            weights = [B[i][j]*B[i][l] for i in a]
            common = sum(weights)
            walk += common**2
            wedge += sum(weights[i] for i in a if order[i][j] <= order[i][l])**2
            veto += common*sum(weights[i] for i in a if cols[l] == ban[i][j])
            count += 1
        assert M**4 <= (len(rows)*len(cols))**2*walk
        assert M**4 <= 4*(len(rows)*len(cols))**2*wedge
        assert veto <= M*D
    return count


if __name__ == "__main__":
    rng = Random(10853217)
    powers()
    print("exponents ok, cyclic windows",quarters(),"heavy points",filters(rng))
    print("pairs and majorants",common_majorant(rng),"common layer subsets",arrays(rng))
    print("obstruction cuts",obstruction(),"clone column pairs",cycles(rng))
