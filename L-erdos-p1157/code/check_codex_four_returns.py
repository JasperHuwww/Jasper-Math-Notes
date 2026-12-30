"""Finite incidence, sign and load checks. Does not verify asymptotic removal."""
from collections import Counter
from itertools import permutations
from random import Random
from check_codex_star_orbits import T, H


def test(n, flip, rng):
    v = range(n)
    # X by D, labels in Y. Reverse the two sides in half the tests.
    m = [list(T[a][:n]) for a in v]
    t = [[m[a].index(d) for d in v] for a in v]
    if flip:
        m, t = t, m
    sign = [[H[d][x] if flip else H[x][d] for d in v] for x in v]
    lab = [[next(a for a in v if m[a][x] == d) for d in v] for x in v]
    for a, x, y in permutations(v, 3):
        assert m[a][x] != m[a][y]
    for a in v:
        for x, y in permutations(v, 2):
            z, u = m[a][x], m[a][y]
            assert sign[x][z]*sign[x][u]*sign[y][z]*sign[y][u] == -1

    def path(x, side, w):
        pos, h = [x], 1
        for a in w:
            y = (t if side else m)[a][x]
            h *= sign[y][x] if side else sign[x][y]
            side ^= 1
            x = y
            pos.append(y)
        return pos, h

    def inter(x, a, s):
        return a != s and m[s][t[a][m[s][x]]] == m[a][x]

    hot = [{s for s in v if all(inter(x, a, s) for x in v)} for a in v]
    hist, counts = Counter(), Counter()
    seen = [set() for _ in range(6)]
    for w in permutations(v, 4):
        a,b,c,d = w
        rows = [path(i, 0, w) for i in v]
        cols = [path(i, 1, w) for i in v]
        fixed = [i for i in v if rows[i][0][4] == i]
        other = [i for i in v if cols[i][0][4] == i]
        k, l = len(fixed), len(other)
        hist[k,l] += 1
        assert max(k,l) <= n/2 + 8
        if min(k,l) > 8:
            assert k+l <= n
        for x in fixed:
            xx, ux = rows[x]
            _, z, r, h, _ = xx
            assert lab[x][h] == d and lab[r][z] == b and lab[r][h] == c
            yy, vz = cols[z]
            y = yy[4]
            assert sign[x][z]*sign[x][y] == -ux*vz
            assert [i for i in range(4) if xx[i] == yy[i+1]] == [0]
            counts["roots"] += 1
            # The fixed-middle local test must carry the signed root.
            for s in hot[b] & hot[c]:
                if inter(x,a,s) and inter(x,d,s):
                    col = m[s][x]
                    assert cols[col][0][4] == col and cols[col][1] == ux
                    counts["local"] += 1
                    if s not in hot[a] or s not in hot[d]:
                        counts["extra_local"] += 1
            if cols[y][0][4] != z:
                continue
            pp, vp = path(z, 1, w+w)
            rr, ur = path(x, 0, w+w)
            assert ur == 1
            hit = [i for i in range(8) if rr[i] == pp[i+1]]
            if vp == 1:
                assert hit == [0,4] and y == z and ux == -vz
                counts["positive"] += 1
            else:
                assert hit == [0] and y != z
                counts["negative"] += 1
            expected = [(t[b][m[a][x]],m[b][x]),(t[c][m[b][x]],m[d][x]),
                        (x,m[d][t[c][m[b][x]]]),(t[b][m[c][t[d][z]]],z),
                        (t[c][m[d][x]],m[c][t[d][m[a][x]]]),(t[d][m[a][x]],m[d][x])]
            for j, pair in enumerate(((b,c),(c,d),(c,d),(b,c),(c,d),(c,d))):
                i = j+2
                pos = (pp[i],rr[i]) if i%2 else (rr[i],pp[i])
                assert pos == expected[j]
                assert (pos,pair) not in seen[j]
                seen[j].add((pos,pair))
                counts["loads"] += 1
        # The paired-word equation on a sample of unrelated pairs.
        i, j = rng.randrange(n), rng.randrange(n)
        p, u = rows[i]
        q, f = cols[j]
        s = sum(p[h] == q[h+1] for h in range(4))
        assert sign[p[4]][q[4]] == u*f*sign[i][j]*(-1)**s
    if n == 16:
        assert hist[16,4] == 336 and hist[4,16] == 336
    print(n, "transpose" if flip else "original", dict(counts))
    # Independently tally local-helper (8)-(9) products on deleted boards.
    for _ in range(8):
        mask = [[rng.randrange(4) != 0 for z in v] for x in v]
        M = [[mask[x][z] and rng.randrange(3) != 0 for z in v] for x in v]
        s = rng.randrange(n)
        def local(x,z):
            a = lab[x][z]
            u = m[s][x]
            y = t[s][z]
            return inter(x,a,s) and mask[x][z] and mask[x][u] and mask[y][z] and mask[y][u]
        N = [[int(M[x][z] and local(x,z)) for z in v] for x in v]
        G = {a for a in v if sum(local(x,m[a][x]) for x in v)*4 >= n}
        R = [[int(M[x][z] and lab[x][z] in G) for z in v] for x in v]
        U = V = C = UU = VV = CC = 0
        for x in v:
            for y in v:
                e = sum(N[x][z]*R[y][z] for z in v)
                c = sum(M[x][z]*M[y][z] for z in v)
                U += e*e
                V += e*c
                C += c*c
                for z in v:
                    for h in v:
                        if M[x][z] and M[x][h] and M[y][z] and M[y][h]:
                            b = local(x,z) and lab[y][z] in G
                            CC += 1
                            VV += b
                            UU += b and local(x,h) and lab[y][h] in G
        assert (U,V,C) == (UU,VV,CC) and V*V <= U*C


if __name__ == "__main__":
    rng = Random(720)
    for n in (4,8,16):
        for flip in (False,True):
            test(n, flip, rng)
