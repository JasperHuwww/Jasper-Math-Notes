"""Integer projection and prediction checks for shared-pin.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(13800101)
stats = Counter()


def tables():
    for mask in range(512):
        yield 3, [(i, j, (i+j) % 3) for i, j in product(range(3), repeat=2)
                  if mask >> (3*i+j) & 1]
    for n in (4, 5, 6, 8):
        for p in (4, 5, 7, 9, 10):
            yield n, [(i, j, (i+j) % n) for i, j in product(range(n), repeat=2)
                      if rng.randrange(10) < p]
        for _ in range(3):
            cells = list(product(range(n), repeat=3))
            rng.shuffle(cells)
            T = []
            for t in cells:
                if all(sum(a == b for a, b in zip(t, u)) < 2 for u in T):
                    T.append(t)
            yield n, T


def raw(table):
    # Read a rectangular shadow directly, independently of the open paths.
    T = {(a, b): c for a, b, c in table}
    H, J = defaultdict(Counter), Counter()
    for (p, w), (l, v) in product(T, repeat=2):
        if (p, v) in T and (l, w) in T:
            H[T[p, v], T[l, v], T[l, w]][T[p, w]] += 1
    for row in H.values():
        for a, b in product(row, repeat=2):
            J[a, b] += row[a]*row[b]
    return H, J


def audit(n, T):
    Y, B = raw([(x, z, y) for x, y, z in T])
    _, A = raw([(y, z, x) for x, y, z in T])
    entry = {(x, y): z for x, y, z in T}
    owner = {(y, z): x for x, y, z in T}
    assert len(T) == len(entry) == len(owner)
    R = range(n)
    f = {(x, y): 2*int((x, y) in entry)-1 for x, y in product(R, repeat=2)}
    D = {(x, s): sum(w for (y, t), w in B.items() if f[x, y]*f[x, t] != f[s, y]*f[s, t])
         for x, s in product(R, repeat=2)}
    pi, pair = Counter(), Counter()
    for (a, b, c), H in Y.items():
        seen = set()
        for s in R:
            u = entry.get((s, a))
            j = owner.get((b, u))
            z = entry.get((j, c))
            if z is None:
                continue
            assert z not in seen
            seen.add(z)
            cols = [(y, owner[y, z], w) for y, w in H.items() if (y, z) in owner]
            for y, x, w in cols:
                pi[x, s] += w
                for t, xp, v in cols:
                    pair[s, z, y, t, x, xp] += w*v
            stats["defined paths"] += 1
    assert pi == A
    proj = [Counter() for _ in range(6)]
    good = err = hits = 0
    for (s, z, y, t, x, xp), w in pair.items():
        assert w == pair[s, z, t, y, xp, x]
        assert A[x, s]*A[xp, s]*B[y, t] > 0
        for C, key in zip(proj, [(x, s), (xp, s), (x, y, t), (xp, y, t), (s, y, t), (z, y, t)]):
            C[key] += w
        b = f[s, y]*f[s, t]
        good += w*(b == 1)
        err += w*(b != f[x, t])
        hits += w*(f[x, t] == f[xp, y] == 1)
        stats["distinct hits"] += int(x != xp and f[x, t] == f[xp, y] == 1)
        stats["two-column records"] += 1
    assert sum(pi.values())**2 <= 2*good*n**4
    assert good <= hits + 2*err
    for C in proj[:2]:
        assert all(w <= n*A[x, s] for (x, s), w in C.items())
    for C in proj[2:]:
        assert all(w <= B[y, t] for (i, y, t), w in C.items())
    stats["projected atoms"] += sum(map(len, proj))

    # A common library with row restrictions, including non-symmetric ones.
    queries = list(B)
    for k in range(4):
        L = rng.sample(queries, min(k, len(queries)))
        words = [tuple(f[x, y]*f[x, t] for y, t in L) for x in R]
        rep = [words.index(w) for w in words]
        heavy = [words.count(w) >= 1 + (k == 3) for w in words]
        allowed = {(x, s) for x, s in pi if rep[x] == rep[s] and heavy[x]
                   and (k == 0 or (k == 1 and x <= s) or (k >= 2 and D[x, s]*2 <= n**5))}
        mass = sum(pi[x, s] for x, s in allowed)
        predicted = actual = lost = 0
        for (s, z, y, t, x, xp), w in pair.items():
            if (x, s) not in allowed or (xp, s) not in allowed:
                continue
            sign = f[rep[s], y]*f[rep[s], t]
            predicted += w*(sign == 1)
            actual += w*(f[x, t] == f[xp, y] == 1)
            lost += w*(sign != f[x, t])
        independent = sum(D[x, rep[x]] for x in R if heavy[x])
        assert mass*mass <= 2*predicted*n**4
        assert predicted <= actual+2*lost
        assert lost <= independent
        stats["library checks"] += 1
        stats["strict representative loss"] += int(lost > 0)
    stats["orientations"] += 1


if __name__ == "__main__":
    for size, table in tables():
        for i in range(3):
            audit(size, [t[i:]+t[:i] for t in table])
        stats["tables"] += 1
    print(sorted(stats.items()))
