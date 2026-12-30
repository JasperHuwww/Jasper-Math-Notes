"""Finite inequalities from stationary-reversals and ternary-reversals."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import sqrt
from random import Random

from check_codex_signed_six_spectrum import eig, gram


def run(tab,n,rng,stats):
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    V=range(n*n)
    sym={(a,b):t for a,b,t in tab}
    cols={(a,t):b for a,b,t in tab}
    adj=[[r*n+cols[a,sym[r,b]] for r in ids
          if (r,b) in sym and (a,sym[r,b]) in cols] for a,b in pairs]
    deg=[Q(len(row),n) for row in adj]
    family=[[int(any(w//n==p for w in adj[v])) for v in V] for p in ids]
    assert all(n*deg[v]==sum(f[v] for f in family) for v in V)
    stats['isolates']+=deg.count(0)
    stats['tables']+=1
    m=rng.choice([3,5,7])
    h=rng.choice([1,2,4,8])
    eta=Q(rng.randrange(1,8),64)
    def step(g):
        return [sum((g[w] for w in li),Q(0))/len(li) if li else Q(0) for li in adj]
    def scalar(f,g):
        return sum(d*x*y for d,x,y in zip(deg,f,g))/n**2
    def costs(p,S):
        a=Q(sum(family[p][v] for v in V if S[v]!=1),n*n)
        c=Q(sum(S[v]!=-S[w] for v in V for w in adj[v]),n**3)
        return a,c
    q=Counter()
    jumps=Counter()
    small=mass=anti=Q(0)
    for p,f in enumerate(family):
        kvec=qvec=z=f
        g=[Q(rng.randrange(8),7) for _ in V]
        base=scalar(g,step(g))
        real=geo=g
        rand=[rng.randrange(-1,2) for _ in V]
        err,flip=costs(p,rand)
        for l in range(1,m+1):
            real=step(real)
            geo=[(1-(1-d)**h)*x for d,x in zip(deg,step(geo))]
            assert all(0<=x<=y for x,y in zip(geo,real))
            assert scalar(g,real)-scalar(g,geo)<=Q(l,h+1)
            kvec=[d*y for d,y in zip(deg,step(kvec))]
            qvec=step(qvec)
            z=[(x-y)/2 for x,y in zip(z,step(z))]
            stats['polynomial approximations']+=1
            if l%2:
                k=sum(x*y for x,y in zip(f,kvec))/n**2
                val=scalar(f,qvec)
                assert k<=2*err+l*flip
                assert base**2<=scalar(g,real)
                q[l]+=val/n
                for t in (Q(1,10),Q(1,3),Q(2,3)):
                    assert val<=(l+1)*t+t**(1-l)*k
                    stats['path bounds']+=1
        for v in V:
            if f[v] and z[v]<=2*eta:
                small+=Q(1,n**3)
                mass+=deg[v]/n**3
            for w in adj[v]:
                anti+=(z[v]+z[w])**2/n**4
                stats['anti comparisons']+=1
                # Integrate the jump indicator exactly on [eta,2eta].
                u,targ=z[v],-z[w]
                clamp=lambda x:max(eta,min(2*eta,abs(x)))
                diff=(abs(clamp(u)-clamp(targ)) if u*targ>=0
                      else clamp(u)+clamp(targ)-2*eta)
                assert diff<=abs(u-targ)
                jumps['cost']+=diff/n**4
                stats['positive jumps']+=diff>0
    assert anti<=Q(4,2*m+1) and jumps['cost']**2<=anti
    assert small**2<=mass and mass**2<=4*eta*mass+max(q.values())
    # Numerical covariance comparison for D^(1/2) B. Use signed inputs too.
    norm=[[1/sqrt(len(adj[v])*len(adj[w])) if w in adj[v] else 0
           for w in V] for v in V]
    lam=eig(norm)
    assert min(lam)>=-1-1e-8 and max(lam)<=1+1e-8
    for U in ([[int((a,t) in cols) for t in ids] for a in ids],
              [[rng.randrange(-3,4) for t in ids] for a in ids]):
        lifted=[[sqrt(float(deg[v])/n)*U[a][sym[p,b]] if (p,b) in sym else 0
                 for v,(a,b) in enumerate(pairs)] for p in ids]
        left=eig(gram(lifted))
        right=eig(gram(U))
        for r in list(range(1,n+1))+[sum(x<=-0.8 for x in lam)]:
            assert sum(left[:r])<=sum(right[:r])+1e-6
            stats['Ky Fan sums']+=1


def main():
    stats=Counter()
    rng=Random(387)
    for n in range(2,7):
        bases=[[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)]]
        if n==6:
            perms=list(permutations(range(3)))
            bases.append([(i,j,perms.index(tuple(p[t] for t in q)))
                          for i,p in enumerate(perms) for j,q in enumerate(perms)])
        for base in bases:
            for j in range(15):
                run([cell for cell in base if rng.randrange(14)>=j],n,rng,stats)
    print(dict(stats))


if __name__=="__main__":
    main()
