"""Exact finite checks for letter-curves.md and algebraic-lifts.md.

This checks the finite identities, not the geometric monodromy assertions.
"""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(1157406)
stats = Counter()


class Field:
    """Polynomial basis with the two displayed reduction rules."""
    def __init__(self, p, k):
        self.p, self.k = p, k
        self.q = p**k
        self.S = range(1, self.q)

        def digits(v):
            return [(v // p**i) % p for i in range(k)]
        def number(ds):
            return sum((c % p)*p**i for i, c in enumerate(ds))
        def times(x, y):
            a = [0]*(2*k)
            for i, u in enumerate(digits(x)):
                for j, v in enumerate(digits(y)):
                    a[i+j] += u*v
            for i in reversed(range(k, 2*k)):
                # Both polynomials are X^k-X-1 in the indicated field.
                a[i-k] += a[i]
                a[i-k+1] += a[i]
            return number(a[:k])

        self.mul = [[times(x, y) for y in range(self.q)] for x in range(self.q)]
        self.sub = [[number([a-b for a, b in zip(digits(x), digits(y))])
                     for y in range(self.q)] for x in range(self.q)]
        assert all(sorted(self.mul[x]) == list(range(self.q)) for x in self.S)

    def power(self, x, n):
        out = 1
        for _ in range(n % (self.q-1)):
            out = self.mul[out][x]
        return out

    def table(self, i, j):
        P, Q = self.p**i, self.p**j
        forbidden = {self.mul[self.power(x, P-1)][self.power(y, Q-1)]
                     for x in self.S for y in self.S}
        c = rng.choice(sorted(set(self.S)-forbidden))
        row, col = {}, {}
        for x, y in product(self.S, repeat=2):
            z = self.mul[x][y]
            w = self.mul[self.power(x, P)][self.power(y, Q)]
            s = self.sub[z][self.mul[c][w]]
            assert s and (s, x) not in row and (s, y) not in col
            row[s, x], col[s, y] = y, x
        deck = [x for x in self.S if self.power(x, Q//P-1) == 1]
        bad = {(x, self.mul[x][d]) for x in self.S for d in deck}
        for s in self.S:
            for x, y in bad:
                assert (row[s, x], row[s, y]) in bad
        return row, col, bad


def box(rows, n):
    # Rows of a sign matrix as bit strings. Count with repeated coordinates.
    return sum((n-2*bin(a ^ b).count("1"))**2 for a in rows for b in rows)


def test_field(F, menu):
    S = F.S
    n = len(S)
    for pair1, pair2 in product(menu, repeat=2):
        R, Ri, bad = F.table(*pair1)
        C, Ci, bad2 = F.table(*pair2)
        # A union of two algebraic graphs, including a Frobenius factor.
        d = rng.choice(list(S)[1:])
        graphs = [[(s, F.power(s, F.p)) for s in S],
                  [(s, F.mul[d][F.power(s, -1)]) for s in S]]
        whole = graphs[0]+graphs[1]
        edges = list(set(whole))
        rng.shuffle(edges)
        use = []
        for s, t in edges:
            if all(s != u and t != v for u, v in use):
                use.append((s, t))
        assert len(use) >= n//2
        for rep in range(4):
            def signs():
                return {(x, y): rng.choice([-1, 1]) for x in S for y in S}
            f, v, g, u = (signs() for _ in range(4))
            if rep == 0:
                for x, y in f:
                    f[x, y] = v[x, y] = g[x, y] = u[x, y] = 1
            right = raw = 0
            for s, t in whole:
                rows = [sum((1 << (j-1)) for j in S
                            if f[i, j]*v[Ci[t, j], R[s, i]] < 0)
                        for i in S]
                b = box(rows, n)
                right += b
                if (s, t) not in use:
                    continue
                direct = sum(f[i, C[t, k]]*v[k, R[s, i]]*
                             g[k, C[t, k]]*u[i, R[s, i]]
                             for i, k in product(S, repeat=2))
                moved = sum(f[i, j]*v[Ci[t, j], R[s, i]]*
                            g[Ci[t, j], j]*u[i, R[s, i]]
                            for i, j in product(S, repeat=2))
                assert direct == moved and direct**4 <= b*n**4
                stats['slot estimates'] += 1
            for s, t in use:
                raw += sum(f[i, C[t, k]]*v[k, R[s, i]]*
                           g[k, C[t, k]]*u[i, R[s, i]]
                           for i, k in product(S, repeat=2))
            assert raw**4 <= n**7 * right
            stats['selected curves'] += 1
        for _ in range(120):
            word = rng.choices(whole, k=10)
            def follow(x, axis):
                for h, (s, t) in enumerate(word):
                    if axis == 0:
                        x = (R if h % 2 == 0 else Ri)[s, x]
                    else:
                        x = (Ci if h % 2 == 0 else C)[t, x]
                return x
            fr = {x for x in S if follow(x, 0) == x}
            fc = {y for y in S if follow(y, 1) == y}
            for _ in range(40):
                i, I, j, J = rng.choices(S, k=4)
                start = i, I, j, J
                ok = (i, I) not in bad and (j, J) not in bad2
                closes = ok and {i, I} <= fr and {j, J} <= fc
                for h, (s, t) in enumerate(word):
                    if h % 2 == 0:
                        i, I, j, J = Ci[t, j], Ci[t, J], R[s, i], R[s, I]
                        good = (i, I) not in bad2 and (j, J) not in bad
                    else:
                        i, I, j, J = Ri[s, j], Ri[s, J], C[t, i], C[t, I]
                        good = (i, I) not in bad and (j, J) not in bad2
                    assert good == ok
                assert (ok and start == (i, I, j, J)) == closes
                stats['paired tracks'] += 1


def traces():
    # Direct 10-letter enumeration compared with the matrix trace via 5-step paths.
    n = 4
    X = range(n)
    points = list(permutations(X, 2))
    states = list(product(points, repeat=2))
    for labels in [[(0, 0), (1, 1)], [(0, 0), (1, 2), (3, 0)]]:
        def move(pair, letter, h):
            (x, y), (s, t) = pair, letter
            if h % 2 == 0:
                return tuple((j ^ t) for j in y), tuple((s-i) % n for i in x)
            return tuple((s-j) % n for j in y), tuple((i ^ t) for i in x)
        lhs = 0
        for start in states:
            path = Counter({start: 1})
            for h in range(5):
                new = Counter()
                for source, w in path.items():
                    for label in labels:
                        new[move(source, label, h)] += w
                path = new
            lhs += sum(w*w for w in path.values())
        rhs = 0
        for word in product(labels, repeat=10):
            a = b = 0
            for x in X:
                i = j = x
                for s, t in word:
                    i = (s-i) % n
                    j ^= t
                a += i == x
                b += j == x
            rhs += a*(a-1)*b*(b-1)
            stats['traced words'] += 1
        assert lhs == rhs and lhs > 0


def patterns():
    edges = list(range(10))
    for k in range(3, 11):
        for matches in combinations(edges, k):
            assert any((e+1) % 10 not in matches for e in matches) or k == 10
            if k >= 7:
                for parity in [0, 1]:
                    assert any(e in matches and (e+1) % 10 in matches
                               for e in range(parity, 10, 2))
            stats['edge patterns'] += 1


if __name__ == '__main__':
    test_field(Field(3, 3), [(1, 2), (2, 4)])
    test_field(Field(2, 6), [(2, 4)])
    traces()
    patterns()
    print(dict(stats))
