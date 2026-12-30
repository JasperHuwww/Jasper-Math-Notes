"""Finite checks for odd-extension.md. All walk sums below are unnormalized."""
from collections import Counter
from itertools import product, permutations
from random import Random


def walk_test(n,E,cnt):
    F = {(x,y):t for x,y,t in E}
    G = {(x,t):y for x,y,t in E}
    H = {(y,t):x for x,y,t in E}
    V = range(n)
    cells = list(product(V,repeat=2))
    nbr = {(x,y): [(H[y,t],G[x,t]) for t in V if (x,t) in G and (y,t) in H]
           for x,y in cells}

    def move(field):
        return {u:sum(field[v] for v in ns) for u,ns in nbr.items()}

    def dot(f,g):
        return sum(f[u]*g[u] for u in cells)

    for p in V:
        D = {(x,y):int((p,y) in F) for x,y in cells}
        f = {(x,y):D[x,y]*(2*int((x,F.get((p,y))) in G)-1) for x,y in cells}
        B = {u:(D[u]+f[u])//2 for u in cells}
        g = move(f)
        AD = move(D)
        assert all(abs(g[u])<=AD[u] for u in cells)
        P = {u:int(u[0]==p) for u in cells}
        assert B==move(P)
        Z = {u:1 if g[u]<=0 else -1 for u in cells}
        assert dot(f,move(Z)) == -sum(abs(t) for t in g.values())
        Q = P
        for k in range(1,10):
            Q = move(Q)
            if k < 5 or k%2==0:
                continue
            L = {u:1 for u in cells}
            h = g
            for _ in range(k-4):
                L,h = move(L),move(h)
            rhs = dot(h,g)
            T = D
            for _ in range(k-2):
                T = move(T)
            assert 4*dot(P,Q) == dot(D,T)+2*dot(f,T)+rhs
            top = sum(L[u]*AD[u]**2 for u in cells)
            actual = sum(L[u]*g[u]**2 for u in cells)
            assert top >= actual >= -rhs
            assert sum((h[u]+L[u]*g[u])**2 for u in cells) <= (
                2*max(L.values())*(actual+rhs))
            cnt['odd projection tests'] += 1


def paths(n,match,k,rng,cnt):
    inv = [{y:x for x,y in M.items()} for M in match]
    def path(x,w):
        out = []
        for i,t in enumerate(w):
            if i%2:
                p=inv[t][x]
                out.append((p,x,t))
            else:
                p=match[t][x]
                out.append((x,p,t))
            x=p
        return out
    for _ in range(3000):
        w = rng.sample(range(n),k)
        x = rng.randrange(n)
        L,R = path(x,w),path(x,w[::-1])
        tot = Counter()
        for i in range(k):
            for j in range(3):
                tot[j,L[i][j]] += (-1)**i
                tot[j,R[i][j]] -= (-1)**i
        tot[1,L[-1][1]] -= 1
        tot[1,R[-1][1]] += 1
        assert not any(tot.values())
        cnt['integer identities'] += 1
        shape = [len({e[j] for e in L+R}) for j in range(3)]
        if shape != [k,k+1,k]:
            continue
        cycle = []
        for i in range(k):
            pair = [L[i],R[k-1-i]]
            cycle += pair[::-1] if i%2 else pair
        assert len(set(cycle))==2*k
        for i,e in enumerate(cycle):
            j = 0 if i%2 else 2
            assert e[j]==cycle[(i+1)%(2*k)][j]
        cnt['simple cycles'] += 1


if __name__=='__main__':
    cnt = Counter()
    rng = Random(1157)
    for n in range(2,9):
        for i in range(15):
            E = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
                 if rng.randrange(4)]
            walk_test(n,E,cnt)
    group = list(permutations(range(5)))
    index = {x:i for i,x in enumerate(group)}
    n = len(group)
    match = [{i:index[tuple(y[j] for j in x)] for i,x in enumerate(group)}
             for y in group]
    assert all(len({M[x] for M in match})==n for x in range(n))
    for k in range(3,14,2):
        paths(n,match,k,rng,cnt)
    print(dict(cnt))

