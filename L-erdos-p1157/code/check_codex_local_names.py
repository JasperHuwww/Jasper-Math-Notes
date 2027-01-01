"""Exact local angle, profile and area checks on partial tables."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng=Random(206581)
out=Counter()


def pos_and_neg(rows,cols,W):
    # Optimize the column side after the row side is fixed.
    hi,lo=0,0
    for mask in range(1<<len(rows)):
        sums=[sum(W[i,j] for l,i in enumerate(rows) if mask>>l & 1) for j in cols]
        hi=max(hi,sum(max(v,0) for v in sums))
        lo=max(lo,sum(max(-v,0) for v in sums))
    assert lo <= 3*hi-sum(W[i,j] for i in rows for j in cols)
    return hi,lo


def angle(C,F):
    labels=defaultdict(list)
    for (x,y),z in C.items():
        labels[z].append((x,y))
    both,area,total,blank=0,0,0,0
    for e in labels.values():
        area+=len(e)**2
        total+=sum((x,v) in F for (x,y),(u,v) in product(e,repeat=2))
        for (x,y),(u,v) in product(e,repeat=2):
            both+=((x,v) in F and (u,y) in F)
            blank+=((x,v) not in F and (u,y) not in F)
    assert 2*total == area+both-blank
    out["angles"]+=area
    return both


for n in range(3,10):
    for _ in range(40):
        T={(x,y):(x+y)%n for x,y in product(range(n),repeat=2) if rng.randrange(3)}
        F=set(T)
        Q=angle(T,F)
        used=set()
        L=0
        for t in range(5):
            I=rng.sample(range(n),rng.randrange(1,n+1))
            J=rng.sample(range(n),rng.randrange(1,n+1))
            K=rng.sample(range(n),rng.randrange(1,n+1))
            C={p:z for p,z in T.items() if p not in used
               and p[0] in I and p[1] in J and z in K}
            L+=angle(C,F)
            used.update(C)
            W={(i,j):int((i,j) in C)+int((i,j) in F)-1 for i,j in product(I,J)}
            hi,lo=pos_and_neg(I,J,W)
            U={(i,j):2*int((i,j) in F)-1 for i,j in product(I,J)}
            h,l=pos_and_neg(I,J,U)
            assert hi<=h<=hi+sum(int(p in F and p not in C) for p in U)
            out["local_tests"]+=1
        assert L<=Q
        out["loads"]+=1

# Small pieces with two actual vertices and two occupied entries per block.
# Separation nine, integer error one. Test all pairs of distinct profiles
# for which a simultaneous active agreement occurs.
for q in range(2,8):
    for _ in range(20):
        maps=[[i for i in range(q) for j in range(2)] for _ in range(2)]
        for p in maps:
            rng.shuffle(p)
        L=range(2*q)
        profiles={}
        tab={}
        for i,j in product(L,repeat=2):
            a,b=maps[0][i],maps[1][j]
            value=(a+b)%q
            flip=rng.randrange(2)
            for x in range(2):
                y=x^flip
                # row perturbation +/-1, column perturbation 0
                assert (a*9+2*x-1+b*9-value*9)%(9*q) in (1,9*q-1)
                tab[i,x,j,y]=value
            profiles[i,j]=value
        for side in [0,1]:
            for i,k in product(L,repeat=2):
                equality=[profiles[(i,j) if side==0 else (j,i)]==
                          profiles[(k,j) if side==0 else (j,k)] for j in L]
                assert any(equality)==all(equality)==(maps[side][i]==maps[side][k])
                out["profile_pairs"]+=1
        for _ in range(8):
            chosen=[[rng.choice([i for i in L if p[i]==k]) for k in range(q)] for p in maps]
            B={(i,j,profiles[chosen[0][i],chosen[1][j]]) for i,j in product(range(q),repeat=2)}
            for s,t in [(0,1),(1,2),(2,0)]:
                assert len({(e[s],e[t]) for e in B})==q*q
            assert all((maps[0][i],maps[1][j],val) in B for (i,x,j,y),val in tab.items())
            out["coarse_tables"]+=1

# Error-equality control. Two physical rows distance four, two columns
# distance two, outputs 0,8 with errors +1,-1. They can coincide elsewhere.
assert abs(0+1-0)==abs(4+3-8)==1
# A common output at another piece of diameter two uses -1,-3.
assert abs(0-1-0)==abs(4-3-0)==1
print(sorted(out.items()))
