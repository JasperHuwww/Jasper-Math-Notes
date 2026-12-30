"""Exact changes of variables for pointed-rows (7)-(8)."""
from itertools import product
from random import Random
from collections import Counter
from check_codex_group_colours import quaternion, dihedral, symmetric

rng = Random(1157488)
counts = Counter()


def kernel(K, phi):
    t,inv,n = K.t, K.inv, K.n
    V = range(n)
    assert sorted(phi)==list(V)
    assert all(phi[t[u][v]]==t[phi[u]][phi[v]] for u,v in product(V,repeat=2))
    def mul(*args):
        p = 0
        for arg in args:
            p = t[p][arg]
        return p
    for _ in range(5):
        a,b,c = [[rng.randrange(-5,6) for i in V] for j in range(3)]
        c = [n*x-sum(c) for x in c]
        first = sum(sum(a[t[x][inv[h]]]*c[t[x][phi[h]]] for h in V)**2 for x in V)
        def term(y,k,u):
            pos = mul(y,u,phi[u])
            return c[pos]*c[mul(pos,phi[mul(inv[u],inv[k],u)])]
        assert first==sum(a[y]*a[t[y][k]]*term(y,k,u) for y,k,u in product(V,repeat=3))
        second = sum(sum(term(y,k,u) for u in V)**2 for y,k in product(V,repeat=2))
        rhs = 0
        for x,j,g,u in product(V,repeat=4):
            q = mul(x,inv[phi[u]],g,phi[u],phi[g])
            j2 = mul(inv[phi[g]],j,phi[g])
            rhs += c[x]*c[t[x][j]]*c[q]*c[t[q][j2]]
            counts['second_terms'] += 1
        assert second==rhs
        counts['exact_transforms'] += 1


def extension(K,N,reps):
    t,inv,n = K.t, K.inv, K.n
    assert {t[x][u] for x in reps for u in N}==set(range(n))
    assert n==len(N)*len(reps)
    for x,g in product(reps,repeat=2):
        for u,h in product(N,repeat=2):
            phi = t[t[g][h]][inv[g]]
            assert phi in N
            a,d = t[x][u],t[h][g]
            b = t[a][d]
            c = t[b][d]
            assert b==t[t[x][t[u][h]]][g]
            assert c==t[t[x][t[t[u][h]][phi]]][t[g][g]]
            counts['coset_tests'] += 1


if __name__=="__main__":
    K = quaternion()
    extension(K,{0,4},range(4))  # quaternion over the Klein four group, nonsplit
    kernel(K,[K.t[K.t[1][x]][K.inv[1]] for x in range(K.n)])
    for m in (3,4,5,6):
        K = dihedral(m)
        kernel(K,[2*((r+s)%m)+s for r,s in product(range(m),range(2))])
    S = symmetric(5,False)
    even = {0} | {S.sq[i] for i in range(S.n)}
    even = {S.t[a][b] for a,b in product(even,repeat=2)}
    assert len(even)==60
    extension(S,even,[0,1])  # conjugation by a transposition on A5
    print(dict(counts))
