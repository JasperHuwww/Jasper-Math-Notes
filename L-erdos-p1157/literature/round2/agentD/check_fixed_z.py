#!/usr/bin/env python3
"""Finite checks for Agent D (round 2): the fixed-z tetrahedral step of
ramsey/moving-glue.md section 1.

Objects at a fixed tested symbol z (T_z is taken to be the identity, which is
allowed since the fixed-z step only uses that T_z is injective):
  * a partial Latin table L : P x R -> X (dict (p,r) -> x),
  * masks A(p,x), B(r,x) (sets of pairs).
Tetrahedra (p,r,q,w): x=L(p,r), y=L(q,w), A(q,x) B(w,x) A(p,y) B(r,y).
Diagonal mass D = #{(p,r): A(p,x) B(r,x), x = L(p,r)}.

Checks (all exact integer identities / inequalities, finite evidence only):
 1. Tet = sum_{x,y} K(x,y) K(y,x), K(x,y) = #{(p,r) in S_x: A(p,y), B(r,y)}
    (brute force over (p,r,q,w)).
 2. Diagonal tetrahedra are face-disjoint (each face triple extends to at most
    one diagonal tetrahedron).
 3. Group model, L = addition restricted to G subset Z_N^2,
    A(p,x)=[(p,x-p) in G], B(r,x)=[(x-r,r) in G]:
    K(x,x+h) = c(x,h) = #corners {(p,r),(p,r+h),(p+h,r)} in G with p+r=x, and
    Tet = sum_{x,h} c(x,h) c(x+h,-h).
 4. 3-AP instance G = {(p,r): p-r in M}: Tet = N * sum_h r3(h)^2 and D = N|M|.
 5. One moving mask (B(r,x) = B0(x)): Tet >= D^4 / n^4.
 6. Fixed masks (A(p,x)=A0(x), B(r,x)=B0(x)): Tet >= D^2.
Usage: python3 -I check_fixed_z.py [seed]
"""
import random
import sys
from itertools import product


def tet_brute(L, A, B):
    pos = list(L.items())
    t = 0
    diag = 0
    for (p, r), x in pos:
        for (q, w), y in pos:
            if (q, x) in A and (w, x) in B and (p, y) in A and (r, y) in B:
                t += 1
                if x == y:
                    diag += 1
    return t, diag


def kmatrix(L, A, B, X):
    K = {}
    for (p, r), x in L.items():
        for y in X:
            if (p, y) in A and (r, y) in B:
                K[(x, y)] = K.get((x, y), 0) + 1
    return K


def tet_from_K(K):
    return sum(v * K.get((y, x), 0) for (x, y), v in K.items())


def diag_mass(L, A, B):
    return sum(1 for (p, r), x in L.items() if (p, x) in A and (r, x) in B)


def face_disjoint(L, A, B):
    # diagonal tetrahedra: x == y
    seen = {}
    pos = list(L.items())
    for (p, r), x in pos:
        for (q, w), y in pos:
            if x != y:
                continue
            if (q, x) in A and (w, x) in B and (p, y) in A and (r, y) in B:
                for face in (("prq", p, r, q), ("prw", p, r, w),
                             ("qwp", q, w, p), ("qwr", q, w, r)):
                    if face in seen and seen[face] != (p, r, q, w):
                        return False
                    seen[face] = (p, r, q, w)
    return True


def random_partial_latin(n, density, rng):
    # random subset of a random isotopic copy of the cyclic square
    rp = list(range(n)); rng.shuffle(rp)
    cp = list(range(n)); rng.shuffle(cp)
    sp = list(range(n)); rng.shuffle(sp)
    L = {}
    for p in range(n):
        for r in range(n):
            if rng.random() < density:
                L[(rp[p], cp[r])] = sp[(p + r) % n]
    return L


def group_instance(N, G):
    L = {(p, r): (p + r) % N for (p, r) in G}
    A = {(p, x) for x in range(N) for p in range(N) if (p, (x - p) % N) in G}
    B = {(r, x) for x in range(N) for r in range(N) if ((x - r) % N, r) in G}
    return L, A, B


def corners(N, G):
    c = {}
    for (p, r) in G:
        x = (p + r) % N
        for h in range(N):
            if (p, (r + h) % N) in G and ((p + h) % N, r) in G:
                c[(x, h)] = c.get((x, h), 0) + 1
    return c


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 115729
    rng = random.Random(seed)
    stats = dict(c1=0, c2=0, c3=0, c4=0, c5=0, c6=0)
    # 1,2: random instances
    for trial in range(40):
        n = rng.randint(3, 7)
        L = random_partial_latin(n, rng.uniform(0.3, 1.0), rng)
        X = range(n)
        A = {(p, x) for p in range(n) for x in X if rng.random() < 0.6}
        B = {(r, x) for r in range(n) for x in X if rng.random() < 0.6}
        t, _ = tet_brute(L, A, B)
        assert t == tet_from_K(kmatrix(L, A, B, X)), "identity 1"
        stats["c1"] += 1
        assert face_disjoint(L, A, B), "face disjointness"
        stats["c2"] += 1
    # 3: group model, random G
    for trial in range(25):
        N = rng.choice([5, 7, 9, 11])
        G = {(p, r) for p in range(N) for r in range(N) if rng.random() < 0.5}
        L, A, B = group_instance(N, G)
        t, _ = tet_brute(L, A, B)
        c = corners(N, G)
        K = kmatrix(L, A, B, range(N))
        for (x, h), v in c.items():
            assert K.get((x, (x + h) % N), 0) == v, "K = corners"
        for (x, y), v in K.items():
            assert c.get((x, (y - x) % N), 0) == v, "corners = K"
        s = sum(v * c.get(((x + h) % N, (-h) % N), 0) for (x, h), v in c.items())
        assert s == t, "corner-pair identity"
        stats["c3"] += 1
    # 4: 3-AP instance
    for trial in range(25):
        N = rng.choice([7, 9, 11, 13])
        M = {m for m in range(N) if rng.random() < 0.4}
        G = {(p, r) for p in range(N) for r in range(N) if (p - r) % N in M}
        L, A, B = group_instance(N, G)
        t, _ = tet_brute(L, A, B)
        r3 = [sum(1 for m in M if (m - h) % N in M and (m + h) % N in M)
              for h in range(N)]
        assert t == N * sum(v * v for v in r3), "3-AP identity"
        assert diag_mass(L, A, B) == N * len(M), "diag = N|M|"
        stats["c4"] += 1
    # 5,6: one / zero moving masks
    for trial in range(60):
        n = rng.randint(3, 8)
        L = random_partial_latin(n, rng.uniform(0.2, 1.0), rng)
        X = range(n)
        A = {(p, x) for p in range(n) for x in X if rng.random() < 0.7}
        B0 = {x for x in X if rng.random() < 0.7}
        B = {(r, x) for r in range(n) for x in B0}
        t = tet_from_K(kmatrix(L, A, B, X))
        D = diag_mass(L, A, B)
        assert t * n ** 4 >= D ** 4, "one moving mask bound"
        stats["c5"] += 1
        A0 = {x for x in X if rng.random() < 0.7}
        A2 = {(p, x) for p in range(n) for x in A0}
        t2 = tet_from_K(kmatrix(L, A2, B, X))
        D2 = diag_mass(L, A2, B)
        assert t2 >= D2 ** 2, "fixed masks bound"
        stats["c6"] += 1
    print("seed", seed, "all checks passed:", stats)


if __name__ == "__main__":
    main()
