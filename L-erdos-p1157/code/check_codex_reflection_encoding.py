"""Integer tests for the reflection and receiver estimates."""
from itertools import product, combinations
from random import Random

rng=Random(1157682)


def family(orders):
    A=list(product(*[range(q) for q in orders]))
    ix={a:i for i,a in enumerate(A)}
    n=len(A)
    add=[[ix[tuple((x+y)%q for x,y,q in zip(a,b,orders))] for b in A] for a in A]
    neg=[ix[tuple((-x)%q for x,q in zip(a,orders))] for a in A]
    sub=[[add[i][neg[j]] for j in range(n)] for i in range(n)]
    tests=0
    for mask in range(1,1<<n):
        I=[i for i in range(n) if (mask>>i)&1]
        m=len(I)
        D=[sum(((mask>>x)^(mask>>sub[a][x]))%2==0 for x in range(n)) for a in range(n)]
        L=[sum(sub[a][x] in I for x in I) for a in range(n)]
        assert all(D[a]==n-2*m+2*L[a] for a in range(n))
        assert 2*sum(D[add[t][u]] for t,u in product(I,repeat=2))>=m*m*n
        for a,b,c in product(range(n),repeat=3):
            assert D[add[sub[a][b]][c]]<=D[a]+D[b]+D[c]
        # An arbitrary lift on M coordinates. All test words and dual
        # evaluations are represented directly in A^M.
        M=3
        R=[[[rng.randrange(n) if k!=i else t for k in range(M)] for t in range(n)] for i in range(M)]
        den=M*M*n**3
        hits=sum(L[add[R[i][t][k]][R[k][u][i]]] for i,k in product(range(M),repeat=2)
                 for t,u in product(I,repeat=2))
        s=(n**(2*M)-1).bit_length()
        assert 32*(2*s+1)*(2*n**3*hits-den*m*m*(2*m-n))>=2*n*den*m*m
        for l in (2,4,10):
            # Repeated samples and arbitrary receiver readings.
            rows=[(rng.randrange(M),rng.choice(I),rng.choice(I)) for _ in range(l)]
            encoded=[R[i][t]+[int(k==i) for k in range(M)] for i,t,_ in rows]
            good=[]
            for h,(i,t,u) in enumerate(rows):
                vals=[D[add[R[j][a][i]][R[i][u][j]]] for j,a,_ in rows]
                if 2*vals[h]>sum(vals):
                    good.append(h)
            sums=set()
            for h in range(len(good)+1):
                for C in combinations(good,h):
                    x=[0]*(2*M)
                    for i in C:
                        x=[add[a][b] for a,b in zip(x,encoded[i])]
                    assert (h,tuple(x)) not in sums
                    sums.add((h,tuple(x)))
        tests+=1
    return tests


def boundary():
    # Use exact histograms of the directed transitions inside cyclic groups.
    count=0
    for n in range(2,12):
        for mask in range(1,1<<n):
            f=lambda x: (mask>>(x%n))&1
            L=[sum(f(x)*f(a-x) for x in range(n)) for a in range(n)]
            size=sum(f(x) for x in range(n))
            for _ in range(3):
                steps=[rng.randrange(n) for _ in range(rng.randrange(2,12))]
                a0=steps[0]
                G=[(a-a0)%n for a in steps]
                # All cosets have the same order, computed from the gcd.
                from math import gcd
                u=gcd(n,*G)
                H=n//u
                loss=[sum(f(x+g) for g in G) if not f(x) else 0 for x in range(n)]
                outside=[x for x in range(n) if f(x) or f(a0-x)]
                assert sum(loss[x] for x in outside)<=sum(L[b] for b in steps)
                assert n-len(outside)==n-2*size+L[a0]
                sizes=[sum(f(x) for x in range(r,n,u)) for r in range(u)]
                var=sum(a*(H-a) for a in sizes)
                for a in range(a0%u,n,u):
                    assert 2*(L[a]-L[a0])*H<=4*var
                # A stricter indicator-only bound (enough on these small cycles).
                assert var*var <= H**2*n**2*sum(bool(c) for c in loss)**2
                count+=1
    return count


if __name__=="__main__":
    print("boundary instances",boundary())
    print("total nonempty marks",sum(family(O) for O in
          [(2,),(3,),(4,),(5,),(6,),(7,),(8,),(9,),(2,2),(2,3),(2,2,2),(3,3)]))
