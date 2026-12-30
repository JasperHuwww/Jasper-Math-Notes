"""Finite accounting checks for the tensor rank descent on nonuniform samples."""
from random import Random
from math import sqrt
from collections import Counter
from check_codex_spectrum import tr, mul, diag, eig, sym, scal


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def mv(a, x):
    return [dot(row,x) for row in a]


def gram(x):
    return mul(x,tr(x))


def sorted_eig(x):
    lam,q=eig(x)
    return sorted(zip(lam,tr(q)), key=lambda t:-t[0])


def sub(x, y):
    return [[a-b for a,b in zip(v,w)] for v,w in zip(x,y)]


def normalize(row):
    return [t/sum(row) for t in row]


def check(n, rng, counts, case):
    ids=range(n)
    # Columns are Euclidean unit vectors, rescaled from the uniform inner product.
    sign=lambda: [rng.choice((-1,1))/sqrt(n) for _ in ids]
    g=[sign() for _ in ids]
    f=[sign() for _ in ids]
    if case%2:
        g[1]=g[0]
    if case%3==0:
        f[-1]=f[1]
    masks=[[rng.randint(0,1) for i in ids] for _ in ids]
    y=[[rng.uniform(-1,1) for _ in range(3)] for i in ids]
    y=[[a/max(sqrt(dot(row,row)),1) for a in row] for row in y]
    if case%5==0:
        y=[[1,0,0] for i in ids]
    if case%7==0:
        y[0]=[0,0,0]
    num=n+3
    roots=range(num)
    nu=normalize([rng.randrange(1,10) for _ in roots])
    atoms=[]
    cond=[]
    for h in roots:
        b=rng.randrange(n)
        event=[]
        cols=[0.]*n
        labels=rng.sample(list(ids),rng.randint(1,n))
        for s in labels:
            c=rng.randrange(n-(case%4==0))
            u=[a*x*z*sqrt(n) for a,x,z in zip(masks[b],f[s],g[c])]
            mass=1/len(labels)
            event.append((c,u,mass))
            cols[c]+=mass
        atoms.append(event)
        cond.append(cols)
    pi=mv(tr(cond),nu)
    yg=gram(y)
    z=[[a*b*d for a in g[i] for b in y[i] for d in y[i]] for i in ids]
    zg=gram(z)
    gg=gram(g)
    assert max(abs(gg[i][j]*yg[i][j]**2-zg[i][j]) for i in ids for j in ids)<1.e-9
    d=sum(pi[i]*pi[j]*yg[i][j]**2 for i in ids for j in ids)
    py=mul(cond,y)
    q=sum(w*dot(x,x) for x,w in zip(py,nu))
    mixed=bad=0.
    threshold=.04
    for h in roots:
        for i,u,a in atoms[h]:
            for j,_,b in atoms[h]:
                w=nu[h]*a*b
                score=dot(u,g[j])
                mixed+=w*score*yg[i][j]**2
                bad+=w*(score<threshold)
    assert mixed >= threshold*q**2-(1+threshold)*bad-1.e-9
    counts['weighted mixed tests']+=1

    # Diagonalize the weighted Gram matrix, including zero stationary atoms.
    w=diag([sqrt(p) for p in pi])
    basis=sorted_eig(mul(mul(w,zg),w))
    spectrum=sorted_eig(scal(gram(tr(f)),1/n))
    for k in sorted({1,n//2,n}):
        phi=[[v[i]/sqrt(p) if p else 0. for i,p in enumerate(pi)]
             for lam,v in basis[:k] if lam>1.e-10]
        if phi:
            ppi=mul(mul(tr(phi),phi),diag(pi))
        else:
            ppi=diag([0.]*n)
        approx=mul(ppi,z)
        resid=sub(z,approx)
        rg=gram(resid)
        assert max(rg[i][i] for i in ids)<=1+1.e-8
        tail=sum(pi[i]*pi[j]*rg[i][j]**2 for i in ids for j in ids)
        assert abs(tail-sum(l*l for l,v in basis[k:]))<1.e-8
        assert tail<=1/k+1.e-8
        al=mul(cond,ppi)
        cost=sum(nu[h]*al[h][j]**2/p for j,p in enumerate(pi) if p for h in roots)
        assert cost<=k+1.e-8
        err=sqrt(sum(nu[h]*dot(x,x) for h,x in enumerate(mul(cond,resid))))
        if k==n:
            assert err<1.e-7
        counts['conditional feature projections']+=1
        for ell in sorted({1,n//2,n}):
            projections=[]
            for i in ids:
                weights=[pi[j]*yg[i][j]**4 for j in ids]
                wc=mul(tr(g),mul(diag(weights),g))
                eigens=sorted_eig(wc)
                proj=mul(tr([v for l,v in eigens[:ell]]),[v for l,v in eigens[:ell]])
                projections.append(proj)
                if ell<n:
                    assert eigens[ell][0]<=sum(weights)/ell+1.e-8
                for a in masks:
                    test=0.
                    for fs in f:
                        x=mv(proj,[t*m*gg0*sqrt(n) for t,m,gg0 in zip(fs,a,g[i])])
                        test+=dot(x,x)/n
                    assert test<=sum(l for l,v in spectrum[:ell])+1.e-8
                    counts['rank bounds on masked columns']+=1
            first=residual=coefficient=cost2=0.
            for h in roots:
                for i,u,p in atoms[h]:
                    v=mv(projections[i],u)
                    r=[x-y0 for x,y0 in zip(u,v)]
                    first+=nu[h]*p*dot(v,v)
                    tt=[dot(r,g[j])*yg[i][j]**2 for j in ids]
                    residual+=nu[h]*p*dot(cond[h],tt)
                    coefficient+=nu[h]*p*dot(al[h],tt)
                    cost2+=nu[h]*p*sum(pi[j]*tt[j]**2 for j in ids)
            assert abs(mixed-residual)<=sqrt(first)+1.e-8
            assert abs(residual-coefficient)<=err+1.e-8
            assert cost2<=d/ell+1.e-8
            assert abs(coefficient)<=sqrt(cost*cost2)+1.e-8
            assert threshold*q*q <= (1+threshold)*bad+sqrt(first)+err+sqrt(k*d/ell)+1.e-8
            counts['two ordered projections']+=1


if __name__=='__main__':
    rng=Random(1157164)
    cnt=Counter()
    for n in (3,4,5,7,9):
        for case in range(14):
            check(n,rng,cnt,case)
    print(dict(cnt))

