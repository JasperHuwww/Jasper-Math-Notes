"""Independent finite tests for near-half-signs.

The scalar tests use actual laws on the four classes. The Taylor estimates
are asymptotic claims in the note, not established by this grid.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter

rng = Random(1089)
stats = Counter()
V = range(4)
triples = list(product(V, repeat=3))


def sign(i, j):
    return (-1)**(((i >> 1)*(j & 1)) ^ ((i & 1)*(j >> 1)) ^ (j != 0))


for L in (3, 5):
    alphabet = range(L)
    square = [(x, y, (x+y)*((L+1)//2) % L) for x, y in product(alphabet, repeat=2)
              if x != y]
    for axis in range(3):
        pairs = {(e[axis], e[(axis+1) % 3]) for e in square}
        assert len(pairs) == L*(L-1) and all(x != y for x, y in pairs)
    total = positive = 0
    for i, j, k in triples:
        # Distinguish the three parts even at repeated labels.
        slots = [((0, j), (1, i ^ j)), ((1, k), (2, j ^ k)), ((2, i), (0, k ^ i))]
        indices = sorted({slot for edge in slots for slot in edge})
        edges = [(indices.index(a), indices.index(b)) for a, b in slots]
        compatible = (i ^ j ^ k) == 0
        assert compatible == (sign(i, j)*sign(j, k)*sign(k, i) == 1)
        assert len(indices) == (3 if compatible else 6)
        count = 0
        for reading in product(alphabet, repeat=len(indices)):
            count += int(all(reading[a] != reading[b] for a, b in edges))
        stats["slot readings"] += L**len(indices)
        w = Q(count, L**len(indices))
        total += w
        if compatible:
            positive += w
    delta = Q(1, L-1)
    assert positive/total == (1-delta**2)/(4-delta**2)


def test_law():
    size = rng.randint(1000, 100000)
    cells = {(i, j, i ^ j): size+rng.randint(-9, 9) for i in V for j in V}
    weights = {e: Q(n, sum(cells.values())) for e, n in cells.items()}
    one = [[sum(p for e, p in weights.items() if e[a] == i) for i in V]
           for a in range(3)]
    kernel = [{(i, j): sum(p for e, p in weights.items()
                            if (e[a], e[(a+1) % 3]) == (i, j))
               / (one[a][i]*one[(a+1) % 3][j]) for i in V for j in V}
              for a in range(3)]
    delta = max(max(mat.values()) for mat in kernel)-1
    assert 0 < delta < Q(1, 10)
    B = sum((x-Q(1, 4))**2 for row in one for x in row)
    S = sum(one[a][i]*(one[(a+1) % 3][j]*kernel[a][i, j]-Q(1, 4))**2
            for a in range(3) for i in V for j in V)
    assert S >= B
    constant = linear = quadratic = Jc = Ja = D = pos = 0
    for i, j, k in triples:
        w = one[0][i]*one[1][j]*one[2][k]
        x, y, z = kernel[0][i, j]-1, kernel[1][j, k]-1, kernel[2][k, i]-1
        holes = w*(delta-x)*(delta-y)*(delta-z)
        occ = w*(1+x)*(1+y)*(1+z)
        Ja += holes
        D += occ
        if i ^ j ^ k:
            continue
        pos += occ
        Jc += holes
        constant += w
        linear += w*(x+y+z)
        quadratic += w*(x*y+y*z+z*x)
    assert D == 1+delta**3-Ja
    assert abs(constant-Q(1, 4)) <= 100*delta**3
    assert abs(linear-B) <= 100*delta**3
    assert abs(quadratic-S+2*B) <= 100*delta**3
    assert Jc <= delta**2/4+(S-B)/3+100*delta**3
    assert D/4-pos <= 3*delta**2/16-3*(S-B)/4+100*delta**3
    stats["compatible weighted laws"] += 1


for turn in range(200):
    test_law()
print(dict(stats))
