"""Finite accounting for the activated six-cycle and reverse row transfer."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random

rng = Random(1157288)
counts = Counter()


def cycle(B):
    p,r=len(B),len(B[0])
    gram=[[sum(B[i][k]*B[j][k] for k in range(r)) for j in range(p)]
          for i in range(p)]
    return sum(gram[i][j]*gram[j][k]*gram[k][i]
               for i,j,k in product(range(p),repeat=3))


def sample(n,full):
    # Arbitrary activated matching tests and a different Latin table.
    R=range(n)
    domain={x for x in R if full or rng.randrange(5)}
    table={(i,j):(i+j)%n for i,j in product(R,repeat=2)
           if full or rng.randrange(5)}
    # Sign + at assigned arguments. Random signs elsewhere.
    active=[{i:(i+z)%n for i in R if (i+z)%n in domain
             and (full or rng.randrange(3))} for z in R]
    sign=lambda: rng.choice((-1,1))
    f={(x,s):sign() for x,s in product(R,repeat=2)}
    for T in active:
        for s,x in T.items():
            f[x,s]=1
    delta_count=sum(f[x,t]==f[y,s] for T in active
                    for s,x in T.items() for t,y in T.items())
    u=[[sign() for x in R] for i in R]
    v=[[sign() for x in R] for j in R]
    scalar={ij:sign() for ij in table}
    approx={(i,j):{x:u[i][x]*v[j][x]*scalar[i,j] for x in domain}
            for i,j in table}
    err=max((sum(approx[e][x]!=f[x,s] for x in domain)
             for e,s in table.items()),default=0)
    B=[[int((i,j) in table) for j in R] for i in R]
    masks=[[[int(table.get((i,j)) in T) for j in R] for i in R] for T in active]
    a=min((sum(s in T for T in active) for s in set(table.values())),default=0)
    total=cycle(B)
    activated=sum(cycle(b) for b in masks)
    assert total*n**6>=len(table)**6
    assert activated*n**5>=a**6*total
    assert (Q(a,n)**6-36*Q(err,n))*total<=15*delta_count*n**3
    cc=aa=bad=wrong=0
    pair_counts=Counter()
    for p0,p1,p2,r0,r1,r2 in product(R,repeat=6):
        E=((p0,r0),(p1,r0),(p1,r1),(p2,r1),(p2,r2),(p0,r2))
        if not all(e in table for e in E):
            continue
        L=[table[e] for e in E]
        cc+=1
        for i,j in combinations(range(6),2):
            pair_counts[i,j,L[i],L[j]]+=1
        for T in active:
            if not all(s in T for s in L):
                continue
            aa+=1
            X=[T[s] for s in L]
            c=sum(f[X[i],L[j]]==f[X[j],L[i]] for i,j in combinations(range(6),2))
            b=sum(f[x,s]!=approx[e][x] for x in X for e,s in zip(E,L))
            assert prod(approx[e][x] for x in X for e in E)==1
            assert prod(f[x,s] for x in X for s in L)==(-1)**(15-c)
            assert (b+c)%2==1
            bad+=c
            wrong+=b
    assert max(pair_counts.values(),default=0)<=n**4
    assert (cc,aa)==(total,activated)
    assert aa<=bad+wrong and bad<=15*n**4*delta_count and wrong<=36*err*cc
    counts.update(latin=1,cycles=cc,joint=aa,slot_loads=len(pair_counts))


def fractional(p,r,n):
    # Integer multiplicities for nonuniform free vertices and subprobabilities.
    P=[rng.randint(1,4) for _ in range(p)]
    R=[rng.randint(1,4) for _ in range(r)]
    a=[i for i in range(p) for _ in range(P[i])]
    b=[j for j in range(r) for _ in range(R[j])]
    W=[[[rng.randrange(4) for s in range(n)] for j in range(r)] for i in range(p)]
    A=[{z,(z+1)%n}|{s for s in range(n) if rng.randrange(4)==0} for z in range(n)]
    def mask(S):
        return [[sum(W[i][j][s] for s in S) for j in b] for i in a]
    Bs=list(map(mask,A))
    full=mask(set(range(n)))
    S=[[sum(B[i][j] for B in Bs) for j in range(len(b))] for i in range(len(a))]
    m=min(sum(s in D for D in A) for s in range(n))
    assert n**5*sum(map(cycle,Bs))>=cycle(S)>=m**6*cycle(full)
    assert cycle(full)*(len(a)*len(b))**3>=sum(map(sum,full))**6
    for X,Y,c in ((a,b,lambda i,j:W[i][j]),(b,a,lambda i,j:W[j][i])):
        lim=max(sum(c(i,j)[s] for j in Y) for i in X for s in range(n))
        for s,t in product(range(n),repeat=2):
            num=sum(sum(c(i,j)[s] for j in Y)*sum(c(i,j)[t] for j in Y) for i in X)
            assert num<=len(X)*lim**2
            counts["fractional_loads"]+=1
    counts["fractional"]+=1


def reverse(m):
    # A full binary Latin square with arbitrary isotopies and membership bits.
    R=range(2*m)
    P={}
    for a,b in product(range(2),repeat=2):
        X,Y,Z=[rng.sample(range(m),m) for _ in range(3)]
        for x,i in product(range(m),repeat=2):
            P[x+a*m,i+b*m]=(a^b)*m+Z[(X[x]+Y[i])%m]
    N={(x,t):i for (x,i),t in P.items()}
    T={(i,t):x for (x,i),t in P.items()}
    H={(i,t):rng.randrange(2) for i,t in product(R,repeat=2)}
    for x,I,J in product(range(m),range(m,2*m),range(m,2*m)):
        # Test all intermediate triples, with a thinned inverse fibre.
        V,U=P[x,I],P[x,J]
        a,b=T[J,V],T[I,U]
        D=[r for r in range(m,2*m) if H[N[a,r],r]!=H[N[b,r],r]]
        S=[s for s in range(m,2*m) if rng.randrange(5)]
        pairs=[(N[s,V],N[s,U]) for s in S]
        assert all(len(set(C))==len(S) for C in zip(*pairs))
        for s,(i,j) in zip(S,pairs):
            assert P[s,i]==V and P[s,j]==U
            assert i<m and j<m
        pp=sum(H[i,r]*H[j,r] for i,j in pairs for r in D)
        mm=sum((1-H[i,r])*(1-H[j,r]) for i,j in pairs for r in D)
        diff=sum(H[i,r]+H[j,r]-1 for i,j in pairs for r in D)
        assert pp-mm==diff
        counts.update(fibres=1,reverse_pairs=len(S)*len(D))


def constants():
    d=Q(1,2**160)
    e=2**60*d
    assert Q(1,2)-2**35*d>Q(49,100)
    assert (Q(1,2)+2**35*d)/4<Q(3,20)
    assert Q(49,200)**6>36*Q(1,2**18)
    B=2**37*e
    assert 8*2**18*2**15*e+8*e<=B
    loss=4*2**18*2**15*B+4*B+7*e+2**6*B
    assert loss<=2**36*B==Q(1,2**27)
    assert 96*2**36*B<Q(1,2**16)<(Q(1,128)-d*d)**2
    print("moment gap", "2^-320", "centre upper", "2^-27")


if __name__=="__main__":
    for n in range(2,6):
        for trial in range(6):
            sample(n,trial==0)
    for n in range(2,9):
        for _ in range(8):
            fractional(3,4,n)
            reverse(n)
    constants()
    print(dict(counts))
