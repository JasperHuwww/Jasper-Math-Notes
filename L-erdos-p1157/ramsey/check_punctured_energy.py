"""Exact finite checks for punctured-energy.md and all-singletons.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(1157908)


def op(w, s):
    return s if w == s else w ^ s


def tilt(b):
    # Check every direction pair and each conditional row support.
    V = range(b+1)
    count = 0
    for a in V:
        allowed = set(V)-{0, a}
        for c0 in (True, False):
            rows = {x: Counter() for x in allowed}
            for c in V:
                if (c == 0) != c0 or (a == c != 0):
                    continue
                xs = set(V)-{0,a,c,a^c}
                assert len(xs) == b+1-2**((a!=0)+(c!=0))
                for x in xs:
                    rows[x][x^c] += 1
                    count += 1
            for x in allowed:
                expected = {x} if c0 else allowed-{x,x^a}
                assert rows[x] == Counter(expected)
    return count


def exclusion(b):
    # Check the ordered pullback of H(w,t)H(w',t).
    P = range(1,b+1)
    laws = Counter()
    count = 0
    for t,w in permutations(P,2):
        for v in set(P)-{t}:
            a = w^v
            rs = set(P)-{t,w,v}
            weights = {r^w for r in rs}
            assert weights == set(P)-{a,w,w^t}
            for x in weights:
                laws[a,x] += 1
                count += 1
    for a in range(b+1):
        assert len({laws[a,x] for x in set(P)-{a}}) == 1
        assert laws[a,0] == 0 and laws[a,a] == 0
    assert sum(laws[0,x] for x in P)*(b-2) == count
    return count


def gram(b, m):
    # Fix z_1=0 by translation. Test conditional marginals exactly.
    V = range(b+1)
    f = {x: rng.choice((-1,1)) for x in range(1,b+1)}
    count = 0
    trace4 = trace2 = 0
    for a in V:
        D = set(V)-{0,a}
        avg = Q(sum(f[x]*f[x^a] for x in D),len(D))
        atoms = Counter()
        for other in product(V,repeat=m-2):
            z = (0,a)+other
            good = set(V)-set(z)
            for x in good:
                atoms[x] += Q(1,len(good))
            dev = Q(len(D)-len(good),len(good))
            assert dev <= Q(m-2,b+1-m)
            count += 1
            if count % 11:
                continue
            h = [[sum(f[x^v]*f[x^w] for x in good) for v in z] for w in z]
            h2 = [[sum(v*w for v,w in zip(r,s)) for s in h] for r in h]
            tr2 = sum(h2[i][i] for i in range(m))
            tr4 = sum(x*x for row in h2 for x in row)
            assert tr2**3 <= tr4*(m*len(good))**2
            trace4 += Q(tr4,(m*len(good))**4)
            trace2 += Q(tr2,(m*len(good))**2)
        assert set(atoms) == D and len(set(atoms.values())) == 1
        assert sum(atoms[x]*f[x]*f[x^a] for x in D) == avg*(b+1)**(m-2)
    assert trace2**3 <= trace4*(count//11)**2
    return count


def beta(b):
    V = range(b+1)
    P = range(1,b+1)
    chi = lambda z: (-1)**bin(z).count("1")
    count = 0
    for z in product((-1,1), repeat=b):
        f = (0,)+z
        d = [Q(sum(f[x]*f[x^a] for x in P), b-(a!=0)) for a in V]
        hat = []
        for k in V:
            p = Q(sum(f[x]*chi(k&x) for x in P),b)
            s = sum(d[a]*chi(k&a) for a in V)/(b+1)
            assert s == p**2-(1-p**2)/(b*b-1)
            hat.append(s)
            count += 1
        assert sum(u**2 for u in hat) == sum(v**2 for v in d)/(b+1)
        if b == 7 and count % 128 == 0:
            cycle = sum(d[a]*d[c]*d[e]*d[a^c^e] for a,c,e in product(V,repeat=3))
            assert cycle/(b+1)**3 == sum(u**4 for u in hat)
    return count


def walk(b):
    P = range(1,b+1)
    counts = Counter()
    total = 0
    for z in product(P,repeat=3):
        for s1,s2,s3 in product(P,repeat=3):
            old = z
            reads = []
            for s in (s1,s2,s3):
                flags = tuple(x == s for x in old)
                new = tuple(op(x,s) for x in old)
                assert flags == tuple(x == s for x in new)
                if not any(flags):
                    assert tuple(x^old[0] for x in old) == tuple(x^new[0] for x in new)
                if flags == (False,True,False) and len(set(old)) == 3:
                    w, r, t = old[0], old[0]^old[1], old[0]^old[2]
                    assert new == (r,w^r,r^t)
                reads.append(flags)
                old = new
            if reads[1][1]:
                clean = len(set(z)) == 3 and not any(reads[0]+reads[2])
                counts[clean] += 1
            total += 1
    assert sum(counts.values()) == b**5
    assert counts[True] == b*(b-1)*(b-2)*(b-3)**2
    return total


if __name__ == "__main__":
    print("tilt rows with edges",sum(tilt(b) for b in (7,15,31,63)))
    print("conditional exclusions",sum(exclusion(b) for b in (7,15,31)))
    print("Gram draws",gram(15,4)+gram(7,4)+gram(15,5))
    print("Walsh tests",beta(3)+beta(7))
    print("three-step paths",walk(3)+walk(7))

