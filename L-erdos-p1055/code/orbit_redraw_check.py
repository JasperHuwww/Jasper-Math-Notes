"""Exact finite check of the conditional labels in the three-block argument.

The finite rule uses primes 2,3,5. Exponents have the full geometric law,
grouped by the action of the announced multiplier on inactive coordinates.
The first step refreshes every coordinate. Test every surviving history up
to two more past steps and four future steps, including nonuniform priors.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import log, prod

P=(2,3,5)
X=list(product(*(range(1,p) for p in P)))
J=(1,2)   # retain or redraw the coordinates at 3 and 5

@lru_cache(None)
def kernel(x):
    active=tuple(i for i,p in enumerate(P) if x[i]==p-1)
    # The exponent period 4 works at every other prime. The geometric
    # tail in residue class e=1,2,3,4 is summed with ratio 1/p^4.
    rows=defaultdict(Q)
    for es in product(range(1,5),repeat=len(active)):
        a=prod(P[i]**e for i,e in zip(active,es))
        change=tuple(0 if i in active else a%p for i,p in enumerate(P))
        prob=prod(Q(P[i]-1,P[i]**e)/(1-Q(1,P[i]**4)) for i,e in zip(active,es))
        choices=[range(1,p) if not change[i] else
                 [((x[i]+1)*pow(change[i],-1,p))%p] for i,p in enumerate(P)]
        for y in product(*choices):
            rows[change,y]+=prob/prod(map(len,choices))
    assert sum(rows.values())==1
    return rows

def project(dist,indices):
    ans=defaultdict(Q)
    for x,wt in dist.items():
        ans[tuple(x[i] for i in indices)]+=wt
    return ans

def uniform_box(dist):
    s=[sorted(set(x[j] for x in dist)) for j in range(len(next(iter(dist))))]
    assert set(dist)==set(product(*s))
    assert len(set(dist.values()))==1
    return s

def advance(dist):
    choices=defaultdict(lambda:defaultdict(Q))
    for (x,y),wt in dist.items():
        for (f,z),p in kernel(y).items():
            choices[f][x,z]+=wt*p
    assert sum(sum(row.values()) for row in choices.values())==sum(dist.values())
    return choices

def forward(dist):
    return {f:project(row,(1,)) for f,row in advance({(x,x):v for x,v in dist.items()}).items()}

def follow(prior,horizon):
    boxes=uniform_box(prior)
    stack=[({(x,x):v for x,v in prior.items()},J,horizon)]
    kl=0.0
    charge=Q(0)
    leaves=0
    kept=defaultdict(int)
    while stack:
        state,retain,t=stack.pop()
        if t:
            for f,z in advance(state).items():
                new=tuple(i for i in retain if f[i])
                charge+=sum(z.values())*(len(retain)-len(new))
                stack.append((z,new,t-1))
            continue
        leaves+=1
        kept[len(retain)]+=1
        # Exact law after marginalizing the coordinates to be redrawn.
        before=project(state,(0,))
        posterior=project({key[0]:v for key,v in before.items()},retain)
        surviving=uniform_box(posterior)
        assert all(set(s)<=set(boxes[i]) for s,i in zip(surviving,retain))
        prob=sum(state.values())
        kl+=float(prob)*sum(log(len(boxes[i])/len(s)) for i,s in zip(retain,surviving))
        # Perform the redraw and evaluate its density ratio directly.
        fresh=[i for i in J if i not in retain]
        m=prod(len(boxes[i]) for i in fresh)
        size=prod(len(boxes[i]) for i in J)
        ratio=Q(size,len(posterior)*m)
        assert all(v*size==prob*m*ratio for v in posterior.values())
    assert kl<=float(charge)+1e-11
    return leaves,kept,kl,charge

def main():
    level=[{x:Q(1,len(X)) for x in X}]
    for t in range(3):
        leaves=0
        counts=defaultdict(int)
        kl=0.0
        charge=Q(0)
        assert sum(sum(q.values()) for q in level)==1
        for prior in level:
            n,kept,k,c=follow(prior,4)
            leaves+=n
            for i,v in kept.items():counts[i]+=v
            kl+=k
            charge+=c
        print("past",1+t,"histories",len(level),"leaves",leaves,
              "retained 0/1/2",tuple(counts[i] for i in range(3)),
              "KL",round(kl,8),"first hits",round(float(charge),8))
        level=[{key[0]:v for key,v in row.items()} for dist in level for row in forward(dist).values()]

if __name__=="__main__":
    main()
