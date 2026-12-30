"""Exact finite reindexings and floating spectral tests for signed-six-spectrum.md."""
from collections import Counter
from itertools import permutations, product
from math import sqrt
from random import Random


def eig(a):
    # Jacobi sweeps. The two grid spectra have both signs.
    n=len(a)
    a=[list(r) for r in a]
    trace=sum(a[i][i] for i in range(n))
    norm=sum(x*x for row in a for x in row)
    for _ in range(120):
        changed=False
        for i in range(n):
            for j in range(i):
                if abs(a[i][j]) < 1e-12:
                    continue
                changed=True
                t=(a[j][j]-a[i][i])/(2*a[i][j])
                t=(1 if t>=0 else -1)/(abs(t)+sqrt(1+t*t))
                c=1/sqrt(1+t*t)
                s=c*t
                a[i][i]-=t*a[i][j]
                a[j][j]+=t*a[i][j]
                a[i][j]=a[j][i]=0.
                for k in range(n):
                    if k==i or k==j:
                        continue
                    u,v=a[i][k],a[j][k]
                    a[k][i]=a[i][k]=c*u-s*v
                    a[k][j]=a[j][k]=c*v+s*u
        if not changed:
            break
    else:
        raise AssertionError("Jacobi iteration limit")
    vals=sorted([a[i][i] for i in range(n)],reverse=True)
    assert abs(sum(vals)-trace)<1e-7 and abs(sum(x*x for x in vals)-norm)<1e-6
    return vals


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def gram(V):
    return [ [dot(u,v) for u in V] for v in V]


def basis(V):
    out=[]
    for col in V:
        v=list(map(float,col))
        for _ in range(2):
            for b in out:
                m=dot(v,b)
                v=[x-m*y for x,y in zip(v,b)]
        l=sqrt(dot(v,v))
        if l>1e-10:
            out.append([x/l for x in v])
    for i,b in enumerate(out):
        for j,c in enumerate(out):
            assert abs(dot(b,c)-(i==j))<1e-9
    return out


def compress(A,X,Y):
    right=[[dot(row,b) for row in A] for b in X]
    return [[dot(y,r) for r in right] for y in Y]


def check(n,tab,rng,stats):
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    P={(b,p):z for p,b,z in tab}
    T={(b,z):p for p,b,z in tab}
    M={(p,z):b for p,b,z in tab}
    assert len(tab)==len(M)==len(T)==len(P)
    def grid(D):
        return [[int(D.get((b,r),-1)==D.get((s,a),-2)) for r,s in pairs]
                for a,b in pairs]
    g1,g2=grid(P),grid(T)
    L=[[sum(P.get((b,r))==t and P.get((b,p))==z for b in ids)
        for t,z in pairs] for r,p in pairs]
    spectra=[[max(0,-v/n) for v in reversed(eig(g))] for g in [g1,g2]]
    spectra.append([sqrt(max(0,v))/n for v in eig(gram(L))])
    assert max(max(d) for d in spectra)<=1+1e-9
    arms=[]
    for p,t,b,s in product(ids,repeat=4):
        r,a,z,w=T.get((b,t)),T.get((s,t)),P.get((b,p)),P.get((s,p))
        if None in [a,r,z,w]:
            continue
        arms.append((r,w,a,z))
        k,l=M.get((r,w)),M.get((a,z))
        if None in (k,l) or b==s or p in (r,a):
            continue
        assert len({p,r,a})==len({w,z,t})==3 and k not in (b,s) and l not in (b,s)
        cells=[(r,k,w),(r,b,t),(a,s,t),(a,l,z),(p,b,z),(p,s,w)]
        tally=Counter()
        for i,e in enumerate(cells):
            for axis,v in enumerate(e):
                tally[axis,v]+=(-1)**i
        assert {k:v for k,v in tally.items() if v}==({(1,k):1,(1,l):-1} if k!=l else {})
        for i,j in product(range(6),repeat=2):
            if i>=j:
                continue
            assert sum(x==y for x,y in zip(cells[i],cells[j]))==int((i-j)%2 and ((i,j)!=(0,3) or k==l))
        stats['integer six' if k!=l else 'grids']+=1
    for it in range(6):
        U=[[int((a,z) in M) if it==0 else rng.randrange(-4,5) for z in ids] for a in ids]
        if it==5 and n==3:
            U=[[0,-1,0],[0,0,1],[0,0,0]]
        K=sum(U[r][w]*U[a][z] for r,w,a,z in arms)
        if K<0:
            stats['negative evaluations']+=1
        families=[
            [[U[a][P[b,p]] if (b,p) in P else 0 for a,b in pairs] for p in ids],
            [[U[T[b,t]][z] if (b,t) in T else 0 for z,b in pairs] for t in ids],
            [[U[T[s,t]][z] if (s,t) in T else 0 for t,z in pairs] for s in ids],
            [[U[r][P[s,p]] if (s,p) in P else 0 for r,p in pairs] for s in ids]]
        sq=eig(gram(U))
        for op,src,dst in [(g1,0,0),(g2,1,1),(L,2,3)]:
            v=sum(dot([dot(row,x) for row in op],y) for x,y in zip(families[src],families[dst]))
            assert v==K
            stats['exact contractions']+=1
            X,Y=basis(families[src]),basis(families[dst])
            A=compress(op,X,Y)
            if src==dst:
                d=[max(0.,-x/n) for x in reversed(eig(A))]
            else:
                d=[sqrt(max(0.,x))/n for x in eig(gram(A))]
            assert (abs(K) if src!=dst else -K)<=dot(d,sq)*n**2+1e-7
            assert all(x<=y+1e-7 for x,y in zip(d,spectra[src]))
            stats['compressed bounds']+=1
        for family in families:
            e=eig(gram(family))
            for j in range(1,n+1):
                assert sum(e[:j])<=n*sum(sq[:j])+1e-7
                stats['Ky Fan']+=1
        for i,d in enumerate(spectra):
            assert (abs(K) if i==2 else -K)<=dot(d,sq)*n**2+1e-7
            stats['spectral bounds']+=1
    stats['tables']+=1


def main():
    stats=Counter()
    rng=Random(385)
    check(3,[(0,1,1),(0,2,2),(1,0,1),(1,1,2)],rng,stats)
    for n in range(2,7):
        cyclic=[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)]
        base=[cyclic]
        if n==6:
            perms=list(permutations(range(3)))
            base.append([(i,j,perms.index(tuple(p[t] for t in q))) for i,p in enumerate(perms)
                         for j,q in enumerate(perms)])
        for cells in base:
            for i in range(12):
                check(n,[e for e in cells if rng.randrange(12)>=i%9],rng,stats)
    assert stats['integer six'] and stats['grids'] and stats['negative evaluations']
    print(dict(stats))


if __name__=="__main__":
    main()
