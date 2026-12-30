"""Integer checks for the block character argument and its Walsh model."""
from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random


rng = Random(1157291)
counts = Counter()


def board(n):
    rows, cols, values = (rng.sample(range(n), n) for _ in range(3))
    return {(x,z): values[(rows[x]+cols[z]) % n]
            for x,z in product(range(n), repeat=2) if rng.random() < .83}


def rectangles(n, table):
    for a,b,t,u in product(range(n), repeat=4):
        corners = [(a,t), (a,u), (b,t), (b,u)]
        if all(c in table for c in corners):
            yield tuple(table[c] for c in corners)


def check(n):
    S = range(n)
    pairs = list(product(S, repeat=2))
    A, B = board(n), board(n)
    edges = list(B.items())
    ra, rb = list(rectangles(n,A)), list(rectangles(n,B))
    q = {(i,k): rng.choice((-1,1)) for i,k in pairs}
    I = rng.sample(S, rng.randint(1,n))
    for h in (1,2,3):
        for slots in combinations(range(4), h):
            loads = Counter(tuple(r[j] for j in slots) for r in ra)
            assert all(a <= n**(4-h) for a in loads.values())
            counts['load bounds'] += len(loads)
        moment = sum(sum(prod(q[i,k] for k in r) for i in I)**h for r in rb)
        alternate = 0
        for labels in product(I, repeat=h):
            g = {c:prod(q[i,k] for i in labels) for c,k in edges}
            alternate += sum(sum(g.get((y,z),0)*g.get((x,z),0)
                                 for z in S)**2 for x,y in pairs)
        assert alternate == moment >= 0
        counts['moments'] += 1
    for r in ra:
        U = [rng.randrange(2) for _ in S]
        V = [rng.randrange(2) for _ in S]
        ys = [sum(U),n-sum(U)]
        zs = [sum(V),n-sum(V)]
        K = [all(q[i,k] == 1 for i in r) for k in S]
        Q = [prod(q[i,k] for i in r) for k in S]
        off = sum((1+Q[k])*(U[y] != V[z]) for (y,z),k in edges)
        wt = sum(K[k]*(U[y] != V[z]) for (y,z),k in edges)
        lower = sum(sum(prod(q[r[j],k] for j in J) for (y,z),k in edges
                        if U[y] != V[z])
                    for j in (1,2,3) for J in combinations(range(4),j))
        assert off + lower == 16*wt
        assert off == 2*sum(Q[k] == 1 and U[y] != V[z] for (y,z),k in edges)
        # Capacity with both finite cut errors kept, denominator 2 n^2.
        for bit in (0,1):
            m = ys[1-bit]
            l = zs[1-bit]
            diagonal = sum(U[y] == V[z] == bit for (y,z),k in edges)
            supplied = sum(1+Q[k] for (y,z),k in edges if U[y] == bit)
            err1 = 2*supplied - m*(n+sum(Q))
            err2 = 2*diagonal - m*l
            assert m*(n+sum(Q)) <= 2*m*l + 2*off + 2*err2 - err1
            counts['capacities'] += 1
        counts['fourth expansions'] += 1
    # Second moments with an arbitrary family of eligible rows.
    for t,u in pairs:
        rows = [a for a in S if (a,t) in A and (a,u) in A and rng.randrange(3)]
        f = [sum(q[A[a,t],k] == q[A[a,u],k] == 1 for a in rows) for k in S]
        error = sum(abs(4*sum(q[A[a,t],k] == q[A[a,u],k] == 1 for k in S)-n)
                    for a in rows)
        assert 16*n*sum(x*x for x in f) >= max(0,n*len(rows)-error)**2
        counts['seed moments'] += 1
    counts['partial boards'] += 1


def chi(x,k):
    return (-1)**bin(x & k).count('1')


def model(n):
    S = range(n)
    phi, psi = ([rng.randrange(n) for _ in S] for _ in range(2))
    q = [[chi(phi[i],k)*chi(i,psi[k]) for k in S] for i in S]
    for a,b,t,u in product(S, repeat=4):
        r = (a^t,a^u,b^t,b^u)
        h = phi[r[0]]^phi[r[1]]^phi[r[2]]^phi[r[3]]
        Q = [prod(q[i][k] for i in r) for k in S]
        assert sum(Q) == (0 if h else n)
        assert all(Q[k] == chi(h,k) for k in S)
        y,z = rng.randrange(n),rng.randrange(n)
        assert Q[y^z] == chi(h,y)*chi(h,z)
        counts['Walsh rectangles'] += 1
        counts['balanced Walsh products'] += int(bool(h))


for n in range(2,7):
    for _ in range(12):
        check(n)
for n in (2,4,8,16):
    model(n)
print(dict(counts))
