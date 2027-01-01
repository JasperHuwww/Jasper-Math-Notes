"""Integer comparisons of the two-key laws and numerical library tests."""
from collections import Counter
from itertools import product
from math import log2, log, sqrt
from random import Random

from check_shared_pin import tables, raw


rng = Random(14050101)
stats = Counter()


def entropy(counts):
    total = sum(counts)
    return sum(t/total*log2(total/t) for t in counts if t)


def library(R, F, H, J, key):
    """Query Y, compare the X marginal of J to a prediction by its other end."""
    n = len(R)
    k = 3
    total = sum(J.values())
    letters = sorted(key)
    mass = sum(key.values())
    if not mass or not total:
        return
    row = Counter()
    for (a, b), w in J.items():
        row[a] += w
    beta = sum(abs(row[i]/total-1/n) for i in R)/2
    info = 2*entropy(row.values())-entropy(J.values())
    ed = sum(key[y] for x,y in F)
    if not ed:
        return
    d = ed/(mass*n)
    e = sum(key[y]*key[t] for (x,y),z in F.items() for t in letters
            if ((x,t) in F) == ((t,z) in H))/(mass*mass*n)
    mis = rel = 0
    for (x,s), val in J.items():
        diff = sum(key[t] for t in letters if ((x,t) in F) != ((s,t) in F))
        mis += min(diff,mass-diff)*val
        rel += 2*diff*(mass-diff)*val
    assert mis*mass <= rel
    h0 = hx = 0
    for D in product(letters, repeat=k):
        w = key[D[0]]*key[D[1]]*key[D[2]]/mass**k
        A = Counter(tuple((x,i) in F for i in D) for x in R)
        B = Counter(tuple((i,z) not in H for i in D) for z in R)
        h0 += w*entropy((A+B).values())
        hx += w*entropy(A.values())
    assert h0+sqrt(2*k*log(2))+1e-10 >= 2*d*sum((1-e/d)**j for j in range(k))
    p = mis/(total*mass)
    assert hx <= info+1+k*entropy([p,1-p])+entropy([beta,1-beta])+k*beta+1e-10
    stats["entropy tests"] += 1


def audit(n,T):
    R = range(n)
    F = {(x,y): z for x,y,z in T}
    G = {(x,z): y for x,y,z in T}
    H = {(y,z): x for x,y,z in T}
    D, A = raw([(y,z,x) for x,y,z in T])
    E, B = raw([(x,z,y) for x,y,z in T])
    f = {(x,y): 1 if (x,y) in F else -1 for x,y in product(R,repeat=2)}
    G7 = Counter()
    for (a,b,c), row in D.items():
        for y in R:
            j = F.get((a,y))
            t = G.get((b,j))
            z = F.get((c,t))
            if z is None:
                continue
            for s,w in row.items():
                G7[s,y,z] += w
    shift,project = 0,Counter()
    for (s,y,z), w in G7.items():
        for t in R:
            r = w*B[y,t]
            if (s,t) in F and (s,z) in G and (t,z) in H:
                shift += r
            project[s,t,z] += r
    actual = sum(project[e] for e in T)
    assert actual == sum(v*v for v in B.values()) <= shift
    assert sum(v*v for v in project.values()) <= n**7 * actual
    pairs = list(product(R, repeat=2))
    bx = sum(p*q*f[x,y]*f[s,y]*f[x,t]*f[s,t]
             for (x,s),p in A.items() for (y,t),q in B.items())
    by = sum(p*sum(v*f[x,y]*f[s,y] for y,v in row.items())**2
             for (x,s),p in A.items() for row in E.values())
    assert bx == by and 0 <= bx <= sum(A.values())*sum(B.values())
    stats["actual shifted"] += actual
    stats["missing shifted"] += shift-actual
    # Trace the exact two-letter errors along three stationary steps.
    degree = {x: sum(A[x,t] for t in R) for x in R}
    mask = {(x,s): sum(q for (y,t),q in B.items() if f[x,y]*f[s,y]*f[x,t]*f[s,t]<0)
            for x,s in pairs}
    data = {(x,s): float(A[x,s]) for x,s in pairs}
    cost = sum(data[j]*mask[j] for j in pairs)
    for k in (1,2,3):
        value = sum(data[j]*mask[j] for j in pairs)
        assert value <= k*cost*(1+1e-10)+1e-8
        data = {(x,s): sum(data[x,y]*A[y,s]/degree[y] for y in R if degree[y])
                for x,s in pairs}
        stats["path tests"] += 1
    for row in rng.sample(list(E.values()), min(3,len(E))):
        library(R,F,H,A,row)
    stats["orientations"] += 1


if __name__ == "__main__":
    for n,T in tables():
        for i in range(3):
            audit(n,[a[i:]+a[:i] for a in T])
        stats["tables"] += 1
    print(sorted(stats.items()))
