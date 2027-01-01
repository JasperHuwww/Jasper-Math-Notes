"""Finite checks for crossing-seventeen and crossing-extension. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations as choose, permutations, product
from random import Random

rng = Random(863)
pairs = list(choose(range(4), 2))
types = set(choose(range(6), 3))
hidden = {(1, 2, 3), (0, 2, 4), (0, 1, 5)}
visible = types - hidden
even = {(0, 1, 2), (0, 4, 5), (1, 3, 5), (2, 3, 4)}
assert len(visible) == 17 and even <= visible
counts = Counter()

def proper(cols):
    for (p, i), (q, j) in choose(zip(pairs, cols), 2):
        if i >= 0 and i == j and set(p) & set(q):
            return False
    return True

def graph_counts():
    vals = Counter()
    for c in product(range(-1, 3), repeat=6):
        if not proper(c):
            continue
        t = 6 - c.count(-1)
        vals[t] += 1
        if t < 6:
            for root in range(4):
                nodes = set(range(4))
                total = 0
                while len(nodes) > 1:
                    deg = {v:sum(i >= 0 and v in p and set(p) <= nodes
                                 for p, i in zip(pairs, c)) for v in nodes - {root}}
                    u = min(deg, key=deg.get)
                    assert deg[u] <= 2
                    total += 2 - deg[u]
                    nodes.remove(u)
                assert total == 6 - t
                counts["peelings"] += 1
    assert [vals[i] for i in range(7)] == [1, 18, 99, 192, 126, 36, 6]
    z = F(1, 128)
    s = 3*z + z*z/2 + sum(vals[t]*z**(6-t)/6 for t in range(6))
    assert s < F(72, 1000) and (1-2*s)**4 > F(1, 2) and 1/(1-2*s) < F(6,5)
    print("probability budget", s, float(s))
    for role in sorted(types):
        # The three new vertices, indexed by pairs of the initial vertices.
        n = 0
        for parts in permutations(range(6), 3):
            if all(a not in uv for a, uv in zip(parts, choose(role, 2))):
                n += 1
        assert n == 34
        counts["Pasch part counts"] += 1
    k = F(17*34, 4) + 3*34 + F(3*3*2*4*2, 2) + F(3*3*2*4, 6)
    assert k == F(661,2) and F(5,8)-F(331,16**3) > F(1,2)
    # Check every possible four-star pattern using only the hidden roles.
    for family in product(hidden, repeat=4):
        for labels in product(*(set(family[i]) & set(family[j]) for i,j in pairs)):
            if proper(labels):
                assert len(set(family)) == 1
                counts["hidden stars"] += 1

def proj(t, coords):
    return tuple(t[i] for i in coords)

def latin(E):
    for p in choose(range(3), 2):
        assert len({proj(e,p) for e in E}) == len(E)

def span(es):
    return sum(len(set(col)) for col in zip(*es))

def boxes(E):
    """Enumerate by axes, independently from the record deficit test."""
    lookup = [{proj(e,p):e for e in E} for p in choose(range(3), 2)]
    out = set()
    for p, dic in zip(choose(range(3), 2), lookup):
        by = defaultdict(list)
        for t in E:
            by[t[3-sum(p)]].append(proj(t,p))
        for cells in by.values():
            for (x,y),(a,b) in choose(cells,2):
                if (a,y) in dic and (x,b) in dic:
                    out.add(frozenset([dic[x,y],dic[a,b],dic[x,b],dic[a,y]]))
    return out

def table(n, binary=False):
    return [(x,y,(x^y if binary else (x+y)%n)) for x in range(n) for y in range(n)]

def permuted(E,n):
    maps = [rng.sample(range(n), n) for _ in range(3)]
    return {tuple(f[v] for f,v in zip(maps,t)) for t in E}

def candidates(M,n):
    X,Y,Z = (permuted(M,n) for _ in range(3))
    X = {(y,z):a for a,y,z in X}
    Y = {(x,z):b for x,b,z in Y}
    Z = {(x,y):c for x,y,c in Z}
    cand = [(x,y,z,X[y,z],Y[x,z],Z[x,y]) for x,y,z in product(range(n),repeat=3)
            if (y,z) in X and (x,z) in Y and (x,y) in Z]
    for v in visible - {(3,4,5)}:
        assert len({proj(t,v) for t in cand}) == len(cand)
    counts["candidates"] += len(cand)
    rng.shuffle(cand)
    C = list({t[3:]:t for t in cand}.values())
    for v in visible:
        assert len({proj(t,v) for t in C}) == len(C)
    for p in choose(range(6), 2):
        assert max(Counter(proj(t,p) for t in C).values(), default=0) <= n
    return C

def entry(t, role):
    return tuple((i//3,t[i]) for i in sorted(role, key=lambda a:a%3))

def check_six(M,n):
    C = candidates(M,n)
    # Saturate greedily to stress the erasure test at higher densities.
    used = set()
    rows = []
    for t in C:
        ps = {(p,proj(t,p)) for p in choose(range(6), 2)}
        if not ps & used:
            used |= ps
            rows.append(t)
    bad = set()
    for four in choose(rows, 4):
        counts["six-column quadruples"] += 1
        assert span(four) >= 18
        if span(four) == 18:
            stars = [tuple(i for i in range(6) if any(w != t and w[i] == t[i] for w in four))
                     for t in four]
            assert all(len(s) == 3 for s in stars)
            if all(s in hidden for s in stars):
                assert len(set(stars)) == 1
            else:
                bad.add(four[0])
    rows = [r for r in rows if r not in bad]
    L = [entry(t,v) for t in rows for v in even]
    old = [entry(t,v) for t in rows for v in hidden]
    latin(L)
    latin(old)
    assert {q for q in boxes(L) if span(q) == 6} == {
        frozenset(entry(t,v) for v in even) for t in rows}
    assert len(boxes(old)) == sum(len(boxes([entry(t,v) for t in rows])) for v in hidden)
    assert len(boxes(old)) <= 3*len(boxes(M))
    counts["intrinsic switches"] += len(rows)

def check_append(M,n,b):
    # Finite examples check implications of avoiding the listed events.
    for trial in range(100):
        fam = [t+tuple(rng.randrange(128*b*n) for _ in range(b)) for t in M]
        if any(span(p) < 2*(3+b)-1 for p in choose(fam, 2)):
            continue
        if all(span(p)>4*(3+b)-6 or span([t[:3] for t in p])==6 for p in choose(fam,4)):
            break
    else:
        raise AssertionError("finite sampling retries")
    for p in choose(fam,4):
        counts["appended quadruples"] += 1
        if span([t[:3] for t in p]) <= 7:
            counts["rainbow witnesses"] += 1
            assert all(len({t[i] for t in p}) == 4 for i in range(3,3+b))
    for ax in choose(range(3+b),3):
        L = [proj(t,ax) for t in fam]
        latin(L)
        if ax != (0,1,2):
            assert all(span(p)>6 for p in boxes(L))
    if b == 3:
        rows = [proj(t,(0,1,5,3,4,2)) for t in fam]
        assert [proj(t,(0,1,5)) for t in rows] == M
        L = [entry(t,v) for t in rows for v in even]
        latin(L)
        assert len([p for p in boxes(L) if span(p)==6]) == len(M)

if __name__ == "__main__":
    graph_counts()
    for n in range(2, 9):
        for i in range(7):
            M = [e for e in table(n, i%2 and n in (2,4,8)) if i < 2 or rng.random() < .72]
            check_six(M,n)
            if n <= 5 and i <= 2:
                for b in (1,3):
                    check_append(M,n,b)
    print(dict(counts))
