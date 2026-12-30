"""Finite accounting for group-scores.md. No asymptotic inference."""
from collections import Counter
from itertools import combinations, product
from random import Random

from check_codex_pivots import partial_latin


def scores(out, stats):
    order = sorted(out, key=lambda a: (len(out[a]), a))
    j = [len(out[a]) for a in order]
    d = len(j)
    pref = 0
    err = 0
    for i, a in enumerate(order):
        pref += j[i] - i
        assert pref >= 0
        assert pref == sum(y in out[x] for x in order[:i+1] for y in order[i+1:])
        err += len(out[a] ^ set(order[:i]))
    assert pref == 0
    back = [(i, k) for i, k in combinations(range(d), 2) if order[k] in out[order[i]]]
    gap = sum(i*i - t*t for i, t in enumerate(j))
    assert gap + sum((t-i)**2 for i, t in enumerate(j)) == 2*sum(k-i for i, k in back)
    assert gap >= sum((t-i)**2 for i, t in enumerate(j))
    assert err == 2*len(back)
    assert (gap == 0) == (err == 0)
    stats['zero gaps'] += gap == 0
    stats['ordered scores'] += 1


def check_group(n, e, S, stats):
    X = [{s: z for y, s, z in e if y == x and s in S} for x in range(n)]
    Z = [{s: x for x, s, t in e if t == z and s in S} for z in range(n)]
    E = [(x,s,z) for x,s,z in e if s in S]
    P = sum(len(L)**2 for L in X)
    Q = sum(len(L)**2 for L in Z)
    assert P == sum(len(X[x]) for x,s,z in E)
    assert Q == sum(len(Z[z]) for x,s,z in E)
    a = sum(len(S - X[x].keys() - Z[z].keys()) for x,s,z in E)
    b = sum(len(X[x].keys() & Z[z].keys()) for x,s,z in E)
    assert a == len(S)*len(E) - P - Q + b
    for A, B, count in ((X,Z,P), (Z,X,Q)):
        plus = len(E)
        minus = 0
        edited = 0
        for L in A:
            out = {s:set() for s in L}
            for s,t in combinations(L, 2):
                i, j = int(t in B[L[s]]), int(s in B[L[t]])
                plus += 2*(i == j == 1)
                minus += 2*(i == j == 0)
                if i == 0:
                    out[s].add(t)
                else:
                    out[t].add(s)
            edited += sum(len(out[s] ^ (S-B[z].keys())) for s,z in L.items())
            if L:
                scores(out, stats)
        assert 2*b-count == plus-minus
        assert 2*edited == 2*a + plus + minus - len(E)
        stats['ordered overlay identities'] += 1


def main():
    stats = Counter()
    for n in range(1,7):
        pairs = list(combinations(range(n),2))
        for mask in range(1 << len(pairs)):
            out = {i:set() for i in range(n)}
            for t, (a,b) in enumerate(pairs):
                if mask >> t & 1:
                    a,b = b,a
                out[a].add(b)
            scores(out, stats)
            stats['labelled tournaments'] += 1
    for n in range(1,4):
        for e in partial_latin(n):
            for mask in range(1, 1 << n):
                check_group(n,e,{t for t in range(n) if mask >> t & 1},stats)
            stats['small boards'] += 1
    rng = Random(501929)
    for n in (5,8,13,19):
        for j in range(20):
            v = range(n)
            x,y = rng.sample(v,n),rng.sample(v,n)
            e = [(a,b,(x[a]+y[b]) % n) for a,b in product(v,repeat=2)
                 if rng.randrange(5) <= j%5]
            check_group(n,e,set(rng.sample(v,rng.randrange(1,n+1))),stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
