"""Exact finite tests for weighted-shadow.md, including the middle-band cut."""
from fractions import Fraction
from itertools import combinations
from random import Random


def partial_systems(n):
    blocks = list(combinations(range(n), 3))
    pairs = [set(combinations(t, 2)) for t in blocks]

    def visit(i, used, out):
        yield out
        for j in range(i, len(blocks)):
            if used.isdisjoint(pairs[j]):
                yield from visit(j+1, used | pairs[j], out+(blocks[j],))
    yield from visit(0, set(), ())


def test_pairs(dom, opp, i, j):
    a, b = dom[i], dom[j]
    common = a.keys() & b.keys()
    left = sum(x not in b and z not in opp[j] for x, z in a.items())
    right = sum(x not in a and z not in opp[i] for x, z in b.items())
    hits = [int(a[x] in opp[j]) + int(b[x] in opp[i]) for x in common]
    return len(common), left+right, hits.count(0), hits.count(2)


def records(dom, opp):
    out = {}
    for i, a in enumerate(dom):
        for j, b in enumerate(dom):
            c, u, z, q = test_pairs(dom, opp, i, j)
            r, v, t, s = test_pairs(opp, dom, i, j)
            assert u == v
            assert c+2*r == len(a)+len(b)-u-z+q
            assert r+2*c == len(a)+len(b)-u-t+s
            out[i, j] = c, u, z, q
    return out


def check(n, blocks, weights, ell):
    # All probability sums use unnormalized integer masses.
    maps = [{} for _ in range(n)]
    for block in blocks:
        for i in block:
            x, z = [v for v in block if i != v]
            assert x not in maps[i] and z not in maps[i]
            maps[i][x], maps[i][z] = z, x
    pairs = records(maps, maps)
    genuine = sum(len(set().union(*quad)) <= 7 for quad in combinations(blocks, 4))
    w = sum(weights)
    assert w > 0
    d = list(map(len, maps))
    r = [sum(weights[i] for i in a) for a in maps]
    pivot = [int(2*t >= w) for t in r]
    band = [int(2*ell*abs(2*t-w) <= w) for t in r]
    twice_g = [4*j-1-2*(2*j-1)*k for j, k in zip(pivot, band)]
    err = [abs(sum(twice_g[x]*(w*int(x in a)-r[x]) for x in range(n)))
           for a in maps]
    # Two times H, multiplied by n*w.
    twice_h = sum(r)-2*sum(max(0, 2*t-w) for t in r)
    success = gap = shadow = load = pair_loss = 0
    for (i, j), (c, u, absent, q) in pairs.items():
        wt = weights[i]*weights[j]
        cross = c-absent+q
        assert 4*c == d[i]+d[j]-u+cross
        success += wt*q
        gap += wt*(u+absent)
        pair_loss += wt*abs(3*c-d[i]-d[j])
        if j in maps[i]:
            shadow += wt
            load += wt*cross
        agree = sum(band[x] for x in range(n)
                    if (x in maps[i]) == (x in maps[j]))
        assert 2*ell*w*agree <= (w*sum(band) + ell*(
            2*twice_h+err[i]+err[j]+w*cross))
    assert gap == 2*w*sum(r)-3*sum(t*t for t in r)+success
    assert pair_loss <= gap+success
    assert sum(r)*shadow <= n*w*(5*gap+3*load)
    assert load <= 686*max(weights)**2*genuine
    if not genuine:
        assert success == sum(v*v*t for v, t in zip(weights, d))
    assert sum(wi*ei for wi, ei in zip(weights, err))**2 <= (
        12*n*w*w*(gap+success))
    return genuine


def main():
    rng = Random(700)
    arbitrary = 0
    for _ in range(600):
        n = rng.randint(2, 15)
        dom = [{x: z for x, z in enumerate(rng.sample(range(n), n))
                if rng.randrange(3)} for _ in range(rng.randint(1, 12))]
        opp = [{z: x for x, z in a.items()} for a in dom]
        arbitrary += len(records(dom, opp))

    total = free = violations = pair_count = 0
    for n in range(1, 8):
        for system in partial_systems(n):
            weights = [rng.randint(0, 8) for _ in range(n)]
            weights[rng.randrange(n)] += 1
            g = check(n, system, weights, rng.randrange(3, 10))
            total += 1
            free += int(g == 0)
            violations += g
            pair_count += n*n
    assert Fraction(24*128, 640**2) < 1
    assert Fraction(20, 640)+Fraction(1, 64)+Fraction(1, 128) < Fraction(1, 16)
    print(arbitrary, "general matching pairs,", total, "labelled linear systems,",
          free, "free,", violations, "witnesses,", pair_count, "weighted pairs passed")


if __name__ == "__main__":
    main()
