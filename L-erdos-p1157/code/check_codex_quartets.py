"""Independent small checks of the physical quartet arguments."""
from itertools import combinations, product
from collections import Counter, defaultdict
from math import gcd
from fractions import Fraction
from random import Random

rng = Random(1102)
stats = Counter()


def perfect(V):
    if not V:
        yield ()
        return
    x = min(V)
    for y in sorted(V-{x}):
        for rest in perfect(V-{x,y}):
            yield ((x,y),)+rest


def cover_test(T):
    for a,b in combinations(range(3),2):
        if len({(e[a],e[b]) for e in T}) < len(T):
            return False
    for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
        F = {(e[a],e[b]) for e in T}
        for z in range(4):
            (x,y),(s,t) = [(e[a],e[b]) for e in T if e[c]==z]
            if (x,t) in F or (s,y) in F:
                return False
    return True


def templates():
    # Label the eight entries and fix the first equality matching.
    P = list(perfect(set(range(8))))
    cases = []
    for Q,R in product(P,repeat=2):
        T = [tuple(next(j for j,pair in enumerate(A) if s in pair)
                   for A in (P[0],Q,R)) for s in range(8)]
        # Independent characterization by the union of three edge matchings.
        E = set(P[0]+Q+R)
        clean = len(E)==12 and not any((i,j) in E and (j,k) in E and (i,k) in E
                                       for i,j,k in combinations(range(8),3))
        assert cover_test(T)==clean
        if clean:
            cases.append(T)
    stats["matching triples"] += len(P)**2
    stats["local templates"] += len(cases)
    return cases


