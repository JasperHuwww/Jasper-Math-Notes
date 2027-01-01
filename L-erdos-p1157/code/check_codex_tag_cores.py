"""Independent finite tests for the pinned counting exponents in tag-triples and tag-four."""
from itertools import combinations, permutations, product
from collections import defaultdict, Counter

pc = [bin(i).count("1") for i in range(1 << 8)]


def bits(x):
    while x:
        v = x & -x
        yield v
        x ^= v


def subsets(x):
    t = x
    while t:
        yield t
        t = (t - 1) & x


def canonical(F, n):
    by_role = defaultdict(list)
    for i in range(n):
        by_role[tuple(sorted(pc[a] for a in F if a & (1 << i)))].append(i)
    choices = [tuple(permutations(by_role[r])) for r in sorted(by_role)]
    out = None
    for blocks in product(*choices):
        order = tuple(i for b in blocks for i in b)
        p = {1 << i: 1 << j for j, i in enumerate(order)}
        z = tuple(sorted(sum(p[x] for x in bits(a)) for a in F))
        if out is None or z < out:
            out = z
    return out


def connected(F, U):
    v = U & -U
    old = 0
    while v != old:
        old = v
        for a in F:
            if a & v:
                v |= a
    return v == U


def cores(n, t):
    full = (1 << n) - 1
    wanted = n + t - 2
    pairs = [a for a in range(full + 1) if pc[a] == 2]
    rich = [a for a in range(full + 1) if 3 <= pc[a] <= t]
    seen = set()
    for r in range(2*t - 3):
        for A in combinations(rich, r):
            if sum(pc[a] - 2 for a in A) > 2 * t - 4:
                continue
            if any(pc[x & y] > 1 for x, y in combinations(A, 2)):
                continue
            l = wanted - sum(pc[a] - 1 for a in A)
            small = [e for e in pairs if all((e & a) != e for a in A)]
            if l < 0:
                continue
            for B in combinations(small, l):
                F = A + B
                if any(sum(bool(a & i) for a in F) < 2 for i in bits(full)):
                    continue
                if not connected(F, full):
                    continue
                if t == 2 and n % 2:
                    continue
                k = canonical(F, n)
                if k not in seen:
                    seen.add(k)
                    yield k


def deficit(F, U):
    return sum(max(pc[x & U]-1, 0) for x in F)


def three_axes(O):
    # Meetings receive original coordinate indices, distinct at each record.
    def extend(i, masks):
        if i == len(O):
            return True
        used = set()
        for j, mask in enumerate(masks):
            if mask in used or mask & O[i]:
                continue
            used.add(mask)
            more = list(masks)
            more[j] |= O[i]
            if extend(i + 1, more):
                return True
        return False
    return extend(0, [0, 0, 0])


def maximal_old(F, full, t, axes):
    # Extra conditions such as actual three-axis colourability are ignored.
    if t < 4:
        yield F
        return
    fours = [u for u in subsets(full) if pc[u] == 4]
    maximal = []
    for z in subsets((1 << len(F))-1):
        if any(z & y == z for y in maximal):
            continue
        O = tuple(x for j, x in enumerate(F) if (z >> j) & 1)
        if any(sum(bool(x & i) for x in O) > 3 for i in bits(full)):
            continue
        if (not three_axes(O) if axes else any(deficit(O, u) > 4 for u in fours)):
            continue
        yield O
        maximal.append(z)


def test_pins(n, t, F, O):
    full = (1 << n) - 1
    new = tuple(a for a in F if a not in O)
    # Exact best placement exponent by erasing one record at a time.
    cost = {}
    for U in subsets(full):
        for v in bits(U):
            old_degree = sum(bool(a & v and a & (U ^ v)) for a in O)
            new_degree = sum(bool(a & v and a & (U ^ v)) for a in new)
            cost[U, v] = 2 - min(old_degree, 2) - new_degree
    distance = {full: 0}
    for U in subsets(full):
        for v in bits(U):
            x = distance[U] + cost[U, v]
            distance[U ^ v] = min(distance.get(U ^ v, 999), x)
    ans = Counter()
    for H in subsets(full):
        h = pc[H]
        d = deficit(F, H)
        u = n-h
        c = max(t-u, max(pc[a & H] for a in F), 1)
        if t == 4:
            if d >= h:
                c = max(c, 3)
            if d > h:
                c = max(c, 4)
        if c > t or c > h:
            continue
        slack = u - (t-c) - distance[H]
        assert slack >= 0, (n, t, F, O, H, c, slack)
        ans["pins"] += 1
        ans["sharp"] += (slack == 0)
    return ans


def main():
    for t in (2, 3, 4):
        for n in range(max(t + 1, 4), 7):
            stats = Counter()
            for F in cores(n, t):
                stats["cores"] += 1
                for axes in ([False, True] if t == 4 else [False]):
                    pre = "axes_" if axes else ""
                    for O in maximal_old(F, (1 << n) - 1, t, axes):
                        stats[pre+"masks"] += 1
                        stats.update({pre+k:v for k,v in test_pins(n, t, F, O).items()})
            print("classes", t, "records", n, dict(stats), flush=True)
    # A K4 minus an edge with a new vertex attached to its two degree-two
    # vertices. If all meetings could be old, the root would lose one power.
    F = tuple((1 << a) | (1 << b) for a, b in
              [(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(3,4)])
    try:
        test_pins(5, 4, F, F)
    except AssertionError as err:
        assert err.args[0][-1] == -1
        assert not three_axes(F)
        print("negative control: fails the count and does not admit three axes")
    else:
        raise AssertionError("negative control missing")


if __name__ == "__main__":
    main()
