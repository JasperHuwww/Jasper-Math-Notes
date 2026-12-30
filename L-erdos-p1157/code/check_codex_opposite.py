"""Finite accounting checks for opposite-centres.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def test(n, edges, cnt):
    arc, xy, xz, yz = triangles(n, edges)
    lists = defaultdict(list)
    for rec in arc.values():
        a, b, c, r, s, t = rec
        lists[b, s].append(rec)
    for (b, s), rows in list(lists.items()):
        assert len({tr[5] for tr in rows}) == len(rows)
        assert len({tr[3] for tr in rows}) == len(rows)
        assert len({tr[0] for tr in rows}) == len(rows)
        for a, _, c, r, _, t in rows:
            for k, _, w, i, _, u in lists.get((s, b), []):
                val1 = ((i, c) in xz) == ((a, w) in xz)
                val2 = ((a, w) in xz) == ((k, t) in xz)
                angle_s = ((i, c) in xz) == ((r, u) in xz)
                angle_b = ((k, t) in xz) == ((r, u) in xz)
                assert (val1 != val2) == (angle_s != angle_b)
                assert (i, s) in xy and (s, w) not in yz
                assert (a, b) not in xy and (b, t) in yz
                # Both branch predictions use the same sign if the angle
                # at s between a and i has the required opposite crosses.
                for sigma in (False, True):
                    pred1 = ((i, t) in xz) == sigma
                    pred2 = ((a, u) in xz) != sigma
                    assert (pred1 == pred2) == (((i, t) in xz) != ((a, u) in xz))
                    assert (not pred1) <= ((val1 != pred1) + (not val2) + angle_b + angle_s)
                cnt["opposite records"] += 1
                cnt["failed switches"] += int(val1 != val2)
                cnt["valid angle pairs"] += int(not angle_s and not angle_b)
            for p in range(n):
                if (p, b) not in xy:
                    continue
                z = xy[p, b]
                if ((p, c) in xz) == ((a, z) in xz):
                    continue
                I, L = int((p, s) in xy), int((s, z) in yz)
                D, E = int((p, t) in xz), int((r, z) in xz)
                assert abs(I-D) == 2*I*(1-D)+D-I
                assert abs(L-(1-D)) == 2*L*D+1-D-L
                if I == D and L != D and D != E:
                    f, h, g, dual = 2*I-1, 2*L-1, 2*D-1, 2*E-1
                    assert f*g == h*dual == 1
                    assert g*h == f*h == dual*f == -1
                    cnt["six products"] += 1
                cnt["negative records"] += 1
    cnt["systems"] += 1


def main():
    cnt = Counter()
    rng = Random(298354)
    for n in range(1, 4):
        for edges in partial_latin(n):
            test(n, edges, cnt)
    for n in range(4, 18):
        for trial in range(29):
            row, col = (rng.sample(range(n), n) for _ in range(2))
            edges = [(p, s, (row[p]+col[s]) % n)
                     for p, s in product(range(n), repeat=2) if rng.randrange(2)]
            test(n, edges, cnt)
    print(dict(cnt))


if __name__ == "__main__":
    main()
