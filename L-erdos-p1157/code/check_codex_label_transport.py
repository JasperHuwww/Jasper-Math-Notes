"""Direct tests of evaluation transport, the signed lift, and the numeric losses."""
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random
from collections import Counter


def mul(*W):
    p=W[-1]
    for q in reversed(W[:-1]):
        p=tuple(q[i] for i in p)
    return p


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def dist(p,q):
    return sum(a!=b for a,b in zip(p,q))


def test(P,phi,tot,signed=False):
    n=len(P)
    V=range(n)
    I=list(map(inv,P))
    C={(x,A[x]):j for j,A in enumerate(P) for x in V}
    assert len(C)==n*n
    tests={}
    e=0
    nonret=0
    for a,z,x in product(V,repeat=3):
        s=C[z,x]
        r=P[a][z]
        t=P[phi[s]][I[a][x]]
        e+=r!=t
        if signed:
            nonret+=(r//2)!=(t//2)
            tests[a,z,x]=1 if r==t else -1 if r^1==t else 0
        else:
            tests[a,z,x]=int(r==t)
    hsum=0
    qcount=0
    success=0
    # Compute the conditional mass using the two actual word permutations.
    for b,o,c in product(V,repeat=3):
        R=mul(P[b],I[o],P[c])
        F=mul(P[phi[c]],I[phi[o]],P[phi[b]])
        h=dist(R,F)
        hsum+=h
        q=Counter(phi[C[i,R[i]]] for i in V)
        ok=sum(q[C[i,F[i]]] for i in V)
        success+=ok
        assert 2*ok<=n*n+h*h
        B=mul(P[b],I[o])
        D=mul(P[c],I[o])
        assert dist(mul(inv(D),inv(B),D),B)==dist(mul(B,inv(D),B),inv(D))
        bound=sum(dist(mul(P[i],I[j],P[i]),P[phi[j]])
                  for i,j in [(b,c),(b,o),(c,b),(b,c),(o,c)])
        assert h<=bound
        if signed:
            for y in V:
                good=[]
                for i,j in ((c,o),(b,c),(b,o)):
                    T=mul(P[i],I[j])
                    good.append(T[T[y]]==(y^1))
                if all(good):
                    assert P[b][I[o][P[c][I[o][y]]]]==F[I[o][y]]
        tot['words']+=1
        # The four tests in the actual evaluation.
        observed=0
        for a,x in product(V,repeat=2):
            z=I[b][x]; v=P[o][z]; u=I[c][v]; y=I[a][x]
            t=tests[a,z,x]*tests[a,z,v]*tests[a,u,v]*tests[a,u,x]
            hit=phi[C[u,x]]==C[y,F[y]]
            if t:
                assert hit==(t==1)
            qcount+=int(t==1)
            observed+=hit
        assert observed==ok
        tot['squares']+=n*n
    assert qcount<=success and hsum<=5*e*n
    eps=Q(e,n**3)
    if signed:
        delta=Q(nonret,n**3)
        assert Q(hsum,n**4)<=3*eps-2*eps**2
        assert (1-delta)**4+(1-2*eps+delta)**4<=2*Q(qcount,n**5)
        assert eps>Q(103,1000)
    else:
        assert (1-eps)**4<=Q(qcount,n**5)
        assert eps>Q(2,25)
    tot['signed' if signed else 'plain']+=1
    return eps


def lift(P,sgn):
    n=len(P)
    return [tuple(2*P[a][x]+(sgn[a][x]^h^t)
                  for x,t in product(range(n),range(2)))
            for a,h in product(range(n),range(2))]


def partial(P,rng,tot):
    n=len(P)
    V=range(n)
    C={(x,A[x]):j for j,A in enumerate(P) for x in V if rng.randrange(5)>0}
    I=list(map(inv,P))
    A=Counter()
    for (x,y),s in C.items():
        for a in V:
            u=I[a][y]
            v=P[a][x]
            if (u,y) in C and (x,v) in C:
                A[s,C.get((u,v),-1)]+=1
    assert all(t<0 or v==A[t,s] for (s,t),v in A.items())
    phi={s:max((t for t in V if t!=s),key=lambda t:A[s,t]) for s in V}
    success=sum(A[s,phi[s]] for s in V)
    good=sum(A[s,phi[s]] for s in V if s==phi[phi[s]])
    direct=0
    for u,v,t in product(V,repeat=3):
        x,y=I[t][v],P[t][u]
        if (x,v) in C and (u,y) in C and (u,v) in C and (x,y) in C:
            direct+=int(C[x,y]==phi[C[u,v]] and C[u,v]==phi[C[x,y]])
    assert good==direct
    assert sum(A.values())-good<=2*(sum(A.values())-success)
    tot['partial']+=1


if __name__=='__main__':
    tot=Counter()
    rng=Random(753)
    eps=Q(103,1000)
    assert 2*(1-eps)**4>1+3*eps-2*eps**2
    assert 12*Q(5,600)/Q(149,300)**2+Q(18,300)<Q(149,300)
    for n in range(2,7):
        V=range(n)
        L=[tuple((x+a)%n for x in V) for a in V]
        for j in range(3):
            phi=[rng.choice([u for u in V if u!=x]) for x in V]
            test(L,phi,tot)
            sgn=[[rng.randrange(2) for x in V] for a in V]
            test(lift(L,sgn),[u^1 for u in range(2*n)],tot,True)
        for j in range(70):
            partial(L,rng,tot)
    S=list(permutations(range(3)))
    L=[tuple(S.index(mul(a,x)) for x in S) for a in S]
    test(L,[1,0,0,1,1,1],tot)
    test(lift(L,[[rng.randrange(2) for _ in S] for _ in S]),
         [u^1 for u in range(12)],tot,True)
    # A tight projected example for the binary group with three base bits.
    L=[tuple(i^a for i in range(8)) for a in range(8)]
    def f(i,j):
        x=[(i>>k)&1 for k in range(3)]
        y=[(j>>k)&1 for k in range(3)]
        return (sum(x[k]*y[l] for k in range(3) for l in range(k,3))+
                sum(x[k]*y[k-1]*y[k-2] for k in range(3)))%2
    sgn=[[f(x,x^a) for x in range(8)] for a in range(8)]
    assert test(lift(L,sgn),[u^1 for u in range(16)],tot,True)==Q(1,8)
    print(dict(tot))
