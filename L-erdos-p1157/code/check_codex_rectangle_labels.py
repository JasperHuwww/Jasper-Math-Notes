"""Finite accounting for the glued rectangles and the two signed comparisons."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(12230)
cnt = Counter()


def proof(n, mask, L):
    r = range(n)
    E = {(x,s):(x+s)%n for x,s in mask}
    D = {x for x in r if rng.randrange(4)}
    T = {(z,s):x for (x,s),z in E.items()}
    f = lambda x,s: 2*((x,s) in E)-1
    sign = lambda: rng.choice((-1,1))
    u = {(p,x):sign() for p in r for x in D}
    v = {(t,x):sign() for t in r for x in D}
    sigma = {pos:sign() for pos in L}
    if rng.randrange(2):
        u = {(p,x):1 for p in r for x in D}
        sigma = {pos:1 for pos in L}
        v = {(t,x):f(x,L.get((0,t),0)) for t in r for x in D}
    err = {(p,t,x) for (p,t),s in L.items() for x in D if
           f(x,s) != sigma[p,t]*u[p,x]*v[t,x]}
    bad = set()
    loads = Counter()
    hits = total = 0
    for z in r:
        A = {s for s in r if T.get((z,s)) in D}
        bad.update((z,s,t) for s,t in product(A,repeat=2)
                   if f(T[z,s],t)==f(T[z,t],s))
        hits += sum(s in A for s in L.values())
        rects = defaultdict(list)
        for p,q,t,w in product(r, repeat=4):
            R = ((p,t),(p,w),(q,t),(q,w))
            if all(L.get(key) in A for key in R):
                rects[L[p,t]].append(R)
        for group in rects.values():
            total += len(group)**2
            for R,S in product(group,repeat=2):
                flip = 0
                for i,key in enumerate(R):
                    for j,other in enumerate(S):
                        if not (i or j):
                            continue
                        test = (z,L[key],L[other])
                        if test in bad:
                            loads[0,i,j,test] += 1
                            flip += 1
                failures = 0
                for order,(U,V) in enumerate(((R,S),(S,R)),1):
                    for i,key in enumerate(U):
                        for j,other in enumerate(V):
                            test = (*key,T[z,L[other]])
                            if test in err:
                                failures += 1
                                loads[order,i,j,test] += 1
                assert (flip+failures)%2==1
    assert max(loads.values(),default=0)<=n**5
    assert hits**8 <= total*n**16
    assert total <= (15*len(bad)+32*len(err))*n**5
    cnt['glued pairs']+=total
    cnt['instances']+=1


def comparison():
    for a,b,c,L,R in product((-1,1), repeat=5):
        if a==-b and L==-a*c and R==-b*c:
            assert L==-R
            cnt['exact comparison patterns'] += 1


if __name__=="__main__":
    for n in range(1,5):
        cells = list(product(range(n),repeat=2))
        for j in range(18):
            pi = rng.sample(range(n),n)
            L = {(p,t):pi[(p+t)%n] for p,t in cells if j<2 or rng.randrange(4)}
            mask = {key for key in cells if j<2 or rng.randrange(3)}
            proof(n,mask,L)
    comparison()
    print(dict(cnt))
