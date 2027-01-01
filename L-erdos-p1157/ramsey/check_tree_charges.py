"""Allocate on actual components from the overlap graph. Verify the group totals."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

from check_old_nonmerger import comps

data = Counter()
rng = Random(1490)


def rate(t, s):
    e = Q(2*max(0,t-s),2*t+s*(t-2))
    L = s*t+6-min(t,s)-2*e
    return e, L


def test_scalar(t, s):
    e, L = rate(t, s)
    assert 0 <= e <= Q(1,2)
    assert L <= s*(t+2)
    assert s*t+6-s-2*e <= L
    w = s*(1+(t-2)*e/2)
    b = min(1,w/t)
    assert s*t+4-s+max(w-(t-2)*b,2*b) <= L
    d = (s-1)*(t-2)
    c = 1-e/2
    assert s*t+2-s+max(s+d*e/2-d*c,4*c) <= L


def check(H, t, l):
    m = len(H)
    s = l+1
    e, L = rate(t,s)
    birth = {x: 1 for x in H[0] | H[1]}
    T = [None,None]
    for i in range(2,m):
        T.append(H[i] & birth.keys())
        assert len(T[i]) == t
        birth.update({x:i for x in H[i] - T[i]})
    time = [1,1]+[max(birth[x] for x in X) for X in T[2:]]
    outside = [None,None]+[T[i]-H[time[i]] for i in range(2,m)]
    for K,B,_ in comps(H,t,range(m)):
        if len(B) != m:
            continue
        def entry(a,b):
            return tuple(sorted((a,b))) in K

        # Root each actual row at its smallest point.
        parent = {}
        for j in range(2,m):
            row = {a:H[a]-H[j] for a in range(j) if entry(a,j)}
            support = set().union(*row.values())
            assert len(support) == l*len(row)+1
            seen = {min(support)}
            while row:
                a = next(a for a,r in row.items() if r & seen)
                r = row.pop(a)
                y, = r & seen
                parent[j,a] = y
                seen |= r

        def weight(j,x,y):
            a, = [a for a in range(j) if entry(a,j) and {x,y} <= H[a]-H[j]]
            if j == 1:
                return Q(1,2)
            v = parent[j,a]
            return 0 if x == v else (1 if y == v else Q(1,2))

        load = [1,1]+[Q(0)]*(m-2)
        for a,b in K:
            if b == 1:
                continue
            j = max(time[a],time[b])
            if a <= j:
                load[b] += 2
            elif time[a] != time[b]:
                load[a if time[a] == j else b] += 2
            else:
                V,W = outside[a],outside[b]
                if len(V)>1 and len(W)>1 or V==W:
                    load[a] += 1
                    load[b] += 1
                elif len(V)==len(W)==1:
                    x, = V
                    y, = W
                    q = weight(j,x,y)
                    load[a] += 2*q
                    load[b] += 2*(1-q)
                    data["tree"] += 1
                    data["directed"] += (q!=Q(1,2))
                else:
                    i,k = (a,b) if len(V)==1 else (b,a)
                    x, = outside[i]
                    y, = outside[k] - {x}
                    assert x in outside[k]
                    q = weight(j,x,y)
                    load[i] += e*q
                    load[k] += 2-e*q
                    data["mixed"] += 1
                    data["positive"] += (e*q>0)
        assert sum(load) == 2*len(K)
        groups = defaultdict(list)
        for i in range(2,m):
            j = time[i]
            if len(outside[i]) != 1:
                assert load[i] <= s*t+6-s-2*e
                continue
            y, = outside[i]
            if j == 1:
                groups[j,y,None].append(i)
            else:
                fresh = T[i]-{v for v in T[i] if birth[v]<j}
                if len(fresh)>1:
                    assert load[i] <= s*(t-1)+2
                else:
                    z, = fresh
                    groups[j,y,z].append(i)
        for key,R in groups.items():
            assert sum(load[i] for i in R) <= L*len(R)
            data["groups"] += 1
            data["over_individual"] += sum(load[i]>L for i in R)
        assert 2*len(K) <= L*(m-2)+2
        data["components"] += 1
        data["angles"] += len(K)


def planted(t, l):
    # A full initial family including all eligible old faces.
    H = [set(range(t+l)),set(range(t-1)) | set(range(t+l,t+2*l+1))]
    H0,H1 = H
    n = len(H0 | H1)
    for X in combinations(sorted(H0 | H1),t):
        T = set(X)
        if max(len(T & H0),len(T & H1)) == t-1:
            H.append(T | set(range(n,n+l)))
            n += l
    check(H,t,l)


def run():
    for t in range(2,101):
        for s in range(2,101):
            test_scalar(t,s)
    for t in range(2,8):
        for l in range(1,5):
            if t+l <= 8:
                planted(t,l)
            for _ in range(12):
                H = [set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
                while len(H) < 15:
                    K = next(K for K,B,_ in comps(H,t,range(len(H))) if (0,1) in K)
                    i,j = rng.choice(sorted(K))
                    opts = set()
                    for a,b in [(i,j),(j,i)]:
                        for P in combinations(H[a],t-1):
                            for x in H[b]-H[a]:
                                R = frozenset(P)|{x}
                                if not any(R <= E for E in H):
                                    opts.add(tuple(sorted(R)))
                    if not opts:
                        break
                    n = len(set().union(*H))
                    H.append(set(rng.choice(sorted(opts)))|set(range(n,n+l)))
                    check(H,t,l)
    print(data)
    for t,r in [(3,7),(7,10),(13,15),(4,5)]:
        s = r-t+1
        e,L = rate(t,s)
        print(t,r,L,Q(comb(r,t-1),s)*(s-1+1/L))


if __name__ == "__main__":
    run()
