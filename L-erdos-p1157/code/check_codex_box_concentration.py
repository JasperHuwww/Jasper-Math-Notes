"""Exact finite cut refinement and two-role telescoping, with all boxes."""

from fractions import Fraction as Q
from itertools import product, permutations
from collections import defaultdict, Counter
from random import Random

rng = Random(1157508)
data = Counter()
axes = range(3)
links = list(permutations(axes,2))


def lin(box,A,k):
    return sum(A[e] for e in box) / k


def cut(n,A):
    # All boxes, optimizing the third side exactly.
    V = range(n)
    subsets = [[x for x in V if mask >> x & 1] for mask in range(1,1<<n)]
    value, witness = 0,None
    for U,W in product(subsets,repeat=2):
        terms = [sum(A[x,y,z] for x in U for y in W) for z in V]
        for sign in (-1,1):
            S = [z for z in V if sign*terms[z] > 0]
            t = sign*sum(terms[z] for z in S)
            if t > value:
                value,witness = t,(U,W,S)
    data['two-side cuts'] += len(subsets)**2
    return Q(value,n**3),witness


def telescope(n,T,A,B,err,L):
    kinds = []
    for weight in A,B:
        D = defaultdict(Q)
        for e in T:
            for i,j in links:
                D[i,j,e[i],e[j]] += weight[e]/n
        assert all(0 <= v <= 1 for v in D.values())
        kinds.append(D)
    terms = [Q(0) for _ in range(9)]
    for e,t in product(T,repeat=2):
        if not (A[e] or B[e]) or not (A[t] or B[t]):
            continue
        w = [A[e],A[t]]+[kinds[0][i,j,e[i],t[j]] for i,j in links]
        v = [B[e],B[t]]+[kinds[1][i,j,e[i],t[j]] for i,j in links]
        left = [Q(1)]
        for a in v:
            left.append(left[-1]*a)
        right = Q(1)
        for k in range(8,-1,-1):
            terms[k] += left[k]*right
            if k:
                right *= w[k-1]
    for k in range(8):
        assert abs(terms[k+1]-terms[k]) <= n**6*err*(L**2 if k>=2 else 1)
        data['telescoping bounds'] += 1
    mass = sum(B.values())/n**3
    c = mass/8
    good = {e for e in T if B[e] >= c and
            all(kinds[1][i,j,e[i],e[j]] >= c for i,j in links)}
    assert Q(len(good),n**3) >= mass/(2*L)
    good_pairs = sum(all(u in good for u in product(*zip(e,t)))
                     for e,t in product(good,repeat=2))
    assert Q(good_pairs,n**6) >= Q(len(good),n**3)**8
    assert terms[-1] >= c**8*good_pairs
    data['dense tests'] += 1


def audit(n,E,L):
    T = list(product(range(n),repeat=3))
    V = range(n)
    a = {e:Q(n if e in E else 0) for e in T}
    tags = [[0]*n for _ in axes]
    old = None
    while True:
        cells = defaultdict(list)
        for e in T:
            cells[tuple(tags[i][e[i]] for i in axes)].append(e)
        s = {}
        for cell in cells.values():
            v = lin(cell,a,len(cell))
            s.update((e,v) for e in cell)
        phi = lambda z: z*z if z<=2*L else 4*L*(z-L)
        energy = sum(map(phi,s.values()))/n**3
        assert energy<=4*L
        if old is not None:
            v,prev,loss = old
            assert energy-prev >= loss**2/4
            data['energy increases'] += 1
            if any(s[e] <= L < v[e] for e in T):
                data['heavy to light'] += 1
        assert sum(s[e]>L for e in T)*L <= n**3
        A = {e:a[e] if s[e]<=L else Q(0) for e in T}
        B = {e:s[e] if s[e]<=L else Q(0) for e in T}
        assert sum(A.values()) == sum(B.values())
        err,wit = cut(n,{e:A[e]-B[e] for e in T})
        if n<=4 or rng.randrange(5)==0:
            telescope(n,T,A,B,err,L)
        if err == 0:
            break
        old = s,energy,err
        tags = [[2*tags[i][u]+int(u in wit[i]) for u in V] for i in axes]
        assert max(map(lambda b:len(set(b)),tags))<=n
    data['boards'] += 1


for n in range(3,7):
    for density in (.41,.62,.85,1):
        audit(n,{(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
                 if rng.random()<density},Q(rng.randrange(4,10),4))
print(dict(data))
