"""Direct matched-pair sums, spectral identities and cycle obstruction checks."""
from collections import Counter
from itertools import permutations, product, combinations
from math import isqrt, prod, factorial
from pathlib import Path
from fractions import Fraction as Q
from random import Random

rng = Random(1139)
stats = Counter()
axes = range(3)


def transpose(A):
    return [list(row) for row in zip(*A)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]


def det(A):
    if not A: return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,x in enumerate(A[0]) if x)


def check(T,n,clean=False):
    I = range(n)
    assert len(T)==n*n
    F = {(i,j):{(p[i],p[j]):v for p,v in T.items()}
         for i,j in permutations(axes,2)}
    assert all(len(M)==n*n for M in F.values())
    lines = {(i,t):[p for p in T if p[i]==t] for i in axes for t in I}
    lam = {key:prod(T[p] for p in L) for key,L in lines.items()}
    w,b = Counter(), Counter()
    for (i,t),L in lines.items():
        j,k=(i+1)%3,(i+2)%3
        for p,q in permutations(L,2):
            c = F[j,k][p[j],q[k]]
            if T[p]!=T[q] or c!=F[j,k][q[j],p[k]]:continue
            w[p,i] -= c*T[p]
            b[p] += 1
    for p,a in T.items():
        assert (-1)**b[p] == (-1)**(n+1)*prod(lam[i,p[i]] for i in axes)*a**n
        stats["entry parity"] += 1
    if clean: assert not sum(b.values())
    for i,j,k in permutations(axes):
        H = [[F[i,j][x,y] for y in I] for x in I]
        row,col = list(map(sum,H)), list(map(sum,transpose(H)))
        detH = det(H) if clean else 0
        def costs(H):
            return [sum(abs(sum(x*y for x,y in zip(u,v))) for v in H)-n for u in H]
        r,c=costs(H),costs(transpose(H))
        positives=0
        for z in I:
            L = sorted(lines[k,z],key=lambda p:p[i])
            P = [p[j] for p in L]
            a = [T[p] for p in L]
            A = [[H[x][P[t]]*a[t] for t in I] for x in I]
            E = [[(A[x][t]+A[t][x])//2-int(x==t) for t in I] for x in I]
            pz=sum(abs(t) for r0 in E for t in r0)
            positives+=pz
            for x,t in permutations(I,2):
                if not E[x][t]:continue
                y,v=P[x],P[t]
                assert 2*n<=2*pz+r[x]+c[y]+2*min(r[t],c[v])
                assert 2*n<=2*pz+r[x]+r[t]+c[y]+c[v]
                if max(3*r[x],3*c[y])<=n and 3*pz<n:
                    assert 3*min(r[t],c[v])>n
                stats["cover inequalities"]+=1
            for x,p in enumerate(L):
                assert sum(E[x]) == w[p,j]-w[p,i]-w[p,k]
                assert sum(c!=0 and a[x]==a[t] for t,c in enumerate(E[x])) == abs(
                    sum(1 for y,q in enumerate(L) if x!=y and T[q]==T[p]
                        and H[x][P[y]]==H[y][P[x]]))
                stats["row sum"] += 1
            if not clean:continue
            assert (-1)**sum(P[x]>P[y] for x,y in combinations(I,2)) == (1 if detH>0 else -1)*lam[k,z]
            K = [[A[x][t]-E[x][t]-int(x==t) for t in I] for x in I]
            assert mul(E,K)==mul(K,E)
            assert all(not sum(r[j]*c for j,c in enumerate(v)) for r in E
                       for v in (a,row,[a[t]*col[P[t]] for t in I]))
            if any(any(r) for r in E):
                stats["nonempty"]+=1
                assert n==8 and sum(c*c for r in E for c in r)==12
                E2=mul(E,E)
                assert mul(E2,E)==[[3*t for t in r] for r in E]
            stats["clean list"]+=1
        assert max(sum(r),sum(c))<=positives
    stats["tables"] += 1


def norm(l):
    n = 2*l+2
    u,v=1-n,2
    A,B=2,0
    a,b=u,v
    x,y=1+a,b
    for _ in range(2,(l+1)//2):
        A,B,a,b=a,b,u*a+n*v*b-A,u*b+v*a-B
        x+=a
        y+=b
    return x*x-n*y*y


def twisted(l):
    n = 2*l
    x = 1-n
    u,v = (2,0),(x,2)
    for _ in range(2,l//2+1):
        u,v=v,(x*v[0]+2*n*v[1]-u[0],x*v[1]+2*v[0]-u[1])
    return v[0]**2-n*v[1]**2


def arithmetic():
    table = {5:{13:3,17:2,37:2,77:2,85:3,97:2,113:3,137:2,145:2,157:2},
             7:{29:6,53:5,65:3,73:3,101:3,109:5,121:6,133:6},
             11:{125:2,149:10,161:10},13:{61:7},17:{41:10},19:{25:13,49:14},23:{89:22}}
    assert {l for d in table.values() for l in d}=={l for l in range(9,169,4) if l%3}
    for p,D in table.items():
        for l,b in D.items():
            assert norm(l)%p==b and b not in {i*i%p for i in range(p)}
            stats["modular witnesses"]+=1
    assert [(l,norm(l)) for l in range(3,169,2) if isqrt(norm(l))**2==norm(l)]==[(3,4),(5,3481)]
    assert sum(Q('2.06')**i/factorial(i) for i in range(8))>Q(31,4)
    assert sum(Q('.92')**i/factorial(i) for i in range(5))>Q(5,2)
    assert (Q('.27')-Q(8,31))*169+Q('.15')+2>Q('4.12')
    assert [twisted(i) for i in [2,4]] == [-7,-31]
    for l in range(2,500,2):
        N=twisted(l)
        assert N<0 or isqrt(N)**2!=N
        stats["twisted exclusions"]+=1
    assert (Q('.27')-Q(8,31))*500-Q('1.26')-2>Q('1.4')
    for l in range(7,3000,2):
        r=(l-1)//2
        assert (r-1)*(2*l+1)+3 < l*(l-1) < (r+1)*(2*l-3-Q(3,l))
        assert (3*r+Q(1,2))/(2*l+1) >= Q(r+3,2*l-4)
        stats["scalar samples"]+=1


if __name__=="__main__":
    arithmetic()
    for n in range(1,13):
        for k in range(2**(n*n) if n<=3 else 13):
            V = [rng.sample(range(n),n) for _ in axes]
            mode = k if n<=3 else rng.getrandbits(n*n)
            check({(V[0][i],V[1][j],V[2][(i+j)%n]):(-1)**(mode>>(n*i+j)&1)
                   for i,j in product(range(n),repeat=2)},n)
    for R in ((0,),(1,0),(3,6,5,0),(51,90,15,105,60,102,85,0)):
        check({(i,j,i^j):(-1)**(r>>j&1) for i,r in enumerate(R) for j in range(len(R))},
              len(R),True)
    # Parse the displayed eight-point witness as data.
    raw = (Path(__file__).resolve().parents[1]/"clean-orders.md").read_text()
    F,P = zip(*(r.split() for r in raw.split("~~~text")[1].split("~~~")[0].strip().splitlines()))
    check({(x,int(y),z):1 if F[x][int(y)]=="+" else -1
           for z,p in enumerate(P) for x,y in enumerate(p)},8,True)
    print(dict(stats))
