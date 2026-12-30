"""Direct checks of the common-input bound and both reverse lookups."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def test(n,e,rng,stats):
    arcs,xy,xz,yz = triangles(n,e)
    v = range(n)
    keys = set(arcs.values())
    lists = defaultdict(list)
    plus, minus = set(),set()
    for tr in keys:
        a,b,c,r,s,t = tr
        if rng.randrange(3):
            lists[a,b].append(c)
        for p in v:
            if (p,b) not in xy:
                continue
            z = xy[p,b]
            i, j = (p,s) in xy, (s,z) in yz
            if i == j:
                continue
            stats['mixed records'] += 1
            if i:
                u = xy[p,s]
                if (b,u) not in yz:
                    assert (s,z) not in yz
                    stats['double missing at row'] += 1
                    continue
                k = yz[b,u]
                other = (k,s,z,p,b,u)
                if other not in keys:
                    assert (k,s) in xy or (k,z) in xz
                    stats['extra outer pair'] += 1
                    continue
                plus.add((tr,other))
                # Both sign flips are required for equality of comparisons.
                mismatch = ((p,c) in xz) != ((k,t) in xz)
                assert mismatch == ((((p,c) in xz) == ((r,u) in xz)) ^
                                    (((k,t) in xz) == ((r,u) in xz)))
                stats['matched switches'] += 1
            else:
                y = yz[s,z]
                if (y,b) not in xy:
                    assert (p,s) not in xy
                    stats['double missing at symbol'] += 1
                    continue
                w = xy[y,b]
                other = (p,s,w,y,b,z)
                if other not in keys:
                    assert (s,w) in yz or (p,w) in xz
                    continue
                minus.add((other,tr))
    assert plus == minus
    freq = Counter()
    for (a,b),C in lists.items():
        m = len(C)
        t = [sum((p,c) in xz for c in C) for p in v]
        T = [p for p in v if (p,b) not in xy or (a,xy[p,b]) in xz]
        U = sum(t[p] for p in T)
        W = sum(t[p]**2 for p in T)
        joint = 0
        errs = 0
        for y in v:
            J = [c for c in C if (y,c) in yz and yz[y,c] in T]
            joint += len(J)**2
            errs += sum((yz[y,c],d) in xz and (yz[y,d],c) in xz
                        for c,d in product(J, repeat=2))
        assert U**2 <= n*joint and joint <= 2*(m*U-W)+errs
        for c,d in product(set(C),repeat=2):
            freq[b,c,d] += C.count(c)*C.count(d)/m**2
        # The removed restriction on the square uses precisely a two-column test.
        lhs = sum((2*((p,b) in xy)-1)*(2*t[p]-m)**2 for p in v)
        rhs = sum((2*((p,b) in xy)-1)*(2*((p,c) in xz)-1)*(2*((p,d) in xz)-1)
                  for p in v for c,d in product(C,repeat=2))
        assert lhs == rhs
        stats['common input inequalities'] += 1
        stats['nonconstant draws'] += len(set(C)) > 1
    stats['systems'] += 1


def main():
    stats = Counter()
    rng = Random(501933)
    for n in range(1,4):
        for e in partial_latin(n):
            test(n,e,rng,stats)
    for n in (5,7,8,11,16,19):
        for i in range(14):
            v = range(n)
            a,b = rng.sample(v,n),rng.sample(v,n)
            e = [(x,s,(a[x]^b[s]) if n in (8,16) else (a[x]+b[s])%n)
                 for x,s in product(v,repeat=2) if rng.randrange(5)<=i%4]
            test(n,e,rng,stats)
    for q in range(65):
        # Polynomial comparison after clearing denominators for q/64.
        k = 64
        assert (3*k+q)**2 - (24*k*k-24*q*q) == 25*q*q+6*k*q-15*k*k
    print(dict(stats))


if __name__ == '__main__':
    main()
