"""Enumerate perfect matchings with negative product at every distinct pair."""
from collections import Counter
from itertools import combinations


def paley(p):
    sq = {i*i % p for i in range(p)}
    return [[1]*(p+1)]+[[-1]+[1 if (j-i) % p in sq else -1 for j in range(p)]
                        for i in range(p)]


def double(H):
    n = len(H)
    return [row+row for row in H]+[[-H[j][i] for j in range(n)]+
                                    [H[j][i] for j in range(n)] for i in range(n)]


def matches(H):
    n = len(H)
    allbits = (1 << n)-1
    same = [[sum(1 << x for x in range(n) if H[i][x] == H[j][x])
             for j in range(n)] for i in range(n)]
    answer = [-1]*n
    def rec(remaining):
        if not remaining:
            yield tuple(answer)
            return
        i = min(remaining, key=lambda a: bin(remaining[a]).count("1"))
        pool = remaining[i]
        while pool:
            bit = pool & -pool
            pool ^= bit
            targets = {}
            for j, avail in remaining.items():
                if i == j:
                    continue
                z = same[i][j]
                cand = avail & (~z if bit & z else z)
                if not cand:
                    break
                targets[j] = cand
            else:
                answer[i] = bit.bit_length()-1
                yield from rec(targets)
    return list(rec({i: allbits for i in range(n)}))


def cycle_typ(p, q):
    n = len(p)
    left = set(range(n))
    sizes = []
    inv = [q.index(i) for i in range(n)]
    while left:
        j = next(iter(left))
        d = 0
        while j in left:
            left.remove(j)
            j = inv[p[j]]
            d += 1
        sizes.append(d)
    return tuple(sorted(sizes))


def extend(E, p, q, j, k):
    n = len(p)
    for i in range(n):
        b = 1 | (1 << (1+j*n+i)) | (1 << (1+k*n+i))
        a = q.index(p[i])
        b |= (1 << (1+j*n+a)) | (1 << (1+k*n+a))
        while b > 1:
            h = b.bit_length()
            if h in E:
                b ^= E[h]
            else:
                E[h] = b
                break
        if b == 1:
            return False
    return True


def solve(E, n):
    w = 1
    for h in sorted(E):
        if bin(w & E[h]).count("1") % 2:
            w |= 1 << (h-1)
    assert all(bin(w & s).count("1") % 2 == 0 for s in E.values())
    return [(w >> (1+i*n)) % (1 << n) for i in range(n)]


def search(H, modes=2, fixed=False, limit=20000):
    n = len(H)
    L = matches(H)
    inv = [tuple(p.index(i) for i in range(n)) for p in L]
    nb = [set() for _ in L]
    for i, j in combinations(range(len(L)), 2):
        c = cycle_typ(L[i], L[j])
        if min(c) >= 2 and (not modes or all(not (d % 2) for d in c)):
            nb[i].add(j)
            nb[j].add(i)
    print("order", n, "perms", len(L), "modes", modes, "degrees", Counter(map(len, nb)))
    hist = Counter()
    def rec(chosen, left, pool, systems):
        k = len(chosen)
        hist[k] += 1
        if not left:
            return [L[i] for i in chosen], [solve(E, n) for E in systems]
        if sum(hist.values()) > limit:
            raise RuntimeError("limit")
        candidates = min(([i for i in pool if L[i][0] == y] for y in left), key=len)
        if fixed and not k:
            candidates = [L.index(tuple(range(n)))]
        for j in candidates:
            ys = left-{L[j][0]}
            ps = pool & nb[j]
            if len(ps) < len(ys):
                continue
            if {L[i][0] for i in ps} != ys:
                continue
            mats = [dict(E) for E in systems]
            if not all(extend(mat, pr[i], pr[j], a, k)
                       for mat, pr in zip(mats, (L, inv))
                       for a, i in enumerate(chosen)):
                continue
            out = rec(chosen+[j], ys, ps, mats)
            if out is not None:
                return out
    out = rec([], set(range(n)), set(range(len(L))), [{} for _ in range(modes)])
    print(hist)
    return out




