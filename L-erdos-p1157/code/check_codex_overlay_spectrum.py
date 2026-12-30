"""Finite masked fourth moment check, with an explicit operator certificate."""
from collections import Counter
from itertools import product
from random import Random
from check_codex_pivots import partial_latin

def check(n, E, rng, stats, seed):
    V=range(n)
    pairs=list(product(V,V))
    P={(x,i):t for x,i,t in E}
    A=[{x for x in V if (x,i) in P} for i in V]
    H={(i,t) for x,i,t in E}
    h={(i,t): 2*int((i,t) in H)-1 for i,t in pairs}
    graph={(i,j) for i in V for j in range(i) if rng.random()<.77}
    graph |= {(j,i) for i,j in graph}
    if n & (n-1)==0 and seed%2:
        R={(i,t):(-1)**bin(i&t).count("1") for i,t in pairs}
        s2=n
    else:
        R={(i,t):rng.choice([-1,1,0]) for i,t in pairs}
        # Maximal absolute row sum of the row Gram matrix bounds its norm.
        s2=max(sum(abs(sum(R[i,t]*R[j,t] for t in V)) for j in V) for i in V)
    rect=Counter()
    direct=square=0
    for i,j in sorted(graph):
        common=A[i]&A[j]
        for x,y in product(common,repeat=2):
            rect[P[x,i],P[x,j],P[y,i],P[y,j]]+=1
        for k in V:
            z=sum(R[k,P[x,i]]*h[k,P[x,j]] for x in common)
            square+=z*z
            if (j,k) in graph and (k,i) in graph:
                direct+=z
    expansion=columns=0
    for (t,u,v,w),r in rect.items():
        z=sum(R[k,t]*R[k,v]*h[k,u]*h[k,w] for k in V)
        expansion+=r*z
        columns+=z*z
    moment=sum(r*r for r in rect.values())
    assert direct**2<=n**3*square and square==expansion
    assert square**2<=moment*columns
    assert columns<=s2*n**4
    assert direct**4<=n**10*moment*s2
    stats["systems"]+=1
    stats["nonzero triangle tests"]+=int(direct!=0)
    stats["masked rectangles"]+=sum(rect.values())

if __name__=="__main__":
    rng=Random(1157213)
    stats=Counter()
    for n in range(1,4):
        for j,E in enumerate(partial_latin(n)):
            check(n,E,rng,stats,j)
    for n in (4,5,7,8,11,16):
        for j in range(20):
            E=[(x,i,x^i if n in (4,8,16) else (x+i)%n)
               for x,i in product(range(n),repeat=2) if j==0 or rng.random()<.8]
            check(n,E,rng,stats,j)
    print(dict(stats))

