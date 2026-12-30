"""Finite audit of the filtration and alternating decompositions."""
from collections import Counter
from itertools import product
from random import Random
from math import gcd
from check_rank_steps import generate,power

rng=Random(11571002)
stats=Counter()

def aut_test(p,k):
    a=1 if p>2 else 2
    m,n,q=p**k,p**(k-a),1+p**a
    G=range(m*n)
    T=[[(x%m+pow(q,x//m,m)*(y%m))%m+m*((x//m+y//m)%n)
        for y in G] for x in G]
    inv=[row.index(0) for row in T]
    def comm(x,y):
        return T[T[x][y]][T[inv[x]][inv[y]]]
    L=[None,set(G)]
    while len(L[-1])>1:
        H=L[-1]
        J=generate(T,{power(T,x,p) for x in H}|{comm(x,y) for x in H for y in G})
        assert J<H
        L.append(J)
    L.append({0})
    for i in range(3,len(L)-2):
        N=sorted(L[i])
        for da,db in product(N,repeat=2):
            x,y=T[da][1],T[db][m]
            if power(T,x,m) or power(T,y,n):continue
            if T[T[y][x]][inv[y]]!=power(T,x,q):continue
            if len(generate(T,[x,y]))<len(G):continue
            powersX=[power(T,x,j) for j in range(m)]
            powersY=[power(T,y,j) for j in range(n)]
            f=[T[powersX[z%m]][powersY[z//m]] for z in G]
            assert len(set(f))==len(G)
            assert all(f[T[z][w]]==T[f[z]][f[w]] for w in [1,m] for z in G)
            for z in G:
                d=T[f[z]][inv[z]]
                assert d in L[i]
                if z in L[3]:assert d in L[i+2]
                z1=z
                for _ in range(p):z1=f[z1]
                e=T[z1][inv[z]]
                assert e in L[i+1] and T[inv[e]][power(T,d,p)] in L[i+2]
                stats["powers"]+=1
                stats["nonzero next"]+=e not in L[i+2]
            stats["automorphisms"]+=1


def forms(p,ns,s):
    A=list(product(*(range(n) for n in ns)))
    zero=A[0]
    def add(x,y):
        return tuple((u+v)%n for u,v,n in zip(x,y,ns))
    def form():
        m=max(ns)
        h=[(i,j,(m//min(ns[i],ns[j]))*rng.randrange(min(ns[i],ns[j])))
            for i in range(len(ns)) for j in range(i)]
        return [[sum((x[i]*y[j]-x[j]*y[i])*b for i,j,b in h)%m for y in A] for x in A]
    ids={x:i for i,x in enumerate(A)}
    T=[[ids[add(x,y)] for y in A] for x in A]
    def split(S,F):
        m=max(ns)
        val,u,v=max((m//gcd(m,F[x][y]),x,y) for x,y in product(S,repeat=2))
        if val==1:return [S,S]
        K={x for x in S if not F[x][u] and not F[x][v]}
        assert K<S
        H,J=split(K,F)
        H=generate(T,H|{u})
        J=generate(T,J|{v})
        assert {T[x][y] for x,y in product(H,J)}==S
        stats["proper splits"]+=1
        return [H,J]
    Fs=[form() for i in range(s)]
    parts=[set(range(len(A)))]
    for F in Fs:
        parts=[V for S in parts for V in split(S,F)]
    counts=Counter({0:1})
    for H in parts:
        assert all(not F[x][y] for x,y in product(H,repeat=2) for F in Fs)
        old=counts
        counts=Counter()
        for x,c in old.items():
            for y in H:counts[T[x][y]]+=c
    assert len(set(counts.values()))==1 and len(counts)==len(A)
    stats["uniform sums"]+=1
    stats["isotropic parts"]+=len(parts)

if __name__=="__main__":
    for p,k in [(2,4),(2,5),(3,3)]:aut_test(p,k)
    for p,ns in [(2,[2]*5),(2,[2,4,8]),(3,[3,3,9]),(5,[5,5])]:
        for _ in range(6):
            for s in (1,2,3):forms(p,ns,s)
    print(stats)
