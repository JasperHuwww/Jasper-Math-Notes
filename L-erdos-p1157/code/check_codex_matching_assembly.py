"""Whole matching and perturbation identities, exact with small Gaussian integers."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157411)
stats = Counter()


def box(a):
    return sum(abs2(sum(x*y.conjugate() for x, y in zip(l, r)))
               for l in a for r in a)


def abs2(x):
    assert x.real.is_integer() and x.imag.is_integer()
    return int(x.real)**2+int(x.imag)**2


def run(n):
    X = range(n)
    rows, cols = (rng.sample(X, n) for _ in range(2))
    match = [{i: cols[(s-rows[i]) % n] for i in X} for s in X]
    kept = [{i: j for i, j in p.items() if rng.random() < .9} for p in match]
    holes = n*n-sum(map(len, kept))
    k = [[rng.choice([1+0j, -1+0j, 1j, -1j, 0j]) for _ in X] for _ in X]

    def move(p):
        q = {v: u for u, v in p.items()}
        return [[k[q[j]][p[i]] if i in p and j in q else 0j for j in X] for i in X]

    def score(f, v):
        return box([[a.conjugate()*b for a, b in zip(row, col)]
                    for row, col in zip(f, v)])

    def total(ps):
        arr = [move(p) for p in ps]
        m = sum(score(f, v) for f, v in product(arr, repeat=2))
        if n <= 6:
            check = sum(abs2(sum(t[i][j]*t[I][J]*
                                 (t[i][J]*t[I][j]).conjugate() for t in arr))
                        for i, I, j, J in product(X, repeat=4))
            assert m == check
            stats['walk expansions'] += 1
        return m

    full = total(match)
    trim = total(kept)
    assert 0 <= full-trim <= 8*holes*n**4
    assert full*n**2 >= box(k)**2
    for s, t in product(X, repeat=2):
        f = move(kept[t])
        a = score(f, move(kept[s]))
        b = score(f, move(match[s]))
        assert a <= b
        stats['strict restrictions'] += a < b
        stats['restrictions'] += 1

    p = rng.choice(match)
    q = {j: i for i, j in p.items()}
    packet = [rng.randrange(3) for _ in X]
    extensions = []
    for z in range(3):
        part = {i: p[i] for i in X if packet[i] == z}
        other = sorted(set(X)-set(part.values()))
        rng.shuffle(other)
        part.update(zip(sorted(set(X)-set(part)), other))
        extensions.append(part)
    test = move(rng.choice(match))
    blocks = 0
    expanded = 0
    for a, b in product(range(3), repeat=2):
        rev = {j: i for i, j in extensions[b].items()}
        cross = [[k[rev[j]][extensions[a][i]] for j in X] for i in X]
        block = [[cross[i][j] if packet[i] == a and packet[q[j]] == b
                  else 0j for j in X] for i in X]
        assert score(test, block) <= score(test, cross)
        blocks += score(test, block)
        expanded += score(test, cross)
        stats['mixed restrictions'] += 1
    assert score(test, move(p)) <= 9*blocks <= 9*expanded
    f = move(rng.choice(match))
    raw = err = bias = 0
    for i, I in product(X, repeat=2):
        a = [f[i][j].conjugate()*f[I][j] for j in X]
        b = [k[y][p[i]]*k[y][p[I]].conjugate() for y in X]
        z = sum((n*a[j]-sum(a))*(n*b[q[j]]-sum(b)) for j in X)
        v = n*sum(a)*sum(b)
        raw += abs2(v+z)
        bias += abs2(v)
        err += abs2(z)
    assert raw == n**4*score(f, move(p))
    assert bias <= n**4*box(k)
    assert (raw-err-bias)**2 <= 4*err*bias
    stats['complex comparisons'] += 1


if __name__ == '__main__':
    for n in range(2, 10):
        for _ in range(16):
            run(n)
    print(dict(stats))
