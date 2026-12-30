"""Finite accounting for sublist-centres.md. No asymptotic inference."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import sqrt
from random import Random


def margins():
    assert R(282,100)**2<8
    assert (R(282,100)*3)**2<72
    slack=1-2*(1+R(7,25))*(R(7,80)+R(80,1000))
    assert slack>0
    return slack


def cut(A):
    # Raw cut with real factors in [-1,1], optimizing rows after column signs.
    n=len(A)
    cols=[j for j in range(n) if any(row[j] for row in A)]
    if not cols:
        return 0
    return max(sum(abs(sum(row[j]*v for j,v in zip(cols,(1,)+w))) for row in A)
               for w in product((-1,1), repeat=len(cols)-1))


def split(A,tol):
    # Jacobi diagonalization on the columns. Also verify the reconstructed
    # low covariance directly instead of relying on the stopping rule.
    n=len(A)
    V=[[float(i==j) for i in range(n)] for j in range(n)]
    B=[list(map(float,col)) for col in zip(*A)]
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    for sweep in range(60):
        changed=False
        for i in range(n):
            for j in range(i):
                w=dot(B[i],B[j])
                if abs(w)<1e-12:
                    continue
                z=(dot(B[j],B[j])-dot(B[i],B[i]))/(2*w)
                t=(1 if z>=0 else -1)/(abs(z)+sqrt(1+z*z))
                c=1/sqrt(1+t*t)
                d=t*c
                for M in (B,V):
                    x,y=M[i],M[j]
                    M[i]=[c*a-d*b for a,b in zip(x,y)]
                    M[j]=[d*a+c*b for a,b in zip(x,y)]
                changed=True
        if not changed:
            break
    assert not changed
    for i,j in product(range(n),repeat=2):
        assert abs(dot(V[i],V[j])-int(i==j))<1e-9
        if i!=j:
            assert abs(dot(B[i],B[j]))<1e-9
        assert abs(A[i][j]-sum(B[k][i]*V[k][j] for k in range(n)))<1e-9
    keep=[k for k in range(n) if dot(B[k],B[k])>(tol*n)**2]
    hi=[[sum(B[k][i]*V[k][j] for k in keep) for i in range(n)] for j in range(n)]
    lo=[[A[i][j]-hi[j][i] for i in range(n)] for j in range(n)]
    norms=[sqrt(dot(col,col)/n) for col in hi]
    for j in range(n):
        assert abs(dot(lo[j],hi[j]))<1e-8 and norms[j]<=1+1e-8
        for k in range(n):
            assert abs(dot(lo[j],lo[k])-sum(V[l][j]*V[l][k]*dot(B[l],B[l])
                                              for l in range(n) if l not in keep))<1e-8
    return norms,lo


def audit(n,E,rng,stats):
    N=range(n)
    pairs=list(product(N,repeat=2))
    P={(a,b):z for a,b,z in E}
    T={(b,z):a for a,b,z in E}
    G={(a,z):b for a,b,z in E}
    assert len(E)==len(P)==len(T)==len(G)
    f=[[2*int((p,s) in P)-1 for s in N] for p in N]
    g=[[2*int((p,t) in G)-1 for t in N] for p in N]
    h=[[2*int((b,z) in T)-1 for z in N] for b in N]
    cf,cg,ch=map(cut,(f,g,h))
    ux=[[[f[p][s]*g[p][P[a,s]] if (a,s) in P else 0 for s in N]
         for p in N] for a in N]
    uz=[[[h[b][z]*g[T[b,t]][z] if (b,t) in T else 0 for b in N]
         for z in N] for t in N]
    cx=list(map(cut,ux))
    cz=list(map(cut,uz))
    tol=rng.choice([.12,.21,.35,.49])
    dx=[split(A,tol) for A in ux]
    dz=[split(A,tol) for A in uz]
    stats['SVD']+=2*n
    bad=sum(g[p][t]==g[r][z] for p,b,z in E for r in N
            if (r,b) in P for t in [P[r,b]])
    tri=[]
    for a,s,t in E:
        for b in N:
            if (b,t) not in T or (a,b) in P:
                continue
            r=T[b,t]
            if (r,s) not in P:
                continue
            c=P[r,s]
            if (a,c) not in G and (b,c) not in T:
                tri.append((a,s,t,r,b,c))
    m=Counter((a,b,c) for a,s,t,r,b,c in tri)
    stats['triangles']+=len(tri)
    stats['multiple']+=sum(v for v in m.values() if v>1)
    assert len({(a,b,s) for a,s,t,r,b,c in tri})==len(tri)
    assert len({(t,s,b) for a,s,t,r,b,c in tri})==len(tri)
    def check(test,split0):
        high,low=split0
        y=[sum(a*b for a,b in zip(col,test))/n for col in low]
        assert sum(t*t for t in y)/n<=tol*tol+1e-9
        stats['low tests']+=1
        return y
    for sig in [-1,1]:
        probe=[[rng.choice([-1,1]) for z in N] for a in N]
        first={(a,b):check([probe[a][P[p,b]] if (p,b) in P else 0 for p in N],
                            dx[a]) for a,b in pairs}
        second={(t,s):check([probe[T[s,t]][z]*h[s][z] for z in N],dz[t])
                for s,t in T}
        loads=Counter()
        terms={}
        for q in tri:
            a,s,t,r,b,c=q
            X=A=B=C=D=D0=D1=0
            for z in N:
                if (b,z) not in T:
                    continue
                p=T[b,z]
                x=f[p][s] if g[p][t]==sig else h[s][z]
                dual=h[s][z] if g[r][z]==sig else f[p][s]
                if g[p][t]!=g[r][z]:
                    assert dual==x
                else:
                    loads[p,b,z,r,t]+=1
                    stats['flip errors']+=1
                w=probe[a][z]
                X+=w*x
                A+=w*f[p][s]
                B+=w*h[s][z]
                C+=w*ux[a][p][s]
                D+=w*h[s][z]*g[p][t]
                stats['activated probes']+=1
            for z in N:
                w=probe[a][z]*h[s][z]
                D0+=w*g[r][z]
                D1+=w*uz[t][z][b]
                assert g[r][z]+uz[t][z][b]==2*int((b,z) in T)*g[r][z]
            assert 2*X==A+B+sig*(C-D)
            assert abs(C/n-first[a,b][s])<=dx[a][0][s]+1e-9
            assert abs(D1/n-second[t,s][b])<=dz[t][0][b]+1e-9
            terms[q]=(X,A,B,C,D,D0,D1)
        assert max(loads.values(),default=0)<=n and len(loads)<=bad
        for case in range(5):
            def mark(q):
                a,s,t,r,b,c=q
                if case==0:
                    return 1
                if case==1:
                    return rng.choice([-1,0,1])
                if case==2:
                    return int((a*c+b*r+t+s)%4==0)
                if case==3:
                    return int(m[a,b,c]>1)
                return 1 if terms[q][0]>=0 else -1
            W={q:mark(q) for q in tri}
            def raw(i):
                return sum(W[q]*terms[q][i] for q in tri)
            X,A,B,C,D,D0,D1=map(raw,range(7))
            I={a for a,s,t,r,b,c in tri if W[a,s,t,r,b,c]}
            J={t for a,s,t,r,b,c in tri if W[a,s,t,r,b,c]}
            b1=n*sum(cx[a] for a in I)
            b2=n*sum(cz[t] for t in J)
            assert abs(A)<=cf*n*n and abs(B)<=ch*n*n
            assert abs(C)<=b1 and abs(D1)<=b2 and abs(D0)<=cg*n*n
            assert abs(2*D+D0+D1)<=4*n*bad
            assert 4*abs(X)<=2*((cf+ch)*n*n+b1)+cg*n*n+b2+4*n*bad
            stats['weight tests']+=1
            stats['nonempty']+=any(W.values())
    stats['boards']+=1


if __name__=="__main__":
    rng=Random(1157413)
    print("Gap slack",margins())
    counts=Counter()
    for n in range(4,10):
        for j in range(8):
            E=[(a,b,(a+b)%n if j%2==0 else (a-b)%n)
               for a,b in product(range(n),repeat=2) if rng.random()<(.4+.075*(j%5))]
            audit(n,E,rng,counts)
            audit(n,[(c,b,a) for a,b,c in E],rng,counts)
    for n in (4,8):
        for j in range(10):
            E=[(a,b,a^b) for a,b in product(range(n),repeat=2) if rng.random()<.58]
            audit(n,E,rng,counts)
    for n in range(4,10):
        # A single outer triple with all n-1 competing representations.
        E=[e for i in range(1,n) for e in ((0,i,i),(i,0,i),(i,i,0))]
        audit(n,E,rng,counts)
    assert counts['multiple']>100
    print(counts)

