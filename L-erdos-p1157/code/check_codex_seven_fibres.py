"""Exact integer checks for relative seven-slot comparisons."""

from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import product, permutations
from random import Random

rng = Random(231176)
stats = Counter()
axes = [1,2,4]
slots = (1,3,7,5,2,6,4)
pairs = [(i,j) for i in range(8) for j in range(i+1,8) if i^j in axes]


def edge(i,j):
    return min(i,j),max(i,j)


def grid(n,k):
    return product(range(n),repeat=k)


def stage(root):
    # Find a tree on the cube minus the prescribed vertex, using
    # a different solving orientation for every specified slot.
    seen = {next(i for i in range(8) if i!=root)}
    tree = []
    while len(seen)<7:
        u,v = next((i,i^a) for i in sorted(seen) for a in axes
                   if i^a!=root and i^a not in seen)
        seen.add(v)
        tree.append((v,u))
    free = sorted(set(pairs)-{edge(i,j) for i,j in tree}
                  -{edge(root,root^a) for a in axes})
    assert len(free)==3
    return free,tree


def maps(table):
    p = {}
    for q in table:
        for i in range(3):
            idx = (i,q[:i]+q[i+1:])
            assert idx not in p
            p[idx] = q[i]
    return p


def drawings(m,table):
    # Solve away from the three free labels in the punctured graph.
    p = maps(table)
    free,tr = stage(0)
    # stage(0) uses vertex one as the collector.
    start = 1
    for target in grid(m,3):
        data = {edge(0,a):v for a,v in zip(axes,target)}
        for w in grid(m,3):
            data.update(zip(free,w))
            for u,v in reversed(tr):
                i = axes.index(u^v)
                fixed = tuple(data[edge(u,u^a)] for a in axes if a!=(u^v))
                if (i,fixed) not in p:
                    break
                data[edge(u,v)] = p[i,fixed]
            else:
                E = {u:tuple(data[edge(u,u^a)] for a in axes) for u in slots}
                if E[start] in table:
                    assert all(q in table for q in E.values())
                    yield target,E


def test_names(m,B,group):
    loads = Counter()
    seen = set()
    for q,S in drawings(m,B):
        if group:
            assert q in B
        for v in S:
            loads[v,S[v]] += 1
            free,_ = stage(v)
            # Map an assignment to an arbitrary chosen entry and three labels.
            a = (v,S[v],tuple((S[i] if i else q)[axes.index(i^j)] for i,j in free))
            assert a not in seen
            seen.add(a)
        stats['assigned names'] += 1
    assert max(loads.values(),default=0)<=m**3
    if group:
        assert all(loads[v,q]==m**3 for v in slots for q in B)
    stats['entry pins'] += len(seen)


def faces(T):
    f = {(x,y):z for x,y,z in T}
    g = {(x,z):y for x,y,z in T}
    h = {(y,z):x for x,y,z in T}
    assert len(f)==len(g)==len(h)==len(T)
    return f,g,h


def by_paths(n,T):
    # Lists of different physical marks in the seven slots.
    q = [faces(M) for M in T]
    def path(base,D,y):
        a,b,c = D
        t = q[base][0].get((a,y))
        r = q[base+1][1].get((b,t))
        return q[base+2][0].get((c,r))
    W = Counter()
    for D in grid(n,3):
        P = Counter()
        for y in range(n):
            z = path(1,D,y)
            s = q[0][2].get((y,z))
            if s is not None:
                P[s] += 1
        for y in range(n):
            z = path(4,D,y)
            if z is not None:
                for s,t in P.items():
                    W[s,y,z] += t
    return W


def d3(n,M):
    signs = list(product((-1,1), repeat=n))
    return max(sum(abs(sum(M[x,y,z]*a[x]*b[y] for x,y in grid(n,2)))
                   for z in range(n)) for a,b in product(signs,repeat=2))


