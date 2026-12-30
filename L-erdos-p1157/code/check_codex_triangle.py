"""Exact local checks of the triangle and column-partition arguments."""
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from random import Random


def check_signs(cnt):
    # At a directed triangle the cyclic rotations compare successive signs.
    for values in product([-1,1],repeat=3):
        agree = sum(x==values[j-1] for j,x in enumerate(values))
        assert agree in (1,3)
        cnt['triangle sign assignments'] += 1
    # q and -q on the two row orders, e and f their agreement fractions.
    for n in range(1,51):
        for r in range(n+1):
            # Two subsets of size r can have this many points in common.
            q = 2*r-n
            for i in range(max(0,q),r+1):
                e = n-2*(r-i)
                assert abs(q)<=e<=n
                for j in range(max(0,-q),n-r+1):
                    f = n-2*(n-r-j)
                    assert abs(q)<=f<=n
                    # |q| |e-f| <= n(3-2 sqrt(2))(e+f)
                    b = n*(e+f)
                    a = 3*b-abs(q*(e-f))
                    assert a>=0 and a*a>=8*b*b
                    cnt['paired agreement bounds'] += 1


def cut_norm(U,n):
    # Maximize over column subsets after fixing a row subset.
    mx = 0
    for flags in product(range(2),repeat=n):
        rows = [i for i in range(n) if flags[i]]
        s = [sum(U[i,j] for i in rows) for j in range(n)]
        mx = max(mx,sum(max(0,t) for t in s),-sum(min(0,t) for t in s))
    return mx


def check_counts(n,rng,cnt):
    V = range(n)
    pairs = list(product(V,repeat=2))
    E = {(i,j):(i+j)%n for i,j in pairs if rng.randrange(3)}
    D = {u:int(u in E) for u in pairs}
    b = rng.randrange(1,n)
    Q = [list(range(b)),list(range(b,n))]
    R = [cells for q in Q for h in (0,1) if (cells:=q[h::2])]
    def means(parts):
        return {(x,y):Fraction(sum(D[x,j] for j in q),len(q))
                for q in parts for x in V for y in q}
    B,C = means(Q),means(R)
    norm1 = sum(abs(C[u]-B[u]) for u in pairs)
    normcut = cut_norm({u:D[u]-C[u] for u in pairs},n)
    assert sum(C[u]**2-B[u]**2 for u in pairs) == sum(
        (C[u]-B[u])**2 for u in pairs)
    m = len(Q)
    for arcs in ([(0,1),(1,2),(2,0)],[(0,1),(1,2),(2,3),(3,0),(0,2)]):
        r = 1+max(max(e) for e in arcs)
        s = [Fraction(0)]*3
        weighted = Fraction(0)
        for t,q in product(V,Q):
            size = max(Fraction(n,m),len(q))
            I = [(x,y) for (x,y),z in E.items()
                 if t==z and y in q and B[x,y]>=Fraction(len(E),2*n*n)]
            weighted += Fraction(len(I)**r,size**(r-1))
            for w in product(I,repeat=r):
                for k,field in enumerate([B,C,D]):
                    p = Fraction(1,size**(r-1))
                    for i,j in arcs:
                        p *= field[w[i][0],w[j][1]]
                    s[k] += p
        assert weighted>=2*n*n*Fraction(len(E),4*n*n)**r
        assert s[0]>=weighted*Fraction(len(E),2*n*n)**len(arcs)
        assert abs(s[1]-s[0])<=len(arcs)*norm1
        assert abs(s[2]-s[1])<=len(arcs)*m*m*normcut
        cnt['weighted telescopings'] += 1
    G = {(x,t) for (x,y),t in E.items()}
    for t in V:
        M = [(x,y) for (x,y),u in E.items() if u==t]
        for (i,b),(k,s),(j,l) in permutations(M,3):
            if not all(D[u] for u in [(i,s),(k,l),(j,b)]):
                continue
            if any(D[u] for u in [(k,b),(j,s),(i,l)]):
                continue
            # Reconstruct the triangle and its extra edge in each rotation.
            sides = [(i,b),(k,s),(j,l)]
            signs = [(j,E[i,s]) in G,(i,E[k,l]) in G,(k,E[j,b]) in G]
            ok = 0
            for h in range(3):
                (x,y),(a,q),(p,w) = sides[h:]+sides[:h]
                c,z = E[x,q],E[p,y]
                assert E[x,y]==E[a,q]==E[p,w]==t and not D[p,q]
                assert ((p,c) in G)==signs[h]
                assert ((a,z) in G)==signs[h-1]
                ok += ((p,c) in G)==((a,z) in G)
            assert ok in (1,3)
            cnt['oriented rotations'] += 3


def check_overlay(cnt):
    # Fix a new colour, changing coordinates so its matching is the identity.
    # Enumerate old partial permutations by deleting arbitrary arrows.
    for n in range(1,6):
        V = range(n)
        maps = {tuple(p[i] if mask[i] else -1 for i in V)
                for p in permutations(V) for mask in product([0,1],repeat=n)}
        for perm in maps:
            for signs in product([-1,1],repeat=n):
                edges = [(i,j) for i,j in enumerate(perm) if j>=0]
                if not all((perm[j]<0 or (perm[j]==i and signs[i]!=signs[j]))
                           and (signs[i]==signs[j] or perm[j]==i) for i,j in edges):
                    continue
                for x,y in edges:
                    assert (perm[y]>=0)==(x in perm)==(signs[x]!=signs[y])
                    assert 2*int(perm[y]>=0)-1==-signs[x]*signs[y]
                    cnt['overlay signs'] += 1


if __name__=='__main__':
    rng = Random(1157)
    cnt = Counter()
    check_signs(cnt)
    check_overlay(cnt)
    for n in range(3,9):
        for _ in range(12):
            check_counts(n,rng,cnt)
    print(dict(cnt))
