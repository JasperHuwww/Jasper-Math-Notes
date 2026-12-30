"""Exact probability normalizations in comparison-traces, including odd a."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


rng = Random(1157393)
stats = Counter()


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def trace_test(n,table):
    S = range(n)
    pairs = list(product(S,repeat=2))
    t = [[0]*(n*n) for _ in range(n*n)]
    # Contributions to the (k,u),(l,v) coordinate from
    # (M_z^* M_t)(k,l) (M_z^* M_t)(v,u).
    for z,b in pairs:
        qs = [(table[x,z],table[x,b]) for x in S
              if (x,z) in table and (x,b) in table]
        for (k,l),(v,u) in product(qs,repeat=2):
            t[n*k+u][n*l+v] += 1
    assert t == list(map(list,zip(*t)))
    return Q(sum(dot(a,b)**2 for a,b in product(t,repeat=2)), n**8)


def trial(n):
    S = range(n)
    I = range(rng.randint(1,min(n,3)))
    J = set(rng.sample(S,rng.randint(1,n)))
    q = [[rng.choice([-1,1]) if k in J else 0 for k in S] for _ in I]
    B = {(y,z):(y+z)%n for y,z in product(S,repeat=2)
         if (y+z)%n in J and rng.random()<.83}
    Bt = {(z,y):k for (y,z),k in B.items()}
    T = min(trace_test(n,B),trace_test(n,Bt))
    grams = [sum(prod(q[i][k] for k in kk) for i in I)
             for kk in product(S,repeat=4)]
    lifted = []
    for y,x,z,t in product(S,repeat=4):
        r = [(y,z),(x,z),(y,t),(x,t)]
        if all(c in B for c in r):
            lifted.append(sum(prod(q[i][B[c]] for c in r) for i in I))
    delta = Q(sum(x*x for x in lifted),n**4*len(I)**2)

    def column(ind):
        return tuple(prod(q[i][k] for i in ind) for k in S)

    for h in (1,2):
        def score(v):
            A = [[v[B[y,z]] if (y,z) in B else 0 for y in S] for z in S]
            return sum(dot(x,y)**2 for x,y in product(A,repeat=2))
        words = {ind:score(column(ind)) for ind in product(I,repeat=2*h)}
        exact = Q(sum(words.values()),n**4*len(words))
        assert exact == Q(sum(x**(2*h) for x in lifted),n**4*len(words))
        assert exact >= delta**h
        for a in range(1,2*h+1):
            partial = Counter()
            for word,num in words.items():
                partial[word[a:]] += num
            best = Q(max(partial.values()),n**4*len(I)**a)
            assert best>=exact
            vecs = [column(ind) for ind in product(I,repeat=a)]
            moment = Q(sum(dot(v,w)**4 for v,w in product(vecs,repeat=2)),
                       n**4*len(vecs)**2)
            assert moment==Q(sum(x**(2*a) for x in grams),n**4*len(I)**(2*a))
            assert T*moment>=best**8>=delta**(8*h)
            stats['trace bounds']+=1
            stats['strictly positive scores']+=int(bool(best))
            stats['odd probes']+=a%2
    stats['boards']+=1


for n in range(2,7):
    for _ in range(9):
        trial(n)
print(dict(stats))