def trial(m,h,B):
    n = m*h
    base = set()
    for q in sorted(B):
        cols = list(range(h))
        rng.shuffle(cols)
        for i,j in grid(h,2):
            k = cols[(i+j)%h]
            base.add(tuple(a*h+b for a,b in zip(q,(i,j,k))))
    def names(t):
        return tuple(v//h for v in t)
    def inner(t):
        return tuple(v%h for v in t)
    full = rng.randrange(3)==0
    T = [base if full else {u for u in sorted(base) if rng.random()<0.90} for v in slots]
    ph = by_paths(n,T)
    all_slots = by_paths(n,[base]*7)
    K = sum(all_slots[t] for t in base)
    R = max(1,Fr(K,n**4*m))
    # Compare base solver with the physical path enumeration even when
    # the projection of the puncture lies outside the base.
    boxes = []
    eps = 0
    for S in T:
        e = defaultdict(set)
        for t in S:
            e[names(t)].add(inner(t))
        boxes.append(e)
        err = sum(d3(h,{t:h**3*(t in V)-len(V) for t in grid(h,3)})
                  for V in e.values())
        eps = max(eps,Fr(err,m*m*h**5))
    g = Counter()
    condensed = Counter()
    for q,E in drawings(m,B):
        w = 1
        for k,v in enumerate(slots):
            w *= len(boxes[k][E[v]])
        g[q] += w
        # Independently solve the lifted name data by the physical face formula.
        restricted = [{tuple(i*h+j for i,j in zip(E[v],p)) for p in boxes[k][E[v]]}
                      for k,v in enumerate(slots)]
        f = [faces(S) for S in restricted]
        def answers(k,D,y):
            t = f[k][0].get((D[0],y))
            l = f[k+1][1].get((D[1],t))
            return f[k+2][0].get((D[2],l))
        for a,b,c in grid(h,3):
            D = tuple(E[v][0]*h+j for v,j in zip((3,7,5),(a,b,c)))
            assert tuple(E[v][0] for v in (2,6,4))==tuple(x//h for x in D)
            for py in range(h):
                r = E[1][1]*h+py
                z0 = answers(1,D,r)
                s = f[0][2].get((r,z0))
                if s is None:
                    continue
                for y0 in range(h):
                    y = q[1]*h+y0
                    z = answers(4,D,y)
                    if z is not None:
                        assert names((s,y,z))==q
                        condensed[s,y,z] += 1
        stats['lifted name diagrams'] += 1
    assert condensed==ph
    for L in (B,{(i,j,(i+j+1)%m) for i,j in grid(m,2)}):
        delta = 0
        for q in L:
            for a in grid(h,3):
                t = tuple(i*h+j for i,j in zip(q,a))
                delta += abs(Fr(ph[t],m*n*n)-Fr(g[q],m**3*h**14))
                stats['physical mask targets'] += 1
                # Squared normalized matrix entries are unchanged by pinching.
                assert Fr(1,n**3)==Fr(1,m*h**3*m*m)
        delta /= m*m*h**3
        assert delta**20<=32**20*R**12*eps
        stats['masked comparisons'] += 1


def main():
    for m in (2,3,4,5,6):
        group = list(permutations(range(3)))
        def op(i,j):
            if m==6:
                return group.index(tuple(group[i][x] for x in group[j]))
            return (i+j)%m
        B = {(i,j,op(i,j)) for i,j in grid(m,2)}
        test_names(m,B,True)
        partial = {q for q in sorted(B) if rng.random()<0.89}
        test_names(m,partial,False)
        if m<=4:
            for h in (2,3):
                for L in (B,partial):
                    trial(m,h,L)
    # A full nonassociative base with nonclosing assignments.
    rows = ['01234','10342','23401','34120','42013']
    B = {(i,j,int(rows[i][j])) for i,j in grid(5,2)}
    assert any(q not in B for q,E in drawings(5,B))
    test_names(5,B,False)
    trial(5,2,B)
    print(dict(stats))


if __name__ == '__main__':
    main()
