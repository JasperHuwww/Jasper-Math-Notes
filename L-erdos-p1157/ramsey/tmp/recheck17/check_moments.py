"""Finite bookkeeping and parameter checks. No asymptotic inference."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb
from random import Random

rng=Random(1157)


def audit(r,n,H,group):
    V=range(n)
    q=r-1
    C=Q(1,2*(q-1))
    owners={}
    for i,e in enumerate(H):
        for x,y in combinations(e,2):
            assert (x,y) not in owners
            owners[x,y]=owners[y,x]=i
    F=[[int((x,y) in owners) for y in V] for x in V]
    parts=[[x for x in V if group[x]==g] for g in sorted(set(group))]
    P=[[None]*n for _ in V]
    for X,Z in product(parts,repeat=2):
        p=Q(sum(F[x][z] for x in X for z in Z),len(X)*len(Z))
        for x,z in product(X,Z):
            P[x][z]=p
    df=[Q(sum(row),n) for row in F]
    dp=[sum(row)/n for row in P]
    d=sum(df)/n
    Dp=sum(x*x for x in dp)/n
    A=sum(df[x]*sum(p*p for p in P[x]) for x in V)/n**2
    T=sum(F[x][y]*F[x][z]*F[y][z] for x,y,z in product(V,repeat=3))
    Tmix=sum(sum(a*b for a,b in zip(P[x],P[y])) for x,y in owners)/n**3
    assert (q-1)*A*n*n == sum(dp[x]*sum(P[x][y] for y in e if y not in (x,s))
        for e in H for x in e for s in e if x!=s)
    # Count both the host angles and four-block subsets independently.
    errors=joins=0
    for i,j in combinations(range(len(H)),2):
        for s in H[i]&H[j]:
            extensions=[owners[x,y] for x in H[i]-{s} for y in H[j]-{s} if F[x][y]]
            assert len(extensions)==len(set(extensions))
            joins+=len(extensions)
            errors+=comb(len(extensions),2)
    assert 2*joins + len(H)*r*q*(q-1)==T
    assert errors <= 6*sum(len(set.union(*B))<=4*r-5 for B in combinations(H,4))
    # Weighted rectangle argument, including vertex-class multiplicities.
    weights=[[0]*n for _ in V]
    meanweights=0
    for X in parts:
        w=max(len(X),Q(n,len(parts)))
        for s in V:
            Arows=[]
            targets=[]
            for e in H:
                if s not in e:continue
                choices=[x for x in X if x!=s and x in e
                         and sum(P[x][y] for y in e-{s,x})>Q(1,2)]
                if choices:
                    x=rng.choice(choices)
                    Arows.append(x)
                    targets.extend(e-{x,s})
            l=len(Arows)
            assert len(set(targets))==(q-1)*l
            for x,y in product(Arows,targets):
                weights[x][y]+=1/Q(w)
            if l:
                assert sum(P[x][y] for x,y in product(Arows,targets))>Q(l*l,2)
            meanweights+=w
    assert meanweights<=2*n*n and max(map(max,weights))<=q-1
    Y=[[p/C for p in row] for row in P]
    R=sum(df[x]*Y[x][z]*(1-Y[x][z]) for x,z in product(V,repeat=2))/n**2
    Rstar=sum(df[x]*Y[x][z]*abs(1-Y[x][z]) for x,z in product(V,repeat=2))/n**2
    assert R == Dp/C-A/C**2
    E=0
    for e in H:
        for x in e:
            h=[1-Y[x][y] for y in e-{x}]
            G=sum(h)
            E+=dp[x]*sum(max(0,a-G) for a in h)
    assert Rstar <= (2*q-3)*R+4*E/(C*n*n)
    S=[sum(Y[x][z] for x in e) for e in H for z in V]
    mu=sum(S)/len(S)
    second=sum(t*t for t in S)/len(S)
    assert mu==r*Dp/(C*d)
    assert second==mu-r*R/d+r*q*Tmix/(C*C*d)
    assert second>=5*mu-6-r*Rstar/d


def numeric():
    count=0
    for q in range(2,7):
        grid=[Q(j,3) for j in range(10)]
        for t in combinations_with_replacement(grid,q):
            G=q-sum(t)
            E=sum(max(0,1-x-G) for x in t)
            assert G>=-E/(q-1)
            assert sum(abs(1-x) for x in t)<=(2*q-3)*G+4*E
            s=sum(t)
            assert (s-2)*(s-3)+sum(x*abs(1-x) for x in t)>=0
            count+=1
    print('Row and integer inequalities on sorted grids:',count)
    for r in range(3,101):
        q=r-1
        b=3-Q(2,q)
        gap=Q(q-2,q*(3*q*q-7*q+5))
        assert gap==(b-2)*(3-b)/(5-b+(2*q-4)*b)
        beta=(b-gap)/(2*r*(q-1))
        if r==5:assert beta==Q(31,375) and Q(1,12)-beta==Q(1,1500)
        if r<=10:print('r',r,'beta',beta,'colours',int(1/beta))
        if r>=4:assert int(Q(2*r*q*(q-1),3*r-5))*beta<1
    assert (Q(1,3)+Q(3,8))/5==Q(17,120)<Q(1,7)


if __name__=='__main__':
    from itertools import combinations_with_replacement
    numeric()
    for r in range(3,9):
        n=4*r+1
        for trial in range(12):
            H=[]
            for _ in range(500):
                b=set(rng.sample(range(n),r))
                if all(len(b&e)<=1 for e in H):
                    H.append(b)
                    if len(H)==15:break
            audit(r,n,H,[rng.randrange(1+trial) for _ in range(n)])
    print('72 random systems and partitions passed')

