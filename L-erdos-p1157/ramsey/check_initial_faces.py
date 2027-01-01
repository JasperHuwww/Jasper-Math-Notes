"""Independent counts and changed exploration orders on saturated initial faces."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

from check_old_nonmerger import comps
from check_tree_charges import check, data, rate

rng = Random(1491)


def formulas(t, s):
    r = t+s-1
    f = comb(r,t-1)-1
    b = s*s*(t-1)
    m = 2+2*s*f-b
    a = 1+2*s*f+s*s*comb(t-1,2)+2*s*(comb(r,t)-s)*comb(t,2)
    d = Q(2*(a-1),m-2)
    assert d == s*(t-1)+2+Q((s*(t-1)+2-t)*b,m-2)
    if s == 2 or t == 2:
        assert d == s*t+2
    assert d <= rate(t,s)[1]
    # A transfer on the orbit graph balances all vertices at the full mean.
    rows = [0]+[(1 if i==1 else 2)*s*comb(s,i)*comb(t-1,i)
                for i in range(1,min(s,t-1)+1)]
    assert sum(rows)==m-2
    base = s*(t-1)+2
    delta = d-base
    transfer = [Q(0)]
    for i in range(1,len(rows)-1):
        up = (2 if i==1 else 1)*(s-i)*(t-1-i)
        assert rows[i]*up == rows[i+1]*(i+1)**2
        w = delta*sum(rows[i+1:])/(rows[i]*up)
        assert 0<=w<=1
        transfer.append(w)
    transfer.append(Q(0))
    for i in range(1,len(rows)):
        up = (2 if i==1 else 1)*(s-i)*(t-1-i)
        cost = base + (base-t if i==1 else 0)
        assert cost+i*i*transfer[i-1]-up*transfer[i]==d
    return m, a


def family(t, s):
    r = t+s-1
    L = set(range(r))
    R = set(range(t-1)) | set(range(r,r+s))
    H = [L,R]
    n = r+s
    for X in combinations(sorted(L | R),t):
        T = set(X)
        if max(len(T & L),len(T & R)) == t-1:
            H.append(T | set(range(n,n+s-1)))
            n += s-1
    return H


def explore(H, K, seed):
    # Traverse the actual angle graph by shared ordered flags, in random order.
    seen = set(seed)
    order = list(seed)
    flags = {}
    for i,j in K:
        for a,b in [(i,j),(j,i)]:
            for x in H[b]-H[a]:
                flags.setdefault((a,x),set()).add((i,j))
    left = set(K)
    frontier = {seed}
    while frontier:
        edge = rng.choice(sorted(frontier))
        frontier.remove(edge)
        left.remove(edge)
        i,j = edge
        for a,b in [(i,j),(j,i)]:
            if a not in seen:
                order.append(a)
                seen.add(a)
            for x in H[b]-H[a]:
                frontier |= flags.pop((a,x),set()) & left
    assert len(order)==len(H) and not left
    return [H[i] for i in order]


def run():
    for t in range(2,61):
        for s in range(2,61):
            formulas(t,s)
    for t,s in [(2,2),(2,5),(3,2),(3,3),(3,4),(3,5),(4,2),(4,3),(5,2),(6,2),(7,2)]:
        H = family(t,s)
        m,a = formulas(t,s)
        K,B,_ = next(c for c in comps(H,t,range(m)) if (0,1) in c[0])
        assert len(H)==len(B)==m and len(K)==a
        check(H,t,s-1)
        seeds = rng.sample(sorted(K),min(a,12))
        for seed in seeds:
            check(explore(H,K,seed),t,s-1)
        print(t,s,m,a,len(seeds))
    print(data)


if __name__=="__main__":
    run()
