"""Exact Cauchy and clipping budgets of centre-bands, Section 5."""
from itertools import product
from random import Random


def bounded_vectors(n, rng):
    # All entries in units of 1/4. Both marginal mean squares <= 1.
    A = [[0]*n for _ in range(n)]
    for _ in range(4*n*n):
        i, j = rng.randrange(n), rng.randrange(n)
        old = A[i][j]
        x = rng.choice((-1, 1)) * rng.randrange(1, 1+int(4*n**.5))
        diff = x*x-old*old
        if sum(a*a for a in A[i])+diff > n*16:
            continue
        if sum(a[j]**2 for a in A)+diff <= n*16:
            A[i][j] = x
    assert max(sum(a*a for a in row) for row in A) <= n*16
    assert max(sum(a*a for a in row) for row in zip(*A)) <= n*16
    return A


def check():
    rng = Random(741262)
    boards = rect = cases = nonzero = losses = 0
    for n in range(2, 9):
        R = range(n)
        for _ in range(6):
            boards += 1
            A, B = [bounded_vectors(n, rng) for _ in range(2)]
            signs = lambda: [[rng.choice((-1, 1)) for _ in R] for _ in R]
            g, w = signs(), signs()
            shifts = list(R)
            rng.shuffle(shifts)
            cell = {(x, b): (x+shifts[b]) % n for x, b in product(R, repeat=2)
                    if rng.randrange(4)}
            terms = [(x, cell[p, s], t, s, w[b][s]*g[p][t])
                     for (x, b), t in cell.items() for p, s in cell if (p, b) in cell]
            rectangles = [(t, cell[y, b], cell[x, a], u)
                          for (x, b), t in cell.items() for (y, a), u in cell.items()
                          if (x, a) in cell and (y, b) in cell]
            rect += len(rectangles)
            def value(V):
                return sum(sgn*A[x][u]*V[t][s] for x, u, t, s, sgn in terms)
            total = value(B)
            budget = 0
            for a in (1, 2, 4, 8, 16):
                V = [[min(a, max(-a, e)) for e in row] for row in B]
                cost = sum(abs(B[i][j]-V[i][j]) for i, j in product(R, repeat=2))
                budget += cost*a
                val = value(V)
                assert abs(total-val) <= 4*cost*n*n
                box = error = 0
                for t, u, v, z in rectangles:
                    others = [V[u][s]*V[v][s]*V[z][s] for s in R]
                    q = sum(V[t][s]*others[s] for s in R)
                    changed = sum(B[t][s]*others[s] for s in R)
                    box += abs(q)
                    error += abs(q-changed)
                # (val/(16*n^4))^4 <= box/(4^4*n^5).
                assert val**4 <= box*4**4*n**11
                assert error <= cost*a*16*n**3
                cases += 1
                nonzero += val != 0
                losses += error != 0
            assert budget <= 2*16*n*n
    print("Boards, rectangles, clips, nonzero tests, changed boxes:",
          boards, rect, cases, nonzero, losses)


if __name__ == "__main__":
    check()
