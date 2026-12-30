"""Integer sanity checks of even-relations.md on small tables and permutations."""
from collections import Counter
from itertools import permutations, product
from random import Random


def group_table(k):
    group = list(permutations(range(k)))
    idx = {x:i for i,x in enumerate(group)}
    return {(i,j):idx[tuple(x[g] for g in y)]
            for i,x in enumerate(group) for j,y in enumerate(group)}


def test_walk(n,L,cnt):
    V = range(n)
    grid = list(product(V,repeat=2))
    G = {(x,t):y for (x,y),t in L.items()}
    H = {(y,t):x for (x,y),t in L.items()}
    assert len(G)==len(H)==len(L)
    adj = {(x,y):[(H[y,t],G[x,t]) for t in V if (x,t) in G and (y,t) in H]
           for x,y in grid}
    N = Counter()
    for x,p,y,q in product(V,repeat=4):
        try:
            N[L[x,y],L[x,q],L[p,y],L[p,q]] += 1
        except KeyError:
            pass
    O = sum(v*v for v in N.values())
    Ot = sum(v*N[a,c,b,d] for (a,b,c,d),v in N.items())
    assert Ot <= O
    cnt['strict transpose gaps'] += int(Ot<O)
    for k in (4,6,8):
        E,T,J = 0,0,0
        for u in grid:
            C = {v:int(v==u) for v in grid}
            for h in range(1,k+1):
                C = {
                    v:sum(C[w] for w in adj[v]) for v in grid}
                if h==k//2:
                    for p in V:
                        row = [C[p,y] for y in V]
                        excess = sum(row)**2-sum(m*m for m in row)
                        assert (sum(row)-max(row))**2<=excess
                        J += excess
            E += sum(C[u[0],y] for y in V)
            T += C[u]
        assert E-T==J
        assert E*n**(3*k-1)>=len(L)**(2*k)
        if k==4:
            assert T==Ot
        cnt['even projections'] += 1


def test_cycle(n,L,k,rng,cnt):
    V = range(n)
    G = {(x,t):y for (x,y),t in L.items()}
    H = {(y,t):x for (x,y),t in L.items()}
    for _ in range(2000):
        cycle = rng.choices(V,k=k)
        cycle.append(cycle[0])
        b = rng.randrange(n)
        start = b
        left,right = [],[]
        for i in range(k):
            x,y = cycle[i:i+2]
            if i%2:
                x,y = y,x
            t = L[x,y]
            left.append((x,y,t))
            if i%2:
                a,b = b,G[b,t]
                right.append((a,b,t))
            else:
                a,b = b,H[b,t]
                right.append((b,a,t))
        coeff = Counter()
        for i in range(k):
            for j in range(3):
                coeff[j,right[i][j]] += (-1)**i
                coeff[j,left[i][j]] -= (-1)**i
        coeff[1,start] -= 1
        coeff[1,b] += 1
        assert not any(coeff.values())
        cnt['signed identities'] += 1
        if [len({e[j] for e in left+right}) for j in range(3)] != [k,k+1,k]:
            continue
        path = []
        for i in range(k):
            pair = [left[i],right[i]]
            path += pair[::-1] if i%2 else pair
        assert len(set(path))==2*k
        for i,e in enumerate(path):
            j = 0 if i%2 else 2
            assert e[j]==path[(i+1)%(2*k)][j]
        cnt['simple cycles'] += 1


def test_rounding(n,rng,cnt):
    V = range(n)
    grid = list(product(V,repeat=2))
    P = {u:rng.sample(V,n) for u in grid}
    asymmetric = sum(P[x,y][p]!=q for (p,q),M in P.items() for x,y in enumerate(M))
    deleted = 0
    for a in V:
        C = {(p,q):M[a] for (p,q),M in P.items() if P[a,M[a]][p]==q}
        assert len({(x,t) for (x,y),t in C.items()})==len(C)
        assert len({(y,t) for (x,y),t in C.items()})==len(C)
        deleted += n*n-len(C)
        cnt['anchor checks'] += 1
    assert asymmetric==deleted


if __name__=='__main__':
    rng = Random(1157)
    cnt = Counter()
    for n in range(2,8):
        base = {(x,y):(x+y)%n for x,y in product(range(n),repeat=2)}
        for L in ([base,group_table(3)] if n==6 else [base]):
            test_walk(n,L,cnt)
            for _ in range(10):
                test_walk(n,{u:t for u,t in L.items() if rng.randrange(4)},cnt)
                test_rounding(n,rng,cnt)
    for k in range(4,13,2):
        test_cycle(120,group_table(5),k,rng,cnt)
    print(dict(cnt))
