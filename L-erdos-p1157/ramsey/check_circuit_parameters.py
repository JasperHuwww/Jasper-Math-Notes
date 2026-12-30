"""UT4 tests of long-circuit.md, seed 11571035.

Use first, second and third superdiagonals as coordinates. Replace free
ordered lifts by additive first diagonals, free kernel and central shifts
in X. This is a separate concrete model. Evaluate only the active faces,
using exact subset differences for their corrections. No field division.
"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from random import Random

from check_long_circuit import masks, bits, n, vec, det, diff, sums, prefix

rng = Random(11571035)
stats = Counter()
r = [tuple(a*b for a, b in product(vec(x, 4), vec(y, 5)))
     for x in masks for y in bits]+[(0,)*20]
K = [tuple(x-y for x, y in zip(r[i+1], r[(i-1) % n])) for i in range(n)]
O = (0, 0)
zeros = (0,)*n
unit = (0,)*6


def mul(a, b, q):
    i, j, k, l, m, o = a
    u, v, w, x, y, z = b
    return ((i+u) % q, (j+v) % q, (k+w) % q,
            (l+x+i*v) % q, (m+y+j*w) % q, (o+z+i*y+l*w) % q)


def inv(a, q):
    i, j, k, l, m, o = a
    return (-i % q, -j % q, -k % q, (i*j-l) % q, (j*k-m) % q,
            (i*m+l*k-i*j*k-o) % q)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def combine(arrays, q, signs=None):
    if signs is None:
        return tuple(sum(t) % q for t in zip(*arrays))
    return tuple(dot(signs, t) % q for t in zip(*arrays))


def inverse(A):
    m = len(A)
    W = [[Fraction(x) for x in row]+[Fraction(i == j) for j in range(m)]
         for i, row in enumerate(A)]
    for j in range(m):
        k = next(i for i in range(j, m) if W[i][j])
        W[k], W[j] = W[j], W[k]
        W[j] = [x/W[j][j] for x in W[j]]
        for i in range(m):
            if i != j and W[i][j]:
                W[i] = [x-W[i][j]*y for x, y in zip(W[i], W[j])]
    assert all(x.denominator == 1 for row in W for x in row)
    return [[int(x) for x in row[m:]] for row in W]


@lru_cache(None)
def pivots(tiles):
    I = [31*h+i for h in tiles for i in range(1, 6)]
    A = list(zip(*(K[i] for i in I)))
    B = inverse(A)
    assert all(dot(x, y) == (i == j) for i, x in enumerate(B)
               for j, y in enumerate(zip(*A)))
    return I, B


def restore(x, q, pins=(), reverse=None):
    if reverse is None:
        usable = [h for h in range(15) if not any(31*h < i < 31*h+31 for i in pins)]
        tiles = next(t for t in combinations(usable, 4)
                     if abs(det([vec(masks[h], 4) for h in t])) == 1)
    else:
        tiles = (0, 1, 2, 3) if reverse else (11, 12, 13, 14)
    I, B = pivots(tiles)
    assert not set(I).intersection(pins)
    residue = [dot(v, x) for v in zip(*K)]
    for i, row in zip(I, B):
        x[i] = (x[i]-dot(row, residue)) % q
    assert all(dot(v, x) % q == 0 for v in zip(*K))
    return tuple(a % q for a in x)


def parameter(q):
    # z and w are represented by their full lists with zero at vertex 0.
    return ([tuple(rng.choices(range(q), k=20)) for _ in range(3)],
            [restore([0]+rng.choices(range(q), k=n-1), q) for _ in range(2)],
            tuple([0]+rng.choices(range(q), k=n-1)))


def projected(t):
    return tuple(tuple(dot(row, v) for row in r) for v in t)


def consecutive(e):
    s, t = e
    if abs(s-t) == n-1:
        s, t = s or n, t or n
    assert abs(s-t) == 1
    return s, t


def J(i, s, a, b, S):
    return ((i-s) % 2)*S[i] - (a[s]-(-1 if (i-s) % 2 else 1)*a[i])*b[i]


def loop_correction(e, A, B):
    s, _ = consecutive(e)
    a, c = A
    b, d = B
    S = prefix(x*y for x, y in zip(sums(a), diff(d)))
    T = prefix(x*y for x, y in zip(sums(c), diff(b)))
    return [J(i, s, a, d, S)+b[i]*(c[i]-c[s])-J(i, s, c, b, T)
            for i in range(n)]


def fields(e, a):
    s, t = e
    return ([x-a[s] for x in a], [l-a[s]-a[t] for l in sums(a)])


def sum2(e, f, A, B):
    U = fields(e, A[0])[1]
    V = fields(f, B[0])[1]
    return prefix(x*y+z*w for x, y, z, w in zip(U, diff(B[1]), V, diff(A[1])))


def initial_motion(e, f, G, q, kernel):
    # G is the residual X+Y before changing the starts.
    rows, cols = {e[0], f[0]}, {e[1], f[1]}
    double = rows & cols
    total = (-G[min(double)]) % q if double else 0
    assert all((total+G[i]) % q == 0 for i in double)
    Z = [0]*n
    for i in cols:
        Z[i] = (total+G[i]) % q
    if kernel:
        Z = restore(Z, q, rows | cols)
    return tuple(Z), total


def dual_correction(e, f, A, B, Z, H, q, loop_first, backwards=False):
    # Both ordinary faces hit v. Solve for every loop direction
    # simultaneously by using unit increments in the unrolled prefix.
    double = {e[0], f[0]} & {e[1], f[1]}
    if not double or 0 in double:
        return Z
    v = min(double)
    rev = 2*v > n
    def reverse(z):
        return [z[0]]+list(z[1:n][::-1])+[z[0]]
    def revface(g):
        return tuple(-i % n for i in g)
    if rev:
        return tuple(reverse(dual_correction(revface(e), revface(f),
                     tuple(a[::-1] for a in A), tuple(a[::-1] for a in B),
                     reverse(Z), reverse(H), q, loop_first, True))[:n])
    assert 1 <= v <= n//2
    # J_i depends only on the increments of b before i. Use a step
    # starting just after k, summing the mixed coefficient at vertex v.
    s, _ = consecutive(e)
    t, _ = consecutive(f)
    a, c = A
    u, w = B
    ax, al = fields(e, a)
    ux, ul = fields(f, u)
    cx, cl = fields(e, c)
    wx, wl = fields(f, w)
    la, lu, lc, lw = map(sums, (a, u, c, w))
    dc, dw = diff(c), diff(w)
    coeff = []
    for k in range(v):
        if not loop_first:
            value = (Z[k+1]+Z[k]-H[k]-al[k]*wx[k+1]-ul[k]*cx[k+1])
            C0 = D0 = 0
            for i in range(k, v):
                j = i+1
                C1 = (j-s) % 2*lc[k]-c[s]+(-1 if (j-s) % 2 else 1)*c[j]
                D1 = (j-t) % 2*lw[k]-w[t]+(-1 if (j-t) % 2 else 1)*w[j]
                value += al[i]*(D1-D0)+ul[i]*(C1-C0)
                C0, D0 = C1, D1
        else:
            value = 0
            C0 = D0 = He = Hf = 0
            for i in range(k, v):
                j = i+1
                l = 1 if i == k else 2
                C1 = ax[j]-((j-s) % 2*la[k]-a[s]+(-1 if (j-s) % 2 else 1)*a[j])
                D1 = ux[j]-((j-t) % 2*lu[k]-u[t]+(-1 if (j-t) % 2 else 1)*u[j])
                value += (l*(Z[j]-Z[i])+(C0+C1-He-l*ax[j])*dw[i]
                          +(D0+D1-Hf-l*ux[j])*dc[i])
                He += l*(a[j]-a[i])
                Hf += l*(u[j]-u[i])
                C0, D0 = C1, D1
            value = -value
        coeff.append(value % q)
    pins = set(e+f)
    if v-1 in pins:
        assert not coeff[-1], (q,e,f,v,loop_first,backwards,coeff[-1])
    motion = [0]*n
    for k in range(v-1, -1, -1):
        motion[k] = (-coeff[k]-motion[k+1]) % q
    assert all(not motion[i] for i in pins)
    if backwards:
        corrected = restore(reverse(motion)[:n], q, {-i % n for i in pins}, True)
        motion = reverse(corrected)[:n]
    else:
        motion = restore(motion, q, pins, False)
    stats["two-face adjustments"] += 1
    return combine((Z, motion), q)



def initial(roles, data, L, ext, q):
    x, y = ext
    F = [combine([data[e][0][j] for e in roles]+[(0,)*20], q) for j in range(3)]
    p = projected(F)
    X, U = [], []
    y0 = []
    for j in range(3):
        a = (x[j]-sum(L[e][j][e[0]] for e in roles)) % q
        b = (y[j]+sum(L[e][j][e[1]] for e in roles)) % q
        X.append([(a+v) % q for v in p[j]])
        U.append([(a-b+v) % q for v in sums(p[j])])
        y0.append(b)
    G = [prefix(a*b for a, b in zip(U[j], diff(X[j+1]))) for j in (0, 1)]
    return F, X, U, y0, G


def motion(e, f, L, q):
    out = []
    for j in range(2):
        A, B = L[e][j:j+2], L[f][j:j+2]
        G = sum2(e, f, A, B)
        if O in (e, f):
            z = (loop_correction(f, B, A) if e == O else loop_correction(e, A, B))
            z, total = tuple(a % q for a in z), 0
            assert not z[0] and all(dot(v, z) % q == 0 for v in zip(*K))
        else:
            z, total = initial_motion(e, f, G, q, True)
            H = [v+total for v in G]
            z = dual_correction(e, f, A, B, z, H, q, j == 1)
        assert all(z[s] == 0 and (G[t]+total-z[t]) % q == 0 for s, t in (e, f))
        out.append((z, total))
    return out


def subsets(roles, cap=3):
    return [s for k in range(min(len(roles), cap)+1) for s in combinations(roles, k)]


def solve(data, ext, q):
    roles = tuple(data)
    L = {e: projected(data[e][0]) for e in roles}
    x, y = ext
    pair = {(e, f): motion(e, f, L, q) for e, f in combinations(roles, 2)}
    single = {e: initial((e,), data, L, ext, q)[4] for e in roles}
    top = {}
    Ztop = [[x[-1]]*n]
    top_total = x[-1]+y[-1]
    sub = subsets(roles)
    for S in sub+([roles] if len(roles) > 3 else []):
        F, X, U, y0, G = initial(S, data, L, ext, q)
        H = []
        for j in (0, 1):
            Zlist = [[x[3+j]]*n]
            b = y[3+j]
            for e in S:
                z = data[e][1][j]
                s, t = e
                Zlist.append([a-z[s] for a in z])
                b += z[t]-single[e][j][t]
            for e, f in combinations(S, 2):
                z, total = pair[e, f][j]
                Zlist.append(z)
                b += total-z[0]
            Z = combine(Zlist, q)
            X.append(Z+Z[:1])
            y0.append(b % q)
            H.append([(v+Z[0]+b) % q for v in G[j]])
        # X14 + Y14 by the matched equations.
        B = prefix(U[0][i]*(X[4][i+1]-X[4][i])+
                   (X[3][i]+X[3][i+1]-H[0][i]-U[0][i]*X[1][i+1])*
                   (X[2][i+1]-X[2][i]) for i in range(n))
        assert not B[-1] % q and all(h[-1] == h[0] for h in H)
        g = combine([B[:n]]+[top[T] for T in subsets(S) if T != S], q,
                    [1]+[-1 for T in subsets(S) if T != S])
        if len(S) > 3:
            assert not any(g)
            continue
        top[S] = g
        if not S:
            continue
        if len(S) == 1:
            s, t = S[0]
            w = data[S[0]][2]
            Ztop.append([a-w[s] for a in w])
            top_total += w[t]-w[s]-g[t]
        else:
            rows, cols = {e[0] for e in S}, {e[1] for e in S}
            dual = rows & cols
            total = (-g[min(dual)]) % q if dual else 0
            assert all((total+g[i]) % q == 0 for i in dual), (q, S, dual)
            if len(dual) >= 2 and len(S) == 3:
                stats["triple comparisons"] += 1
            Ztop.append([(total+g[i]) % q if i in cols else 0 for i in range(n)])
            top_total += total
    V = combine(Ztop, q)
    X.append(V+V[:1])
    y0.append((top_total-V[0]) % q)
    rows = list(zip(*X))
    cols = [tuple(y0)]
    for i in range(n):
        step = mul(inv(rows[i], q), rows[i+1], q)
        col = mul(cols[i], inv(step, q), q)
        assert mul(rows[i], inv(col, q), q) == mul(rows[i+1], inv(cols[i], q), q)
        assert all((col[3+j]+rows[i+1][3+j]-H[j][i+1]) % q == 0 for j in (0, 1))
        assert not (col[5]+rows[i+1][5]-top_total-B[i+1]) % q
        cols.append(col)
    assert rows[-1] == rows[0] and cols[-1] == cols[0]
    Zout, Wout = [tuple((a-z[0]) % q for a in z[:-1]) for z in X[3:5]], \
        tuple((a-X[5][0]) % q for a in X[5][:-1])
    assert all(not dot(v, z) % q for z in Zout for v in zip(*K))
    stats["closures"] += 1
    stats["edges"] += n
    return (F, Zout, Wout), rows, cols


def recover(roles, data, ext, q, target):
    e = roles[0]
    t = [combine([target[0][j]]+[data[f][0][j] for f in roles[1:]], q,
                 [1]+[-1]*(len(roles)-1)) for j in range(3)]
    temp = dict(data)
    temp[e] = t, (zeros, zeros), zeros
    out = solve(temp, ext, q)[0]
    z = [combine((a, b), q, (1, -1)) for a, b in zip(target[1], out[1])]
    temp[e] = t, z, zeros
    w = combine((target[2], solve(temp, ext, q)[0][2]), q, (1, -1))
    temp[e] = t, z, w
    out, X, Y = solve(temp, ext, q)
    assert out == target
    return temp[e], X, Y


def test(roles, q):
    ext = [tuple(rng.choices(range(q), k=6)) for _ in range(2)]
    data = {e: parameter(q) for e in roles}
    out, X, Y = solve(data, ext, q)
    for e in roles:
        smaller = {f: data[f] for f in roles if f != e}
        _, A, B = solve(smaller, ext, q)
        s, t = e
        assert A[s] == X[s] and B[t] == Y[t], (e, roles, q)
        stats["omissions"] += 1
    found, _, _ = recover(roles, data, ext, q, out)
    assert found == data[roles[0]]
    zero = ([(0,)*20]*3, [zeros]*2, zeros)
    _, A, B = recover(roles, data, ext, q, zero)
    assert len(set(A)) == len(set(B)) == 1
    stats["recoveries"] += 1
    stats["root completions"] += 1


def run(moduli=(2, 3, 4, 5, 8, 9)):
    for q in moduli:
        for i, v in enumerate([1, 2, 31, 86, 232, 233, 338, n-2, n-1]):
            u, w = v-1, (v+1) % n
            A, B, C = (v, u), (v, w), (u, v)
            D = (w, v)
            roles = [(A, D, O), (C, B, O), (A, C, O),
                     (D, B, A, O), (B, (w, (w+1) % n), C, O)][i % 5]
            k = (i+q) % len(roles)
            test(roles[k:]+roles[:k], q)
        test(((0, n-1), (n-1, 0), (1, 0), O), q)
        test(((2, 1), (n-2, n-1), (211, 210), O), q)
        print(q, dict(stats), flush=True)


if __name__ == "__main__":
    run()
