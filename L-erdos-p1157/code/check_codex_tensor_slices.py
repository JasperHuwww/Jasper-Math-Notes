"""Rational checks for tensor-slices on weighted binary character examples.

Compress each h-tuple to its XOR.  The Hilbert coordinates carry the induced
probability law; no orthonormal-coordinate floating point conversion is used.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def sign(i, x):
    return 1-2*(bin(i & x).count("1") % 2)


def conv(p, q):
    return [sum(p[z ^ x]*q[x] for x in range(len(p))) for z in range(len(p))]


def case(p, h, rng, stats):
    n = len(p)
    R = range(n)
    b = p
    for _ in range(h-1):
        b = conv(b, p)
    B = conv(b, b)
    assert sum(b) == sum(B) == 1
    # In probability coordinates each tensor is the character on the sum.
    for i in R:
        orig = sum(sign(i,x)*p[x] for x in R)
        assert orig**h == sum(sign(i,x)*b[x] for x in R)
        assert orig**(2*h) == sum(sign(i,x)*B[x] for x in R)
    head = sorted(R, key=lambda x: -b[x])
    double = sorted(R, key=lambda x: -B[x])
    for s in sorted({1, n//4, n//2}):
        rest = set(head[s:])
        t = sum(b[x] for x in rest)
        assert t > 0 and max(b[x] for x in rest) <= Q(1,s)
        gram = [sum(b[x]*sign(i,x) for x in rest) for i in R]
        assert sum(v*v for v in gram)/n == sum(b[x]**2 for x in rest) <= Q(1,s)
        k = next(k for k in range(s,n+1) if sum(B[x] for x in double[k:]) <= t*t/8)
        eta = Q(1,2)
        gamma2 = t**4*s/(128*k)
        tol = t*eta**2*gamma2/512
        l = next(l for l in range(k,n+1) if sum(B[x] for x in double[l:]) <= tol)
        keep = set(double[:l])
        rest_cost = sum(B[x] for x in double[l:])
        # Missing indices allowed. Test the lower bound inside an arbitrary remainder.
        alive = rng.sample(list(R),n-rng.randrange(int(t*n/2)+1))
        fourth = sum(gram[i^j]**4 for i,j in product(alive,repeat=2))/(n*n)
        assert fourth >= t**4/(64*k)
        heavy = [(i,j) for i,j in product(alive,repeat=2) if gram[i^j]**2 >= gamma2]
        assert Q(len(heavy),n*n) >= t**4/(128*k)
        # Exact Hilbert-Schmidt trace of contraction on the full optimal space.
        hs = sum(sum(b[x]**2*b[r^x] for x in rest)/B[r] for r in keep)
        assert hs <= Q(l,s)
        # The same estimate holds on a coarser arbitrary subset of directions.
        # Contract the projected w_i tensor square against u_j. The squared
        # discrepancy at y is independent of j once a=i XOR j is fixed.
        for rset in (keep,set(double[:max(1,k//2)])):
            omitted = sum(B[r] for r in R if r not in rset)
            for a in range(n):
                e = sum(b[y]*(gram[a]-sum(b[x]*sign(a,x) for x in rest if (x^y) in rset))**2
                        for y in R)
                assert e <= t*omitted
                stats["contractions"] += 1
                stats["nonzero charge"] += int(bool(e))
        stats["spectral choices"] += 1
        stats["heavy pairs"] += len(heavy)
        stats["strict initial truncations"] += int(k<n)
        stats["strict final truncations"] += int(bool(rest_cost))


def signs(n, rng, stats):
    R = range(n)
    xs,ys,zs = (rng.sample(list(R),n) for _ in range(3))
    P = [{x:zs[(xs[x]+ys[j])%n] for x in R if rng.randrange(7)<5} for j in R]
    T = [{z:x for x,z in m.items()} for m in P]
    G = {(x,z) for m in P for x,z in m.items()}
    J = {j for j in R if rng.randrange(5)}
    I = {e for e in R if rng.randrange(4)}
    for j,e in product(J,I):
        for x,v in product(P[j],T[j]):
            if x not in P[e] or v not in T[e]:
                continue
            a = 2*int((T[j][v],P[e][x]) in G)-1
            b = 2*int((T[e][v],P[j][x]) in G)-1
            assert 2*int(a==b) == 4*int(a==b==1)-a-b
            stats["equal sign identities"] += 1
    # Two removals of H followed by two removals of F in the coefficient.
    for x,a in product(R,repeat=2):
        for i,k in product(I,repeat=2):
            co = [j for j in J if a in P[j] and x in P[j]]
            both = sum(P[j][a] in T[i] and P[j][a] in T[k] for j in co)
            first = sum((2*int(P[j][a] in T[i])-1)*int(P[j][a] in T[k]) for j in co)
            second = sum(2*int(P[j][a] in T[k])-1 for j in co)
            third = sum((2*int(x in P[j])-1)*int(a in P[j]) for j in J)
            last = sum(2*int(a in P[j])-1 for j in J)
            assert 16*both-len(J) == 8*first+4*second+2*third+last
            stats["four removals"] += 1


if __name__ == "__main__":
    rng = Random(1157265)
    counts = Counter()
    for n in (4,8,16):
        for trial in range(6):
            w = [rng.randrange(1,7) for _ in range(n)]
            if trial % 2:
                for j in range(n//2):
                    w[j] *= 2**38
            p = [Q(x,sum(w)) for x in w]
            for h in (1,2,3,4):
                case(p,h,rng,counts)
    for n in range(3,10):
        for _ in range(6):
            signs(n,rng,counts)
    print(dict(counts))
