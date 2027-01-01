"""Local checks of the triangle-cube positions, composition and loss estimates.

This uses greedy partial lists. It does not check the asymptotic rounding lemma.
"""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
import cmath
import math
import random

rng = random.Random(89131)
counts = Counter()


def remove_face(t, i):
    return t[:i] + t[i+1:]


def faces(T):
    out = [{remove_face(t,i) for t in T} for i in range(4)]
    assert all(len(S) == len(T) for S in out)
    return out


def cubes(n,h,law,holes):
    I = range(h)
    A = {(p,b,law(p,b)) for p,b in product(range(n),repeat=2)
         if rng.random() >= holes}
    F = {(p,b): t for p,b,t in A}
    G = {(p,t): b for p,b,t in A}
    H = {(b,t): p for p,b,t in A}
    D = {(b,F[p,b],G[p,z],z) for a,b,z in A for p in range(n)
         if p != a and (p,b) in F and (p,z) in G}
    orig = faces(D)
    busy = defaultdict(set)
    used = set()
    L = defaultdict(dict)
    out = defaultdict(set)
    one = 0
    roots = sorted(A)
    rng.shuffle(roots)
    for a,b,z in roots:
        active = [p for p in range(n) if p != a and
                  (p,b) in F and (p,z) in G]
        # Random attempts, then verify every recorded assignment independently.
        if len(active) < h:
            continue
        for turn in range(180):
            ps = rng.sample(active,h)
            ts = [F[p,b] for p in ps]
            ss = [G[p,z] for p in ps]
            slots = {(i,i):(b,ts[i],ss[i],z) for i in I}
            if any(w in busy[i] for i,w in slots.items()):
                continue
            outputs = {(i,j):(b,ts[i],ss[j],z) for i,j in product(I,repeat=2)}
            if any(i != j and w in used for (i,j),w in outputs.items()):
                continue
            rows,cols,labels = {a,*ps},{b,*ss},{z,*ts}
            for i,j in combinations(I,2):
                v = F.get((ps[i],ss[j]))
                u = G.get((ps[j],ts[i]))
                c,d = H.get((b,v)),H.get((u,z))
                if (u in cols or v in labels or c is None or d is None
                        or c in rows or d in rows):
                    break
                rows.update([c,d])
                labels.add(v)
                cols.add(u)
                slots[i,j] = b,ts[i],ss[j],v
                slots[j,i] = u,ts[i],ss[j],z
            if len(slots) != h*h or any(w in busy[i] for i,w in slots.items()):
                continue
            assert len(set(slots.values())) == h*h and set(slots.values()) <= D
            for key,w in slots.items():
                busy[key].add(w)
            for (i,j),w in outputs.items():
                if i != j:
                    assert w not in D and w not in used
                    used.add(w)
                assert ts[i] not in L[b,z,i,j]
                L[b,z,i,j][ts[i]] = ss[j]
                out[i,j].add(w)
            one += 1
    assert one, (n,h,holes)
    for (i,j),T in out.items():
        assert len(T) == one
        if i==j:
            assert T <= D
        if i<j:
            for U,V in zip(faces(T),orig):
                assert U <= V and len(V-U) == len(D)-one
                counts["forward triple projections"] += len(U)
        if i>j:
            for axis in (1,2):
                Q = {remove_face(w,axis) for w in T}
                assert len(Q)==len(T) and Q <= orig[axis]
                counts["reverse triple projections"] += len(Q)
    for a,b,z in A:
        for i,j,k in combinations(I,3):
            inv = {s:t for t,s in L[b,z,i,k].items()}
            assert len(inv) == len(L[b,z,i,k])
            comp = {t:L[b,z,i,j][inv[s]] for t,s in L[b,z,j,k].items()}
            assert comp == L[b,z,j,j]
            counts["composed entries"] += len(comp)
            # Changing the middle factor usually changes the domain or values.
            bad = {t:L[b,z,i,j][s] for t,s in L[b,z,j,k].items()
                   if s in L[b,z,i,j]}
            counts["wrong composite differs"] += int(bad != comp)
    counts["chains"] += one
    counts["hosts"] += 1


def additive(m):
    k = (m-1)//2
    R = range(-k,k+1)
    A = {(x,y,x+y) for x,y in product(R,repeat=2) if x+y in R}
    assert len(A)==3*k*k+3*k+1
    D = {(b,p+b,z-p,z) for a,b,z in A for p in R
         if p!=a and p+b in R and z-p in R}
    orig = faces(D)
    for shift in range(4):
        axis = list(R)
        rng.shuffle(axis)
        C = {q[:shift]+(axis[q[shift]+k],)+q[shift+1:] for q in D
             if rng.randrange(8)}
        err = sum((t+s-b-z)**2 for b,t,s,z in C)
        P = faces(C)
        for axes in combinations(range(4),3):
            eps = max(len(P[i]^orig[i]) for i in axes)
            assert err <= 4*m*m*eps
            counts["three-face squared bounds"] += 1
        # The same first two faces can leave the missing pair unconstrained
        # on a separate toy example, tested in main.
    for L in (1, m/3, m/2):
        e = lambda r: cmath.exp(2j*math.pi*r)
        value = sum(abs(sum(e(L*j*v/m**2) for v in R)/m)**2
                    * (m-abs(j))/m**2 for j in range(1-m,m))
        assert value <= 1/m+3/L
        for a,b,c in permutations(range(3)):
            by = defaultdict(dict)
            for u in A:
                by[u[c]][u[a]] = u[b]
            for s,M in by.items():
                for x,y in product(M,repeat=2):
                    for z in M:
                        assert (x-z)*(M[y]-M[x]) == (y-x)*(M[x]-M[z])
                        counts["matching difference identities"] += 1
            counts["grid phase tests"] += 1


if __name__=="__main__":
    for n,h in [(11,3),(13,3),(29,4)]:
        for holes in (0,.09):
            cubes(n,h,lambda p,b:(p+b)%n,holes)
    for n,h in [(8,3),(16,4)]:
        cubes(n,h,lambda p,b:p^b,0)
    for m in (3,7,11,17,25):
        additive(m)
    P = faces({(0,0,0,0),(1,1,0,0)})
    Q = faces({(0,1,0,0),(1,0,0,0)})
    assert P[:2]==Q[:2] and P[2]!=Q[2] and P[3]!=Q[3]
    assert counts["wrong composite differs"]
    for name in sorted(counts):
        print(name,counts[name])
