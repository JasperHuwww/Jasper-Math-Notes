"""Independent incidence accounting on exact-span components, including r > 3."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations as choose
from fractions import Fraction
from math import comb
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_components import components, span

stats = Counter()
best = {}


def audit(H, r):
    # Groups are identified by their angle sets, not their overlapping block sets.
    flags = set()
    for B, K, L in components(H):
        m, A = len(B), len(K)
        blocks = sorted(B)
        localflags = set()
        C, F = 0, 0
        for e in B:
            others = [j for j in B if tuple(sorted((e,j))) in K]
            d = Counter()
            sets = []
            for j in others:
                p = H[j]-H[e]
                d.update(p)
                pairs = [s for s in sets if s & p]
                sets = [s for s in sets if not (s & p)]
                sets.append(set(p).union(*pairs))
            C += len(sets)
            F += sum(comb(t-1,2) for t in d.values())
            localflags.update((e,x) for x in d)
        assert not flags & localflags
        flags.update(localflags)
        if span(H,B) != (r-2)*m+3: continue
        assert C>=m and (r-2)*2*A+C==len(localflags)
        assert 3*L-2*A==F-C
        Zs=set()
        for start in sorted(K)[:4]:
            order = list(start)
            old = H[start[0]] | H[start[1]]
            while len(order)<m:
                i=next(i for i in blocks if i not in order and len(H[i]&old)>=2)
                assert len(H[i]&old)==2
                order.append(i)
                old=old|H[i]
            index = {x:i for i,x in enumerate(order)}
            born=Counter()
            for e,f in K:
                e,f=sorted((e,f),key=index.get)
                t=sum(bool(H[g] & (H[e]-H[f]) and H[g] & (H[f]-H[e]))
                      for g in order[:index[f]])
                born[t]+=1
            assert sum(t*j for t,j in born.items())==2*L
            assert sum(max(0,t-1)*j for t,j in born.items())==F
            Zs.add(born[0])
            stats["orders"]+=1
        assert len(Zs)==1
        Z=Zs.pop()
        assert Z>=1 and A==F+2*C-3*Z and A-L==C-Z
        assert m==2 or A<=(r+1)*C-3*r
        if r==3 and m==5:stats["m5_A"+str(A)] +=1
        if r==3 and m<=9 and (m not in best or Fraction(A,C)>best[m][0]):
            best[m]=(Fraction(A,C),(A,C,F,L,Z),[sorted(H[i]) for i in B])
        stats["tight"]+=1
    assert len(flags)==sum(len(set.union(set(),*(set(f-e) for f in H if len(e&f)==1)))
                           for e in H)
    stats["hosts"]+=1


def extend(H, n, u):
    audit(H,3)
    if n==u:return
    # Generators from the first angle in the chosen order.
    possible=set()
    for e,f in choose(H,2):
        if e&f:
            for a in e-f:
                for b in f-e:
                    if not any(a in g and b in g for g in H):
                        possible.add(tuple(sorted((a,b))))
    for a,b in sorted(possible):
        extend(H+[frozenset((a,b,n))],n+1,u)


def run():
    extend([frozenset((0,1,2)),frozenset((0,3,4))],5,9)
    rng=Random(11572026)
    for r in range(3,10):
        for t in range(2,r+1):
            H=[frozenset(range(r))]
            for i in range(t):
                H.append(frozenset([i,r]+list(range(r+1+i*r,2*r-1+i*r))))
            audit(H,r)
        for it in range(75):
            H=[frozenset(range(r)),frozenset(range(r-1,2*r-1))]
            n=2*r-1
            for _ in range(13):
                i,j=rng.choice([(i,j) for i,j in choose(range(len(H)),2) if H[i]&H[j]])
                a=rng.choice(sorted(H[i]-H[j]))
                b=rng.choice(sorted(H[j]-H[i]))
                if any(a in e and b in e for e in H):continue
                H.append(frozenset([a,b]+list(range(n,n+r-2))))
                n+=r-2
            audit(H,r)
    for m in (5,8,17,28,40):
        audit([frozenset((i,i+2,i+3)) for i in range(m)],3)
    for m in sorted(best):print(m,*best[m])
    print(dict(stats))


if __name__=="__main__":
    run()
