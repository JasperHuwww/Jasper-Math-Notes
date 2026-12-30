"""Finite checks for the two-block argument. Python 3.9+, standard library."""
from fractions import Fraction as Q
from random import Random

rng = Random(10851228)


def gram(matrix):
    return [[sum(x*y for x, y in zip(a, b)) for b in matrix] for a in matrix]


def tr(matrix):
    return list(zip(*matrix))


def total(matrix):
    return sum(map(sum, matrix))


def count_square(matrix):
    return sum(x*x for row in matrix for x in row)


def matrices():
    tests = 0
    for _ in range(500):
        n = rng.randrange(1, 13)
        labels = [i for i in range(rng.randrange(1, 9))
                  for _ in range(rng.randrange(1, 4))]
        b = len(labels)
        f = [[rng.randrange(11) for _ in range(n)] for _ in labels]
        # All masses have the same denominator. Work with the numerators.
        unit = max(1, max(sum(f[i][j] for i in range(b) if labels[i] == p)
                          for j in range(n) for p in set(labels)))
        mass = total(f)
        cap = max(map(sum, f))
        left, right = gram(f), gram(tr(f))
        energy = count_square(left)
        assert energy == count_square(right)
        assert mass**4 <= n**2 * b**2 * energy
        repeated = sum(left[i][j]**2 for i in range(b)
                       for j in range(b) if labels[i] == labels[j])
        assert repeated <= cap * mass * unit**2
        diagonal = sum(right[j][j]**2 for j in range(n))
        assert diagonal**2 <= b**2 * energy * unit**4
        for mat in (left, right):
            g = rng.randrange(1, 300)
            bad = [[rng.randint(0, min(g, x)) for x in row] for row in mat]
            loss = sum(x*y for r, s in zip(mat, bad) for x, y in zip(r, s))
            assert loss**2 <= total(bad)*g*energy
            if energy:
                assert any(x > 0 and y * energy <= loss * x
                           for r, s in zip(mat, bad) for x, y in zip(r, s))
            tests += sum(map(len, mat))
    return tests


def peel(graph, threshold):
    """Peel positive rows and columns. Record which fibers fired."""
    alive = set(graph)
    charged = {}
    while True:
        fibers = {}
        for edge in alive:
            for i in range(2):
                fibers.setdefault((i, edge[i]), set()).add(edge)
        small = [k for k in fibers if len(fibers[k]) < threshold]
        if not small:
            break
        chosen = rng.choice(small)
        assert chosen not in charged
        charged[chosen] = len(fibers[chosen])
        alive.difference_update(fibers[chosen])
    assert len(graph) == len(alive) + sum(charged.values())
    if alive:
        assert min(map(len, fibers.values())) >= threshold
        assert threshold * max(map(len, fibers.values())) <= len(alive)
    return alive


def core_tests():
    layers, atoms = 0, 0
    for _ in range(400):
        r = rng.randrange(2, 35)
        p = rng.random()
        graph = {(i, j) for i in range(r) for j in range(r) if rng.random() < p}
        s = 1
        while graph:
            new = peel(graph, 2*s)
            assert len(graph-new) <= 2*r*(2*s-1)
            assert new <= graph
            graph = new
            layers += 1
            s *= 2
        # A given connector can be an original gap at two pole contacts.
        # All off-pole endpoints in this role are distinct.
        for n in range(3, 26):
            circ = rng.sample(range(3*n), n)
            contacts = set(rng.sample(circ, 2))
            y = sorted(set(circ)-contacts)
            possible = [(v, x) for v in contacts for x in y
                        if (circ.index(x)-circ.index(v)) % n in (1, n-1)]
            assert len(possible) <= 4
            atoms += 1
    return layers, atoms


def exponents():
    # Coordinates are the exponents of X,k,d in the proof.
    def lin(*terms):
        return tuple(sum(Q(a)*v[i] for a, v in terms) for i in range(3))
    def dominates(a, b):
        return all(x >= y for x, y in zip(a, b))
    n, w, r, d = (9, 11, 0), (3, 4, 0), (1, 1, 0), (0, 0, 1)
    H, cap = (Q(7, 2), 4, 0), (6, 9, 0)
    M = lin((2, n), (1, d), (-2, r))
    G = lin((1, cap), (-2, r))
    h = lin((Q(5, 2), M), (-4, n), (-Q(1, 2), H), (-Q(1, 2), G))
    assert h == (Q(1, 4), Q(1, 2), Q(5, 2))
    assert dominates(lin((3, M), (-5, n)), h)
    assert dominates(lin((4, M), (-7, n)), h)
    m0 = lin((1, n), (4, d), (-3, r))
    points = lin((1, m0), (-1, H), (-1, r))
    circles = lin((1, m0), (-1, w), (-1, r))
    assert points == (Q(3, 2), 3, 4) and circles == (2, 3, 4)
    for scale in [points, circles, lin((Q(1, 3), points), (Q(1, 3), circles)),
                  lin((Q(5, 11), points), (Q(2, 11), circles))]:
        assert dominates(scale, h)
    assert Q(4, 5)-Q(4, 35) == Q(24, 35)
    # Check the two branches of the inverse bound on a grid in log space.
    checks = 0
    for i in range(61):
        for j in range(61):
            N, R = Q(i, 3), Q(j, 5)
            t = min(N, max((7*N+2*R)/11, (7*N+14*R)/23))
            v = max(t, (11*t + 12*min(t, R))/7 - 2*R)
            assert v == N
            if N <= 7*R/8:
                assert t == N
            checks += 1
    return checks


def four_turns():
    assert Q(995, 1000)-Q(61, 100)-(2-Q(61, 100))/4-Q(2, 100) == Q(7, 400)
    # Exponent vectors in X,k for the two orientation test.
    n, w, k, X, R = (9, 11), (3, 4), (0, 1), (1, 0), (1, 1)
    def lin(*terms):
        return tuple(sum(Q(a)*v[i] for a, v in terms) for i in range(2))
    t = lin((1, w), (1, k), (-Q(1, 4), n))
    terms = [lin((Q(2, 3), R), (-Q(2, 3), k), (-1, t)),
             lin((Q(2, 3), R), (-Q(1, 3), w), (-Q(1, 3), k), (-Q(1, 3), t)),
             lin((1, R), (Q(13, 100), n), (-1, w))]
    assert [-(1+2*x)/(2*y) for x, y in terms] == [Q(5, 27), -Q(1, 21), -Q(33, 157)]
    assert Q(5, 27)/(9+11*Q(5, 27)) == Q(5, 298)
    h = (1, 4)
    for r, H0 in [(R, (6, 9)), ((Q(2, 3), 1), (Q(16, 3), 9))]:
        assert lin((1, n), (2, r), (1, h), (-2, w), (-1, H0)) == (0, 0)
        assert all(x <= 0 for x in lin((1, w), (1, r), (1, h), (-1, H0)))
        assert all(x < 0 for x in lin((1, (Q(7, 2), 4)), (2, r),
                                      (Q(2, 5), h), (-1, H0)))
    return "reserve, three thresholds, two clipping scales"


if __name__ == "__main__":
    print("matrix entries", matrices())
    print("nested layers and cyclic contact tests", core_tests())
    print("inverse exponents", exponents())
    print("four-turn checks", four_turns())
