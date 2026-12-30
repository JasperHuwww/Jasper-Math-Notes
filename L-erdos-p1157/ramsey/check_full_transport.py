"""Exact tests of averaged-flips §§5–7 in the pullback convention."""
from itertools import product
from random import Random
from collections import Counter
from check_cyclic_subsquares import chein, binary, bose, divisions

rng = Random(1157821)
stats = Counter()


def apply(p,h):
    return [h[i] for i in p]


def test(t,exact):
    n = len(t)
    N = range(n)
    P = [[row.index(s) for row in t] for s in N]
    I = [[p.index(y) for y in N] for p in P]
    best = forced = broken = 0
    for s,b in product(N,repeat=2):
        r = [P[s][I[b][P[s][x]]] for x in N]
        d = [sum(a!=z for a,z in zip(r,q)) for q in P]
        best += min(d)
        broken += min(d)>0
        for x in N:
            v = P[s][x]
            u = I[b][v]
            y = P[s][u]
            assert r[x]==y
            a = t[x][y]
            forced += d[a]
            if exact:
                assert r == P[a]
            stats["forced"] += 1
    assert n*best <= forced <= 2*n*best
    assert (not broken)==exact
    stats["not_closed"] += broken
    stats["hamming"] += forced

    # Transposed base convention. Inputs (u,v), outputs (y,x).
    # At pivot s, N_s sends h to h(P_s^-1 y, P_s x).
    perms = [[n*I[s][y]+P[s][x] for y,x in product(N,repeat=2)] for s in N]
    inv = [[p.index(i) for i in range(n*n)] for p in perms]
    w = [rng.randrange(-5,6) for _ in range(n*n)]

    def total(ps,a):
        return [sum(tup) for tup in zip(*(apply(p,a) for p in ps))]

    tw = total(inv,w)
    for s in N:
        left = total(perms,apply(inv[s],w))
        right = apply(perms[s],tw)
        if exact:
            assert left == right
        stats["noncommuting"] += left!=right
        stats["full_tests"] += 1
    if not exact:
        return
    F = [[rng.randrange(2) for _ in N] for _ in N]
    f = [[2*z-1 for z in row] for row in F]
    D = [sum(f[u][y]*w[n*u+P[t[u][y]][x]] for u in N)
         for y,x in product(N,repeat=2)]
    adj = [sum(f[u][y]*D[n*y+I[t[u][y]][v]] for y in N)
           for u,v in product(N,repeat=2)]
    assert sum(z*z for z in D)==sum(a*b for a,b in zip(w,adj))
    for s in N:
        active = [F[I[s][y]][y] for y in N]
        vector = [active[y]*w[n*y+x] for y,x in product(N,repeat=2)]
        assert total(perms,apply(inv[s],vector)) == apply(perms[s],total(inv,vector))
        for y,z in product(N, repeat=2):
            if not (active[y] and active[z]):
                continue
            u,i = I[s][z],I[s][y]
            for x in N:
                v = P[t[u][y]][x]
                x1 = I[s][v]
                assert I[s][P[t[i][z]][x1]]==x
                stats["active_pullbacks"] += 1


if __name__ == "__main__":
    for t,ok in [(chein(),True),(binary(3),True),(binary(7),False),(bose(5),False)]:
        for B in (t,)+divisions(t):
            test(B,ok)
    # A Latin trade on two rows and two columns of a group table.
    for n in (8,16,32):
        mat = [[(i+j)%n for j in range(n)] for i in range(n)]
        for i,j in product((0,n//2),repeat=2):
            mat[i][j]=(mat[i][j]+n//2)%n
        divisions(mat)
        test(mat,False)
    print(dict(stats))

