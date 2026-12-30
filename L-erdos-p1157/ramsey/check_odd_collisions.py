"""Latin paths with holes and the two independent conditional collisions."""
from collections import Counter
from itertools import product, combinations
from random import Random
from check_odd_short import M


def verify(table, holes, rng, stats):
    n = len(table)
    labels = range(n)
    signs = [[rng.choice((-1, 1)) for y in labels] for x in labels]

    def move(point, letter):
        side, z = point
        x, y = (z, table[letter][z]) if side == 0 else (table[letter].index(z), z)
        if (x, y) in holes:
            return None
        return (1-side, x if side else y), signs[x][y]

    def path(point, word):
        s = 1
        for u in word:
            edge = move(point, u)
            if edge is None:
                return None
            point, t = edge
            s *= t
        return point, s

    def swap_ok(point, u, v):
        forward = path(point, (u, v))
        backward = path(point, (v, u))
        return forward and backward and forward == (backward[0], -backward[1])

    # Exhaustively test (2)–(4) on the tilted collision laws.
    lost = 0
    for x in labels:
        by_end = [[] for _ in labels]
        for a, b in product(labels, repeat=2):
            pair = path((0, x), (a, b))
            if pair:
                by_end[pair[0][1]].append((a, b))
        for a in labels:
            triples = [(b, c, d) for paths in by_end for u, b in paths
                       if u == a for c, d in paths]
            loss = n*n-len(triples)
            lost += loss
            for i, j in combinations(range(3), 2):
                assert len({(w[i], w[j]) for w in triples}) == len(triples)
            for mask in range(1 << n):
                S = {v for v in labels if mask >> v & 1}
                h = len(S)
                ok = [w for w in triples if all(v in S for v in w)]
                assert h*(2*h-n)-loss <= len(ok) <= h*h
                for i in range(3):
                    counts = Counter(w[i] for w in ok)
                    assert max(counts.values(), default=0) <= h
                    assert sum(max(0, 2*h-n-counts[v]) for v in S) <= loss
                stats["subset laws"] += 1
            if not triples:
                continue
            candidates = product(triples, repeat=2) if n <= 4 else (
                (rng.choice(triples), rng.choice(triples)) for _ in range(30))
            for (b, c, d), (k, i, j) in candidates:
                good = 0
                tested = Counter()
                for r, word in enumerate(((a, b, i, j), (c, d, i, j),
                                          (a, b, a, k), (c, d, a, k))):
                    z = list(word)
                    for step, l in enumerate((1, 0, 2, 1)):
                        if r == 2 and step == 1:
                            continue
                        before = path((0, x), z[:l])
                        if before and swap_ok(before[0], z[l], z[l+1]):
                            good += 1
                        tested[tuple(sorted(z[l:l+2]))] += 1
                        z[l], z[l+1] = z[l+1], z[l]
                assert good < 15
                X = b, c, d
                Y = k, i, j
                edges = list(product((a,), X+Y))+list(product(X, Y))
                assert tested == Counter(tuple(sorted(edge)) for edge in edges)
                stats["collision pairs"] += 1
    assert 0 <= lost <= 4*n*n*len(holes)
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(1157949)
    for n in (2, 3, 4, 6, 8):
        table = M if n == 6 else tuple(
            tuple((x+b) % n if n == 3 else x ^ b for x in range(n)) for b in range(n))
        cells = list(product(range(n), repeat=2))
        masks = range(1 << (n*n)) if n <= 3 else [0]+[
            sum(1 << i for i in range(n*n) if rng.random() < 0.15)
            for _ in range(5)]
        for mask in masks:
            holes = {c for i, c in enumerate(cells) if mask >> i & 1}
            verify(table, holes, rng, stats)
    print(stats)


if __name__ == "__main__":
    main()
