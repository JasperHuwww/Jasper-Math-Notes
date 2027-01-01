"""Direct word and half-word counts for the endpoint estimates."""
from itertools import product
from collections import Counter
from random import Random

def make(n,rng):
    a,b,c=[rng.sample(range(n),n) for _ in range(3)]
    p=rng.choice([.55,.8,1])
    return {(x,y):c[(a[x]+b[y])%n] for x,y in product(range(n),repeat=2) if rng.random()<p}

def transforms(A,R):
    inv={(p,z):x for (x,p),z in A.items()}
    def path(x,w):
        t=[x]
        for j,p in enumerate(w):
            z=A.get((t[-1],p)) if j%2==0 else inv.get((p,t[-1]))
            if z is None:return None
            t.append(z)
        return t
    pair={(x,p,q):t[-1] for x,p,q in product(R,repeat=3) if (t:=path(x,[p,q]))}
    return path,pair

def verify(n,E,F):
    R=range(n)
    e,ep=transforms(E,R)
    f,fp=transforms(F,R)
    J=Counter()
    bad=Counter()
    diag=ue=uf=0
    for w in product(R,repeat=4):
        left=[l for a in R if (l:=e(a,w)) and l[0]==l[-1]]
        right=[r for s in R if (r:=f(s,w))]
        returns=sum(r[0]==r[-1] for r in right)
        diag+=len(left)*returns
        ue+=len(left)**2
        uf+=returns**2
        for l,r in product(left,right):
            J[r[0],r[-1]]+=1
            if len(set(w))<4 or len(set(l[:4:2]+r[::2]))<5 or len(set(l[1::2]+r[1::2]))<4:
                bad[r[0]]+=1
    H=Counter()
    for a,s,p,q in product(R,repeat=4):
        if (a,p,q) in ep and (s,p,q) in fp:
            H[s,a,ep[a,p,q],fp[s,p,q]]+=1
    assert diag==sum(J[s,s] for s in R)
    assert diag**2<=ue*uf and sum(bad.values())<=diag+14*n**4
    for s,t in product(R,repeat=2):
        assert J[s,t]==sum(H[s,a,b,u]*H[t,a,b,u] for a,b,u in product(R,repeat=3))
        assert J[s,t]**2<=J[s,s]*J[t,t]
    for shift in R:
        assert sum(J[s,(s+shift)%n] for s in R)<=diag
    order=sorted(J.values(),reverse=True)
    total=0
    for b,x in enumerate(order,1):
        total+=x
        assert total**2<=ue*n**4*b
    return sum(order)-sum(bad.values())

def Q(t,k):
    lo,rem=divmod(t,k)
    return (k-rem)*lo**2+rem*(lo+1)**2

def names(n,m,E):
    assert n%m==0
    R=range(n)
    b=n//m
    path,P=transforms(E,R)
    H=Counter()
    for (a,p,q),v in P.items():
        for s in R:
            if (s,p,q) in P:
                u=P[s,p,q]
                assert (s-u+v-a)%m==0
                H[s,a,v,u]+=1
    mass=Counter()
    A=B=C=h=0
    support=Counter()
    for (s,a,v,u),t in H.items():
        mass[s]+=t
        if s==a:
            assert v==u
            A+=t*t
        elif a==v:
            assert s==u
            B+=t*t
        else:
            assert v!=u
            support[a,v,u]+=1
            C+=t*t
            h+=t
    assert max(support.values(),default=0)<=b
    total=A+B+C
    assert sum(mass.values())**2<=n**3*b*total
    e=len(E)
    T=Q(e,n)-e
    U=Q(T,n*(n-1))
    assert A>=Q(e,n)+U and B>=U
    assert h>=U-T and C>=Q(h,b*n*(n-1)**2)
    if e==n*n and b==1:
        assert total==Q(e,n)+2*U+Q(U-T,b*n*(n-1)**2)==n**5

def name_examples(rng):
    cases=0
    for n in range(2,17):
        for m in range(1,n+1):
            if n%m:continue
            for d in (0,.25,.5,.75,1):
                # Permute the inner labels independently in each quotient cell.
                b=n//m
                perm={(i,j):rng.sample(range(b),b) for i,j in product(range(m),repeat=2)}
                E={(x,p):(x+p)%m+m*perm[x%m,p%m][(x//m+p//m)%b]
                   for x,p in product(range(n),repeat=2) if rng.random()<d}
                assert len({(x,z) for (x,p),z in E.items()})==len(E)
                assert len({(p,z) for (x,p),z in E.items()})==len(E)
                names(n,m,E)
                cases+=1
    print("group name examples",cases)

if __name__=="__main__":
    rng=Random(11571306)
    count=witnesses=0
    for n in range(2,9):
        for j in range(12):
            E=make(n,rng)
            F=E if j%2 else make(n,rng)
            witnesses+=verify(n,E,F)
            count+=1
    print("word vs Gram",count,"injective diagrams",witnesses)
    assert witnesses>0
    name_examples(rng)
