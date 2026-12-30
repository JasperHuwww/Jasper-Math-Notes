"""Finite accounting for missing-paths.md, with failures left in the data."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def sign(flag):
    return 2*int(flag)-1


def trial(n, edges, cnt):
    records, xy, xz, yz = triangles(n, edges)
    v = range(n)
    expected = set()
    for a, b, c, r, s, t in records.values():
        for p in v:
            if (p, b) not in xy:
                continue
            z = xy[p, b]
            W = sign((p, c) in xz)*sign((a, z) in xz)
            plus = (p, t) in xz
            opp = (r, z) in xz
            f, h = sign((p, s) in xy), sign((s, z) in yz)
            if plus != opp:
                baseline = (not plus and f == 1) or (not opp and h == 1)
                ez = plus and W != h
                ex = opp and W != f
                assert int(ez)+int(ex) == int((W == 1) != baseline)
                cnt['disjoint tests'] += 1
                if plus:
                    expected.add((t, b, z, s))
            else:
                cnt['discarded test angles'] += 1
    seen = set()
    for b, t in yz:
        r = yz[b, t]
        zs = [z for z in v if (b, z) in yz and (r, z) not in xz]
        ss = [s for s in v if (s, t) in yz and (r, s) in xy]
        assert len({yz[b, z] for z in zs}) == len(zs)
        assert len({xy[r, s] for s in ss}) == len(ss)
        for z, s in product(zs, ss):
            p, a, c = yz[b, z], yz[s, t], xy[r, s]
            if ((p, t) not in xz or (a, b) in xy or
                    (a, c) in xz or (b, c) in yz):
                cnt['rectangle exclusions'] += 1
                continue
            assert records[t, r, a] == (a, b, c, r, s, t)
            seen.add((t, b, z, s))
            h = sign((s, z) in yz)
            gt = sign((a, z) in xz)
            g = sign((p, c) in xz)
            assert abs(h*gt-g) == 2*int(g*gt != h)
            cnt['path equations'] += 1
            cnt['path failures'] += g*gt != h
    assert seen == expected
    for t, z in product(v, repeat=2):
        B = [b for b in v if (b, t) in yz]
        h = [sign((b, z) in yz) for b in B]
        g = [sign((yz[b, t], z) in xz) for b in B]
        mass = sum((b, z) in yz and (yz[b, t], z) not in xz for b in B)
        assert 4*mass == len(B)+sum(h)-sum(g)-sum(x*y for x, y in zip(h, g))
        cnt['row weights'] += 1
    cnt['systems'] += 1


def main():
    cnt = Counter()
    rng = Random(6511826)
    for n in range(1, 4):
        for edges in partial_latin(n):
            trial(n, edges, cnt)
    for n in range(4, 17):
        for _ in range(20):
            rows, cols = (rng.sample(range(n), n) for _ in range(2))
            edges = [(p, s, (rows[p] + cols[s]) % n) for p, s in product(range(n), repeat=2)
                     if rng.randrange(2)]
            trial(n, edges, cnt)
    print(dict(cnt))


if __name__ == '__main__':
    main()
