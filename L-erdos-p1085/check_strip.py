"""Finite exact verification of the signed strip comparison.

All arcs are polynomial graphs in the tests. Both parallel copies
and row tags are present. The proof in the manuscript needs only
continuity, and the final geometric reduction uses genuine circles.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random


def sign(t):
    return 1 if t >= 0 else -1


def sign_cases():
    tested = charged = 0
    for A, B, C, D in product((-1, 0, 1), repeat=4):
        hit = A*D >= 0 or B*C <= 0
        score = sign(A)*sign(B) + sign(C)*sign(D)
        assert score <= 2*hit
        if not hit:
            assert score == 0
        if A*B*C*D != 0 and score > 0:
            assert (A*D > 0) != (B*C < 0)
            charged += 1
        tested += 1
    for C, D in product((-1, 0, 1), repeat=2):
        hit = C*D >= 0
        score = 1+sign(C)*sign(D)
        assert score <= 2*hit
        tested += 1
    return tested, charged


def scenario(seed):
    rng = Random(seed)
    xs = list(range(7))
    ys = [rng.randrange(-7, 8) for _ in xs]
    if seed % 4 == 0:
        ys = [x*x for x in xs]  # allow shared subarcs and ties
    rows = list(product(xs, (-1, 1)))
    fields = {}
    M = Counter()
    for a, p in product(rows, xs):
        i, direction = a
        if (p-i)*direction <= 0:
            fields[a, p] = []
            continue
        def arc(curve):
            return {x: Q((p-x)*ys[i]+(x-i)*ys[p], p-i)+curve*(x-i)*(x-p)
                    for x in range(min(i,p), max(i,p)+1)}
        fields[a, p] = [(rng.randint(1, 4), arc(rng.randint(-2, 2)))
                        for _ in range(rng.randint(0, 3))]
        M[a, p] = sum(w for w, _ in fields[a, p])
    def S(a, b, p, ap, bp):
        if a[1] != b[1]:
            return 1
        if abs(a[0]-p) > abs(b[0]-p):
            return sign(ap[b[0]]-ys[b[0]])
        return sign(bp[a[0]]-ys[a[0]])
    def T(p, q, a, ap, aq):
        if abs(a[0]-p) > abs(a[0]-q):
            return sign(ap[q]-ys[q])
        return sign(aq[p]-ys[p])
    def meet(src, dst):
        dom = set(src).intersection(dst)
        if not dom:
            return False
        lo, hi = min(dom), max(dom)
        return (src[lo]-dst[lo])*(src[hi]-dst[hi]) <= 0
    sc, tc = Counter(), Counter()
    for a, b in permutations(rows, 2):
        for p in xs:
            sc[a, b, p] = sum(u*v*S(a,b,p,e,f)
                          for (u,e),(v,f) in product(fields[a,p], fields[b,p]))
    for p, q in permutations(xs, 2):
        for a in rows:
            tc[p, q, a] = sum(u*v*T(p,q,a,e,f)
                          for (u,e),(v,f) in product(fields[a,p], fields[a,q]))
    B2 = sum(sum(sc[a,b,p] for p in xs)**2 for a,b in permutations(rows, 2))
    C2 = sum(sum(tc[p,q,a] for a in rows)**2 for p,q in permutations(xs, 2))
    errors = sum(sum(M[a,p]**2 for a in rows)**2 for p in xs)
    errors += sum(sum(M[a,p]**2 for p in xs)**2 for a in rows)
    Z2 = sum(sum(M[a,p]*M[b,p] for p in xs)**2 for a,b in permutations(rows, 2)
             if a[1] == 1 and b[1] == -1)
    diag = sum(z*z for z in sc.values())+sum(z*z for z in tc.values())
    assert diag <= errors and 2*Z2 <= B2
    count, hit, opposite, rhs, mixed = 0, 0, 0, 0, 0
    for a,b in permutations(rows, 2):
        for p,q in permutations(xs, 2):
            for (u,ap),(v,aq),(w,bp),(d,bq) in product(
                    fields[a,p],fields[a,q],fields[b,p],fields[b,q]):
                c = meet(ap,bq)
                h = c or meet(aq,bp)
                s = S(a,b,p,ap,bp)*S(a,b,q,aq,bq)+T(p,q,a,ap,aq)*T(p,q,b,bp,bq)
                assert s <= 2*h and (h or not s)
                wt = u*v*w*d
                hit += wt*h
                opposite += wt*c
                rhs += wt*s
                mixed += a[1] != b[1]
                count += 1
    assert rhs+diag == B2+C2
    assert 2*hit+errors >= B2+C2
    assert 2*Z2 <= 2*hit+errors
    assert hit <= 2*opposite
    return count, mixed


if __name__ == "__main__":
    print("Sign patterns and strict positive equal-tag patterns:", sign_cases())
    assert Q(19,11)+Q(1,4) == Q(87,44) < 2
    cases = [scenario(i) for i in range(24)]
    print("Weighted arrays, ordered rectangles, mixed rectangles:",
          len(cases), sum(n for n, _ in cases), sum(m for _, m in cases))
