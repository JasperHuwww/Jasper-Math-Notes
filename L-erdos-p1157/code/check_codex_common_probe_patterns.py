"""Exact certificate checks for common-probe-patterns.md."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

rng = Random(1157361)
stats = Counter()


def random_tree(depth, r, a):
    """Ordered paths, allowing different indices after different answers."""
    def node(prefix):
        remaining = depth-len(prefix)
        if not remaining:
            return [prefix]
        first = prefix[-1][0]+1 if prefix else 0
        index = rng.randint(first, r-remaining)
        pair = tuple(rng.sample(range(a), 2))
        return node(prefix+((index, pair, 0),))+node(prefix+((index, pair, 1),))
    return node(())


def certificates(paths):
    if not paths:
        return set()
    if not paths[0]:
        assert len(paths) == 1
        return {()}
    root = paths[0][0][:2]
    assert all(p[0][:2] == root for p in paths)
    A, B = (certificates([p[1:] for p in paths if p[0][2] == bit]) for bit in (0, 1))
    out = A | B | {(root,)+rest for rest in A & B}
    assert len(out) >= len(paths)
    return out


def verify(cert, paths):
    assert len(cert) == len(set(i for i, pair in cert))
    responses = set()
    for path in paths:
        words = {(i, pair): bit for i, pair, bit in path}
        if all(x in words for x in cert):
            responses.add(tuple(words[x] for x in cert))
    assert len(responses) == 2**len(cert)
    stats["certificates"] += 1
    stats["realized strings"] += len(responses)


for d in range(1, 6):
    for trial in range(12):
        paths = random_tree(d, d+3, 5)
        for mask in range(1 << len(paths)) if d <= 3 else [rng.getrandbits(len(paths)) for _ in range(40)]:
            marked = [p for i, p in enumerate(paths) if mask & (1 << i)]
            certs = certificates(marked)
            for cert in certs:
                verify(cert, marked)
            stats["pruned trees"] += 1

for _ in range(128):
    # A two-pool case with nonidentical suffix certificates.
    first = random_tree(6, 9, 3)
    groups = {}
    paths = []
    for p in first:
        suffix = random_tree(3, 4, 2)
        marked = [q for q in suffix if rng.randrange(4)]
        paths += [p+tuple((9+i, pair, bit) for i, pair, bit in q) for q in marked]
        if len(marked) < 3:
            continue
        cert = max(certificates(marked), key=len)[:1]
        assert cert
        groups.setdefault(cert, []).append(p)
    tail, keep = max(groups.items(), key=lambda item: len(item[1]))
    head = max(certificates(keep), key=len)
    assert head and tail
    verify(head+tuple((9+i, pair) for i, pair in tail), paths)
    stats["two-block lifts"] += 1

# Test the collision of physical positions between two index blocks.
for n in (2, 3, 4):
    for pool in product(range(n), repeat=5):
        rows = list(product((0, 1), repeat=n))
        strings = {tuple(row[x] for x in pool) for row in rows}
        assert len(strings) == 2**len(set(pool)) < 32
        stats["repeated pools"] += 1

# Rational scale checks for (2) for small h.
for h in range(1, 6):
    k, A, delta_inverse = 2, 6, 4
    Rs = (262144, 1024)
    for i, R in enumerate(Rs):
        r = R*h
        t = r//(4*delta_inverse)
        assert t >= 4*(k+2)
        assert (1+A)**(sum(Rs[i+1:])*h) <= 2**(t//4)
        assert sum(comb(r, j)*A**j for j in range(h)) < 2**(t//2)
        assert 8*k < 2**(r//(8*delta_inverse))
        stats["pool scales"] += 1
print(dict(stats))
