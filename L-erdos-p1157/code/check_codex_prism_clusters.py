"""Bookkeeping for prism-clusters. No external dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def template(h, k):
    out = []
    for a in range(h):
        i, l = ("i", a), ("l", a)
        out.extend([(("a", a), i, "t"), (("a", a), l, "u")])
        for b in range(k):
            x, p, j = ("x", a, b), ("p", a, b), ("j", a, b)
            v, w = ("v", b), ("w", b)
            out.extend([(x, j, "t"), (x, i, v), (p, j, "u"), (p, l, v), (p, i, w)])
    assert len(set(out)) == 2*h + 5*h*k
    assert len(set().union(*out)) == 2 + 3*h + (2 + 3*h)*k
    assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(out, 2))
    return out


def check_table(n, binary, density, rng):
    ops = [(rng.sample(range(n), n)) for _ in range(3)]
    p, t, l = {}, {}, {}
    for a, i in product(range(n), repeat=2):
        u, v = ops[0][a], ops[1][i]
        c = ops[2][u ^ v if binary else (u + v) % n]
        if rng.random() < density:
            p[i, a] = c
            t[i, c] = a
            l[a, c] = i
    out = Counter(tables=1)
    g = lambda x, w: 1 if (x,w) in l else -1
    for z, u in product(range(n), repeat=2):
        if z == u:
            continue
        x = {j:t[j,z] for j in range(n) if (j,z) in t and (j,u) in t}
        y = {j:t[j,u] for j in x}
        slots, vals, label = {}, {}, {}
        neighbours = defaultdict(set)
        vectors = {}
        for i in range(n):
            if (i,z) not in t or (t[i,z],u) not in l:
                continue
            b = l[t[i,z],u]
            assert b != i and b not in label.values()
            label[i] = b
            a, r = {}, set()
            for j in x:
                if (i,x[j]) not in p or (i,y[j]) not in p:
                    continue
                v, w = p[i,x[j]], p[i,y[j]]
                if p.get((b,y[j])) != v:
                    continue
                assert v != w and all(v != c and w != d for c,d in r)
                a[j] = v,w
                r.add((v,w))
                neighbours[v,w].add(i)
                vectors[v,w] = {q:g(y[q],v)*g(x[q],w) for q in x}
                out["records"] += 1
            slots[i], vals[i] = a,r
            grouped = {q:sum(vectors[vw][q] for vw in r) for q in x}
            for j,q in product(a, repeat=2):
                v,w = a[j]
                common = g(y[j],a[q][0])
                first = g(y[q],v) == common
                second = g(x[q],w) == common
                assert (vectors[v,w][q] < 0) == (first ^ second)
                out["two_flips"] += 1
            err = sum(len(a)-grouped[q] for q in a)
            assert sum(k*k for k in grouped.values()) >= len(a)**3-2*len(a)*err
        for vw, rows in neighbours.items():
            nbh = {pair for pair in neighbours
                   if 4*sum(vectors[vw][k]*vectors[pair][k] for k in x) >= n}
            degrees = Counter((pair,q) for i in rows for pair in vals[i]&nbh for q in slots[i])
            if not degrees:
                continue
            area = sum(degrees.values())
            assert area == sum(len(nbh&vals[i])*len(slots[i]) for i in rows)
            second = sum(len(nbh & vals[i] & vals[j])*len(slots[i].keys() & slots[j].keys())
                         for i,j in product(rows, repeat=2))
            assert second == sum(d*d for d in degrees.values())
            assert second * (n*len(nbh)) >= area**2
            out["key_rectangles"] += 1
            out["repeated_keys"] += (len(rows)>1)
            for i in rows:
                assert sum(bool({i,label[i]} & {j,label[j]}) for j in rows) <= 4
    return out


if __name__ == "__main__":
    rng = Random(260106)
    counts = Counter()
    for n in (4,5,6,7,8,9,10,11,12,16):
        for density in (.48, .68, .87, 1):
            for binary in ([False,True] if n in (4,8,16) else [False]):
                counts.update(check_table(n, binary, density, rng))
    # Every four chosen edges involve at most four indices of either kind.
    for block in combinations(template(4,4),4):
        assert len(set().union(*block)) >= 8
        counts["template_fours"] += 1
    print(dict(counts))
