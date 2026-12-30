"""Check strip-transfer.md with integer numerators, including repetitions."""
from collections import Counter
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def test(n, e, S, stats):
    V = range(n)
    pairs = list(product(S, repeat=2))
    F = {(x,s) for x,s,z in e}
    T = {(z,s): x for x,s,z in e}
    f = [[2*((x,s) in F)-1 for s in V] for x in V]
    h = [[2*((z,s) in T)-1 for s in V] for z in V]
    a = [sum(row[s] for row in h) for s in V]
    assert all(a[s] == sum(row[s] for row in f) for s in S)
    gram = {(s,d): sum(row[s]*row[d] for row in f) for s,d in pairs}
    weight = {k:n+c for k,c in gram.items()}
    for s,d in pairs:
        assert weight[s,d] == 2*sum(row[s] == row[d] for row in f)
    q = lhs = res = 0
    for z in V:
        for s,d in pairs:
            if (z,s) not in T:
                continue
            r = T[z,s]
            res += weight[s,d]*h[z][d]*f[r][d]
            if (z,d) in T:
                q += int(f[r][d] == 1 and f[T[z,d]][s] == 1)
                lhs += weight[s,d]*f[r][d]
    assert lhs <= 2*n*q
    g = sum(gram[s,d]**2 for s,d in pairs)
    mu = sum(sum(row[s] for s in S)**2 for row in f)
    deg = sum(weight[s,d]*a[d] for s,d in pairs)
    assert 4*lhs == g + n*mu + deg + 2*res
    beta = max(sum(abs(sum(t*row[s] for s,t in zip(S,b))) for row in h)
               for b in product((-1,1), repeat=len(S)))
    assert abs(deg) <= 2*len(S)*n*beta
    assert abs(res) <= 2*n*n*beta
    assert g + n*mu <= 8*n*q + (4*n+2*len(S))*n*beta
    assert mu <= 4*q+(2*n+len(S))*beta
    stats['strips'] += 1
    stats['without distinct positive pairs'] += q == sum(s in S for x,s,z in e)
    stats['zero arms'] += q == 0


def main():
    stats = Counter()
    for n in range(1,4):
        for e in partial_latin(n):
            for mask in range(1 << n):
                test(n,e,[s for s in range(n) if mask >> s & 1],stats)
    rng = Random(501931)
    for n in range(4,13):
        v = range(n)
        for j in range(24):
            x,y = rng.sample(v,n),rng.sample(v,n)
            e = [(r,s,(x[r]+y[s])%n) for r,s in product(v,repeat=2) if rng.randrange(5)<=j%5]
            test(n,e,rng.sample(v,rng.randrange(1,min(9,n)+1)),stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
