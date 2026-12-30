"""Verify the explicit noncommutative cancellations in dihedral-words.md."""
from collections import Counter
from itertools import product
from random import Random

from check_prism_chart import direct, quaternion, symmetric
from check_cyclic_subsquares import binary, bose
from check_triple_joins import cyclic, grids

rng = Random(1157837)
stats = Counter()


def dihedral(m):
    # s^b r^i is b*m+i
    return [[(a//m ^ b//m)*m + (((-1)**(b//m))*a+b) % m for b in range(2*m)]
            for a in range(2*m)]


def inverse(w):
    return [(e, g, -d) for e, g, d in reversed(w)]


def act(t, w, u, v, swap=False):
    return [(e ^ swap, t[g][u if e else v], d) for e, g, d in w]


def reduced(w):
    stack = []
    for x, e in w:
        if stack and stack[-1] == (x, -e):
            stack.pop()
        else:
            stack.append((x, e))
    return stack


def verify(t, w, slots, name):
    for h in slots:
        assert not reduced((t[g][h] if e else g, d) for e, g, d in w)
        stats[name+"_slots"] += 1
        stats[name+"_letters"] += len(w)


def signed(w):
    c = Counter()
    for e, g, d in w:
        c[e, g] += d
    return c


def explicit(m):
    t = dihedral(m)
    w = [(e, g, d) for i in range(m) for e, g, d in [(1, i, 1), (0, -i % m, -1)]]
    verify(t, w, range(m), "cyclic")
    v = w + inverse(act(t, w, m, m, True))
    z = [term for a in range(m) for term in act(t, v, -a % m, -a % m)]
    assert len(z) == 4*m*m
    verify(t, z, range(2*m), "dihedral")
    assert signed(z) == {(e, g): (2*e-1)*m for e, g in product((0, 1), range(2*m))}
    return t, z


def cyclic_operation(t, subgroup):
    def op(w):
        v = w + inverse(act(t, w, 0, 0, True))
        return [term for a in subgroup for term in act(t, v, a, t[a].index(0))]
    return op


def extend(t, op, reps):
    def extended(w):
        for q in reps:
            w = act(t, op(act(t, w, q, 0)), t[q].index(0), 0)
        return w
    return extended


def recursive(t, subgroup, levels):
    op = cyclic_operation(t, subgroup)
    current = set(subgroup)
    for reps in levels:
        op = extend(t, op, reps)
        current = {t[q][a] for q in reps for a in current}
        for size in (1, 3, 5):
            w = [(rng.randrange(2), rng.randrange(len(t)), rng.choice((-1, 1)))
                 for _ in range(size)]
            z = op(w)
            verify(t, z, current, "operation")
            score = lambda u: sum((2*e-1)*d for e, g, d in u)
            assert score(w)*len(z) == score(z)*len(w)
    assert current == set(range(len(t)))
    u = op([(1, 0, 1)])
    y = [(e, t[h][g], d) for h in current for e, g, d in u]
    assert len(y) == len(t)*len(u)
    verify(t, y, current, "symmetrized")
    assert all(signed(y)[e, g] == (2*e-1)*len(u)//2
               for e, g in product((0, 1), current))


def grid_substitution():
    t, z = explicit(3)
    idx = (0, 1, 2, 3, 5, 4)
    for latin in (cyclic(2), cyclic(3), binary(7), symmetric(3), bose(3)):
        words = set(grids(latin))
        for w in words:
            f = tuple(w[i] for i in idx)
            table = {}
            for g in range(6):
                permuted = tuple(f[t[g][h]] for h in idx)
                diagonal = (f[g],)*6
                assert permuted in words and diagonal in words
                table[1, g] = permuted
                table[0, g] = diagonal
            for i in range(6):
                assert not reduced((table[e, g][i], d) for e, g, d in z)
                stats["cell_slots"] += 1
            counts = Counter()
            for e, g, d in z:
                counts[table[e, g]] += d
            target = Counter()
            for g in range(6):
                target[table[1, g]] += 3
                target[table[0, g]] -= 3
            assert counts == target
            stats["cell_descriptions"] += 1


def matching_reduction():
    t, z = explicit(3)
    # Natural action of D6 on three vertices and a fixed point.
    def move(g, x):
        return 3 if x == 3 else ((-1)**(g//3)*(x+g)) % 3
    for g, k in product(range(6), repeat=2):
        for x in range(4):
            assert move(t[g][k], x) == move(g, move(k, x))
    inv = [row.index(0) for row in t]
    for _ in range(100):
        sig = list(range(6))+[rng.randrange(6) for _ in range(6)]
        neg = [tuple(rng.randrange(5) for _ in sig) for _ in range(4)]
        pos = [tuple(neg[move(g, x)][i] for i, g in enumerate(sig)) for x in range(4)]
        real = [(e, move(inv[g], o), d) for o, times in [(0, 3), (3, 1)]
                for _ in range(times) for e, g, d in z]
        assert signed(real) == {(e, i): 18*(2*e-1) for e, i in product((0, 1), range(4))}
        for i in range(len(sig)):
            assert not reduced(((pos if e else neg)[x][i], d) for e, x, d in real)
            stats["matching_slots"] += 1


if __name__ == "__main__":
    for m in range(1, 22):
        explicit(m)
    recursive(quaternion(), range(4), [[0, 4]])
    recursive(dihedral(5), range(5), [[0, 5]])
    recursive(direct(cyclic(2), cyclic(2)), [0], [[0, 1, 2, 3]])
    recursive(direct(quaternion(), cyclic(2)), [0, 2, 4, 6], [[0, 8], [0, 1]])
    grid_substitution()
    matching_reduction()
    print(dict(stats))