def board(masks):
    return [[-1 if (bits >> j) & 1 else 1 for j in range(len(masks))]
            for bits in masks]


def verify_list(H, p):
    n = len(H)
    assert sorted(p) == list(range(n))
    for i, j in combinations(range(n), 2):
        assert H[i][p[i]]*H[i][p[j]]*H[j][p[i]]*H[j][p[j]] == -1


def verify_cover(H, cover):
    lists, masks = cover
    n = len(H)
    base = [(i, s[i], z) for z,s in enumerate(lists) for i in range(n)]
    for a,b in combinations(range(3), 2):
        assert len({(e[a], e[b]) for e in base}) == n*n
    tests = [((0,1,2),H)]+[(orient, board(data)) for orient,data in
                             zip(((2,0,1),(2,1,0)), masks)]
    for (a,b,c),B in tests:
        for i,j in combinations(range(n), 2):
            assert not sum(x*y for x,y in zip(B[i],B[j]))
        for z in range(n):
            col = {e[a]:e[b] for e in base if e[c] == z}
            verify_list(B, tuple(col[i] for i in range(n)))
    # Explicit lifts, padding any untested sign boards by a constant.
    Y = board(masks[0]) if masks else [[1]*n]*n
    X = board(masks[1]) if len(masks)>1 else [[1]*n]*n
    cells = {}
    for i,j,z in base:
        for t in (1,-1):
            for a in (1,-1):
                for b in (1,-1):
                    for c in (1,-1):
                        e = ((i,a,b),(j,t*a*H[i][j],c),(z,t*b*Y[z][i],t*c*X[z][j]))
                        cells[e] = t
    N = 4*n
    assert len(cells) == N*N
    for (a,b,c) in ((0,1,2),(2,0,1),(2,1,0)):
        colours = {(e[a],e[b]):s for e,s in cells.items()}
        assert len(colours) == N*N
    for (a,b,c),_ in tests:
        buckets = {}
        for e,s in cells.items():
            buckets.setdefault((e[c],s),[]).append((e[a],e[b]))
        colours = {(e[a],e[b]):s for e,s in cells.items()}
        assert len(buckets) == 2*N
        for (_,s),L in buckets.items():
            assert len(L) == N//2
            for (i,j),(u,v) in combinations(L, 2):
                assert colours[i,v]!=s or colours[u,j]!=s
    return len(tests)*2*N*(N//2)*(N//2-1)//2


def check_cycles(H):
    n = len(H)
    L = matches(H)
    for p in L:
        verify_list(H, p)
    count = 0
    for p,q in combinations(L, 2):
        sizes = cycle_typ(p, q)
        assert len({k & -k for k in sizes}) == 1
        if n>4:
            assert all(m%2 == 0 for m in Counter(sizes).values())
        left = set(range(n))
        while left:
            cycle = []
            j = min(left)
            signs = [1]
            while j in left:
                left.remove(j)
                cycle.append(j)
                nxt = q.index(p[j])
                signs.append(signs[-1]*H[j][p[j]]*H[nxt][p[j]])
                j = nxt
            assert signs[-1] == (-1)**(len(cycle)-1)
            for a,b in combinations(range(len(cycle)), 2):
                x,y = cycle[a], cycle[b]
                assert signs[a]*signs[b]*H[x][q[y]]*H[y][q[y]] == (-1)**(b-a-1)
            count += 1
    return count


if __name__ == "__main__":
    total = cycles = 0
    for H,d in ((paley(3),2),(paley(7),2),(paley(11),0),(double(paley(7)),1)):
        cycles += check_cycles(H)
        out = search(H, d)
        assert out is not None
        total += verify_cover(H, out)
        print("cover",len(H),d+1, "row masks",out[1])
        if d<2:
            assert search(H,d+1) is None
    print("relative cycles", cycles, "lift comparisons", total)
