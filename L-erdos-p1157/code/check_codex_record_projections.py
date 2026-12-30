"""Exact finite tests for record projections. No asymptotic removal input."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157311)
counts = Counter()


def check_faces(rows, points, sizes, star):
    """Count diagonal and full faces with actual masks in the shuffled roles."""
    n = len(rows)
    colours, supports = {}, [set() for _ in range(3)]
    for i, row in enumerate(rows):
        for v, (w, j) in row.items():
            colours[i, v, w] = j
            for edges, val in zip(supports, (i, v, w)):
                assert (val, j) not in edges
                edges.add((val, j))
    for k in range(n):
        for val in range(n):
            for edges in supports[1:]:
                if rng.randrange(6) == 0:
                    edges.add((val, k))
    def accepted(e, k):
        return all((a, k) in s for s, a in zip(supports, e))
    total = sum(accepted(e, k) for e in colours for k in range(n))
    faces = [Counter() for _ in range(4)]
    loads = Counter()
    tetra = 0
    for xyz, e in points.items():
        loads[e] += 1
        if e not in colours:
            continue
        j = colours[e]
        assert accepted(e, j)
        tetra += sum(accepted(e, k) for k in range(n))
        for d in range(4):
            q = xyz + (j,)
            faces[d][q[:d]+q[d+1:]] += 1
    volume = sizes[0]*sizes[1]*sizes[2]
    assert max(loads.values(), default=0)*n*n <= volume
    assert tetra*n*n <= volume*total
    for d, length in enumerate(sizes+(n,)):
        assert max(faces[d].values(), default=0)*n <= length
        counts['diagonal faces'] += len(faces[d])
    counts['all tetrahedra'] += tetra
    counts[star] += sum(faces[3].values())


def run(n, turn):
    I = range(n)
    perm = list(I)
    rng.shuffle(perm)
    mode = turn % 4
    if mode == 0 and n % 2:
        g, colour = list(I), 2
    else:
        g = [(i+perm[i]) % n for i in I]
        if mode == 1:
            g = [0]*n
        if mode == 2:
            g = [2*i % n for i in I]
        colour = 1
    rows = [{v: ((v+g[i]) % n, (v+colour*i) % n) for v in I
             if turn < 4 or rng.random() < .72} for i in I]
    inv = [{w: v for v, (w, _) in row.items()} for row in rows]
    H = max(Counter((v, w) for row in rows for v, (w, _) in row.items()).values(), default=1)
    counts['non-Latin'] += (H > 1)
    counts['boards'] += 1
    shifts = {}
    rectangles = Counter()
    for a, b in product(I, repeat=2):
        shift = {rows[a][v][0]: rows[b][v][0] for v in rows[a] if v in rows[b]}
        shifts[a, b] = shift
        assert len(set(shift.values())) == len(shift)
        for x, y in product(shift, repeat=2):
            rectangles[x, y, shift[x], shift[y]] += 1
    octa = sum(q*q for q in rectangles.values())
    sum1 = sum2 = 0
    # Threshold n/3. Use T=6H colours.
    T = 6*H
    points = {}
    for c, d in product(I, repeat=2):
        seen_a, seen_b = defaultdict(set), defaultdict(set)
        left, right = Counter(), Counter()
        for a, b in product(I, repeat=2):
            agree = [x for x,w in shifts[a,b].items() if shifts[c,d].get(x) == w]
            N = len(agree)
            left[a] += N
            right[b] += N
            sum1 += N
            sum2 += N*N
            if 3*N < n:
                continue
            h = min(set(range(T))-seen_a[a]-seen_b[b])
            seen_a[a].add(h)
            seen_b[b].add(h)
            counts['coloured agreements'] += 1
            for x in shifts[c,d].keys() & inv[a].keys():
                key = x, a, (c, d, h)
                assert key not in points
                v, w = inv[a][x], shifts[c,d][x]
                points[key] = b, v, w
                assert (x in agree) == (v in rows[b] and rows[b][v][0] == w)
        assert max(left.values()) <= n*H and max(right.values()) <= n*H
    assert octa == sum2 <= n*sum1 <= H*n**5
    check_faces(rows, points, (n, n, n*n*T), 'shift hits')
    # The other five Latin tables in the mixed array are cyclic addition.
    # Fix C', D', d. Compare successful c,c' before building the templates.
    grid = defaultdict(set)
    for a, b, c, d in product(I, repeat=4):
        if b not in rows[a]:
            continue
        A = rows[a][b][0]
        if (A+c+d) % n == (a+c+b+d) % n:
            grid[(a+c) % n, (b+d) % n, d].add(c)
    points, successes = {}, set()
    for a, A, c, cp, d in product(I, repeat=5):
        if A not in inv[a]:
            continue
        b = inv[a][A]
        aa, Ap = (a+c-cp) % n, (A+c-cp) % n
        point = a, A, (c, cp, d)
        points[point] = aa, b, Ap
        if c in grid[(a+c) % n, (b+d) % n, d] and cp in grid[(a+c) % n, (b+d) % n, d]:
            assert rows[aa][b][0] == Ap
            successes.add(point)
    assert len(successes) == sum(len(v)**2 for v in grid.values())
    assert len(successes)*n**3 >= sum(map(len,grid.values()))**2
    counts['mixed pairs'] += len(successes)
    check_faces(rows, points, (n, n, n**3), 'grid hits')
    # Integer version of (13) with arbitrary signs.
    triples = [(i, v, w) for i in I for v, (w, _) in rows[i].items()]
    for d in range(3):
        Y, U, V = [[[rng.choice((-1,1)) for _ in I] for _ in I] for _ in range(3)]
        value = sum(Y[e[d]][k]*U[e[(d+1)%3]][k]*V[e[(d+2)%3]][k]
                    for e in triples for k in I)
        gram = sum(sum(Y[x][j]*Y[x][k] for x in I)**2 for j,k in product(I, repeat=2))
        assert value**8 <= H**8*octa*gram*n**16
        counts['moment tests'] += 1


for order in range(3,8):
    for sample in range(12):
        run(order, sample)
print(dict(counts))
