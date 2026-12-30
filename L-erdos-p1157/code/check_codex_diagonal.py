"""Finite consistency tests of the puncturing identity and diagram bookkeeping."""
from collections import defaultdict
from itertools import permutations, product, combinations
from math import prod
from random import Random

def falling(n, m):
    return prod(range(n-m+1, n+1))

def check_deletion():
    # Evaluate characters in finite fields with primitive n-th roots.
    rng = Random(20261227)
    checks=0
    for n,mod in ((5,11),(7,29),(9,19)):
        g=next(t for t in range(2,mod) if len({pow(t,i,mod) for i in range(n)})==n
               and pow(t,n,mod)==1)
        def char(f,x):
            return pow(g,f*x,mod)
        def coeff(freq,values):
            return sum(char(1,sum(f*x for f,x in zip(freq,z))) for z in permutations(values,len(freq)))%mod
        for r in (1,2,3):
            U=rng.sample(range(n),r)
            for m in range(1,min(5,n-r)+1):
                freq=[rng.randrange(1,n) for _ in range(m)]
                # Inverse of the product in the squarefree polynomial ring.
                b=defaultdict(int,{():1})
                for x in U:
                    nxt={}
                    for j in range(m+1):
                        for J in combinations(range(m),j):
                            nxt[J]=(b[J] - sum(nxt[tuple(t for t in J if t!=i)]*char(freq[i],x) for i in J))%mod
                    b=defaultdict(int,nxt)
                actual=coeff(freq,[x for x in range(n) if x not in U])
                predicted=sum(v*coeff([f for i,f in enumerate(freq) if i not in J],range(n))
                              for J,v in b.items())%mod
                assert actual==predicted
                checks+=1
    print("Punctured coefficient identity:",checks)

def check_diagrams():
    rng=Random(139)
    checked=parallel=0
    for n in (5,7,9,11,13):
        for run in range(1600):
            if run%80==0:
                # A non-affine orthomorphism when available.
                def extend(p,used,dif):
                    if len(p)==n:
                        return p
                    for y in rng.sample(range(n),n):
                        d=(y-len(p))%n
                        if y in used or d in dif:
                            continue
                        sol=extend(p+[y],used|{y},dif|{d})
                        if sol is not None:
                            return sol
                pi=extend([],set(),set())
                inv=[pi.index(x) for x in range(n)]
            word=[rng.randrange(n) for _ in range(10)]
            if any(word[t]==word[(t+1)%10] for t in range(10)):
                continue
            def walk(x,rot):
                z=x
                keys=[]
                for t,s in enumerate(word):
                    u=(z-s)%n if (t+rot)%2==0 else inv[(z-s)%n]
                    z=(s+(pi[u] if (t+rot)%2==0 else u))%n
                    keys.append(u)
                return keys if z==x else None
            rays=[[a for x in range(n) if (a:=walk(x,rot)) is not None] for rot in range(2)]
            if min(map(len,rays))<2:
                continue
            edges=defaultdict(list)
            for rot in range(2):
                for ray in rays[rot][:2]:
                    for t,u in enumerate(ray):
                        v=ray[(t+1)%10]
                        assert u!=v
                        ty=(t+rot+1)%2
                        value=pi if ty else range(n)
                        assert (value[u]-value[v]-word[(t+1)%10]+word[t])%n==0
                        edges[(ty,min(u,v),max(u,v))].append(t)
            assert all(len(times)==len(set(times)) for times in edges.values())
            parallel+=int(any(len(times)>1 for times in edges.values()))
            checked+=1
    assert parallel>0
    print("Nonbacktracking closed diagrams:",checked,"with parallel edges:",parallel)

if __name__=='__main__':
    check_deletion()
    check_diagrams()
