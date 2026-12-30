"""Integer weighted tournaments and finite error accounting in axis-boundary.md."""
from collections import Counter
from itertools import combinations, product
from random import Random

from check_isolated_arcs import systems


def tournament(weights,mask,stats):
    # Doubled scores include the half diagonal.
    n=len(weights)
    r=weights[:]
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if mask>>k & 1:
            r[i]+=2*weights[j]
        else:
            r[j]+=2*weights[i]
    p=sum(weights)
    assert sum(x*y for x,y in zip(weights,r))==p*p
    for b in range(1<<n):
        mass=sum(weights[i] for i in range(n) if b>>i&1)
        assert sum(weights[i]*r[i] for i in range(n) if b>>i&1)>=mass*mass
        stats['internal subsets']+=1
    for h in range(2*p+1):
        assert 4*sum(w*max(h-u,0) for w,u in zip(weights,r))<=h*h
        stats['weighted hinges']+=1
    stats['tournaments']+=1


def board(n,E,rng,stats):
    R=range(n)
    M=[{} for _ in R]
    for i,b,z in E:
        M[b][i]=z
    dom=[set() for _ in R]
    for i,b,z in E:
        dom[i].add(z)
    w=[rng.randrange(6) for i in R]
    W=sum(w)
    p=[sum(w[i] for i in m) for m in M]
    q=[sum(w[i] for i in R if z in dom[i]) for z in R]
    P=Q=D=A=X=Y=excess=0
    for i,b,z in E:
        P+=w[i]*p[b]
        Q+=w[i]*q[z]
        out=zero=both=none=0
        for j in R:
            f=j in M[b]
            g=z in dom[j]
            A+=w[i]*w[j]*int(not f and not g)
            D+=w[i]*w[j]*int(f and g)
            if not f:
                zero+=w[j]*int(not g)
                continue
            h=M[b][j] in dom[i]
            both+=w[j]*int(g and h)
            none+=w[j]*int(not g and not h)
            if i!=j and (not g if g!=h else j<i):
                out+=w[j]
        X+=w[i]*both
        Y+=w[i]*none
        excess+=w[i]*abs(W-q[z]-out)
        assert abs(W-q[z]-out)<=zero+both+none
        stats['cell costs']+=1
    assert P==sum(t*t for t in p)
    assert Q==sum(t*t for t in q)
    assert D==A+P+Q-sum(p)*W
    assert 2*D==P+X-Y
    assert excess<=A+X+Y
    stats['nonzero corrections']+=int(excess>0)
    stats['boards']+=1


if __name__=='__main__':
    stats=Counter()
    rng=Random(630)
    for n in range(1,6):
        for mask in range(1<<(n*(n-1)//2)):
            for w in ([1]*n, [rng.randrange(0,7) for _ in range(n)]):
                tournament(w,mask,stats)
    for n,E in systems():
        board(n,E,rng,stats)
    for d in product(range(0,11),repeat=3):
        mass=sum((10-x) for x in d if x>0)
        for t in range(1,11):
            assert mass<=30-t*sum(x>=t for x in d)
            stats['negative tilt checks']+=1
    print(dict(stats))

