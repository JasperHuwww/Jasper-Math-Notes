"""Finite audit of the full-host graph bound and actual paired collisions."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157148)
stats = Counter()


def full(H, signs):
    n = len(H)
    I = range(n)
    rev = [tuple(row.index(y) for y in I) for row in H]
    char = [[next(a for a in I if H[a][t] == y) for y in I] for t in I]

    # Directly compute the two directed steps and the comparison signs.
    def step(v, a, b, side):
        if not side:
            m = H[a][v]
            z = rev[b][m]
            return z, signs[a][v]*signs[b][z]
        m = rev[a][v]
        return H[b][m], signs[a][m]*signs[b][m]

    def good(v, a, b, side):
        z, e = step(v, a, b, side)
        return step(v, b, a, side) == (z, -e)

    def collision(v, a, b, c, d, side):
        z, e = step(v, a, b, side)
        w, f = step(v, c, d, side)
        return e*f if z == w else 0

    edges = cycles = triangles = 0
    for i in I:
        G = [[int(good(t, char[t][y], i, 0)) for y in I] for t in I]
        C = [[G[t][H[i][z]] for z in I] for t in I]
        for t, z in product(I, repeat=2):
            assert C[t][z] == C[z][t] and not C[t][t]
            assert G[t][z] == good(z, char[t][z], i, 1)
        m = sum(map(sum, G))
        w = sum(sum(G[t][p]*G[z][p] for p in I)**2 for t, z in product(I, repeat=2))
        h = sum(C[x][y]*C[y][z]*C[z][x] for x, y, z in product(I, repeat=3))
        assert w*n**4 >= m**4
        assert h*n >= 2*m*m - m*n*n
        edges += m
        cycles += w
        triangles += h
    gen = spe = 0
    for a, b, c, d in product(I, repeat=4):
        T = [collision(t, a, b, c, d, 0) for t in I]
        Y = [collision(y, a, b, c, d, 1) for y in I]
        x, y, u, v = T.count(1), T.count(-1), Y.count(1), Y.count(-1)
        assert 2*(x*u+y*v)+n*(min(x,v)+min(y,u)) <= n*(x+y+u+v)
        g = s = 0
        for t, e in enumerate(T):
            if not e:
                continue
            p, h = H[a][t], H[c][t]
            for i in I:
                if good(p,b,i,1) and good(t,a,i,0) and good(h,d,i,1) and good(t,c,i,0):
                    assert e == Y[H[i][t]]
                    g += 1
            if good(p,b,a,1) and good(h,d,a,1) and good(t,c,a,0):
                assert e == -Y[p]
                s += 1
        assert g <= x*u+y*v and s <= min(x,v)+min(y,u)
        gen += g
        spe += s
        stats["ordered_quadruples"] += 1
    assert gen == cycles and spe == triangles
    dim = n**3
    assert 2*edges**4 + 2*edges**2*dim**2 - edges*dim**3 <= 2*dim**4
    stats["good_swaps"] += edges
    stats["triangles"] += triangles
    stats["cycles"] += cycles
    stats["latin_hosts"] += 1


def partial(H):
    n, m = len(H[0]), len(H)
    # H[a][t] may be missing, and may have two inverse images.
    assert all(max(Counter(x for x in row if x is not None).values(), default=0) <= 2
               for row in H)
    for col in zip(*H):
        assert len(set(col)-{None}) == sum(v is not None for v in col)
    edges = defaultdict(list)
    for a, t in product(range(m), range(n)):
        if H[a][t] is not None:
            edges[H[a][t]].append((a,t))
    pairs = defaultdict(list)
    for group in edges.values():
        for (a,t),(b,z) in product(group, repeat=2):
            pairs[t,z].append((a,b))
    roots = defaultdict(list)
    for (t,z), words in pairs.items():
        for (a,b),(c,d) in product(words, repeat=2):
            roots[t,a].append((z,b,c,d))
    hist = [Counter() for _ in range(4)]
    W = 0
    for (t,a), ends in roots.items():
        for (z,b,c,d),(w,k,i,j) in product(ends, repeat=2):
            assert H[a][t] == H[b][z] == H[k][w]
            assert H[c][t] == H[d][z] and H[i][t] == H[j][w]
            for h,key in zip(hist, [(t,a,b,i,j),(t,c,d,i,j),(t,a,b,k),(t,c,d,a,k)]):
                h[key] += 1
            W += 1
    for h, bound in zip(hist, [4*m,4*m,4*m*m,4*m]):
        assert max(h.values(), default=0) <= bound
    assert W*n*m >= sum(len(words)**2 for words in pairs.values())**2
    stats["partial_arrays"] += 1
    stats["partial_collisions"] += W


def main():
    for n in range(1, 8):
        tables = [[[ (a+t)%n for t in range(n)] for a in range(n)]]
        if n in (2,4):
            tables.append([[a^t for t in range(n)] for a in range(n)])
        if n == 5:
            tables.append([list(map(int, row)) for row in
                           ["01234","10342","23401","34120","42013"]])
        for table in tables:
            for _ in range(6):
                full(table, [rng.choices((-1,1), k=n) for _ in range(n)])
        for _ in range(8):
            m = rng.randint(1,n)
            H = [[] for _ in range(m)]
            for t in range(n):
                for a, y in enumerate(rng.sample(range(n), m)):
                    H[a].append(y if H[a].count(y)<2 and rng.randrange(8) else None)
            partial(H)
    for n in range(1,25):
        for x, y, u, v in product(range(n+1), repeat=4):
            if x+y <= n and u+v <= n:
                assert 2*(x*u+y*v)+n*(min(x,v)+min(y,u)) <= n*(x+y+u+v)
                stats["scalar_tests"] += 1
    # In the deterministic four-vector comparison, the four identities
    # imply the product of their exterior signs would have to be both signs.
    for values in product((-1,1), repeat=8):
        a,b,i,k,U,V,P,Q = values
        assert not (a*U==i*P and b*U==i*Q and a*V==-k*P and b*V==k*Q)
        stats["sign_tests"] += 1
    print(dict(stats))


if __name__ == "__main__":
    main()
