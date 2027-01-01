"""Independent finite tests for three signed boards. Python 3, assertions on."""
from collections import Counter
from itertools import combinations, product
from random import Random

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def check(H,brute=False,twist=False):
    # H maps triples of actual letters to signs. The board opposite i
    # is addressed by deleting letter i, with the original order kept.
    n=int(len(H)**.5)
    assert n*n==len(H)
    I=range(3)
    J=range(n)
    B=[{p[:i]+p[i+1:]:s for p,s in H.items()} for i in I]
    assert all(len(b)==n*n for b in B)
    D=[[sum(s for p,s in H.items() if p[i]==x) for x in J] for i in I]
    def val(i,x,j,y):
        return B[3-i-j][(x,y) if i<j else (y,x)]
    rows={(i,x,j):[val(i,x,j,y) for y in J] for i in I for j in I if i!=j for x in J}
    for (i,x,j),v in rows.items(): assert sum(v)==D[i][x]
    lines={(i,x):[p for p in H if p[i]==x] for i in I for x in J}
    U,Q,W,C,R=Counter(),Counter(),Counter(),{},Counter()
    for p,s in H.items():
        for i in I:
            j,k=[v for v in I if v!=i]
            C[p,i]=dot(rows[j,p[j],i],rows[k,p[k],i])
            for t in lines[i,p[i]]:
                if t==p or H[t]!=s: continue
                a=val(j,p[j],k,t[k])
                b=val(k,p[k],j,t[j])
                if a!=b: continue
                w=-a*s
                if w>0:U[p,i]+=1
                else:Q[p,i]+=1
                W[p,i]+=w
                for l in (j,k):R[i,l,p[l],t[l]]+=w
        for i in I:
            assert C[p,i]+s*D[i][p[i]]==2*(1+2*W[p,i]-sum(W[p,j] for j in I))
    S=sum(dot(d,d) for d in D)
    assert sum(U.values())-sum(Q.values())==3*n*n-S
    assert sum(C.values())==S
    E=[0,0,0]
    L2=0
    for i in I:
        j,k=[v for v in I if v!=i]
        assert 2*sum(W[p,i] for p in H)==2*n*n-S+dot(D[i],D[i])
        for x,t in product(J,repeat=2):
            ff=dot(rows[i,x,j],rows[i,t,j])
            gg=dot(rows[i,x,k],rows[i,t,k])
            assert ff-gg==2*(R[j,i,x,t]-R[k,i,x,t])
            L2+=(ff-gg)**2
            E[k]+=ff**2
            E[j]+=gg**2
    assert sum(E)==L2+2*sum(c*c for c in C.values())
    assert sum(E)<=23*n*(3*n*n+2*sum(Q.values()))
    if brute:
        small=Counter()
        for P in combinations(H,4):
            if len({H[p] for p in P})!=1:continue
            v=sum(len(set(L)) for L in zip(*P))
            if v<=7:small[v]+=1
        assert sum(Q.values())==12*small[6]+2*small[7]
    if twist:
        assert not Q and not S
        assert all(U[p,i]==1 for p in H for i in I)
        m,r=twist
        assert E[1]==E[2]==8*n**3
        assert E[0]*m*m==4*n**3*(m*m+(m-2*r)**2)
    return sum(Q.values())==0

def odd(m):
    # The first row and column have been normalized.
    for signs in product([-1,1],repeat=(m-1)**2):
        A={(i,j):(1 if not i*j else signs[(i-1)*(m-1)+j-1])
           for i,j in product(range(m),repeat=2)}
        if all(A[i,j]*A[i^t,j]*A[i,j^t]*A[i^t,j^t]==-1
               for i,j in product(range(m),repeat=2) for t in range(1,m)):
            return A
    raise AssertionError("no board")

def lift(m,d):
    A=odd(m)
    letters=list(product(range(m),[-1,1],[-1,1]))
    H={}
    for x,(i,r,u) in enumerate(letters):
        for y,(j,s,v) in enumerate(letters):
            color=r*s*A[i,j]
            k=i^j
            p=color*u*A[i,j]
            q=color*v*A[j,k]*(s*p)**d[i]
            H[x,y,letters.index((k,p,q))]=color
    return H

if __name__=="__main__":
    assert __debug__
    for n in (2,3):
        z=0
        for signs in product([-1,1],repeat=n*n):
            z+=check({(x,y,(x+y)%n):signs[x*n+y] for x,y in product(range(n),repeat=2)},True)
        print("all cyclic",n,2**(n*n),"without hits",z)
    rng=Random(1130)
    for n in (4,5,6,7):
        for trial in range(16):
            H={(x,y, x^y if n==4 and trial%2 else (x+y)%n):rng.choice([-1,1])
               for x,y in product(range(n),repeat=2)}
            check(H,brute=n<=5)
    print("seeded sign tests",64)
    for m in (1,2,4):
        for d in product((0,1),repeat=m):
            check(lift(m,d),brute=m==1,twist=(m,sum(d)))
        print("twisted lifts",m,2**m)
