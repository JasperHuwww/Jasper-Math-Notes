"""Independent finite tests for the two readings in letter-address.md."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(523899)
tests = Counter()


def perm(n):
    v = list(range(n))
    rng.shuffle(v)
    return v


def compare(m, n, z, scalar=False):
    # z[h][r][t] is arbitrary Latin, by base index of the output.
    H, V = range(m), range(n)
    g = [list(V) if scalar else [j % 2 for j in perm(n)] for _ in H]
    R = [[[next(r for r in V if a[r][t] == s) for t in V]
          for s in V] for a in z]
    T = [[[a[r].index(s) for r in V] for s in V] for a in z]
    left, right, queries, collisions = Counter(), Counter(), Counter(), Counter()
    count = same = 0
    for i, d, h in product(H, repeat=3):
        j, k = (i+d) % m, (h+d) % m
        for a,b,c,u,w in product(V, repeat=5):
            r1,r2 = R[i][a][u], R[j][b][u]
            v = T[k][c][r2]
            s = z[h][r1][v]
            y,r3 = R[i][a][w], R[j][b][w]
            t = T[k][c][r3]
            x = R[h][s][t]
            assert z[h][x][t] == s
            left[x,y] += 1
            queries[h,t,x] += 1
            collisions[i,d,h,a,b,c,w,g[h][s]] += 1
            same += int(g[h][s] == g[h][z[h][y][t]])
            count += 1
    assert len(queries) == m*n*n and len(set(queries.values())) == 1
    assert sum(c*c for c in collisions.values()) == same*n
    # Draw actual P keys and two starts. Free b and b'' have no tag effect.
    for d, e, f in product(H, repeat=3):
        def close(r1,r2,r3,idx,start):
            idx2 = (idx+d) % m
            a = z[idx][r1][start]
            b = z[idx2][r2][start]
            end = T[idx2][b][r3]
            return R[idx][a][end]
        for a,b,c,u,v in product(V, repeat=5):
            right[close(a,b,c,e,u),close(a,b,c,f,v)] += 1
    assert left == right
    tests["coupled records"] += count
    tests["query atoms"] += len(queries)
    if scalar:
        diff = sum(freq for (x,y),freq in right.items() if x != y)
        assert count == same+diff
        tests["scalar identities"] += 1
    return count, same, right, g


def scalar_tests():
    # F4 multiplication modulo x^2+x+1.
    M = [[0]*4,[0,1,2,3],[0,2,3,1],[0,3,1,2]]
    for coeff in product([1,2,3],repeat=3):
        z = [[[r ^ M[alpha][t] for t in range(4)] for r in range(4)]
             for alpha in coeff]
        total, same, _, _ = compare(3,4,z,True)
        good = sum(M[coeff[i]][coeff[(h+d)%3]] ==
                   M[coeff[h]][coeff[(i+d)%3]]
                   for i,h,d in product(range(3),repeat=3))
        assert same*4*27 == total*(27+3*good)


def nonlinear_tests():
    for m,n in [(3,4),(2,6)]:
        for _ in range(5):
            z = []
            for __ in range(m):
                a,b,c = perm(n),perm(n),perm(n)
                z.append([[a[(u+v)%n] for v in b] for u in c])
            compare(m,n,z)


def bit_tests():
    # Each type denotes whether a passive family changes when its
    # P or its W is shifted. The two crosses retain different partners.
    for sides in product(range(2),repeat=2):
        for own,first,second in product(range(2),repeat=3):
            mass = Counter()
            for data in product(range(2),repeat=6):
                a,b = data[:2]
                # In the own family we read v and 1+w+c.
                match = a
                pair = [b,1 ^ b] if own else [a,a]
                for i,change in enumerate((first,second)):
                    x,y = data[2+2*i:4+2*i]
                    match ^= x
                    pair[sides[i]] ^= x
                    pair[1-sides[i]] ^= y if change else x
                mass[match,pair[0],pair[1]] += 1
                tests["fresh sign assignments"] += 1
            for b in (0,1):
                if not own or first or second:
                    assert 8*mass[b,b,b] >= 64
                else:
                    assert mass[b,b,b] == 0


def answer_tests():
    # Enumerate small lists of uniform linear address queries at q=16.
    # A query reads a full field-size coordinate, plus a known permutation.
    for m in (3,4,5):
        for l in range(1,7):
            short = 0
            for names in product(range(m), repeat=l):
                # Before a named coordinate is seen its answer is uniform.
                # A word class has fraction 16^(-number of distinct names).
                short += int(4*len(set(names)) < l)
                tests["query libraries"] += 1
            assert short*m <= m**l*l
    # Match the clipping threshold and the two losses.
    for q in (4096,8192,16384):
        for i in range(1,2*q+1):
            # a = i / (2q)
            loss = max(2*(q-6)**2, (i-24)*q) - 64*i
            assert 64*loss >= q*i
            tests["good-event bounds"] += 1


if __name__ == "__main__":
    scalar_tests()
    nonlinear_tests()
    bit_tests()
    answer_tests()
    print(dict(tests))
