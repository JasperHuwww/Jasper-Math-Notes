"""Finite accounting checks for ordered-descent.md, with weighted roots and ties."""
from collections import Counter
from math import ceil, sqrt, log2
from random import Random
from check_codex_spectrum import tr, mul, diag, eig
from check_codex_descent import sorted_eig, gram, mv, dot, normalize


def weighted_spectrum(g, pi):
    scale=diag([sqrt(t) for t in pi])
    ev=sorted_eig(mul(mul(scale,g),scale))
    return [(v,[q[i]/sqrt(p) if p else 0. for i,p in enumerate(pi)])
            for v,q in ev if v>1.e-10]


def test(n,rng,counts):
    rows=range(n)
    holes=range(n+1)
    nu=normalize([rng.randint(1,10) for _ in holes])
    # Each internal label supplies a single occurrence.
    by_hole=[]
    occ=[]
    buckets=set()
    sigma=lambda: [rng.choice((-1,1))/sqrt(n) for _ in rows]
    g=[sigma() for _ in rows]
    y=[sigma() for _ in rows]
    if rng.random()<.5:
        g[1]=g[0]
    for h in holes:
        labels=[rng.choices(list(rows),weights=[1/(i+1) for i in rows])[0]
                for _ in range(rng.randint(1,n))]
        rng.shuffle(labels)
        cnt=Counter(labels)
        p=[cnt[i]/len(labels) for i in rows]
        j=[2**ceil(log2(cnt[i])) if cnt[i] else 0 for i in rows]
        buckets.update(x for x in j if x)
        by_hole.append((p,j))
        occ.append([(c,sigma(),1/len(labels)) for c in labels])
    pi=[sum(nu[h]*by_hole[h][0][i] for h in holes) for i in rows]
    ygram=gram(y)
    zgram=[[dot(g[i],g[j])*ygram[i][j]**2 for j in rows] for i in rows]
    zv=weighted_spectrum(zgram,pi)
    yv=weighted_spectrum(ygram,pi)
    ds=sorted(buckets)
    for r in (2,4):
        delta=1/r
        for num in range(1,r+1):
            beta=num*delta
            gamma=beta-delta
            # At the first step use the exact coefficients, with no truncation.
            e0=cost0=mix=active=bad=target=diff=cost1=cost2=0.
            th=.1
            baseC=max(p[c]*n/j[c] for p,j in by_hole for c in rows if j[c])
            for h in holes:
                p,j=by_hole[h]
                prefix={}
                largest_error=largest_cost=0.
                for d in ds:
                    t=[p[i]*(j[i]<=d) for i in rows]
                    k=ceil(d**beta)
                    if num==r:
                        coef=t
                    else:
                        coef=[pi[i]*sum(dot(phi,t)*phi[i] for val,phi in zv[:k])
                              for i in rows]
                    err=[x-z for x,z in zip(t,coef)]
                    eps2=dot(err,mv(zgram,err))
                    budget=sum(coef[i]**2/pi[i] for i in rows if pi[i])
                    largest_error=max(largest_error,eps2)
                    largest_cost=max(largest_cost,budget/d**(beta+delta))
                    prefix[d]=(coef,t,budget)
                    counts['prefix projections']+=1
                e0+=nu[h]*largest_error
                cost0+=nu[h]*largest_cost
                best=-1.
                for d in ds:
                    k=ceil(d**gamma) if gamma else 0
                    a=[[sum(val*phi[i]*phi[t] for val,phi in yv[k:]) for t in rows]
                       for i in rows]
                    t=prefix[d][1]
                    value=dot(t,mv(a,t))
                    if value>best:
                        best=value
                        cutoff=d
                        residual=a
                target+=nu[h]*best
                for c,u,w in occ[h]:
                    mass=nu[h]*w
                    for d,v,w2 in occ[h]:
                        sc=dot(u,g[d])
                        bad+=mass*w2*(sc<th)
                        if j[d]<=j[c]<=cutoff:
                            wt=mass*w2*residual[c][d]**2
                            mix+=wt*sc
                            active+=wt
                            if j[c]==j[d]:
                                counts['retained ties']+=1
                    if j[c]>cutoff:
                        continue
                    wmat=mul(tr(g),mul(diag([pi[d]*residual[c][d]**4 for d in rows]),g))
                    values=sorted_eig(wmat)
                    bound=cutoff**(-gamma)
                    assert sum(val for val,vec in values)<=bound+1.e-8
                    ell=ceil(j[c]**(3*delta))
                    if gamma and cutoff**gamma>=j[c]**(beta+2*delta):
                        ell=0
                    projected=[sum(dot(vec,u)*vec[i] for val,vec in values[:ell]) for i in rows]
                    a=[x-y0 for x,y0 in zip(u,projected)]
                    q=[dot(a,g[d])*residual[c][d]**2 for d in rows]
                    assert sum(pi[d]*q[d]**2 for d in rows)<=j[c]**(-beta-2*delta)+1.e-8
                    co,t,budget=prefix[j[c]]
                    diff+=mass*abs(dot(t,q)-dot(co,q))
                    cost1+=mass*budget/j[c]**(beta+delta)
                    cost2+=mass*j[c]**(beta+delta)*sum(pi[d]*q[d]**2 for d in rows)
                    counts['adaptive residuals']+=1
            assert active>=target**2/2-1.e-8
            assert mix>=th*active-(1+th)*bad-1.e-8
            assert diff<=sqrt(e0)+1.e-7
            assert cost1<=cost0+1.e-8
            assert cost2<=min(ds)**(-delta)+1.e-8
            if num==r:
                assert cost0<=baseC+1.e-8
            else:
                assert cost0<=sum(2*d**(-delta) for d in ds)+1.e-8
            counts['weighted maximum bounds']+=1


if __name__=="__main__":
    rng=Random(1157165)
    counts=Counter()
    for n in (3,5,7):
        for _ in range(6):
            test(n,rng,counts)
    print(dict(counts))

