"""Finite audit for two-class-rank.md and sampled-predictions.md, including exceptions."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product, permutations, combinations
from random import Random
from math import sqrt

from check_missing_energy import systems, transpose, norm2
from check_two_class_loss import heads, masses, avg

TOL = 1.e-6


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def gram(M):
    cols = transpose(M)
    return [[dot(a,b)/len(M) for b in cols] for a in cols]


def rank_tests(n,E,rng,stats):
    X = list(range(n))
    F = {(i,s):t for i,s,t in E}
    H = {(t,s):i for i,s,t in E}
    assert len(E)==len(H)==len(F)
    def f(i,b):
        return 2*int((i,b) in F)-1
    def h(t,b):
        return 2*int((t,b) in H)-1
    def d(b,s):
        return sum(f(i,s)*h(t,s) for i,y,t in E if y==b)
    rng.shuffle(X)
    L,B = X[:n//2],X[n//2:]
    l,m = len(L),len(B)
    U = [[f(i,s) for s in L] for i in X]
    W = [[h(t,s) for s in L] for t in X]
    R = [[1 if d(b,s)>=d(s,b) else -1 for s in L] for b in B]
    proj = heads(W,n)
    r = next(k for k,J in enumerate(proj) if norm2(J)*2>=n*l-TOL)
    k = rng.randrange(0,r)
    P = heads(R,n)[k]
    V = [[x-y for x,y in zip(row,head)] for row,head in zip(R,P)]
    U2,W2,R2,V2 = map(gram,(U,W,R,V))
    good = [rng.random()>.15 for s in L]
    prob = 2/(n*m)
    cells = [(X.index(i),B.index(b),X.index(t)) for i,b,t in E if b in B]
    errors = [prob*sum(U[i][s]*W[t][s]!=R[b][s] for i,b,t in cells) for s in range(l)]
    for s,j in product(range(l),repeat=2):
        a,b,c = U2[s][j],W2[s][j],R2[s][j]
        uv = [(U[i][s]*U[i][j],W[t][s]*W[t][j],R[y][s]*R[y][j]) for i,y,t in cells]
        first = prob*sum(x for x,y,z in uv)
        other = prob*sum(y*z for x,y,z in uv)
        err = errors[s]+errors[j]
        assert abs(first-other)<=2*err+TOL
        assert abs(a-b*c)<=abs(a-first)+abs(b*c-other)+2*err+TOL
        sa,sc = 1 if a>=0 else -1,1 if c>=0 else -1
        adj = [(sa*x,sa*sc*y,sc*z) for x,y,z in uv]
        neg = prob*sum(z<0 for x,y,z in adj)
        assert prob*sum(x!=y for x,y,z in adj)<=err+neg+TOL
        assert prob*sum(x==y==-1 for x,y,z in adj)>=prob*sum(x==-1 for x,y,z in adj)-err-neg-TOL
        if P and abs(c)>=.6 and V2[s][s]>.9375 and V2[j][j]>.9375:
            assert abs(V2[s][j])>=.5-TOL
        stats['pair checks'] += 1
    # Compare one pulled leading subspace with an unrestricted tensor.
    A = [[U[i][s]*V[b][s]*good[s] for s in range(l)] for i,b in product(range(n),range(m))]
    G = gram(A)
    assert all(abs(G[i][j]-U2[i][j]*V2[i][j]*good[i]*good[j])<TOL
               for i,j in product(range(l),repeat=2))
    fourth = norm2(G)/l**2
    assert all(avg(v*v for v in row)<=1/(k+1)+TOL for row in V2)
    inner = sum(dot(A[i*m+b],proj[r][t]) for i,b,t in cells)/(n*m*l)
    energy = sum(dot(proj[r][t],proj[r][t]) for i,b,t in cells)/(n*m*l)
    assert inner**4<=energy**2*r*fourth+TOL
    stats['positive tensor pairings'] += inner>TOL
    stats['tensor tests'] += 1
    # Two simultaneous positive distances, retaining degree errors.
    for s,j in product(L,repeat=2):
        active = [t for t in X if (t,s) in H and (t,j) in H]
        double = sum((H[t,s],j) in F and (H[t,j],s) in F for t in active)
        dist = sum(f(i,s)!=f(i,j) for i in X)
        assert double>=len(active)-2*dist
        stats['angular lower bounds'] += 1


def compression(n,E,size,stats,rng):
    # The low bit of each vertex differentiates copies of an additive label.
    D = {(i,t):s for i,s,t in E}
    F = {(i,s) for i,s,t in E}
    rep = {s:s-s%2 for s in range(n)}
    kept = {p:s for p,s in D.items() if (p[0],rep[s]) in F}
    marks = set()
    for i,j,t in product(range(n),repeat=3):
        if (i,t) not in kept or (j,t) not in kept:
            continue
        b,c = kept[i,t],kept[j,t]
        if (j,rep[b]) in F and (i,rep[c]) in F:
            marks.add((i,j,t))
    draws = list(product(range(n),repeat=2*size)) if size==2 else (
        [tuple(rng.randrange(n) for _ in range(2*size)) for _ in range(300)]
        +[tuple(range(0,n,2))*2])
    total = badtriples = 0
    for tup in draws:
        X,Z = tup[:size],tup[size:]
        I,J = ([i for i,x in enumerate(V) if sum(y//2==x//2 for y in V)==1] for V in (X,Z))
        A = {(i,j):kept[X[i],Z[j]]//2 for i,j in product(I,J) if (X[i],Z[j]) in kept}
        assert len(A)==len({(i,c) for (i,j),c in A.items()})==len({(j,c) for (i,j),c in A.items()})
        assert all((X[i]//2)^(Z[j]//2)==a for (i,j),a in A.items())
        used = set()
        for (i,j),(t,u) in product(permutations(I,2),permutations(J,2)):
            if not all(p in A for p in product((i,j),(t,u))):
                continue
            if (A[i,t],A[j,t])!=(A[j,u],A[i,u]):
                continue
            assert (i,j,t) not in used
            used.add((i,j,t))
            x,y,z = X[i],X[j],Z[t]
            b,c = kept[x,z],kept[y,z]
            assert (x,y,z) in marks
            if (x,c) in F and (y,b) in F:
                stats['double positives'] += 1
            else:
                assert ((x,c) not in F and (x,rep[c]) in F) or ((y,b) not in F and (y,rep[b]) in F)
                stats['representative errors'] += 1
        badtriples += sum((X[i],X[j],Z[t]) in marks for i,j in permutations(range(size),2)
                          for t in range(size))
        total += len(used)
        stats['draws'] += 1
        stats['pruned draws'] += len(I)+len(J)<2*size
    if size==2:
        assert badtriples*n**3==len(draws)*size*(size-1)*size*len(marks)
    assert total<=badtriples
    stats['ordered intercalates'] += total


def directions(stats):
    # Two directions, four letters, with nontrivial restrictions on initial positions.
    D = range(4)
    for cells in (set(product(D,repeat=2)),{(x,y) for x,y in product(D,repeat=2) if x^y!=3}):
        marks = Counter()
        for a,b in cells:
            for g,h,x,y in product(D,repeat=4):
                def shift(mask):
                    return ((g^x) if mask&1 else 0)^((h^y) if mask&2 else 0)
                table = {(u,v):(a^shift(u),b^shift(v)) for u,v in product(D,repeat=2)}
                marked = {p for p,t in table.items() if t in cells}
                marks.update(marked)
                for I in (1,2,3):
                    for u,v in product(D,repeat=2):
                        if I&(u|v):
                            continue
                        line = [(u,v),(u|I,v),(u,v|I),(u|I,v|I)]
                        if not set(line)<=marked:
                            continue
                        (a0,b0),(a1,b2),(a2,b1),(a3,b3) = (table[p] for p in line)
                        assert a0==a2 and a1==a3 and b0==b2 and b1==b3
                        assert a0^a1==b0^b1==shift(I)
                        assert a0^b0==a1^b1 and a0^b1==a1^b0
                        stats['marked lines'] += 1
                        stats['nondegenerate lines'] += a0!=a1
        assert all(marks[p]*16>=len(cells)**2*4**4 for p in product(D,repeat=2))


def parameters():
    p = lambda k:Fr(2)**k
    assert 32*p(-102)+64*p(-11)+4*p(-102)+8*p(-9)<p(-4)
    assert 32*p(-102)+64*p(-20)+4*p(-102)+8*p(-20)<p(-12)
    assert p(-19)+16*p(-12)<Fr(1,128)
    assert 2*Fr(1,8)+Fr(1,16)<Fr(1,2)-Fr(1,8)
    for k,e,r in [(-40,-92,62),(-72,-160,121)]:
        assert p(-12)-p(2*k+r)>p(-13)
        assert 20*p(e-2*k)<(Fr(1,100) if k==-40 else Fr(1,2))
    assert p(-14)/p(121)==p(-135)
    assert p(-135)/p(123)==p(-258)
    assert p(-258)*p(-19)==p(-277)
    ratio = p(-160)*p(-160)
    assert ratio/4==p(-322)
    assert p(-277)*(Fr(1,2)-Fr(2,256)-p(-400))-ratio/4>p(-280)
    assert 2*p(-130)*p(123)<Fr(1,2)
    assert p(-281)*p(-262)/p(38)==p(-581)
    assert p(-581)>2*p(-600)
    assert Fr(4,1000)+Fr(2,1000*1024)<Fr(1,8)
    assert p(-22)/12>p(-26)


if __name__=='__main__':
    rng = Random(611)
    stats = Counter()
    parameters()
    for n,E in systems():
        rank_tests(n,E,rng,stats)
        stats['boards'] += 1
    for n in (4,8):
        for rate in (1.,.85,.7,.5):
            for _ in range(3):
                E = [(x,x^t,t) for x,t in product(range(n),repeat=2) if rng.random()<rate]
                compression(n,E,n//2,stats,rng)
    directions(stats)
    print(dict(stats))

