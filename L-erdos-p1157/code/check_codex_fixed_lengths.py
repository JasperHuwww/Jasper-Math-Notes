"""Independently solve the three named incidence equations over Q.
Check the normalized partition mixture and raw seven/nine/seventeen counts.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(74106)
stats = Counter()


def cube(seven, prefix, start, end=None):
    rows = []
    for i in range(1 if seven else 0, 8):
        line = []
        for axis in (1,2,4):
            if seven and i==axis:
                v = {1:'s',2:'y',4:'z'}[axis]
            elif not seven and axis==1 and i<=1:
                v = (start,end)[i]
            else:
                v = (prefix,axis,i&~axis)
            line.append(v)
        rows.append(tuple(line))
    return rows


def incidence(length):
    entries = [('x','y','z'),('s','p','z'),('s','y','u')]
    if length==7:
        entries += cube(True,'a',None)
    if length==9:
        entries += cube(False,'a','x','s')
    if length==17:
        entries += cube(False,'a','x','m')+cube(False,'b','m','s')
    target = ('s','y','z')
    names = list(dict.fromkeys(v for e in entries for v in e))
    assert len(entries)==length+(3 if length==7 else 2)
    assert all(len(set(e)&set(f))<=1 for e,f in product(entries,repeat=2) if e!=f)
    assert len(set(entries))==len(entries)
    assert all(len({e.index(v) for e in entries if v in e})==1 for v in names)
    a = [[Q(v in e) for e in entries+[target]] for v in names]
    for j in range(len(entries)):
        i = next(i for i in range(j,len(names)) if a[i][j])
        a[j],a[i] = a[i],a[j]
        a[j] = [v/a[j][j] for v in a[j]]
        for k in range(len(names)):
            if k!=j:
                a[k] = [v-a[k][j]*u for v,u in zip(a[k],a[j])]
    assert all(not any(row) for row in a[len(entries):])
    coeff = [row[-1] for row in a[:len(entries)]]
    assert all(v in (-1,0,1) for v in coeff)
    assert sum(map(abs,coeff))==length
    assert coeff[:3]==[int(length!=7),0,0]
    assert all(sum(c*(v in e) for c,e in zip(coeff,entries))==(v in target) for v in names)
    stats['exact incidence cost '+str(length)]=(len(names),len(entries))


def table(n,T):
    S = range(n)
    f = {(x,y):z for x,y,z in T}
    g = {(x,z):y for x,y,z in T}
    h = {(y,z):x for x,y,z in T}
    pages = []
    for a,b,c in product(S,repeat=3):
        v = Counter()
        for y in S:
            z = f.get((c,g.get((b,f.get((a,y))))))
            if (y,z) in h:
                v[h[y,z]] += 1
        if v:
            pages.append([v[x] for x in S])
    A = [[sum(p[x]*p[s] for p in pages) for s in S] for x in S]
    for j,vs in enumerate([pages,A],1):
        den = n**(4*j)
        B = [[sum(p[x]*p[s] for p in vs) for s in S] for x in S]
        cls = [rng.randrange(3) for _ in S]
        m = len(set(cls))
        tau = Q(1,4)
        P = [[Q(0) for _ in S] for _ in S]
        for v in vs:
            for i in set(cls):
                pts = [x for x in S if cls[x]==i]
                mass = sum(v[x] for x in pts)
                if mass==0 or mass*m < tau*sum(v):
                    continue
                for x,s in product(pts,repeat=2):
                    P[x][s] += Q(v[x]*v[s]*sum(v),mass)
        assert all(sum(P[x])<=sum(B[x])<=den for x in S)
        assert all(tau*P[x][s]<=m*B[x][s] for x,s in product(S,repeat=2))
        assert sum(sum(row) for row in P)>=sum(sum(row) for row in B)-tau*n*den
        a = sum(sum(B[x]) for x,y,z in T)
        base = sum(P[x][s] for x,y,z in T for s in S if (s,y) in f)
        assert (base+tau*n*n*den)*n*n*den>=a*a
        assert Q(a,n*n*den)>=(Q(len(T),2*n*n)**17)
        targets = Counter()
        counts = Counter()
        for x,y,z in T:
            for s in S:
                if (s,y) in f and (s,z) in g:
                    targets[s,y,z]+=B[x][s]
                    counts[s,y,z]+=1
                    if x!=s:
                        assert (s,y,z) not in T and f[s,y]!=z and g[s,z]!=y
                        stats['missing supports']+=int(B[x][s]>0)
        assert all(v==1 for v in counts.values())
        assert sum(v*v for v in targets.values())<=n*sum(v*v for row in B for v in row)
        assert sum(v for t,v in targets.items() if t in T)<=n*sum(B[x][x] for x in S)
        stats['matrix tests']+=1


for d in (7,9,17):
    incidence(d)
for n in range(2,9):
    for _ in range(20):
        p = rng.random()**0.4
        T = {(x,y,(x+y)%n) for x,y in product(range(n),repeat=2) if rng.random()<p}
        table(n,T)
        pool = [(x,y,z) for x,y,z in product(range(n),repeat=3)]
        rng.shuffle(pool)
        blocked = set()
        fresh = set()
        for x,y,z in pool:
            pairs = {(0,x,y),(1,x,z),(2,y,z)}
            if pairs.isdisjoint(blocked):
                blocked.update(pairs)
                fresh.add((x,y,z))
        table(n,fresh)
assert stats['missing supports']>0
print(sorted(stats.items()))
