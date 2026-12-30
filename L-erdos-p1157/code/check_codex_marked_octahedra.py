"""Finite accounting checks for marked-octahedra.md, not the limiting theorems."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles
from check_codex_pivots import partial_latin


def rects(n, D):
    table = {(x, z): y for x, y, z in D}
    assert len(table) == len(D)
    R = defaultdict(list)
    for x, u in table:
        for y in range(n):
            if (y, u) not in table:
                continue
            for w in range(n):
                if (y, w) in table and (x, w) in table:
                    R[table[y, u], table[y, w], table[x, u], table[x, w]].append((y, x, u, w))
    return R


def views(n, D, xy, xz, yz, stats):
    R = rects(n, D)
    total = sum(len(L)**2 for L in R.values())
    assert total == sum(len(L)**2 for L in rects(n, [(x, z, y) for x, y, z in D]).values())
    assert total <= n**5
    cols, rows = defaultdict(set), defaultdict(set)
    for (x, u), s in xz.items():
        for up in range(n):
            if (s, up) not in yz:
                continue
            xp = yz[s, up]
            for w in range(n):
                if (x, w) not in xz:
                    continue
                c = xz[x, w]
                if (xp, c) in xy:
                    rows[u, w, up, xy[xp,c]].add((x, s))
            for y in range(n):
                if (y,u) not in xz:
                    continue
                b = xz[y,u]
                if (b,up) in yz:
                    cols[x, y, xp, yz[b, up]].add((s, u))

    def test_lists(lists):
        loads = Counter()
        for L in lists.values():
            assert len({i for i,j in L}) == len(L) == len({j for i,j in L})
            loads.update(L)
        assert max(loads.values(), default=0) <= n**2
        assert sum(len(L)**2 for L in lists.values()) == total
        stats["matching lists"] += len(lists)
        stats["equality in load bound"] += sum(z == n*n for z in loads.values())

    test_lists(rows)
    test_lists(cols)
    first = sum((s,w) in yz for L in cols.values() for s,u in L for c,w in L)
    second = thinned = direct = 0
    for (_,w,_,_), L in rows.items():
        A = [(x,s) for x,s in L if (s,w) in yz]
        direct += len(A) * len(L)
        thinned += len(A)**2
        second += sum((x,s) in xy for y,s in A for x,b in A)
    assert direct == first and thinned * total >= first**2
    one = both = 0
    for (s,c,b,d), L in R.items():
        act = [r for r in L if (r[1],s) in xy and (s,r[3]) in yz]
        one += len(act) * len(L)
        both += len(act)**2
    assert one >= second and both * total >= one**2
    stats["ordered octahedra"] += total
    stats["both active"] += both
    return R, total


def audit(n, E, D, stats):
    tr, F, G, H = triangles(n, E)
    _, xy, xz, yz = triangles(n, D)
    R, total = views(n, D, xy, xz, yz, stats)
    arc_load = Counter()
    for (s,c,b,d), L in R.items():
        act = [(x,y,yz[s,w]) for y,x,u,w in L if (x,s) in xy and (s,w) in yz]
        for (x,y,z),(xp,yp,zp) in product(act, repeat=2):
            fail = 0
            for pos, (q,i,j,k,l) in enumerate(((b,x,y,xp,yp),(c,y,z,yp,zp),(d,x,z,xp,zp))):
                assert xy[i,q] == xy[j,s] and xy[k,q] == xy[l,s]
                arc_load[pos,s,q,i,j,k,l] += 1
                S = lambda r,u: (r,xy[u,s]) in G
                fail += S(i,k) == S(j,l)
                if S(i,l) == S(k,j) or S(i,k) == S(k,i) or S(j,l) == S(l,j):
                    continue
                for p,t in [(i,xy[l,s]),(k,xy[j,s])]:
                    assert all((p,jj) in xy and (jj,t) in yz for jj in (q,s))
                    assert (((yz[q,t],xy[p,s]) in G) == ((yz[s,t],xy[p,q]) in G)) == (S(i,k) == S(j,l))
                    stats["diamond checks"] += 1
            assert fail % 2 == 1
    assert max(arc_load.values(), default=0) <= n

    m = Counter()
    root_symbols = defaultdict(Counter)
    cells = set()
    for a,b,c,r,s,t in tr.values():
        if (r,b) not in xy:
            continue
        m[a,b,c] += 1
        if (a,s) not in xy:
            continue
        assert (a,b,s) not in cells
        cells.add((a,b,s))
        root_symbols[a,b][c] += 1
        for p in range(n):
            if (p,b) not in xy or (p,s) not in F:
                continue
            z = xy[p,b]
            assert (p,b,z) in D and (r,b,t) in D and (a,s,t) in D
            if ((p,c) in G) != ((r,F[p,s]) in G):
                assert (((p,c) in G) != ((a,z) in G)) == (((r,F[p,s]) in G) == ((a,z) in G))
                stats["prescribed path comparisons"] += 1
    # For every two symbols at a common (a,b), count losses of fresh activations.
    for (a,b), mult in root_symbols.items():
        A = {p for p in range(n) if (p,b) in xy}
        assert sum(mult.values()) <= n
        for c,d in product(mult,repeat=2):
            if c == d:
                continue
            active = [y for y in range(n) if H.get((y,c)) in A and H.get((y,d)) in A]
            err = sum(((p,v) in G) != ((a,xy[p,b]) in G) for p in A for v in (c,d))
            good = sum((H[y,c],d) in G and (H[y,d],c) in G for y in active)
            assert len(active) <= good + 2*err
            stats["symbol resamplings"] += mult[c]*mult[d]
    moment = sum(k*k for k in m.values())
    assert moment**4 <= n**6 * total * sum(len(L)**2 for L in rects(n, E).values())
    stats["positive single-mark moments"] += int(bool(moment))

    # Averages of the within-label biases, followed by the two Cauchy bounds.
    def f(x,s):
        return 2 * int((x,s) in F) - 1
    def h(s,t):
        return 2 * int((s,t) in H) - 1
    T = sum(sum(f(x,s)*h(s,xy[x,b]) for x in range(n) if (x,b) in xy)**2
            for b,s in product(range(n),repeat=2))
    M = 0
    for x,xp,s in product(range(n),repeat=3):
        M += sum(h(s,xy[x,b])*h(s,xy[xp,b]) for b in range(n)
                 if (x,b) in xy and (xp,b) in xy)**2
    assert T*T <= n**3*M
    P = rects(n, [(x,z,y) for x,y,z in D])
    assert M == sum(len(L)*sum(h(s,u)*h(s,v)*h(s,w)*h(s,z) for s in range(n))
                    for (u,v,w,z),L in P.items())
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(1157210)
    for n in (1, 2, 3):
        for E in partial_latin(n):
            audit(n, set(E), set(E), stats)
    for n in (4,5,7,8,11,13,16):
        for j in range(18):
            full = {(a,b,a ^ b if n in (4,8,16) else (a+b) % n)
                    for a,b in product(range(n),repeat=2)}
            E = {e for e in full if (j == 0 and n <= 8) or rng.random() < (.72 if j < 12 else .47)}
            D = {e for e in E if j == 0 or rng.random() < (.8 if j < 12 else .96)}
            audit(n, E, D, stats)
    assert stats['diamond checks'] and stats['prescribed path comparisons']
    print(dict(stats))


if __name__ == "__main__":
    main()
