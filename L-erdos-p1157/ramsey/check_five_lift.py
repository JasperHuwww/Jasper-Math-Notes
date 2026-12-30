"""Small independent checks of five-lift.md and pinned-transfer.md."""
from collections import Counter, defaultdict
from itertools import product, permutations
from math import prod
from random import Random
from check_cyclic_subsquares import chein, binary, bose, divisions
from check_prism_chart import direct, symmetric

rng = Random(1157830)
stats = Counter()


def reduce_letters(word, base=None):
    stack = []
    for value, sign in word:
        if value == base:
            continue
        if stack and stack[-1] == (value, -sign):
            stack.pop()
        else:
            stack.append((value, sign))
    return stack


def circuits(positive, negative):
    m = len(positive)
    by_left = {y: (y, w, a) for y, w, a in positive}
    by_right = {w: (y, w, a) for y, w, a in negative}
    assert len(by_left) == len(by_right) == m
    while by_left:
        start = next(iter(by_left))
        y, word = start, []
        while True:
            e = by_left.pop(y)
            f = by_right.pop(e[1])
            word.extend(((e, 1), (f, -1)))
            y = f[0]
            if y == start:
                break
        for axis in (0, 1):
            assert not reduce_letters((e[axis], s) for e, s in word)
        assert [e[2] for e, _ in word] == [positive[0][2], negative[0][2]]*(len(word)//2)
        stats['cycles'] += 1
        stats['signed_letters'] += len(word)
    assert not by_right


def clauses(T):
    m = len(T)
    L, _ = divisions(T)
    for x, u, y in product(range(m), repeat=3):
        v = L[x][T[u][y]]
        w = L[x][T[u][v]]
        yield ((x, y), (x, w), (u, v), (u, y), (x, v))


def check_table(T, steiner=False):
    m = len(T)
    dom = range(m)
    steps = defaultdict(list)
    marg = [Counter() for _ in range(5)]
    for e in clauses(T):
        for j in range(5):
            marg[j][e[j]] += 1
        (x, y), (_, w), (u, _), _, (_, v) = e
        steps[x, v].append((y, w, v))
        if x == u:
            assert len(set(e)) == 1
            continue
        n = len(set(e))
        assert n == (4 if y == w else 5)
        cells = {(i, j, T[i][j]) for i, j in e}
        assert sum(len(set(z)) for z in zip(*cells)) == (6 if n == 4 else 8)
        stats['intercalates' if n == 4 else 'paths'] += 1
        if n == 4 and m >= 3:
            h = next(t for t in dom if t not in (y, v))
            extended = cells | {(x, h, T[x][h])}
            assert sum(len(set(z)) for z in zip(*extended)) == 8
            stats['extensions'] += 1
        if steiner:
            X, Y, Z = map(set, zip(*cells))
            if X.isdisjoint(Y) and X.isdisjoint(Z) and Y.isdisjoint(Z):
                blocks = {frozenset(c) for c in cells}
                assert len(blocks) == n
                assert len(set().union(*blocks)) == (6 if n == 4 else 8)
                stats['disjoint_steiner'] += 1
    assert all(len(c) == m*m and set(c.values()) == {m} for c in marg)
    for x, u in permutations(dom, 2):
        circuits([(y, T[x][y], x) for y in dom], [(y, T[u][y], u) for y in dom])
        for a in dom:
            circuits(steps[a, x], steps[a, u])
            stats['target_differences'] += 1
    stats['tables'] += 1


def check_pins(T, p):
    # Two independent destination coordinates. All arithmetic has the
    # common denominator (4*m**3) per column and (4*m) given its pin.
    m = len(T)
    atoms = list(clauses(T))
    if p == 4:
        atoms = [(a, c, d, e) for a, b, c, d, e in atoms]
    words = list(product(atoms, repeat=2))
    letters = list(product(range(m), repeat=2))
    sets = [{w for w in product(letters, repeat=2) if rng.random() < 0.81}
            for _ in range(p)]
    hits = [(a, b) for a, b in words if all((a[i], b[i]) in sets[i] for i in range(p))]
    assert hits

    def wt(a, t, scale=1):
        return t + (m*(4*scale-t) if len(set(a)) == 1 else 0)

    for i, w, t, u, v in product(range(p), (1, 4), (2, 4), (-1, 3), (2, 5)):
        total = 0
        for mask in range(4):
            inside = [j for j in range(2) if mask >> j & 1]
            outside = [j for j in range(2) if j not in inside]
            groups, mass = defaultdict(list), {}
            for e in hits:
                key = (tuple(e[j] for j in outside), tuple(e[j][i] for j in inside))
                groups[key].append(tuple(e[j] for j in inside))
                mass[key] = prod(wt(e[j], w) for j in outside)
            mom = [0, 0, 0]
            via_last = 0
            for key, fillings in groups.items():
                a, b, c = [sum(prod(wt(atom, x) for atom in f) for f in fillings)
                           for x in (t, u, v)]
                for k, val in enumerate((a, a*b, a*b*c)):
                    mom[k] += mass[key]*val
                # Absorb the first two factors in the last completion.
                for f in fillings:
                    via_last += mass[key]*prod(wt(atom, v) for atom in f)*a*b
            assert mom[2] == via_last
            stats['pin_tests'] += 1
            total += (p-1)**len(outside)*mom[0]
        mix = (p-1)*w+t
        assert total == sum(wt(a, mix, p)*wt(b, mix, p) for a, b in hits)
        stats['mixture'] += 1


if __name__ == '__main__':
    for T in (symmetric(3), chein(), [[(i+j)%5 for j in range(5)] for i in range(5)]):
        check_table(T)
    for T in (binary(3), binary(7), binary(15), bose(5),
              direct(binary(7), binary(3)), direct(binary(3), binary(3))):
        check_table(T, True)
    for p in (4, 5):
        check_pins(binary(3), p)
    print(dict(stats))
