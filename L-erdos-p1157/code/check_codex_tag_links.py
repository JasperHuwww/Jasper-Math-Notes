"""Exact finite checks for tag profiles and both types of five-record core."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

rng = Random(538695)
count = Counter()


def core_graph(entries):
    G = defaultdict(set)
    for i, e in enumerate(entries):
        for j, x in enumerate(e):
            G[i].add((j, x))
            G[j, x].add(i)
    for x in list(G):
        while x in G and len(G[x]) <= 1:
            S = G.pop(x)
            if not S:
                break
            v = S.pop()
            G[v].remove(x)
            x = v
    out = []
    while G:
        start = next(iter(G))
        comp, stack = set(), [start]
        degs = []
        while stack:
            x = stack.pop()
            if x not in G:
                continue
            neigh = G.pop(x)
            comp.add(x)
            degs.append((isinstance(x, int), len(neigh)))
            stack.extend(neigh)
        rank = sum(d for _, d in degs)//2 - len(degs) + 1
        records = frozenset(entries[x] for x in comp if isinstance(x, int))
        out.append((rank, records, sorted(s for s, d in degs if d == 3)))
    return out


def cert(M, tag):
    L = sorted(set(tag.values()))
    slot = defaultdict(list)
    for e in M:
        slot[tag[e]].append(e)
    for group in slot.values():
        if any(len({e[j] for e in group}) < len(group) for j in range(3)):
            return None
    codes = {}
    for k in (2, 3, 4):
        for C in combinations(L, k):
            count["restrictions"] += 1
            es = [e for x in C for e in slot[x]]
            if len(es) <= 2 or (k == 3 and len(es) == 3):
                continue
            cores = core_graph(es)
            if k < 4:
                if any(r >= k - 1 for r, _, _ in cores):
                    return None
            else:
                large = [(r, A, b) for r, A, b in cores if r >= 2]
                if len(large) > 1:
                    return None
                if large:
                    r, A, b = large[0]
                    if r >= 3 and (r != 3 or len(A) != 4):
                        return None
                    if {tag[e] for e in A} != set(C):
                        return None
                    codes[C] = large[0]
    return codes


def audit(M, tag, codes):
    count["accepted"] += 1
    used = set()

    def register(A, key):
        C = tuple(sorted(set(tag[e] for e in A)))
        assert len(C) == 4 and C not in used
        used.add(C)
        rank, records, branches = codes[C]
        assert records == frozenset(A)
        if key == "witness":
            assert rank in (2, 3)
        else:
            assert rank == 2 and branches == [key == "records"]*2
        count[key] += 1

    for A in combinations(M, 4):
        if sum(len({e[i] for e in A}) for i in range(3)) <= 7:
            register(A, "witness")
    assert set(c for c, (_, A, _) in codes.items() if len(A) == 4) == used
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        F = {(e[i], e[j]): e for e in M}
        H = {(e[j], e[k]): e for e in M}
        G = {(e[i], e[k]): e for e in M}
        for f, a in product(M, repeat=2):
            x, y = f[i], a[j]
            if f == a or tag[f] != tag[a] or (x,y) not in F:
                continue
            if (y, f[k]) in H and (x, a[k]) in G:
                register([F[x,y], f, H[y,f[k]], G[x,a[k]], a], "points")
            if i == 0 and (f[j], a[k]) in H and (a[i], f[k]) in G:
                register([f, a, F[x,y], H[f[j], a[k]], G[a[i], f[k]]], "records")


def weighted(M, n):
    F = {(x,y) for x,y,z in M}
    G = {(x,z) for x,y,z in M}
    H = {(y,z) for x,y,z in M}
    links = 0
    for (x,y,z), (a,b,c) in product(M, repeat=2):
        if (x,b) in F and (y,c) in H and (a,z) in G:
            links += 1
    if len(M) == n*n:
        assert links == n**4
    part = [rng.randrange(3) for _ in range(n)]
    groups = {r: [x for x in range(n) if part[x] == r] for r in set(part)}
    sizes = {r:len(g) for r,g in groups.items()}
    fp, gp, U, V = [defaultdict(Q) for _ in range(4)]
    for x,y in F:
        fp[part[x],y] += Q(1,sizes[part[x]])
    for x,z in G:
        gp[part[x],z] += Q(1,sizes[part[x]])
    for x,y,z in M:
        r = part[x]
        U[r,y] += gp[r,z]/sizes[r]
        V[r,z] += fp[r,y]/sizes[r]
    left = sum(Q(n,sizes[part[x]]) * fp[part[x],b] * gp[part[a],z]
               for (x,y,z),(a,b,c) in product(M, repeat=2)
               if part[x] == part[a] and (y,c) in H)
    right = n * sum(sizes[r]*U[r,y]*V[r,z] for r in groups for y,z in H)
    assert left == right
    tau = Q(len(M),8*n*n)
    assert 2*sum(U[part[x],y] >= tau*tau and V[part[x],z] >= tau*tau
                 for x,y,z in M) >= len(M)
    count["coarse"] += 1
    if n & (n-1):
        return
    # Walsh A has normalized operator norm 1/sqrt(n).
    A = [[(-1)**bin(i & j).count("1") for j in range(n)] for i in range(n)]
    B, C = [[[rng.randrange(-2,3) for j in range(n)] for i in range(n)]
            for _ in range(2)]
    val = sum(A[x][b] * B[y][c] * C[z][a] for (x,y,z),(a,b,c) in product(M,repeat=2))
    assert val**2 <= n**3 * sum(t*t for row in B for t in row)*sum(t*t for row in C for t in row)
    for r in groups:
        sub = [e for e in M if part[e[0]] == r]
        v = sum(A[x][b] * B[y][c] * C[z][a] for (x,y,z),(a,b,c) in product(sub,repeat=2))
        assert v**2 <= 16*n**3*len(sub)**2
        count["operator"] += 1


def sign_example():
    D = list(product([-1,1],repeat=3))
    T = [((x,b,c),(y,d,e),(b*d,c*y,e*x)) for (x,b,c),(y,d,e) in product(D,repeat=2)]
    F = {(x,y):z for x,y,z in T}
    H = {(y,z):x for x,y,z in T}
    G = {(x,z):y for x,y,z in T}
    assert len(F) == len(G) == len(H) == 64
    def wt(x,y,z):
        x,y,z = x[0],y[0],z[0]
        return 10 - (x*y+y*z+x*z) + 7*x*y*z
    total = 0
    cells = Counter()
    for (x,y,z),(u,v,w) in product(T,repeat=2):
        total += wt(x,y,z)*wt(u,v,w)*wt(x,v,F[x,v])*wt(H[y,w],y,w)*wt(u,G[u,z],z)
        cells[x[0],y[0],z[0],u[0],v[0],w[0],F[x,v][0],H[y,w][0],G[u,z][0]] += 1
        count["sign_pairs"] += 1
    assert len(cells) == 512 and set(cells.values()) == {8}
    assert Q(total,64**2*10**5) == Q(99981,100000)


def examples():
    sign_example()
    # Minimal branch examples and their common-tag readings.
    for M, tags in [
            ([(0,0,0),(0,1,1),(1,0,1),(0,2,2),(2,0,2)], [0,1,2,3,1]),
            ([(0,0,0),(1,1,1),(0,1,2),(2,0,1),(1,2,0)], [0,0,1,2,3]),
            ([(0,0,0),(1,1,0),(0,1,1),(1,0,2)], [0,1,2,3]),
            ([(0,0,0),(1,1,0),(0,1,1),(1,0,1)], [0,1,2,3])]:
        tag = dict(zip(M, tags))
        codes = cert(M, tag)
        assert codes is not None
        audit(M, tag, codes)
    for n in range(2, 8):
        board = [(x,y,(x+y) % n) for x,y in product(range(n),repeat=2)]
        for trial in range(48):
            M = [e for e in board if not trial or rng.random() < .61]
            weighted(M,n)
            if len(M) > 18:
                M = rng.sample(M, 18)
            tag = {e:i for i,e in enumerate(M)}
            for i, e in enumerate(M):
                if i and rng.random() < .35:
                    t = [tag[f] for f in M[:i] if all(
                        not any(a==b for a,b in zip(g,e)) for g in M[:i] if tag[g]==tag[f])]
                    if t:
                        tag[e] = rng.choice(t)
            codes = cert(M,tag)
            if codes is not None:
                audit(M,tag,codes)
    print(dict(count))


if __name__ == "__main__":
    examples()
