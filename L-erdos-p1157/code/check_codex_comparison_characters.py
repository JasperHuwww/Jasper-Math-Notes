"""Finite accounting for the oriented comparison and moving positive set."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


rng = Random(1157391)
stats = Counter()


def majority_costs():
    for n in range(1,33):
        for size in range(n+1):
            for l in range(size//2+1):
                if 4*size >= n:
                    assert 4*2*l*(size-l) >= n*l
                    stats['minority estimates'] += 1
        for ri,ro,rh,si,so,sh in product((-1,1), repeat=6):
            qi,qo,qh = ri*si,ro*so,rh*sh
            assert (qi*qo)*(qi*qh)*(qo*qh)==1


def model(d):
    n = 2**d
    S = range(n)
    sign = {(y,k):(-1)**bin(y & k).count('1') for y,k in product(S,repeat=2)}
    for _ in range(6):
        # The labels are edge sums. Independent signs per comparison give
        # both orientations, including the case of no common positive seed.
        factors = [rng.choice((-1,1)) for _ in range(3)]
        i,o,h = rng.sample(S,3)
        rows = [tuple(f*sign[y,b^c] for y in S)
                for f,(b,c) in zip(factors,[(i,o),(i,h),(o,h)])]
        triple = [a*b*c for a,b,c in zip(*rows)]
        assert len(set(triple))==1
        if any(min(a,b,c)>0 for a,b,c in zip(*rows)):
            assert all(x>0 for x in triple)
            stats['oriented comparisons'] += 1
        for r,(b,c) in zip(rows,[(i,o),(i,h),(o,h)]):
            assert sum(r)==0
            assert all(r[y]*r[z]==sign[y^z,b^c] for y,z in product(S,repeat=2))
        stats['orientation tests'] += 1


def moving_sets(n):
    S = range(n)
    # P_b maps row to symbol. All its images are genuine G entries.
    occ = {(y,b): (b+y)%n for y,b in product(S,repeat=2) if rng.random()<.54}
    T = {(b,w):y for (y,b),w in occ.items()}
    G = {(y,w) for (y,b),w in occ.items()}
    E = {(w,u):sum((b,w) in T and (b,u) in T and (T[b,w],u) in G
                   and (T[b,u],w) in G for b in S)
         for w,u in product(S,repeat=2)}
    C = {(v,i):w for i in S for v,w in enumerate(rng.sample(S,n))
         if rng.random()<.85}
    laws = {v:Counter(C[v,i] for i in S if (v,i) in C) for v in S}
    laws = {v:c for v,c in laws.items() if c}
    full = len(laws)
    if not full:
        return
    marginal, joint = Counter(), Counter()
    size = common = costs = errors = Fraction(0)
    for v,row in laws.items():
        Y = {y for y in S if rng.randrange(2)}
        pos = sum(row.values())
        L = {w:{b for b in S if T.get((b,w)) in Y} for w in row}
        miss = {w:sum((y,w) not in G for y in Y) for w in row}
        for w in row:
            assert len(L[w])==len(Y)-miss[w]
            weight = Fraction(row[w],pos*full)
            marginal[w] += weight
            size += weight*len(L[w])
            errors += weight*miss[w]
            for u in row:
                overlap = len(L[w]&L[u])
                assert overlap <= E[w,u]+miss[w]+miss[u]
                weight2 = weight * Fraction(row[u],pos)
                joint[w,u] += weight2
                common += weight2*overlap
                costs += weight2*E[w,u]
                stats['pair charges'] += 1
                stats['repeated positions'] += int(w==u and row[w]>1)
    assert size**2 <= n*common <= n*(costs+2*errors)
    atom = max(Fraction(max(row.values()),sum(row.values())) for row in laws.values())
    assert max(joint.values()) <= atom*max(marginal.values())
    assert costs <= atom*max(marginal.values())*sum(E.values())
    stats['moving laws'] += 1


majority_costs()
for d in range(2,7):
    for _ in range(10):
        model(d)
for n in range(2,11):
    for _ in range(12):
        moving_sets(n)
print(dict(stats))