def bases(rows):
    echelon = {}
    for row in rows:
        a = list(row)
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in echelon:
                echelon[i] = a
                break
            b = echelon[i]
            a = [b[i]*u-a[i]*v for u,v in zip(a,b)]
            d = 0
            for u in a:
                d = gcd(d,u)
            a = [u//max(d,1) for u in a]
    return list(echelon.values())


def check(n, T):
    F = {(x,y) for x,y,z in T}
    G = {(x,z) for x,y,z in T}
    assert len(F)==len(G)==len(T)
    f = [[1 if (x,y) in F else -1 for y in range(n)] for x in range(n)]
    def fsum(D):
        a,b = D
        return [u+v for u,v in zip(f[a],f[b])]
    def columns(T):
        L = defaultdict(list)
        for x,y,z in T:
            L[y].append((x,z))
        return L
    Y = columns(T)
    Z = columns([(x,z,y) for x,y,z in T])
    def terms(L, board):
        C = Counter()
        for row in L.values():
            for (x,y),(s,t) in combinations(row,2):
                C[min(x,s),max(x,s)] += ((x,t) in board)+((s,y) in board)
        return +C
    assert terms(Y,G)==terms(Z,F)
    stats["ordered row identities"] += n*(n-1)
    E = 0
    pairs = [Counter() for _ in range(2)]
    for L,count in zip((Y,Z),pairs):
        for j,row in L.items():
            C = Counter(x//4 for x,s in row)
            assert all(m==2 for m in C.values())
            for i in C:
                count[tuple(sorted(x for x,s in row if x//4==i))] += 1
    for row in Z.values():
        for (x,y),(s,t) in combinations(row,2):
            if x//4!=s//4 and f[x][t]==f[s][y]:
                E += 1
    totaldim = 0
    for z in range(n):
        S = defaultdict(list)
        for x,y in Z[z]:
            S[x//4].append(x)
        W = bases(fsum(D) for D in S.values())
        totaldim += len(W)
        inW = {D for D in pairs[0] if len(bases(W+[fsum(D)]))==len(W)}
        count = sum(pairs[0][D] for D in inW)
        assert count <= 4*(6*(n//4)*len(W)+E)
        used = set()
        groups = defaultdict(list)
        for y in sorted(Y):
            for i in {x//4 for x,t in Y[y]}:
                D = [(t,x) for x,t in Y[y] if x//4==i]
                key = (i,y//4)
                if key in used or tuple(sorted(x for t,x in D)) not in inW:
                    continue
                used.add(key)
                (a,x),(b,s) = sorted(D)
                assert a//4==b//4
                groups[a,b].append((x,s,y))
        bad = 0
        for group in groups.values():
            C = [[f[x][u]+f[s][u] for _,_,u in group] for x,s,_ in group]
            r = len(bases(C))
            assert r <= len(W)
            assert all(C[i][i]==2 for i in range(len(C)))
            wrong = sum(C[i][j]!=-C[j][i] for i,j in combinations(range(len(C)),2))
            assert r+wrong >= len(C)
            bad += wrong
            stats["two-output matrices"] += 1
        assert bad<=E
        stats["list bounds"] += 1
    assert sum(a*pairs[1][D] for D,a in pairs[0].items())<=4*(6*(n//4)*totaldim+n*E)
    stats["averaged bounds"] += 1
    return E


def rotate(n,T,clean=False):
    for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
        E = check(n,[(e[a],e[b],e[c]) for e in T])
        if clean:
            assert not E


def lifts(bits):
    r = len(bits)
    T = []
    def sign(i,j):
        return (bits[i] >> j)&1
    for i,j in product(range(r),repeat=2):
        k = i^j
        for t,u,v in product((0,1), repeat=3):
            T.append((4*i+2*t+u,4*j+2*(t^sign(i,j))+v,
                      4*k+2*(u^sign(i,k))+(v^sign(j,k))))
    for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
        F = {(e[a],e[b]) for e in T}
        f = [[1 if (x,y) in F else -1 for y in range(4*r)] for x in range(4*r)]
        assert len(bases(f))==r
        for x,s in product(range(4*r),repeat=2):
            assert abs(sum(u*v for u,v in zip(f[x],f[s])))==4*r*(x//4==s//4)
            stats["Gram entries"] += 1
    rotate(4*r,T,True)


def transport():
    rng = Random(1107)
    bits = tuple(product((1,-1),repeat=2))
    slots = list(product(bits, repeat=2))
    for A,B,C,D,E,F in product((1,-1),repeat=6):
        copies = {}
        for zx,zy in bits:
            first = [(x,y) for x,y in slots if x[0]*y[0]==A and
                     x[1]*zx==B and y[1]*zy==C]
            second = [(x,y) for x,y in slots if x[0]*y[0]==D and
                      x[1]*zx==E and y[1]*zy==F]
            for (x,y),(u,v) in product(first,second):
                assert (x,v) not in copies
                copies[x,v] = (u,y)
                assert u[0]*y[0]==A*D*x[0]*v[0]
                stats["corner correspondences"] += 1
        assert set(copies.values())==set(slots)==set(copies)
        for _ in range(10):
            U = {s:rng.choice((1,-1)) for s in slots}
            V = {copies[s]:-U[s] for s in slots}
            project = lambda H: sum(x[0]*y[0]*H[x,y] for x,y in slots)
            assert project(U)==-A*D*project(V)
            stats["erased projections"] += 1


def budget(n,T):
    M = len(T)
    d = Fraction(M,n*n)
    D = []
    ranks = []
    signed = []
    counts = []
    for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
        cells = {(e[a],e[b]) for e in T}
        f = [[1 if (u,v) in cells else -1 for v in range(n)] for u in range(n)]
        signed.append(f)
        ranks.append(len(bases(f)))
        D.append(sum(t*t for t in Counter(e[c] for e in T).values()))
        counts.append(sum((e[a],w[b]) in cells and (w[a],e[b]) in cells
                          for e,w in product(T,repeat=2) if e[c]==w[c] and e!=w))
    f,g,h = signed
    P = sum(f[x][y]*g[x][z]*h[y][z] for x,y,z in product(range(n),repeat=3))
    L = sum(f[x][y]==g[x][z]==h[y][z]==1 for x,y,z in product(range(n),repeat=3))
    V = [w-Fraction(M*M,n) for w in D]
    main = Fraction(P,8)+n**3*(d-Fraction(1,2))*(d-Fraction(1,4))
    for j in range(3):
        assert L-Fraction(D[j],2)==main+(sum(V)-V[j])/2
    rhs = main+sum(V)/3+Fraction(3*M*M,2*n*sum(ranks))-M
    assert Fraction(sum(counts),3) >= rhs
    if n<=3:
        N = sum(sum(len({e[j] for e in S}) for j in range(3))<=7
                for S in combinations(T,4))
        assert max(counts)<=4*N
    stats["combined budgets"] += 1


if __name__=="__main__":
    L = templates()
    transport()
    assert len(L)==624
    for T in L:
        check(4,T)
    for r in range(2,7):
        for _ in range(10):
            T = []
            for i,j in product(range(r), repeat=2):
                if rng.randrange(5)==0:
                    continue
                k = (i+j)%r
                perms = [rng.sample(range(4),4) for _ in range(3)]
                for x,y,z in rng.choice(L):
                    T.append((4*i+perms[0][x],4*j+perms[1][y],4*k+perms[2][z]))
            rotate(4*r,T)
    for B in ((0,), (1,0), (3,6,5,0), (51,90,15,105,60,102,85,0)):
        lifts(B)
    s = Random(1109)
    for n in range(1,10):
        host = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        for t in range(1 << (n*n) if n<=3 else 128):
            mask = t if n<=3 else s.getrandbits(n*n)
            budget(n,[e for j,e in enumerate(host) if (mask>>j)&1])
    print(dict(stats))
