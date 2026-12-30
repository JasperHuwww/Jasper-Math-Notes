"""Finite norm, multiplier and conditional tensor tests. No limiting assertions."""
from collections import Counter
from math import sqrt
from random import Random

from check_codex_spectrum import tr, mul, diag, eig, sym, scal
from check_codex_weighted_descent import dot, norm2, frob2, mv


def had(a, b):
    return [[u*v for u,v in zip(x,y)] for x,y in zip(a,b)]


def op2(a):
    return max(eig(mul(a,tr(a)))[0])


def project(a, k):
    n=len(a)
    lam,q=eig(mul(a,tr(a)))
    return mul(sym([x+1e-10 >= (n/k)**2 for x in lam],q),a)


def diff(x,y):
    return [a-b for a,b in zip(x,y)]


def avg(vs):
    return [sum(col)/len(vs) for col in zip(*vs)]


def ot(x,y):
    return [u*v for u in x for v in y]


def square(x):
    return ot(x,x)


def check(n, rep, rng, stats):
    ids=range(n)
    bit=lambda:rng.choice((-1,1))
    L=[[rng.uniform(-1,1) for _ in ids] for _ in ids]
    L[rep%n][0]=n
    L=scal(L,n/sqrt(frob2(L)))
    Y=[[bit() for _ in ids] for _ in ids]
    D=[[rng.randrange(2) for _ in ids] for _ in ids]
    G=[[bit() for _ in ids] for _ in ids]
    K=rng.choice([1.5,2.,3.,5.,8.])
    V=project(Y,K)
    D1=project(D,K)
    P=had(L,V)
    assert op2(P) <= op2(L)*K*K+1e-7
    for v in V+tr(V)+D1+tr(D1):
        assert norm2(v) <= n+1e-7
        assert max(map(abs,v)) <= K+1e-7
        stats["row or column bounds"]+=1
    stats["truncated multipliers"]+=1
    stats["overshoots"]+=int(max(max(map(abs,row)) for row in V)>1.00001)
    # First conditional laws have distinct labels, repeated outputs allowed.
    # Within each c the surviving labels carry unrelated fine information.
    ls=tr(L)
    us=tr(P)
    ds,ds1=tr(D),tr(D1)
    out=[rng.sample(list(ids),n) if rep%3 else list(ids) for _ in ids]
    holes=[]
    for a in ids:
        sel=rng.sample(list(ids),rng.randint((n+1)//2,n))
        holes.append([(s,out[s][a]) for s in sel])
    probes=[(bit()/sqrt(2),bit()/sqrt(2)) for _ in ids]
    projections=[]
    ell=1+rep%n
    for c in ids:
        q=eig(mul(diag(G[c]),mul(P,tr(P))))[1]
        Q=mul(diag(G[c]),q)
        projections.append(sym([j<ell for j in ids],Q))
    projerr=0.
    minlen=min(map(len,holes))
    for L0 in holes:
        t=len(L0)
        U=[[bit0*bit1 for bit0,bit1 in zip(us[s],G[c])] for s,c in L0]
        uabs=avg([list(map(abs,row)) for row in U])
        # Every row has mean square <=1 in the retained truncation of Y.
        for p in ids:
            assert uabs[p]**2 <= (n/t)**2 * norm2(L[p])/n+1e-7
        assert norm2(uabs)/n <= (n/t)**2+1e-7
        tensor=avg([ot(u,square(probes[s])) for (s,c),u in zip(L0,U)])
        assert norm2(tensor) <= norm2(uabs)+1e-7
        stats["conditional tensor tests"]+=1
        Ddiff=[list(map(abs,diff(ds[j],ds1[j]))) for j,c1 in L0]
        bound=dot(uabs,avg(Ddiff))
        z=[[G[c1][p]*ds[j][p] for p in ids] for j,c1 in L0]
        z1=[[G[c1][p]*ds1[j][p] for p in ids] for j,c1 in L0]
        loss=sum(max(0,dot(u,diff(v,v1))) for u in U for v,v1 in zip(z,z1))/t**2
        assert loss<=bound+1e-7
        assert bound**2<=norm2(uabs)*sum(map(norm2,Ddiff))/t+1e-7
        stats["independent pair bounds"]+=1
        stats["ordered pairs"]+=t*t
        U2=[]
        for (s,c),u in zip(L0,U):
            r=mv(projections[c],u)
            projerr+=norm2(r)/(n*n*t)
            U2.append(diff(u,r))
        tensor2=avg([ot(u,square(probes[s])) for (s,c),u in zip(L0,U2)])
        assert norm2(diff(tensor2,tensor))<=sum(norm2(diff(x,y)) for x,y in zip(U,U2))/t+1e-6
        # The second draw is averaged before replacing by its approximation.
        mixed=dot(tensor2,avg([ot(v,square(probes[j])) for v,(j,c1) in zip(z1,L0)]))
        direct=sum(dot(u,v)*dot(probes[s],probes[j])**2
                   for (s,c),u in zip(L0,U2) for (j,c1),v in zip(L0,z1))/t**2
        assert abs(mixed-direct)<1e-7
        stats["projected contractions"]+=1
    assert projerr<=ell*K*K*op2(L)/n**2*(n/minlen)+1e-7
    stats["atom projection costs"]+=1
    # In a product of two independent probes the common truncation may spike.
    # No uniform norm bound is inferred from L2 convergence.
    for j in range(1,5):
        val=sum((row[0]**j)**2 for row in V)
        assert val <= n*K**(2*j-2)+1e-6
        stats["pointwise power checks"]+=1


def output_versions(n,rng,stats):
    ids=range(n)
    bit=lambda:rng.choice((-1,1))
    # Conditional on s, a maps injectively to c. Several s can use one c.
    C=[rng.sample(list(ids),n) for _ in ids]
    partial=[rng.sample(list(ids),rng.randint(1,n)) for a in ids]
    for common_Y in (True,False):
        def dual():
            A=[[rng.uniform(-1,1) for _ in ids] for _ in ids]
            A[rng.randrange(n)][rng.randrange(n)]=rng.choice((n,n*n))
            return scal(A,n/sqrt(frob2(A)))
        def trunc():
            return project([[bit() for _ in ids] for _ in ids],rng.choice((2.,3.,5.)))
        L=[dual() for _ in ids] if common_Y else [dual()]*n
        Y=[trunc()]*n if common_Y else [trunc() for _ in ids]
        # At each p compare the conditional tensor bound before averaging p.
        for p in ids:
            lhs=0.
            for a,S in enumerate(partial):
                u=[abs(L[C[s][a]][p][s]*Y[C[s][a]][p][s]) for s in S]
                lhs+=(sum(u)/n)**2/n
            rhs=sum(norm2(A[p]) for A in L)/n**2
            assert lhs<=rhs+1e-8
            stats["retained output row tests" if common_Y else "averaged output row tests"]+=1
        for ell in (1,n//2,n):
            total=0.
            upper=0.
            for c in ids:
                A=had(L[c],Y[c])
                B=mul(A,tr(A))
                val,V=eig(B)
                Q=sym([int(x in sorted(range(n),key=lambda j:-val[j])[:ell]) for x in ids],V)
                for a,S in enumerate(partial):
                    for s in S:
                        if C[s][a]==c:
                            total+=norm2(mv(Q,[A[p][s] for p in ids]))
                upper+=ell*max(val)
            assert total<=upper+1e-6
            stats["both key projections"]+=1


def budgets(stats):
    for a in range(1,65):
        # Check the step and exponent margins by exact integer arithmetic.
        # alpha=1/a, M=2^(a*b), l=2^b, b even.
        J=8*a+5
        for b in (2,4,8,12,16,24):
            k=1<<(2*a*b)
            div=1<<(b//2)
            step=0
            while k>1:
                k=(k+div-1)//div
                step+=1
            assert step<=J
            stats["finite budgets"]+=1


if __name__=="__main__":
    stats=Counter()
    rng=Random(1228256)
    for n in (3,4,6,7,9):
        for rep in range(20):
            check(n,rep,rng,stats)
    for n in (3,4,5,7):
        for _ in range(5):
            output_versions(n,rng,stats)
    budgets(stats)
    print(dict(stats))
