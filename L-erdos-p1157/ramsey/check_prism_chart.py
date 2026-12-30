"""Finite audit of the two product arguments in prism-chart.md.
Group multiplication is exact on the first component. On the second
component use arbitrary small noncommuting tags, at distance 1/25.
"""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng=Random(1157756)
stats=Counter()

def symmetric(m):
    elements=list(permutations(range(m)))
    index={p:i for i,p in enumerate(elements)}
    return [[index[tuple(p[i] for i in q)] for q in elements] for p in elements]


def quaternion():
    # i^a j^b, with j^2=i^2, ji=i^(-1)j.
    def mul(i,j):
        a,b=i%4,i//4
        c,d=j%4,j//4
        return (a+(-1)**b*c+2*b*d)%4+4*(b^d)
    return [[mul(i,j) for j in range(8)] for i in range(8)]


def direct(A,B):
    m=len(B)
    return [[A[i//m][j//m]*m+B[i%m][j%m] for j in range(len(A)*m)]
            for i in range(len(A)*m)]


def test(M,prob,large=False):
    n=len(M)
    G=range(n)
    inv=[row.index(0) for row in M]
    def mul(*args):
        p=0
        for g in args:
            p=M[p][g]
        return p
    # Row, internal label and output are tagged independently.
    T=symmetric(3)
    X,Y,Z=([rng.randrange(6) for _ in G] for _ in range(3))
    E={(x,s):M[x][s] for x in G for s in G if rng.random()<prob}
    stats['inexact_cells']+=sum(T[X[x]][Y[s]]!=Z[z] for (x,s),z in E.items())
    tags={(x,t):s for (x,s),t in E.items()}
    at={(s,t):x for (x,s),t in E.items()}
    incidence=defaultdict(set)
    rev=defaultdict(set)
    for (r,s),c in E.items():
        for t in G:
            if t==c or (s,t) not in at or (r,t) not in tags:
                continue
            a,b=at[s,t],tags[r,t]
            assert a!=r and s!=b
            assert mul(inv[b],s,inv[b],s)==mul(inv[b],inv[a],c)
            incidence[a,b,c].add(s)
            stats['triangles']+=1
    for (a,b,c),S in incidence.items():
        for s,sp in product(S,repeat=2):
            q=M[inv[b]][s]
            d=M[inv[s]][sp]
            assert mul(q,d,inv[q])==inv[d]
            rev[s,sp].add(b)
            stats['reversals']+=1
    if not large:
        for (s,sp),bs in rev.items():
            for b0,b in product(bs,repeat=2):
                h=mul(inv[s],b0,inv[b],s)
                d=M[inv[s]][sp]
                assert M[h][d]==M[d][h]
                stats['commuting']+=1
                if b0==b or s==sp:
                    continue
                x=rng.choice([x for x in G if (x,sp) in E])
                v=rng.choice(G)
                u=M[x][s]
                assert M[u][d]==E[x,sp]
                assert mul(u,h,d,v)==mul(E[x,sp],h,v)
                stats['arrays']+=1
    masks=defaultdict(set)
    for (a,b,c),S in incidence.items():
        masks[b,mul(inv[b],inv[a],c)] |= S
    # No enumeration of arbitrary aliasing. Distinct indices in both axes.
    seen=set()
    for (b0,j),S in masks.items():
        if len(S)<3 or (b0,tuple(sorted(S))) in seen:
            continue
        seen.add((b0,tuple(sorted(S))))
        if large and len(seen)>55:
            break
        V={i:M[inv[b0]][i] for i in G}
        assert all(mul(V[i],V[i])==j for i in S)
        for s,b in permutations(sorted(S),2):
            for p in G:
                if (p,b) not in E or (p,s) not in E:
                    continue
                u,w=E[p,s],E[p,b]
                for x in G:
                    if x==p or (x,b) not in E:
                        continue
                    t=E[x,b]
                    if t in (u,w) or (s,t) not in at:
                        continue
                    y=at[s,t]
                    if y in (p,x) or any(pos not in tags for pos in ((x,u),(x,w),(y,w))):
                        continue
                    k,d,l=tags[x,u],tags[x,w],tags[y,w]
                    B,C,D,K,L=(V[i] for i in (b,s,d,k,l))
                    assert K==mul(D,inv[B],C)
                    assert L==mul(C,inv[B],D)
                    if d not in S or k not in S:
                        stats['outside_different']+=k!=l
                        continue
                    assert mul(inv[j],K)==mul(inv[C],B,inv[D])==mul(inv[j],L)
                    assert k==l
                    # A correction on the small metric factor may be essential.
                    stats['noncentral']+=any(M[g][j]!=M[j][g] for g in G)
                    stats['diagrams']+=1
                    C1=[(p,s,u),(x,b,t),(y,k,w)]
                    C2=[(p,b,w),(x,k,u),(y,s,t)]
                    assert all(E[i,h]==z for i,h,z in C1+C2)
                    for i,H in enumerate(C1+C2):
                        for r,F in enumerate(C1+C2):
                            if i!=r:
                                assert sum(v==z for v,z in zip(H,F))==((i<3)!=(r<3))
    stats['systems']+=1


if __name__=='__main__':
    A=symmetric(3)
    for M in (A,quaternion(),[[i^j for j in range(8)] for i in range(8)],
              [[(i+j)%8 for j in range(8)] for i in range(8)],symmetric(4),direct(A,A)):
        for p in (1,.81,.62):
            test(M,p,len(M)>10)
    assert all(stats[k]>0 for k in ('diagrams','noncentral','outside_different','arrays'))
    print(dict(stats))

