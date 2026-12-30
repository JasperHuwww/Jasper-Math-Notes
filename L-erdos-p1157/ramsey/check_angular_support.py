"""Exact finite checks for angular-support.md, retaining every defect term."""
from collections import Counter
from itertools import product
from random import Random

from check_local_completion import boards

rng = Random(1157331)
stats = Counter()


def check(n, E, graph):
    R = range(n)
    pairs = list(product(R, repeat=2))
    P = {(s, t): x for (x, s), t in E.items()}
    M = {(x, t): s for (x, s), t in E.items()}
    real = sorted((p, b, z) for (p, b), z in E.items())
    cells = [(e, s) for e in real for s in R]
    left = {x: rng.randrange(2) for x in pairs}
    right = {x: rng.randrange(2) for x in pairs}
    left_boundary = right_boundary = 0
    F = lambda p, b: int((p, b) in E)
    H = lambda s, z: int((s, z) in P)
    G = lambda p, z: int((p, z) in M)
    f = lambda p, b: 2*F(p, b)-1
    h = lambda s, z: 2*H(s, z)-1
    total_moves = 0
    V = {x: rng.randrange(8) for x in pairs}
    degree, images = Counter(), Counter()
    direct_energy = 0
    for (p, b, z), s in cells:
        if H(s, z):
            a = P[s, z]
            left_boundary += abs(left[p, s]-left[a, b])
            degree[p, s] += 1
            images[p, s] += V[a, b]
            direct_energy += (V[p, s]+V[a, b])**2
            total_moves += 1
        if F(p, s):
            c = E[p, s]
            right_boundary += abs(right[z, s]-right[c, b])
    assert direct_energy == 2*sum(
        V[x]*(degree[x]*V[x]+images[x]) for x in pairs)
    stats["signed energy steps"] += total_moves

    def triangle(e, s):
        p, b, z = e
        if not (F(p, s) and H(s, z)):
            return None
        a, c = P[s, z], E[p, s]
        if F(a, b) or H(b, c) or G(a, c):
            return None
        return a, c

    T, Q, W, marked = {}, {}, Counter(), Counter()
    defects = angle = 0
    for e, s in cells:
        p, b, z = e
        Q[e, s] = left[p, s]*right[z, s]
        tip = triangle(e, s)
        if tip is None:
            angle += F(p, s)*H(s, z)
            T[e, s] = 0
        else:
            a, c = tip
            T[e, s] = left[a, b]*right[c, b]
            if (b, s) in graph:
                marked[b, s] += 1
                for x in R:
                    if F(x, b) and G(x, c) != G(a, E[x, b]):
                        W[(x, b, E[x, b]), s] += 1
        defects += abs(T[e, s] - Q[e, s]*F(p, s)*H(s, z))
    assert defects <= angle+left_boundary+right_boundary
    stats["marked tests"] += len(cells)
    common = {(b, s): sum(H(b, t)*H(s, t) for t in R) for b, s in pairs}
    assert all(marked[x] <= common[x] for x in pairs)
    for (p, b, z), s in cells:
        assert W[(p, b, z), s] <= marked[b, s]
    for trial in range(4):
        u = {e: rng.randrange(4) for e in real}
        v = {s: rng.randrange(4) for s in R}
        hist = Counter()
        corr = [0]*4
        lhs = leakage = codeg = transfer = 0
        for e, s in cells:
            p, b, z = e
            weight = u[e]*v[s]
            x, y = f(p, s), h(s, z)
            m = Q[e, s]*weight
            hist[x, y] += m
            for i, chi in enumerate((1, x, y, x*y)):
                corr[i] += m*chi
            lhs += weight*(4*W[e, s]-n*T[e, s])
            if not (Q[e, s] and x == y == -1):
                leakage += weight*4*W[e, s]
            else:
                codeg += weight*max(0, 4*common[b, s]-n)
            transfer += weight*n*abs(Q[e, s]*int(x == y == 1)-T[e, s])
        for x, y in product((-1, 1), repeat=2):
            assert 4*hist[x, y] == corr[0]+x*corr[1]+y*corr[2]+x*y*corr[3]
            stats["character counts"] += 1
        assert 2*lhs <= 2*(leakage+codeg+transfer)-n*(corr[1]+corr[2])
        stats["one-sided comparisons"] += 1

    # Charge all missing boundary terms in a finite discounted sum.
    V = Counter()
    seed = Counter()
    for e, s in cells:
        seed[e[0], s] += W[e, s]
    for j in range(5):
        old = V
        V = Counter({x: (2*n)**j*seed[x] for x in pairs})
        for (p, b, z), s in cells:
            if H(s, z):
                V[p, s] += old[P[s, z], b]
    # S is the unnormalized move sum. The fifth-order endpoint S^5 seed
    # remains when this finite polynomial is used instead of the resolvent.
    last = seed
    for _ in range(5):
        old = last
        last = Counter()
        for (p, b, z), s in cells:
            if H(s, z):
                last[p, s] += old[P[s, z], b]
    for t in (0, n, 2*n*n):
        cutoff = t*(2*n)**4
        boundary = reverse = next_mass = low_mass = 0
        for (p, b, z), s in cells:
            if H(s, z):
                v0, v1 = V[p, s], V[P[s, z], b]
                boundary += int(v0 <= cutoff < v1)
                reverse += int(v1 <= cutoff < v0)
                if v0 <= cutoff:
                    next_mass += v1
        low_mass = sum(v for v in V.values() if v <= cutoff)
        assert boundary == reverse
        endpoint = sum(last[x] for x in pairs if V[x] <= cutoff)
        source = sum(seed[x] for x in pairs if V[x] <= cutoff)
        assert next_mass == 2*n*low_mass-(2*n)**5*source+endpoint
        assert (cutoff+1)*boundary <= next_mass <= 2*n*low_mass+endpoint
        stats["nonzero endpoints"] += int(bool(endpoint))
        stats["support boundaries"] += 1
    stats["boards"] += 1


if __name__ == "__main__":
    for data in boards():
        check(*data)
    print(dict(stats))
