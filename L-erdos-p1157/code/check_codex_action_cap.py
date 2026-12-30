"""Exact tests for finite-action-cap and the private-index step sampler."""

from collections import Counter
from itertools import permutations, product
from random import Random


def sym(n):
    S=list(permutations(range(n)))
    index={x:i for i,x in enumerate(S)}
    op=[[index[tuple(x[i] for i in y)] for y in S] for x in S]
    inverse=[row.index(0) for row in op]
    return op,inverse


def test_actions(op, inv):
    n=len(op)
    # Omega is one copy of the group with commuting right and inverse left shifts.
    G=range(n)
    slot=exchange=0
    for z,t in product(G,repeat=2):
        u,v=op[z][inv[t]],op[inv[t]][z]
        cross=op[inv[t]][u]
        assert op[cross][t]==v and op[t][cross]==u
        assert op[t][op[cross][t]]==z
        assert op[inv[t]][op[u][t]]==v
        exchange+=1
        for h in G:
            uu=op[op[z][h]][inv[op[t][h]]]
            vv=op[inv[op[inv[h]][t]]][op[inv[h]][z]]
            assert uu==u and vv==v
            slot+=1
    return slot,exchange


def test_moments(op,inv):
    n=len(op)
    rng=Random(632)
    G=range(n)
    checks=0
    for _ in range(260):
        # A noncentral independent difference distribution. For exact local tests use
        # uniform Omega and the uniform law at the larger index to make w invariant.
        subset=rng.sample(list(G),rng.randrange(1,n+1))
        m=len(subset)
        law=Counter(op[inv[a]][b] for a,b in product(subset,repeat=2))
        assert all(law[t]==law[inv[t]] for t in G)
        # Example with two invariant components and an unequal weight on each.
        weighted_t=weighted_f=weighted_both=weighted_q=0
        for weight in [1,5]:
            f=[rng.randrange(2) for _ in G]
            H=[a*rng.randrange(2) for a in f]
            T=base=first=second=both=full=0
            corr=norm=0
            for z in G:
                base+=sum(H[op[inv[a]][op[z][a]]] for a in subset)**2
                norm+=sum(H[op[z][t]]*count for t,count in law.items())**2
                for t,count in law.items():
                    a,b=op[z][inv[t]],op[inv[t]][z]
                    c=op[inv[t]][a]
                    d=op[inv[t]][op[z][t]]
                    term=H[a]*H[b]*count
                    T+=term
                    first+=term*f[z]
                    second+=term*f[c]
                    both+=term*f[z]*f[c]
                    full+=count*f[z]*f[op[z][t]]*f[op[inv[t]][z]]*f[d]
                    corr+=count*H[z]*H[op[z][t]]
            assert base==T and first==second and both<=full
            assert norm<=m*m*corr and T*n>=sum(H)**2*m*m
            weighted_t+=weight*T
            weighted_f+=weight*first
            weighted_both+=weight*both
            weighted_q+=weight*full
            checks+=1
        assert 2*weighted_f<=weighted_t+weighted_both<=weighted_t+weighted_q
    return checks


def test_sampler(op,inv):
    G=range(len(op))
    checks=0
    for a,b in product(G,repeat=2):
        # Give the earlier subgroup any distribution that depends on a,b alone.
        comm=op[inv[a]][op[inv[b]][op[a][b]]]
        u=op[a][comm]
        v=op[comm][b]
        for k in G:
            # One possible substituted list uses a fixed earlier letter
            # around a privately occurring inverse. Vary only the private letter.
            right=op[op[b][k]][inv[a]]
            values=Counter()
            for h in G:
                left=op[inv[b]][op[inv[h]][a]]
                values[op[inv[u]][op[inv[left]][op[right][v]]]]+=1
            assert values==Counter(G)
            checks+=1
    return checks


if __name__=="__main__":
    for d in [3,4]:
        tab,inv=sym(d)
        print(d, "invariants and exchange",test_actions(tab,inv),
              "moments",test_moments(tab,inv),"private",test_sampler(tab,inv))
