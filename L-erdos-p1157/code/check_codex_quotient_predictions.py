"""Finite accounting for quotient-predictions.md. No asymptotic removal test."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from random import Random

rng = Random(1157319)
stat = Counter()
eta = Fraction(1, 256)
r = 2 * eta
a = Fraction(1, 8)
assert a + 2 * (a + 4 * r) == Fraction(7, 16)
assert 2 * Fraction(7, 16) + 4 * r < 1
assert 4 * r + 10 * eta + Fraction(1, 20) < a


def heisenberg(q):
    def mul(X, Y):
        x, y, z = X
        u, v, w = Y
        return (x+u) % q, (y+v) % q, (z+w+x*v) % q
    def inv(X):
        x, y, z = X
        return (-x) % q, (-y) % q, (x*y-z) % q
    return list(product(range(q), repeat=3)), mul, inv


def symmetric(q):
    def mul(x, y):
        return tuple(x[i] for i in y)
    def inv(x):
        return tuple(x.index(i) for i in range(len(x)))
    return list(permutations(range(q))), mul, inv


def trial(data, central):
    G, mul, inv = data
    n = len(G)
    # Product with a real central coordinate, in units of eta/4.
    X, Y, Z = [{x: rng.choice((-1, 0, 1)) for x in G} for _ in range(3)]
    def quot(x, y):
        return mul(inv(x), y)
    for d in rng.sample(G, min(n, 6)):
        rec = []
        D, E = {}, {}
        offset_D, offset_E = {}, {}
        centre = rng.randint(-16, 16)
        mask = {(x, z) for x in G for z in G if rng.random() < .86}
        for j in G:
            p = mul(d, j)
            assert abs(X[p]-X[j]-centre) <= 20
            E[j] = quot(p, j)
            offset_E[j] = X[j]-X[p]
            assert E[j] == mul(quot(j, inv(d)), j)
            for v in G:
                i = mul(j, v)
                l = mul(p, v)
                w = quot(p, i)
                if {(j, v), (p, v), (p, w)} - mask:
                    continue
                assert mul(d, i) == l
                D[i] = quot(l, i)
                offset_D[i] = Y[i]-Y[l]
                assert w == mul(v, D[i]) == mul(E[j], v)
                assert abs(Z[w]-Z[v]-offset_D[i]) <= 8
                assert abs(Z[w]-Z[v]-offset_E[j]) <= 8
                rec.append((i,j,v,w))
        assert all(len({(e[u],e[t]) for e in rec}) == len(rec)
                   for u,t in [(0,1),(0,2),(0,3),(1,2),(1,3)])
        by_v = defaultdict(list)
        for e in rec:
            by_v[e[2]].append(e)
        for v, column in by_v.items():
            for (i,j,_,w), (b,k,_,y) in product(column,repeat=2):
                T = quot(E[j], E[k])
                U = mul(j, inv(k))
                assert mul(mul(j,T),inv(j)) == mul(mul(mul(d,U),inv(d)),inv(U))
                prediction = mul(quot(v,T),v)
                assert quot(D[i], D[b]) == prediction
                assert abs(offset_D[b]-offset_D[i]) <= 4*8 + 2*20
                if central:
                    assert prediction == T
                    stat['class two'] += 1
                elif prediction != T:
                    stat['necessary conjugations'] += 1
        # The two sides use unrelated reference symbols.
        def side():
            v0, v1 = rng.choices(G, k=2)
            I = {i:w for i,j,v,w in by_v[v0]}
            J = {j:w for i,j,v,w in by_v[v1]}
            s, t = Counter(I.values()), Counter(J.values())
            keys = defaultdict(list)
            for i,j,v,w in rec:
                if i in I and j in J:
                    keys[v,w].append((i,j))
            loss = 0
            outputs = {}
            heights = set()
            xi = Fraction(rng.choice((1,2,3)),4)
            for (v,w), pairs in keys.items():
                assert len({I[i] for i,j in pairs}) == 1
                assert len({J[j] for i,j in pairs}) == 1
                i,j = pairs[0]
                u, z = s[I[i]], t[J[j]]
                assert len(pairs) <= min(u,z)
                if len(pairs) < xi*max(u,z):
                    loss += len(pairs)
                    continue
                if 8*sum(xi*z <= s[I[b]] <= z/xi for b in I) < n:
                    continue
                h = 2**(z.bit_length()-1)
                heights.add(h)
                for i,j in pairs:
                    outputs[j,v] = w, h
            assert loss <= 2*xi*n*n
            return keys,outputs
        A,L = side()
        B,R = side()
        # A prediction is obtained at a random common column per colour pair.
        buckets = defaultdict(list)
        for j,v in L:
            for k in G:
                if (k,v) in R:
                    w,h1 = L[j,v]
                    y,h2 = R[k,v]
                    buckets[j,k,h1,h2].append((v,w,y))
        for (j,k,h1,h2), vals in buckets.items():
            v0,_,_ = rng.choice(vals)
            T = quot(E[j],E[k])
            P = mul(quot(v0,T),v0)
            counts = Counter()
            hits = 0
            for v,w,y in vals:
                if mul(quot(v,T),v) != P:
                    continue
                hits += 1
                assert len(A[v,w])*4 >= h1 and len(B[v,y])*4 >= h2
                for (i,_),(b,_) in product(A[v,w],B[v,y]):
                    assert quot(D[i],D[b]) == P
                    counts[i,b] += 1
            assert max(counts.values()) <= 2*min(h1,h2)
            assert 32*len(counts) >= hits*max(h1,h2)
            stat['predictions'] += 1
            stat['unequal scales'] += h1 != h2
            stat['replacement triples'] += sum(counts.values())
            stat['repeated row pairs'] += sum(t>1 for t in counts.values())
        stat['classes'] += 1


if __name__ == '__main__':
    for _ in range(4):
        for p in (2,3):
            trial(heisenberg(p), True)
        for m in (3,4):
            trial(symmetric(m), False)
    assert min(stat.values()) > 0
    print(dict(stat))
