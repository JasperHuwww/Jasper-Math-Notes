"""Finite record, recovery and incidence tests for short-extensions.md."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

from check_codex_centre import triangles


def span(edges):
    return sum(len(set(col)) for col in zip(*edges))


def check(n,e,stats):
    arc,xy,xz,yz = triangles(n,e)
    v = range(n)
    T = sum((x,z) in xz and (s,z) in yz for x,s in xy for z in v)
    for o in range(3):
        at = defaultdict(list)
        pairs = set()
        for E in e:
            x,y,z = E[o:]+E[:o]
            at[x].append((y,z))
            pairs.add((y,z))
        plus = minus = 0
        for L in at.values():
            for (y,z),(Y,Z) in product(L,repeat=2):
                plus += (y,Z) in pairs and (Y,z) in pairs
                minus += (y,Z) not in pairs and (Y,z) not in pairs
        assert minus == sum(len(L)**2 for L in at.values()) - 2*T + plus
        stats['bad angle identities'] += 1
    roots = defaultdict(list)
    unique = set()
    for a,b,c,r,s,t in arc.values():
        roots[a,b,c].append((r,s,t))
        assert (r,b,s) not in unique
        unique.add((r,b,s))
    recovery = set()
    for (a,b,c),L in roots.items():
        for (r,s,t),(R,S,U) in permutations(L,2):
            assert span([(a,b,c),(r,s,t),(R,S,U)]) == 9
            p = {(r,b,t),(R,b,U),(a,s,t),(a,S,U),(r,s,c),(R,S,c)}
            assert len(p) == 6 and span(p) == 9
            stats['ordered pairs'] += 1
            added = []
            for x,y,z in [(r,S,U),(R,s,t)]:
                if (x,y) in xy:
                    added.append((x,y,xy[x,y]))
                if (x,z) in xz:
                    added.append((x,xz[x,z],z))
            for y,z in [(s,U),(S,t)]:
                if (y,z) in yz:
                    added.append((yz[y,z],y,z))
            assert not (set(added) & p)
            assert len(set(added)) == len(added)
            if len(added) >= 2:
                stats['two distinct crosses'] += 1
                assert span(p | set(added[:2])) <= 11
            if len(added) == 1 and (r,S) in xy:
                z = xy[r,S]
                assert z not in (c,t,U)
                assert (S,t) not in yz and (r,U) not in xz and (R,t) not in xz
                assert xy[R,S] == c and yz[S,U] == a and xz[r,c] == s
                key = (r,b,t,S,z,R)
                assert key not in recovery
                recovery.add(key)
                if (b,z) not in yz:
                    stats['charged failures'] += 1
                else:
                    stats['one-cross augmentations'] += 1
                    extra = (yz[b,z],b,z)
                    out = p | {extra,added[0]}
                    assert len(out) == 8 and span(out) <= 11
            if not added:
                stats['no crosses'] += 1


def examples():
    # Pilot examples make both outcomes of the one-cross lookup nonvacuous.
    base = [(0,0,0),(1,0,1),(2,1,0),(2,2,1),(0,1,2),(1,2,2)]
    yield 5,base
    yield 5,base+[(0,2,3)]
    yield 5,base+[(0,2,3),(3,0,3)]
    yield 6,base+[(0,2,3),(1,1,4)]
    rng = Random(501934)
    for n in (5,7,8,11,13,16,19,23):
        v = range(n)
        for trial in range(30):
            a,b = rng.sample(v,n),rng.sample(v,n)
            yield n,[(x,y,(a[x]^b[y]) if n in (8,16) else (a[x]+b[y])%n)
                for x,y in product(v,repeat=2) if rng.randrange(7) <= trial%5]


def main():
    stats = Counter()
    for n,e in examples():
        check(n,e,stats)
        stats['systems'] += 1
    for name in ['no crosses','charged failures','one-cross augmentations','two distinct crosses']:
        assert stats[name]
    print(dict(stats))


if __name__ == '__main__':
    main()
