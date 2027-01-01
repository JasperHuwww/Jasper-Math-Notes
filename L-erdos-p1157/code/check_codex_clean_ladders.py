"""Small finite tests of the directed walk proof and the free identities."""
from random import Random
from itertools import product, permutations
from collections import Counter, defaultdict
from fractions import Fraction


rng = Random(95471)
counts = Counter()


def inv(w):
    return tuple(-j for j in w[::-1])


def red(w):
    out = []
    for j in w:
        if out and out[-1] == -j:
            out.pop()
        else:
            out.append(j)
    return tuple(out)


def walks(adj, length):
    def extend(path):
        if len(path) == length:
            if path[0] in adj[path[-1]]:
                yield path
        else:
            for v in adj[path[-1]]:
                yield from extend(path + (v,))
    for u in adj:
        yield from extend((u,))


def directed(adj, k):
    d = max(map(len, adj.values()))
    total = sum(1 for _ in walks(adj, 2*k-2))
    H = 0
    # Deliberately impose asymmetric restrictions, only one forbidden
    # neighbor in the chosen direction. Use matchings at opposite steps.
    bad = Counter()
    fail = {}
    opp = {}
    for u in adj:
        for v in adj[u]:
            fail[u, v] = {t: rng.choice(list(adj[t])) for t in adj if adj[t]}
            covered = set()
            fatal = set()
            E = [(a, b) for a in adj for b in adj[a] if a < b]
            rng.shuffle(E)
            for x, y in E:
                if x not in covered and y not in covered:
                    covered.update([x, y])
                    fatal.update([(x, y), (y, x)])
            opp[u, v] = fatal
    for p in walks(adj, 2*k):
        H += 1
        e = p[:2]
        for j in range(1, k):
            bad[j] += fail[e][p[j]] == p[j+1]
        bad[k] += p[k:k+2] in opp[e]
    assert bad[k] <= d * total
    for j in range(1, k):
        assert bad[j]**2 <= H * d * total
    counts["directed tests"] += k
    counts["closed walks"] += H


def paired(table, n):
    layers = defaultdict(list)
    for x, y, z in table:
        layers[z].append((x, y))
    adj, labels = defaultdict(set), {}
    for z, pairs in layers.items():
        for (x, y), (s, t) in permutations(pairs, 2):
            u, v = (0, x, s), (1, y, t)
            assert v not in adj[u]
            adj[u].add(v)
            adj[v].add(u)
            labels[u, v] = labels[v, u] = z
    assert sum(map(len, adj.values())) == 2*sum(
        len(a)*(len(a)-1) for a in layers.values())
    for u in adj:
        for seq in ([v[1] for v in adj[u]], [v[2] for v in adj[u]],
                    [labels[u, v] for v in adj[u]]):
            assert len(set(seq)) == len(seq)
    # Split into batches even at low degree, so small examples can
    # exercise both splitting and projecting.
    for cap in (2, n):
        out, cp = defaultdict(set), {}
        for u in adj:
            for j, v in enumerate(sorted(adj[u])):
                cp[u, v] = (u, j//cap)
        for u in adj:
            for v in adj[u]:
                out[cp[u, v]].add(cp[v, u])
        projected = set()
        for w in walks(out, 6):
            if w[0][0][0] != 0:
                continue
            p = tuple(u[0] for u in w)
            assert p not in projected
            projected.add(p)
            verts = {v for u in p for v in u[1:]}
            cells = []
            cert = ()
            for j in range(6):
                a, b = p[j], p[(j+1) % 6]
                if j % 2:
                    a, b = b, a
                z = labels[a, b]
                verts.add(z)
                e = (a[1], b[1], z)
                f = (a[2], b[2], z)
                assert e in table and f in table
                cells += [e, f]
                word = (-a[2],) + e + inv(f) + (a[2],)
                assert red(word) == (-a[2], a[1], b[1], -b[2])
                cert += inv(word) if j % 2 else word
            assert not red(cert)
            counts["projected walks"] += 1
            if len(verts) == 18:
                counts["clean ladders"] += 1
                assert len(set(cells)) == 12
                assert sorted(Counter(v for e in cells for v in e).values()) == [2]*18


def words(table, n):
    rows = list(table)
    rng.shuffle(rows)
    times = {e: i for i, e in enumerate(rows)}
    axis = {(p, t): s for s, p, t in rows}
    keys = defaultdict(list)
    births = defaultdict(dict)
    for p, t in axis:
        for q, l in axis:
            if p == q or t == l or (p, l) not in axis or (q, t) not in axis:
                continue
            s, u, v, w = (axis[p, t], axis[p, l], axis[q, l], axis[q, t])
            a, b, c, d = (s,p,t), (u,p,l), (v,q,l), (w,q,t)
            g = (w, q, l)
            assert red(a + inv(d) + g + inv(b) + c + inv(g)) == red((s,-u,v,-w))
            key = (u, v, w)
            page = (a, b, c, d)
            time = max(times[e] for e in page)
            keys[s, key].append(page)
            births[s][key] = min(time, births[s].get(key, time))
            counts["page identities"] += 1
    for pages in keys.values():
        for j in range(4):
            assert len(set(a[j] for a in pages)) == len(pages)
        for a in pages:
            assert sum(bool(set(a).intersection(b)) for b in pages) <= 16
    for size in (1, 2, 4, 9):
        low = {e for e in rows if sum(t < times[e] for t in births[e[0]].values()) < size}
        last = {e[0]: e for e in rows if e in low}
        for e in last.values():
            before, current = 0, 0
            for key, pages in keys.items():
                if key[0] != e[0]:
                    continue
                for a in pages:
                    if not set(a) <= low or times[a[0]] != max(times[b] for b in a):
                        continue
                    if a[0] == e:
                        current += 1
                    else:
                        assert times[a[0]] < times[e]
                        before += 1
            assert current <= len(low)
            assert before <= (size-1)*max([len(p) for p in keys.values()] + [0])
            counts["last low tests"] += 1
        sampled = set(rng.sample(list(product(range(1, n+1), repeat=3)),
                                 min(n**3, (n**3+size-1)//size)))
        for e in rows:
            sel = set(births[e[0]]).intersection(sampled)
            if any(births[e[0]][key] < times[e] for key in sel):
                key = min(sel, key=lambda a: (births[e[0]][a], a))
                assert births[e[0]][key] < times[e]
                counts["earlier keys"] += 1


def main():
    for k in (2, 3, 4):
        for _ in range(40):
            a = {i: set() for i in range(6)}
            for i, j in product(range(6), repeat=2):
                if i < j and len(a[i]) < 3 and len(a[j]) < 3 and rng.randrange(2):
                    a[i].add(j)
                    a[j].add(i)
            directed(a, k)
    for n in range(2, 9):
        for _ in range(16):
            tab = {(1+i, 1+n+j, 1+2*n+(i+j)%n) for i in range(n)
                   for j in range(n) if rng.random() < .72}
            words(tab, n)
            if n <= 6:
                paired(tab, n)
    paired({(1+i, 7+j, 13+(i+j)%6) for i in range(6) for j in range(6)}, 6)
    paired({(1+2*i+b, 7+2*j+b, 13+2*j+(i!=j)) for j in range(3)
            for i in (j, (j+1)%3) for b in (0,1)}, 6)
    p = Fraction(17, 9)
    for j in range(7):
        a = 2/(p+Fraction(1,4))
        assert a*p == 2-a/4
        assert Fraction(7,4) < a*p < p
        p = a*p
    assert counts["clean ladders"] > 0
    print(dict(counts))


if __name__ == "__main__":
    main()
