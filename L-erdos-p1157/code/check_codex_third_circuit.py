"""Independent integer tests of the explicit loop motion in third-circuit-review."""
from random import Random
from itertools import combinations_with_replacement

rng=Random(1157648)
B=[0,6,30,29,9,31,26,22,3,18,8,24,5,10,11,12,19,15,7,25,2,21,23,4,13,20,16,27,17,28,14]
A=[13,3,7,15,4,9,14,6,11,10,1,12,8,5,2]
n=len(B)*len(A)


def bits(x,l):
    return [(x>>j)&1 for j in range(l)]


def det(M):
    if not M:
        return 1
    return sum((-1)**i*r[0]*det([s[1:] for s in M[:i]+M[i+1:]])
               for i,r in enumerate(M) if r[0])


def rows():
    assert n==465
    assert len(set(A))==15
    for p in (A[:4],A[-4:]):
        assert abs(det([bits(i,4) for i in p]))==1
    row=[bits(b,5) for b in B]+[[0]*5]
    assert abs(det([[x-y for x,y in zip(row[i+1],row[i-1])] for i in range(1,6)]))==1
    first=[x+y for x,y in zip(row,row[1:])]
    for k in (1,2,3):
        for index in combinations_with_replacement(range(10),k):
            assert sum(all(r[j] for j in index) for r in first)==sum(
                all(r[(j+5)%10] for j in index) for r in first)
    cols=[bits(i,4) for i in A]
    for j in combinations_with_replacement(range(4),3):
        assert not sum((-1)**i for i,t in enumerate(cols) if all(t[k] for k in j))
    return [[x*y for x in t for y in u] for t in cols for u in row[:-1]]+[[0]*20]


def diff(r):
    return [b-a for a,b in zip(r,r[1:])]


def adj(r):
    return [b+a for a,b in zip(r,r[1:])]


def prefix(z):
    x=[0]
    for y in z:
        x.append(x[-1]+y)
    return x


def loop(a,b):
    # J[s][i] from the parity expression, including separate s=0,n.
    f=prefix(x*y for x,y in zip(adj(a),diff(b)))
    return [[(y-(v+x)*z if (i-s)%2 else (x-v)*z)
             for i,(x,y,z) in enumerate(zip(a,f,b))]
            for s,v in enumerate(a)]


def check(a,b,c):
    la,lc=adj(a),adj(c)
    db,dc=diff(b),diff(c)
    J=loop(a,b)
    W=loop(c,b)
    P=[0]
    for j in range(n):
        S=sum((la[k]-la[j])*(lc[k]-lc[j])*db[k] for k in range(j))
        P.append(-S-P[-1])
    assert P[n]==0
    for s,z in enumerate(J):
        assert z[s]==z[0]==z[n]==0
        assert sum((lc[i]-lc[i-1])*z[i] for i in range(1,s))==P[s]
        assert sum((lc[i]-lc[i-1])*z[i] for i in range(1,n))==0
        for t in (s-1,s+1):
            if 0<=t<=n:
                edge=min(s,t)
                assert z[t]==sum((la[k]-la[edge])*db[k] for k in range(t))
    # Evaluate [abc] by the two decompositions a|bc and ab|c.
    for v in range(1,n):
        for t in (v-1,v+1):
            U=la[min(t,v)]
            H=prefix((x-U)*y for x,y in zip(la[:v],db))
            for s in (v-1,v+1):
                Q=J[v]
                T=W[s]
                f=0
                for i in range(v):
                    Delta=((c[i+1]-c[s])*b[i+1]-T[i+1]-(c[i]-c[s])*b[i]+T[i])
                    Yab=H[i]-Q[i]
                    f+=(la[i]-U)*Delta+(Q[i+1]-Yab-(la[i]-U)*b[i+1])*dc[i]
                assert f==0,(v,t,s,f)
    # Check that the coefficient of the inaccessible final difference
    # in the [acb] formula vanishes, also when the first vertex is pinned.
    cases=0
    for v in range(1,n//2+1):
        for t,s in ((v-1,v-1),(v-1,v+1),(v+1,v-1)):
            U=la[min(t,v)]
            A=la[v-1]-U
            Gprev=-A*dc[v-1]
            Zprev=Gprev if t==v-1 else 0
            Tv=lc[v-1]-lc[min(s,v)]
            assert A*Tv+Zprev-Gprev-A*(c[v]-c[s])==0
            cases+=1
    return 4*(n-1),cases


def main():
    R=rows()
    total=pin=0
    for j in range(7):
        a,b,c=[[sum(x*y for x,y in zip(row,w)) for row in R] for w in
               [[rng.randrange(-5,6) for _ in range(20)] for _ in range(3)]]
        assert loop(a,b)==[z[::-1] for z in loop(a[::-1],b[::-1])[::-1]]
        for order in (1,-1):
            hits,k=check(a[::order],b[::order],c[::order])
            total+=hits
            pin+=k
    print("loop source checks",14*(n+1),"mixed triples",total,"last pins",pin)
    print("reversal entries",7*(n+1)**2)
    # Validate that using the wrapped index zero instead of n can fail.
    e=[row[6] for row in R]
    H=loop(e,e)
    assert H[n][-2]==0 and H[0][-2]!=0
    print("wrap negative control passed")


if __name__=="__main__":
    main()
