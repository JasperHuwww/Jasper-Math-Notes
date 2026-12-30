"""Finite accounting checks for reverse-masks.md on partial Latin tables."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def check(n, edges, rng, stats):
    arcs, xy, xz, yz = triangles(n, edges)
    lists = defaultdict(list)
    labels = defaultdict(set)
    masks = {}
    j10 = defaultdict(set)
    j01 = defaultdict(set)
    for (p, b), z in xy.items():
        for s in range(n):
            at_x = (p, s) in xy
            at_z = (s, z) in yz
            if at_x and not at_z:
                j10[b, s].add(p)
            if at_z and not at_x:
                j01[b, s].add(p)

    for tr in arcs.values():
        a, b, c, r, s, t = tr
        root = (a, b, c)
        lists[b, s].append(tr)
        assert s not in labels[root]
        labels[root].add(s)
        mask = {p for p in range(n) if (p, b) in xy and
                (((p, c) in xz) != ((a, xy[p, b]) in xz))}
        assert mask == masks.setdefault(root, mask)
        filled = {p for p in j10[b, s] if (p, t) in xz}
        filled |= {p for p in j01[b, s] if (p, t) not in xz}
        bad = {p for p in mask if ((p, s) in xy) != ((p, t) in xz)
               or ((s, xy[p, b]) in yz) == ((p, t) in xz)}
        assert mask - filled == bad
        assert len(filled - mask) == len(filled) - len(mask) + len(bad)
        stats['quadrant bounds'] += 1

    for (b, s), forward in list(lists.items()):
        selected = [tr for tr in forward if rng.randrange(5)]
        A = {tr[0] for tr in selected}
        assert len(A) == len(selected) == len({tr[-1] for tr in selected})
        reverse = lists.get((s, b), [])
        assert len({tr[:3] for tr in reverse}) == len(reverse)
        assert len({tr[0] for tr in reverse}) == len(reverse)
        table = {}
        for k, _, w, i, _, u in reverse:
            root = (k, s, w)
            D = masks[root] & A
            errors = 0
            active = 0
            for a, _, c, r, _, t in selected:
                W = ((i, c) in xz) == ((a, w) in xz)
                failed = W == ((i, t) in xz)
                flip1 = ((i, c) in xz) == ((r, u) in xz)
                flip2 = ((k, t) in xz) == ((r, u) in xz)
                assert ((a in D) != ((i, t) in xz)) == (failed ^ flip1 ^ flip2)
                active += int((i, t) in xz)
                errors += failed + flip1 + flip2
                stats['opposite pairs'] += 1
            assert abs(len(D)-active) <= errors
            if D:
                stats['nonempty restricted masks'] += 1
            for j in labels[root]:
                v = table[j, k] = xy[k, j]
                for p in D:
                    assert p in masks[root]
                    stats['mask evaluations'] += 1
                    stats['first sign errors'] += int(((p, v) in xz) != ((p, j) in xy))
            if len(labels[root]) > 1:
                stats['repeated root tests'] += 1
        assert len({(j, v) for (j, k), v in table.items()}) == len(table)
        assert len({(k, v) for (j, k), v in table.items()}) == len(table)
        stats['nonempty tables'] += bool(table)
    stats['systems'] += 1


def main():
    stats = Counter()
    rng = Random(328532)
    for n in range(1, 4):
        for edges in partial_latin(n):
            check(n, edges, rng, stats)
    for n in range(4, 25):
        for trial in range(23):
            row, col = (rng.sample(range(n), n) for _ in range(2))
            binary = n & (n-1) == 0 and trial % 2 == 0
            edges = [(p, s, (row[p]^col[s]) if binary else (row[p]+col[s]) % n)
                     for p, s in product(range(n), repeat=2) if rng.randrange(2)]
            check(n, edges, rng, stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
