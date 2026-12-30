"""Exact distances and incidence checks for the two faces of metric-switches."""
from itertools import product, permutations
from collections import Counter
from random import Random

# Metric group S3 x C3 x R. Use units of 10^(-17).
G = list(permutations(range(3)))
v = range(6)
mul = [[G.index(tuple(g[j] for j in h)) for h in G] for g in G]
rev = [row.index(0) for row in mul]
rho = 10**10
eps = 100
one = (0,0,0)


def f(*args):
    i,j,k = one
    for a,b,c in args:
        i,j,k = mul[i][a], (j+b)%3, k+c
    return (i,j,k)


def inv(g):
    i,j,k=g
    return rev[i], -j%3, -k


def d(g,h):
    return int(g[0]!=h[0])*10**17 + int(g[1]!=h[1])*2*rho + abs(g[2]-h[2])


def audit(seed):
    rng = Random(seed)
    def coords(tag):
        return [(i,tag[i],rng.randint(-15,15)) for i in v]
    X=coords([0,0,0,0,0,1])
    Z=coords([0,0,0,0,0,0])
    Y=coords([0,0,0,0,0,0])
    E={(x,j):mul[x][rev[j]] for x,j in product(v,v)
       if d(f(X[x],inv(Z[j])), Y[mul[x][rev[j]]])<=eps
       and rng.random() < .96}
    assert E and any(d(f(X[x],inv(Z[j])), Y[s])>0 for (x,j),s in E.items())
    col={(x,s):j for (x,j),s in E.items()}
    row={(j,s):x for (x,j),s in E.items()}
    B = X+[inv(x) for x in X]+[one]
    Bj={one}
    nets={}
    for i in range(1,10):
        Bj={f(a,b) for a,b in product(Bj,B)}
        if i==2:
            assert all(min(d(z,g) for g in Bj)<=2*eps for z in Z)
        if i==3:
            assert all(min(d(y,g) for g in Bj)<=3*eps for y in Y)
        if i in (4,8):
            net=[]
            for g in sorted(Bj):
                if all(d(g,h)>rho for h in net):
                    net.append(g)
            assert all(min(d(g,h) for h in net)<=rho for g in Bj)
            nets[i]=net
    max_deg=max(sum(d(g,h)<=10**17//4 for g in nets[i]) for i in nets for h in nets[i])
    assert max_deg>=2

    def read(g):
        allowed = [i for i in v if d(g,Y[i])<=10*rho]
        assert len(allowed)<=1
        return allowed[0] if allowed else None

    def faces(p,r,u,j,h):
        t,s=read(f(p,r)),read(f(p,h,r))
        if (u,t) not in col or (j,s) not in row:
            return None
        c,b=col[u,t],row[j,s]
        if (c,s) not in row or (b,t) not in col:
            return None
        a,w=row[c,s],col[b,t]
        assert d(Z[c], f(inv(r),inv(p),X[u]))<=11*rho
        assert d(X[a], f(p,h,inv(p),X[u]))<=22*rho
        assert d(X[b], f(p,h,r,Z[j]))<=11*rho
        assert d(Z[w], f(inv(r),h,r,Z[j]))<=22*rho
        return a,b,c,w,t,s

    roots=set()
    for (u,j),t in E.items():
        for x in v:
            if (x,j) not in E or (x,t) not in col:
                continue
            s,w=E[x,j],col[x,t]
            for p in X:
                raw_r=f(inv(p),Y[t])
                raw_h=f(inv(p),Y[s],inv(Y[t]),p)
                r=min(nets[4], key=lambda g:d(g,raw_r))
                h=min(nets[8], key=lambda g:d(g,raw_h))
                assert d(r,raw_r)<=rho+3*eps and d(h,raw_h)<=rho+6*eps
                assert d(X[u],f(p,r,Z[j]))<=11*rho
                assert faces(p,r,u,j,h)==(x,x,j,w,t,s)
                roots.add((h,p,r,u,j))
    mult = [Counter() for _ in v][:4]
    for h,p,r,u,j in roots:
        key=(p,r,u,j)
        for i in range(4):
            mult[i][h,key[:i]+key[i+1:]]+=1
    assert all(max(c.values())<=max_deg for c in mult)
    distinct=passed=large=0
    for h,p,r,u,j in roots:
        A=faces(p,r,u,j,h)
        for pp,rr in product(X,nets[4]):
            C=faces(pp,r,u,j,h)
            D=faces(pp,rr,u,j,h)
            F=faces(p,rr,u,j,h)
            if None in (C,D,F):
                continue
            assert A[0]==F[0] and C[0]==D[0] and A[3]==C[3] and D[3]==F[3]
            passed+=1
            prev=(A[0],j)
            diff=True
            for ids,P,R,t_step in ((A,p,r,True),(C,pp,r,True),(C,pp,r,False),
                    (D,pp,rr,False),(D,pp,rr,True),(F,p,rr,True),(F,p,rr,False)):
                a,b,c,w,t,s=ids
                second=w if t_step else j
                label=t if t_step else s
                left=row[c,label]
                right=row[second,label]
                pair1,pair2=(left,second),(right,c)
                assert prev in (pair1,pair2)
                prev=pair2 if prev==pair1 else pair1
                diff &= (c!=second)
                relative=f(inv(r),inv(p),P,R)
                if t_step:
                    relative=f(inv(R),h,R,relative)
                err=d(f(Z[second],inv(Z[c])),relative)
                assert err<=44*rho
                large+=int(err>rho)
            assert prev==(A[0],j)
            distinct+=diff
    return Counter(roots=len(roots),passed=passed,distinct=distinct,large=large)


if __name__=="__main__":
    total=audit(738)
    print(total)
    assert total["large"] and total["distinct"]
