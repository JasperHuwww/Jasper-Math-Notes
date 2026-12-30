"""Independent finite checks for switch-duplication, using exact words and counts."""
from collections import Counter
from itertools import product


def reduced(*strings):
    stack = []
    for c in ''.join(strings):
        if stack and c == stack[-1].swapcase():
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)


def inv(word):
    return word[::-1].swapcase()


def words():
    # q and s are the fresh copies of p and r, respectively.
    u = 'prv'
    row, col = 'phrv', 'v'
    start = (row, col)
    for p, r, move, private in [('p', 'r', 0, 'h'), ('q', 'r', 0, 'p'),
                                ('q', 'r', 1, 'p'), ('q', 's', 1, 'r'),
                                ('q', 's', 0, 'h'), ('p', 's', 0, 'r'),
                                ('p', 's', 1, 'r')]:
        t = p+r
        label = p+'h'*move+r
        c = reduced(inv(t), u)
        w = reduced(inv(r), 'h', r, 'v') if not move else 'v'
        displacement = reduced(w, inv(c))
        assert displacement.lower().count(private) == 1
        assert private not in label and label.count(p) == 1
        assert reduced(label, c) == (reduced(p, 'h', inv(p), u) if move else u)
        assert reduced(label, w) == p+'h'+r+'v'
        assert (col, reduced(inv(label), row)) in [(w, c), (c, w)]
        row, col = reduced(label, col), reduced(inv(label), row)
    assert (row, col) == start
    print("seven moves and private variables pass")


def metric():
    for j in range(1, 6):
        assert (2+4*(j-1))-(j+3*(j-1)) == 1
        assert 2*(8*j+4*(j-1)) == 24*j-8
    b = 1280
    spacing = 24*5-8
    t = spacing+3
    h = spacing+2
    s = t+h
    c = t+1
    w = c+s+1
    displacement = w+2*c
    assert (t, h, s, c, w, displacement) == (115, 114, 229, 116, 346, 578)
    assert 2*max(s, c, w) < b
    assert b-2*displacement > spacing
    print("packing slack in units of e", b-2*displacement-spacing)


def binary_boxes():
    # True root u=p+r+v mod 2 with raw mass 1/8, restricted by the tests.
    # After adding p' every surviving record has mass 1/16.
    bit = (0, 1)
    triples = list(product(bit, repeat=3))
    def pos(p, r, a):
        return 1 << (4*p+2*r+a)
    valid = [[0]*8 for _ in range(2)]
    for p in bit:
        for i, (r, u, v) in enumerate(triples):
            valid[p][i] = (pos(p, r, u), pos(p, r, v))
    count, retained = 0, 0
    for A, B in product(range(256), repeat=2):
        test = {(p, r, u, v): bool(A & valid[p][i][0] and B & valid[p][i][1])
                for p in bit for i, (r, u, v) in enumerate(triples)}
        root = [(r^u^v, r, u, v) for r, u, v in triples if test[r^u^v, r, u, v]]
        passed = [((p, q), r, u, v) for p, r, u, v in root for q in bit if test[q, r, u, v]]
        for k in range(4):
            load = Counter(z[:k]+z[k+1:] for z in passed)
            assert max(load.values(), default=0) <= (2 if k == 0 else 1)
        full = sum(test[p, s, u, v] and test[q, s, u, v]
                   for (p, q), r, u, v in passed for s in bit)
        direct = sum(all(test[x, y, u, v] for x in (p, q) for y in (r, s))
                     for p, r, u, v in root for q, s in product(bit, repeat=2))
        assert direct == full
        count += 1
        retained += full
    print("pairs of face predicates", count, "retained records", retained)


if __name__ == "__main__":
    words()
    metric()
    binary_boxes()
