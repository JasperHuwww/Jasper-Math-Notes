"""Finite audit of the sparse sampling lemma, detection bound and example."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from math import comb
from random import Random

from check_prism_obstruction import links
from check_prism_slopes import triangles

rng=Random(673208)
stats=Counter()


def trace(s,M,k):
    # q=1/3. Evaluate the trace of the matrix scaled by three.
    # An r-fold use of a variable contributes (2^r+2(-1)^r)/3.
    walks=Counter()
    total=0
    for tup in product(range(s),repeat=2*k):
        C=Counter()
        for h in range(0,2*k,2):
            b=tup[h+1]
            x,y=tup[h],tup[(h+2)%(2*k)]
            if (x,b) not in M or (y,b) not in M:
                break
            C[M[x,b]]+=1
            C[M[y,b]]+=1
        else:
            if min(C.values())==1:
                stats['singletons']+=1
                continue
            r=len(C)
            walks[r]+=1
            a=1
            for v in C.values():
                a*=2**v+2*(-1)**v
            total+=a*3**(k-r)
    bound=0
    for r in range(1,k+1):
        cap=s*comb(2*k,r)*s**r*k**(2*k-r)
        assert walks[r]<=cap
        bound+=cap*3**(3*k-r)
        stats['walk_bounds']+=1
    assert 0<=total<=bound
    stats['surviving_walks']+=sum(walks.values())


def rectangle(m,B,kept,k):
    # Check the averaging identities before the lower bound on D.
    h=len(B)
    v=sum(name in kept for name in B.values())
    nr=valid=sampled=coll=distinct=0
    best=-10**9
    for I,J in product(combinations(range(m),k),repeat=2):
        names=[B[i,j] for i,j in product(I,J) if (i,j) in B]
        nr+=1
        valid+=len(names)
        sub=sum(z in kept for z in names)
        sampled+=sub
        counts=Counter(names)
        coll+=sum(r*(r-1)//2 for r in counts.values())
        distinct+=len(counts)
        best=max(best,len(counts)-6*sub)
    pairs=sum(r*(r-1)//2 for r in Counter(B.values()).values())
    assert valid*m*m==nr*h*k*k
    assert sampled*m*m==nr*v*k*k
    assert coll*m*m*(m-1)**2==nr*pairs*k*k*(k-1)**2
    assert 2*coll*m<=nr*k**4
    assert distinct>=valid-coll
    assert best*nr>=valid-coll-6*sampled
    stats['rectangle_trials']+=1
    stats['subrectangles']+=nr


def example(r,u):
    l=r*u
    def add(i,j):
        return (i//u ^ j//u)*u+(i%u+j%u)%u
    E={(x+i*l,y+j*l,add(x,y)+k*l)
       for i,j,k in ((0,1,1),(1,0,1),(1,1,0))
       for x,y in product(range(l),repeat=2)}
    at=links(E)
    T=defaultdict(list)
    for w,h,A in triangles(E,2*l):
        if max(w)<l and min(h)>=l:
            T[w].append(h)
    assert len(T)*r==l**3 and all(len(A)==r for A in T.values())
    R={e for e in E if rng.randrange(7)==0}
    gone=set()
    pairs=Counter()
    for w,A in T.items():
        for h,g in permutations(A,2):
            cross=[]
            for i,j,k in permutations(range(3)):
                z=at[i,j,h[i],g[j]]
                assert z not in (w[k],h[k],g[k])
                E0={i:h[i],j:g[j],k:z}
                edge=tuple(E0[p] for p in range(3))
                cross.append((k,edge))
            if any(e in R and f in R and i!=j
                   for (i,e),(j,f) in combinations(cross,2)):
                gone.add((w,h))
                pairs[w,h,g]+=1
            stats['example_records']+=1
    assert all((w,h) in gone for w,h,g in pairs)
    W=sum(sum((w,h) not in gone for h in A)**2 for w,A in T.items())
    assert W*len(T)>=(l**3-len(gone))**2
    stats['example_tips']+=len(T)
    stats['removed_occurrences']+=len(gone)
    stats['examples']+=1


if __name__=='__main__':
    for s in range(2,8):
        for trial in range(4):
            M={(i,j):(i+j)%s for i,j in product(range(s),repeat=2)
               if rng.randrange(5)>=trial}
            for k in (1,2,3):
                trace(s,M,k)
            for k in range(1,s):
                rectangle(s,M,{b for b in range(s) if rng.randrange(3)==0},k)
    for r,u in ((2,1),(2,3),(4,1),(4,3),(8,1),(8,3),(16,1)):
        example(r,u)
    print(dict(stats))
