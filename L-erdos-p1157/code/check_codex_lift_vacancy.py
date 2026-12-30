"""Check the exact remainders for the single-pivot identity in partial Latin lifts."""
from random import Random

rng = Random(1157654)


def shuffle(m):
    a = list(range(m))
    rng.shuffle(a)
    return a


def cyclic(n):
    return [[(i+j) % n for j in range(n)] for i in range(n)]


def nonassoc():
    # A switched intercalate, followed by arbitrary relabellings below.
    C = cyclic(8)
    for i in (0, 4):
        for j in (0, 4):
            C[i][j] ^= 4
    return C


def check(B, b, d):
    m = len(B)
    n = m*b
    I = range(n)
    perm = [shuffle(m) for _ in range(3)]
    base = [[perm[0][B[i][j]] for j in perm[1]] for i in perm[2]]
    row = {(base[i][j], j): i for j in range(m) for i in range(m)}
    x_at = {}
    F = [[-1]*n for _ in I]
    H = [[0]*n for _ in I]
    for i in range(m):
        for j in range(m):
            p, a, c = [shuffle(b) for _ in range(3)]
            for u in range(b):
                for v in range(b):
                    x, y = i*b+u, j*b+v
                    z = b*base[i][j]+p[(a[u]+c[v]) % b]
                    if rng.randrange(9) < d:
                        assert (y, z) not in x_at and H[x][z] == 0
                        x_at[y, z] = x
                        F[x][y] = 1
                        H[x][z] = 1
    # r uses denominator b, q denominator n. Every reported sum uses n^3 b^2.
    r = [[sum(F[x][y] for x in range(i*b, (i+1)*b)) for y in I] for i in range(m)]
    defect = linear = angle = remove = pairs = 0
    for (y, z), x in x_at.items():
        i = x//b
        for v in I:
            k = row[z//b, v//b]
            a = r[k][y]
            f = F[x][v]
            t = b*f-r[i][v]
            assert abs(t) == b-r[i][v]*f
            linear += a*t
            if (v, z) in x_at:
                u = x_at[v, z]
                assert k == u//b
                angle += b*a*(f+F[u][y])
                remove += a*r[i][v]
                pairs += 1
            else:
                cost = abs(t)*(b-a*f)
                assert cost >= 0
                defect += cost
    degree = sum(sum(H[x])*b*(b-F[x][v]*r[x//b][v]) for x in I for v in I)
    codegree = sum(sum(H[x][z] for x in I)**2 for z in I)*b*b
    assert codegree == pairs*b*b
    assert defect == degree-codegree-linear+angle-remove
    return len(x_at)*n, pairs, defect > 0, int(all((linear, angle, remove)))


if __name__ == "__main__":
    result = [check(B, b, d)
              for B in (cyclic(2), cyclic(5), nonassoc())
              for b in (1, 2, 4, 7)
              for d in range(10)]
    print("boards, first-edge samples, angles, positive defects, all three errors nonzero")
    print(len(result), *(sum(x) for x in zip(*result)))
