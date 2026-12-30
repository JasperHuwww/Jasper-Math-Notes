"""Finite change of variables in uniform-crosses, sections 3 and 4.

Integer sums, with arbitrary signed edge marks and a nonsymmetric joint label
mark.  These checks do not test the asymptotic spectral hypotheses.
"""
from itertools import product
from random import Random


def val(bit, mask, s):
    return s if mask & (1 << bit) else 1


def board(rng, n):
    I = range(n)
    rows, cols, entries = [rng.sample(list(I), n) for _ in range(3)]
    edges = [(p, b, entries[(rows[p]+cols[b]) % n])
             for p, b in product(I, repeat=2) if rng.random() < 0.66]
    v = {e: rng.randint(-2, 2) for e in edges}
    u = {e: rng.randint(-2, 2) for e in edges}
    w = {(b, s): rng.randint(-2, 2) for b, s in product(I, repeat=2)}
    P = {(p, b): t for p, b, t in edges}
    T = {(b, t): p for p, b, t in edges}
    M = {(p, t): b for p, b, t in edges}
    f, g, h = [{k: 2 * int(k in J)-1 for k in product(I, repeat=2)}
               for J in (P, M, T)]
    assert len(P) == len(M) == len(T) == len(edges)
    ntests = nz = 0
    for m in range(1, 64):
        direct = sum(u[p, b, t]*v[x, s, z]*w[b, s] *
                     val(0, m, f[p, s])*val(1, m, h[s, t]) *
                     val(2, m, g[p, z])*val(3, m, f[x, b]) *
                     val(4, m, h[b, z])*val(5, m, g[x, t])
                     for p, b, t in edges for x, s, z in edges)
        for flip in range(2):
            A, B = (v, u) if flip else (u, v)
            W = {(b,s): w[s,b] if flip else w[b,s]
                 for b,s in product(I, repeat=2)}
            a = (m >> 3) | ((m & 7) << 3) if flip else m
            for bit in range(3):
                if not (a >> bit) & 1:
                    continue
                total = 0
                for fixed in I:
                    for test in I:
                        if bit == 0:
                            z, s = fixed, test
                            if (s, z) not in T:
                                continue
                            x = T[s, z]
                            Q = [val(1,a,h[s,t])*val(5,a,g[x,t]) for t in I]
                        elif bit == 1:
                            x, s = fixed, test
                            if (x, s) not in P:
                                continue
                            z = P[x, s]
                            Q = [val(0,a,f[p,s])*val(2,a,g[p,z]) for p in I]
                        else:
                            s, z = fixed, test
                            if (s, z) not in T:
                                continue
                            x = T[s, z]
                            Q = [val(5,a,g[x,t]) for t in I]
                        V = [W[b,s]*B[x,s,z]*val(3,a,f[x,b])*val(4,a,h[b,z])
                             for b in I]
                        for p,b,t in edges:
                            if bit == 0:
                                left = f[p,test]*val(2,a,g[p,fixed])*Q[t]
                            elif bit == 1:
                                left = h[test,t]*val(5,a,g[fixed,t])*Q[p]
                            else:
                                left = g[p,test]*val(0,a,f[p,fixed])*val(1,a,h[fixed,t])*Q[t]
                            total += A[p,b,t]*left*V[b]
                assert total == direct, (m, flip, bit, total, direct)
                ntests += 1
                nz += direct != 0
        if not (m & 36):
            # Summation at fixed label, with no row-symbol signs.
            total = 0
            for b,s in product(I, repeat=2):
                left = sum(u[p,b,t]*val(0,m,f[p,s])*val(1,m,h[s,t])
                           for p,j,t in edges if j == b)
                right = sum(v[x,s,z]*val(3,m,f[x,b])*val(4,m,h[b,z])
                            for x,j,z in edges if j == s)
                total += w[b,s]*left*right
            assert total == direct
        if m == 36:
            total = sum(v[x,s,P[x,s]]*w[b,s]*g[p,P[x,s]] *
                        u[p,b,P[p,b]]*g[x,P[p,b]]
                        for x,b,p,s in product(I, repeat=4)
                        if (p,b) in P and (x,s) in P)
            assert total == direct
        if (m & 36) in (4,32):
            # Fixed b,s, all weights except the single g factor separate.
            total = 0
            for b,s in product(I, repeat=2):
                left = [(p,t,u[p,b,t]*val(0,m,f[p,s])*val(1,m,h[s,t]))
                        for p,j,t in edges if j == b]
                right = [(x,z,v[x,s,z]*val(3,m,f[x,b])*val(4,m,h[b,z]))
                         for x,j,z in edges if j == s]
                total += w[b,s]*sum(l*r*(g[p,z] if m & 4 else g[x,t])
                                    for p,t,l in left for x,z,r in right)
            assert total == direct
    return ntests, nz


if __name__ == "__main__":
    rng = Random(1157262)
    checks = [board(rng, n) for n in range(2,9) for _ in range(6)]
    print("boards", len(checks), "monomials", 63*len(checks),
          "target substitutions", sum(a for a, _ in checks),
          "nonzero", sum(b for _, b in checks),
          "additional factorizations", 48*len(checks))
