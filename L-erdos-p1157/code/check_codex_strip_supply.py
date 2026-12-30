"""Integer tests of strip-supply with arbitrary angle errors."""
from collections import Counter, defaultdict
from itertools import product, permutations

from check_codex_centre import triangles
from check_codex_pivots import partial_latin
from check_codex_short import examples


def check(n, e, rows, stats):
    v = range(n)
    _, xy, xz, yz = triangles(n, e)
    f = [[2 * ((x, y) in xy) - 1 for y in v] for x in v]
    gi = [[(2 * ((x, z) in xz) - 1) * (x in rows) for z in v] for x in v]
    cut = max(sum(abs(sum(f[x][y] * a for y, a in zip(v, signs))) for x in rows)
              for signs in product([-1, 1], repeat=n))
    ds = [sum((r, b) in xy for r in rows) for b in v]
    dt = [sum((r, t) in xz for r in rows) for t in v]
    assert sum(abs(2 * a - len(rows)) for a in ds) <= cut
    pair = sum((p, b) in xy and (p, t) in xz
               for r, b, t in e if r in rows for p in rows)
    partner = sum((p, b) in xy for r, b, t in e if r in rows
                  for p in rows if (p, t) in xz)
    assert pair == partner
    assert abs(2 * pair - sum(a*a for a in dt)) <= n * cut
    assert 4 * (sum(a*a for a in ds) - 2*pair) <= 9*n*cut
    # Raw sum of moved matrices before the coefficient -4/|I|.
    moved = [[sum(gi[yz[b,z]][xy[p,b]] for b in v if (p,b) in xy and (b,z) in yz)
              for z in v] for p in v]
    for p, z in product(v, repeat=2):
        terms = [gi[yz[b,z]][xy[p,b]] for b in v if (p,b) in xy and (b,z) in yz
                 and yz[b,z] in rows]
        sign = 2*((p,z) in xz) - 1
        assert sign*moved[p][z] + len(terms) == 2*terms.count(sign)
    def fourth(m):
        return sum(sum(x*y for x,y in zip(a,b))**2 for a,b in product(m,repeat=2))
    assert fourth(moved) <= n**4 * fourth(gi)
    for b in v:
        gram = sum(sum(gi[p][c]*moved[a][xy[p,b]] for p in rows if (p,b) in xy)**2
                   for a,c in product(v, repeat=2))
        assert gram**2 <= fourth(moved) * fourth(gi)
        stats['Gram tests'] += 1
    stats['strip tests'] += 1


def charges(n, e, stats):
    data, xy, xz, yz = triangles(n, e)
    roots = defaultdict(list)
    for a,b,c,r,s,t in data.values():
        roots[a,b,c].append((r,s,t))
    seen = set()
    for (a,b,c), values in roots.items():
        for (r,s,t),(R,S,U) in permutations(values,2):
            present = [(r,S) in xy, (s,U) in yz, (r,U) in xz,
                       (R,s) in xy, (S,t) in yz, (R,t) in xz]
            if sum(present) != 1 or not any(present[:3]):
                continue
            idx = present.index(True)
            if idx == 0:
                z = xy[r,S]
                key = (idx,r,b,t,S,z,R)
                assert (R,t) not in xz and (r,U) not in xz and (S,t) not in yz
                assert xy[R,b] == U and xy[R,S] == c and yz[S,U] == a and xz[r,c] == s
                ok = (b,z) in yz
            elif idx == 1:
                x = yz[s,U]
                key = (idx,R,b,U,x,s,r)
                assert (R,t) not in xz and (r,U) not in xz and (R,s) not in xy
                assert xy[r,b] == t and xy[r,s] == c and yz[s,t] == a and xz[R,c] == S
                ok = (x,b) in xy
            else:
                d = xz[r,U]
                key = (idx,r,s,c,d,U,R)
                assert (r,S) not in xy and (R,s) not in xy and (s,U) not in yz
                assert xz[R,c] == S and xz[R,U] == b and yz[S,U] == a and xy[r,b] == t
                ok = (d,c) in yz
            assert key not in seen
            seen.add(key)
            stats['recovery ' + 'FHG'[idx]] += 1
            stats['good lifts'] += int(ok)


def main():
    stats = Counter()
    for n in range(1,4):
        for e in partial_latin(n):
            for mask in range(1, 1 << n):
                check(n,e,[x for x in range(n) if mask >> x & 1],stats)
    for n,e in examples():
        charges(n,e,stats)
    assert all(stats['recovery ' + x] for x in 'FHG')
    print(dict(stats))


if __name__ == '__main__':
    main()
