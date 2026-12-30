"""Finite tests of star-growth.md and the adjustments of triangle-padding.md."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from random import Random

rng = Random(501125)
stats = Counter()


def vertices(E):
    return {(i, x) for a in E for i, x in enumerate(a)}


def verify(T, size=None):
    assert all(len(tri) == 3 and len(vertices(tri)) == 6 for tri in T)
    E = set().union(*T)
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for e in E}) == len(E)
    if size is not None:
        assert len(E) == size and len(vertices(E)) == size+3
    return E


def adjustments(T, start, a, b, t):
    for typ, count in ((1, a), (2, b), (0, t)):
        for _ in range(count):
            u = start
            start += 8
            A = {(u, u, u), (u, u+1, u+1), (u+1, u, u+1)}
            T.append(A)
            if typ:
                if typ == 1:
                    B = {(u, u+2, u+2), (u+2, u, u+2), (u, u, u)}
                else:
                    # Use exactly one shared vertex.
                    B = {(u, u+2, u+2), (u+2, u+2, u+3), (u+2, u+3, u+2)}
                assert len(vertices(A) & vertices(B)) == (3 if typ == 1 else 1)
                T.append(B)
            stats['adjust_'+str(typ)] += 1
    return start


def bfs(n, graph, minimum=6):
    neigh = defaultdict(set)
    for a, b in graph:
        neigh[a].add(b)
        neigh[b].add(a)
    weak = [v for v in neigh if len(neigh[v]) < minimum]
    while weak:
        x = weak.pop()
        for v in neigh.pop(x):
            neigh[v].remove(x)
            if len(neigh[v]) == minimum-1:
                weak.append(v)
        stats['peeled'] += 1
    assert min(map(len, neigh.values())) >= minimum
    root = rng.choice(list(neigh))
    R = (n-1).bit_length()+1
    if minimum > 6:
        R, cap = 1, 1
        while cap < n:
            cap *= minimum-2
            R += 1
    parent = {root: None}
    depth = {root: 0}
    queue = deque([root])
    while queue:
        v = queue.popleft()
        if depth[v] == R:
            continue
        for w in neigh[v]:
            if w not in parent:
                parent[w] = v
                depth[w] = depth[v]+1
                queue.append(w)
    extra = [(a, b) for a in depth for b in neigh[a]
             if a < b and b in depth and parent[a] != b and parent[b] != a]
    extra = rng.sample(extra, 2)
    selected = set()
    for e in extra:
        for x in e:
            while x != root and x not in selected:
                selected.add(x)
                x = parent[x]
    part = [tuple(sorted((x, parent[x]))) for x in sorted(selected, key=depth.get)] + extra
    v = {root}
    for e in part:
        assert set(e) & v and e in graph
        v.update(e)
    assert len(part) == len(v)+1 and len(part) <= 4*R+2
    stats["bfs"] += 1
    return part


def cross_test(n=192):
    # A star of the group table (x,y,x+y mod n) at symbol zero.
    graph = {}
    for x, y in combinations(range(n), 2):
        i, j = (x, y) if rng.getrandbits(1) else (y, x)
        if (i-j) % n <= 24 and rng.random() < .80:
            graph[x, y] = (i, (-j) % n, (i-j) % n)
    assert len(graph) >= 8*n
    unused = set(graph)
    letters, arms, T = set(), set(), []
    m, pieces = 0, 0
    while m <= n:
        path = bfs(n, unused)
        unused.difference_update(path)
        for x, y in path:
            e = graph[x, y]
            m += 1
            arms.update((x, y))
            letters.add(e[2])
            T.append({(x, (-x) % n, 0), (y, (-y) % n, 0), e})
            E = set().union(*T)
            d = m+len(arms)
            v = 1+2*len(arms)+len(letters)
            assert m-len(arms) >= pieces-1
            assert len(E) == d and len(vertices(E)) == v
            H = 3+d-v
            assert H == 2+m-len(arms)-len(letters)
            stats["prefixes"] += 1
            if H >= 20 and rng.randrange(6) == 0:
                for J in (2, 3):
                    target = 2*m-len(letters)+2+J
                    assert J == target-d-H
                    u = (H-4*J) % 3
                    t = (H-4*J-u)//3
                    new = T.copy()
                    adjustments(new, 2*n, J-u, u, t)
                    verify(new, target)
                    stats["exact_bfs"] += 1
        pieces += 1


def sampling(n=256):
    def permute(k, x, y, z):
        return ((x,y,z), (x,z,y), (z,x,y))[k]
    # The binary table is symmetric under axis permutations.
    T = []
    by_vertex = defaultdict(list)
    for k in range(3):
        pivot = rng.randrange(n)
        kept = rng.sample(range(n), rng.randrange(36, 58))
        cover = {}
        for u, v in product(kept, repeat=2):
            if u == v:
                continue
            cell = permute(k, u, v ^ pivot, u ^ v ^ pivot)
            a = permute(k, u, u ^ pivot, pivot)
            b = permute(k, v, v ^ pivot, pivot)
            assert all(x ^ y == z for x, y, z in (cell, a, b))
            by_vertex[2-k, u ^ v ^ pivot].append((cell, a, b))
            cover[a] = {cell, a, b}
        T.extend(cover.values())
    E0 = verify(T)
    # A complete small protected square to give surplus, using all its triangles.
    start = n
    side = 8
    while 3+len(E0)+side**2-len(vertices(E0))-3*side < 9:
        side *= 2
    for i, j in product(range(side), repeat=2):
        T.append({(start+x, start+y, start+(x ^ y))
                  for x,y in ((i,j), (i ^ 1,j), (i,j ^ 1))})
    E1 = verify(T)
    H = 3+len(E1)-len(vertices(E1))
    adjustments(T, start+side, H % 3, 0, (H-4*(H % 3))//3)
    base = verify(T)
    V = vertices(base)
    assert len(V) == len(base)+3
    fresh = [x for x in by_vertex if x not in V]
    assert len({k for k, _ in fresh}) == 3
    rng.shuffle(fresh)
    choice = {}
    for x in fresh:
        records = by_vertex[x]
        assert len({r[1] for r in records}) == len(records)
        assert len({r[2] for r in records}) == len(records)
        cell, a, b = rng.choice(records)
        assert a in base and b in base and vertices({cell})-V == {x}
        T.append({cell,a,b})
        choice[x] = cell
        stats["fresh_options"] += len(records)
        stats["fresh_cells"] += 1
    E = verify(T, len(base)+len(fresh))
    assert {next(iter(vertices({cell})-V)): cell for cell in E-base} == choice
    stats["simultaneous"] += 1


def sampled_prefix(n=48):
    R = [set(rng.sample(range(n), 21)) for _ in range(3)]
    use = set()
    loads = Counter()
    T = []
    for i, b, j in product(*[sorted(R[k]) for k in (0, 1, 1)]):
        t = (i+b) % n
        if t not in R[2] or b == j:
            continue
        tri = {((t-j) % n, j, t), (i,b,t), (i,j,(i+j) % n)}
        loads.update(tri)
        if use.isdisjoint(tri):
            use.update(tri)
            T.append(tri)
    assert max(loads.values()) <= 3*len(R[0])
    for q in range(1, len(T)+1):
        E = set().union(*T[:q])
        v = len(vertices(E))
        assert len(E) == 3*q and v <= sum(map(len, R))+2*q
        H = 3+3*q-v
        if H >= 32 and rng.randrange(8) == 0:
            J = rng.randint(2, 7)
            u = (H-4*J) % 3
            new = T[:q]
            adjustments(new, n, J-u, u, (H-4*J-u)//3)
            verify(new, 3*q+H+J)
            stats["sampled_outputs"] += 1
        stats["sampled_prefixes"] += 1


if __name__ == '__main__':
    for _ in range(15):
        cross_test()
        sampling()
        sampled_prefix()
    for H, J in product(range(32, 5000), range(2, 8)):
        u = (H-4*J) % 3
        t = (H-4*J-u)//3
        assert t >= 0 and H+J == 5*J+u+3*t
        stats['residues'] += 1
    print(dict(stats))
