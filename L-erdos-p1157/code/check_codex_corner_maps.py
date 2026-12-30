"""Corner-map tetrahedra, simultaneous shifts, and opposite-order examples."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157314)
stats = Counter()


def check(n, L, triples):
    # Finite version with arbitrary partial bijections, including empty ones.
    row = {(x,i):v for (x,v),i in L.items()}
    col = {(v,i):x for (x,v),i in L.items()}
    assert len(row) == len(col) == len(L)
    sources, loads = [], [Counter() for _ in range(3)]
    for f,g,h in triples:
        for index,fn in enumerate([f,g,h]):
            assert len(set(fn.values())) == len(fn)
            loads[index].update(fn.items())
        S = {(x,v) for (x,v),i in L.items() if i in h and
             L.get((f.get(x),v)) == L.get((x,g.get(v))) == h[i]}
        sources.append(S)
    caps = [max(u.values(),default=0) for u in loads]
    face = [Counter() for _ in range(4)]
    grid = Counter()
    for a,(f,g,h) in enumerate(triples):
        invf,invg,invh = ({b:a for a,b in fn.items()} for fn in (f,g,h))
        diags,seen = set(),set()
        for y,j,w in product(invf,invh,invg):
            x,i,z = invf[y],invh[j],invg[w]
            v,p = row.get((y,j)),col.get((w,j))
            if ((p,v) not in L or L.get((p,z)) != i or
                    (x,z) not in L or L.get((x,v)) != i):
                continue
            assert ((x,v),(p,z)) not in seen
            seen.add(((x,v),(p,z)))
            if p == x:
                assert v == z
                diags.add((x,v))
                for u in range(4):
                    quad = a,y,j,w
                    face[u][quad[:u]+quad[u+1:]] += 1
            else:
                assert v != z and len({(p,v),(x,z),(p,z),(x,v)}) == 4
                stats['proper tetrahedra'] += 1
        assert diags == sources[a]
        stats['diagonals'] += len(diags)
        side = {x for x in range(n) if rng.getrandbits(1)}
        sub = {(x,v) for x,v in diags if x in side and f[x] not in side}
        for (x,z),(y,v) in product(sub,repeat=2):
            if x == y or (x,v) not in sub or L[x,z] != L[y,v]:
                continue
            d,e = L[x,v],L[x,z]
            p,t,s,b = f[x],g[v],h[e],h[d]
            assert min(len({p,x,y}),len({t,z,v}),len({s,e,b})) == 3
            lhs = [(p,z,s),(x,t,b),(y,v,e)]
            rhs = [(p,v,b),(x,z,e),(y,t,s)]
            for part in (lhs,rhs):
                assert all(L[u,w] == i for u,w,i in part)
                assert all(len(set(col)) == 3 for col in zip(*part))
            assert all(sum(a == b for a,b in zip(u,w)) == 1 for u,w in product(lhs,rhs))
            grid[tuple(lhs+rhs)] += 1
    assert max(face[0].values(),default=0) <= min(caps)
    assert all(max(f.values(),default=0) <= 1 for f in face[1:])
    assert max(grid.values(),default=0) <= min(caps)
    stats['ordered grids'] += len(grid)
    stats['boards'] += 1
    return sum(map(len,sources))


def random_maps(n):
    def perm():
        rows = list(range(n))
        rng.shuffle(rows)
        return {x:v for x,v in enumerate(rows) if rng.random() < .9}
    for _ in range(3*n):
        yield tuple(perm() for _ in range(3))


def cyclic(n, frac):
    # Values in the first coordinate commute. The ambient group need not:
    # X_x=A x, Z_v=v B and U_v=A v, V_x=x B with x,v from a cyclic subgroup.
    # Bounded central jitter does not change any decoded map.
    L = {(x,v):(x+v)%n for x,v in product(range(n),repeat=2) if rng.random()<frac}
    X,Y,U = ([rng.randrange(-9,10) for _ in range(n)] for _ in range(3))
    mult = Counter()
    for (x,v),i in L.items():
        for p in range(n):
            if (p,v) in L and (p,(i-p)%n) in L:
                mult[i,L[p,v]] += 1
    def shift(a,c,d):
        return {x:(x+a)%n for x in range(n) if abs(c[(x+a)%n]-c[x]-d) <= 80}
    triples = []
    for x,p in product(range(n),repeat=2):
        a,d = (x-p)%n,X[x]-X[p]
        triples.append(tuple(shift(a,c,d) for c in (X,U,Y)))
    assert check(n,L,triples) >= sum(m*m for m in mult.values())
    if n < 8:
        check(n,L,list(random_maps(n)))


def twisted():
    # Matched transports between distinct blocks with opposite label coordinates.
    group = list(permutations(range(3)))
    def mul(x,y):
        return tuple(x[i] for i in y)
    def inv(x):
        return tuple(x.index(i) for i in range(len(x)))
    def label(r,c):
        h,x = r
        l,z = c
        return h^l, ((mul(z,x) if h == 0 else inv(mul(z,x))) if h==l
                     else (mul(x,z) if h == 0 else inv(mul(x,z))))
    V = list(product(range(2),group))
    L = {(x,t):label(x,t) for x,t in product(V,repeat=2)}
    assert len({(x,i) for (x,t),i in L.items()}) == len(V)**2
    assert len({(t,i) for (x,t),i in L.items()}) == len(V)**2
    for x,t,a,c in product(V,repeat=4):
        if x[0]==a[0] or t[0]==c[0]:
            continue
        if L[x,t] != L[a,c]:
            continue
        assert L[x,c] == L[a,t]
        stats['transposed block matches'] += 1


if __name__ == '__main__':
    for n in range(3,10):
        for f in (.35,.58,.73,1):
            cyclic(n,f)
    twisted()
    assert min(stats.values()) > 0
    print(dict(stats))
