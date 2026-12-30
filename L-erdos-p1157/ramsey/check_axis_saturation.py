"""Exact margins and conditional projection checks for axis-saturation.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial
from random import Random

from check_private_probes import TOL, indices, normalized, tree


def scalar(stats):
    t,s=F('.552'),F('.885')
    a=2*s/(1+s)
    b=(1-t)/(1+s)
    assert b*(1+1/s)<1 and 2*b<=t and (2-a)*(1-t)==2*b
    def h(c):
        return t-c+(b*(1+c)*(c-s)/c if c>s else 0)
    def hinge(x,t):
        return (1+x)*max(0,x-t)
    cvals=sorted(set([F(i,100) for i in range(101)]+[t,s]))
    for x,y in zip(cvals,cvals[1:]):
        assert abs(h(x)-h(y))<=y-x
    for c in cvals:
        for v in set(cvals+[-x for x in cvals]+[c/3,-c/2]):
            rhs=t*c+h(c)*v+a*hinge(v,t)+b*hinge(-v,s)+(1+t)*max(abs(v)-c,0)
            assert v*v<=rhs
            stats['hinge comparisons']+=1
            if rhs==v*v:
                stats['equalities']+=1
            if s<=-v<=c:
                y=-v
                assert (h(c)-t+c)*y-b*(1+y)*(y-s)==b*(c-y)*(y+s/c)
    floor=(F(1,3)-a*(1-t)**2/2-b*(1-s)**2)/t
    assert floor==F(4169864,9754875)
    assert 1-2*floor==F(1415147,9754875)<F('.14508')
    assert floor*(4-floor)/(4+floor)>F(1,3)
    assert sum(F('13.2')**k/factorial(k) for k in range(31))>500000
    assert 7*(1+F('13.2'))<100
    for d,ei,gi,groot,Groot,upper,lower in (
            ('.15',9,20,'1e-10','.00006634','.00105','.00136'),
            ('.18',7,17,'3.163e-9','.000526','.0083','.00964')):
        g=F(groot)
        assert g*g>=F(1,10**gi)
        G=2*(F(1,10**ei)+12*g)
        assert G<=F(Groot)**2
        R=G+(1+t)*(F(7,10**6)+10*(F(Groot)+2*g))
        L=t*(floor-(1-F(d))/2)
        assert R<F(upper)<F(lower)<L
        print('d',d,'R at most',float(R),'L at least',float(L))


def conditional(n,rng,stats):
    # Partial masks are deliberately not regular. Test (6) with the
    # actual finite mass correction on both sides, using two initial bins.
    R=range(n)
    P=normalized({i:rng.randrange(1,15) for i in product(R,repeat=3)})
    g=[[rng.choice([-1,1]) for c in R] for a in R]
    T={(b,z):(z-b)%n for b,z in product(R,repeat=2) if rng.random()<.58}
    def private(first):
        out={}
        for d in (0,1):
            if first:
                M={(a,(b,c)):p for (a,b,c),p in P.items() if a%2==d}
                X=g
            else:
                M={(c,(a,b)):p for (a,b,c),p in P.items() if c%2==d}
                X=list(zip(*g))
            law=normalized(M)
            h=tree(law,X,.36,.065,1,stats)
            out.update(indices(h,law))
        return out
    U=private(True)
    V=private(False)
    bins={(d,z):rng.random() for d,z in product(range(2),R)}
    prior=Counter()
    for (a,b,c),prob in P.items():
        prior[a]+=prob
    minority=Counter()
    for a,z in product(R,repeat=2):
        cap=bins[a%2,z]
        for j,(pu,u,_,_) in enumerate(U[a]):
            m,y,avg,rhs=0.,0.,0.,0.
            for b,c in product(R,repeat=2):
                if (b,z) not in T:
                    continue
                i=T[b,z]
                w=2*P[a,b,c]/prior[a]
                m+=w
                y+=w*g[i][c]
                for pv,v,sharp,_ in V[c]:
                    v0=sharp[a,b][i]
                    avg+=w*pv*v0
                    rhs+=w*pv*(v0-u[z])**2
            assert abs(y-avg)<TOL
            assert (y-m*u[z])**2<=m*rhs+TOL
            stats['conditional projections']+=1
            stats['nonunit masses']+=int(abs(m-1)>TOL)
            # Histories with identical means can occur more than once.
            # Group by actual bin and prefix index, preserving the prior.
            w=prior[a]*pu/n
            key=(a%2,z,j)
            excess=max(abs(u[z])-cap,0)**2
            minority[key,'weighted']+=w*(1-abs(u[z]))/2*excess
            minority[key,'direct']+=w*int(g[a][z]*u[z]<0)*excess
            if g[a][z]*u[z]<0:
                err=max(-g[a][z]*y-cap,0)
                assert max(abs(u[z])-cap,0)<=abs(y-u[z])+err+TOL
    for key in set(k[0] for k in minority):
        assert abs(minority[key,'weighted']-minority[key,'direct'])<TOL
        stats['minority identities']+=1
        stats['positive minority costs']+=int(minority[key,'direct']>TOL)


if __name__=='__main__':
    stats=Counter()
    scalar(stats)
    rng=Random(628)
    for n in (3,4,5):
        for trial in range(6):
            conditional(n,rng,stats)
    assert stats['positive minority costs'] and stats['nonunit masses']
    print(dict(stats))

