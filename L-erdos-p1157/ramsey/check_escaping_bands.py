"""Finite accounting checks for escaping-bands.md."""
from collections import Counter
from random import Random
from itertools import product

rng=Random(1157348)
stats=Counter()

# Legal partial Latin positions. H is the scalar product in a step column class.
for n in range(3,18):
    for _ in range(12):
        A=range(n)
        shift=list(A)
        rng.shuffle(shift)
        U=[[rng.randrange(2) for b in A] for p in A]
        D=[[rng.randrange(2) for s in A] for b in A]
        classes=[rng.randrange(3) for s in A]
        Z0=[[rng.randrange(6) for _ in range(3)] for z in A]
        Z=[[Z0[z][classes[s]] if rng.randrange(4) else rng.randrange(6)
            for s in A] for z in A]
        I=[[sum(U[p][b]*D[b][s]*Z[(p+shift[b])%n][s] for b in A)
            for s in A] for p in A]
        for c in set(classes):
            rows=[[U[p][b]*Z0[(p+shift[b])%n][c] for b in A] for p in A]
            for s in A:
                if classes[s]!=c: continue
                err=sum(abs(Z[z][s]-Z0[z][c]) for z in A)
                for p in A:
                    H=sum(rows[p][b]*D[b][s] for b in A)
                    assert abs(I[p][s]-H)<=err
                    stats["uniform errors"]+=1
                stats["step columns"]+=1

# Test truncation with orthogonal coordinates of chosen amplitudes.
for n in (4,8,16,32):
    A=range(n)
    chi=[[(-1)**bin(i&j).count("1") for j in A] for i in A]
    for _ in range(10):
        weights=sorted([rng.randrange(9) for _ in A],reverse=True)
        for rep in range(4):
            vec=[rng.randrange(-5,6) for i in A]
            for m in range(1,n):
                lhs=sum(sum(weights[j]*chi[j][p]*vec[j] for j in range(m,n))**2 for p in A)
                rhs=sum((weights[j]*vec[j])**2 for j in range(m,n))
                assert lhs==n*rhs
                assert (m+1)*rhs<=sum(w*w for w in weights)*sum(x*x for x in vec)
                stats["scalar product tails"]+=1
        # A compact perturbation sharing a basis, with arbitrary rank order.
        base=[rng.randrange(-15,16) for i in A]
        comp=[rng.randrange(-8,9) for i in A]
        order=lambda a:sorted(map(abs,a),reverse=True)
        J=order([a+b for a,b in zip(base,comp)])
        Jc,J0=order(comp),order(base)
        for r in range(2,n+1):
            m=r//2
            for j in range(r-1,min(n,3*r)):
                assert J0[j]<=J[j-m]+Jc[m]
                stats["rank shifts"]+=1
# The two Cauchy inequalities with the four indicators of U retained.
# A,B,V are in units of 1/2, C is an unscaled sign. For B use
# three independent Walsh terms so its unclipped operator norm is 1/2.
from math import prod
for n in (4,8):
    A=range(n)
    chi=[[(-1)**bin(i&j).count("1") for j in A] for i in A]
    for _ in range(10):
        E=[(x,b,(x+b)%n) for x,b in product(A,repeat=2) if rng.randrange(4)]
        for orientation in range(3):
            M={(e[orientation],e[(orientation+1)%3]):e[(orientation+2)%3] for e in E}
            mult=Counter()
            for x,y,b,c in product(A,repeat=4):
                cells=((x,b),(y,b),(x,c),(y,c))
                if all(t in M for t in cells):
                    mult[tuple(M[t] for t in cells)]+=1
            assert max(mult.values(),default=0)<=n
            stats["marked rectangles"]+=sum(mult.values())
            def terms():
                ids=list(zip(rng.sample(A,3),rng.sample(A,3)))
                return [[sum(chi[a][x]*chi[b][s] for a,b in ids) for s in A] for x in A]
            R=terms()
            B=terms()
            C=[[rng.choice([-1,1]) for s in A] for y in A]
            def raw(G):
                return sum(R[x][s]*G[t][s]*C[y][s] for (x,y),t in M.items() for s in A)
            for a in (1,2):
                V=[[max(-a,min(a,u)) for u in row] for row in B]
                cost=sum(abs(B[t][s]-V[t][s]) for t,s in product(A,repeat=2))
                assert abs(raw(B)-raw(V))<=2*n*cost
                def q0(tup,G):
                    i,j,k,l=tup
                    return sum(G[i][s]*V[j][s]*V[k][s]*V[l][s] for s in A)
                rhs=sum(m*abs(q0(w,V)) for w,m in mult.items())
                err=sum(m*abs(q0(w,V)-q0(w,B)) for w,m in mult.items())
                assert raw(V)**4<=n**7*16*rhs
                assert err<=4*a*n**3*cost
                stats["marked fourth moments"]+=1
                stats["nonzero fourth moments"]+=int(raw(V)!=0)
                for tail in {w[1:] for w in mult}:
                    assert sum(q0((i,)+tail,B)**2 for i in A)<=n**3*a**6
                    stats["entry operator tests"]+=1
print(dict(stats))
