"""Short endpoint multiplicities and the five-edge obstruction."""
from collections import Counter
from itertools import product, permutations

M = tuple(tuple(int(x) for x in word)
          for word in ("012345", "103254", "234501", "345012", "450123", "521430"))


def latin(table):
    n = len(table)
    return all(set(row) == set(range(n)) for row in table) and all(
        set(col) == set(range(n)) for col in zip(*table))


def word_histograms(table):
    assert latin(table)
    n = len(table)
    periods = Counter()
    counts = [Counter() for _ in range(6)]
    for x, s, t in product(range(n), table, table):
        u = x
        for a in range(6):
            counts[a][x, s[u]] += 1
            u = s.index(t[u])
            if u == x:
                periods[a+1] += 1
    assert periods[6] == n**3
    for a in (0, 1, 2, 5):
        assert len(counts[a]) == n*n and set(counts[a].values()) == {n}
    assert counts[3] == counts[4]
    return counts, periods


def test_base():
    counts, periods = word_histograms(M)
    assert [periods[i] for i in [2, 3, 6]] == [72, 108, 216]
    for x in range(6):
        assert sorted(counts[3][x, y] for y in range(6)) == [3, 3, 6, 6, 6, 12]
        assert counts[3][x, x] == 12
    print("base", counts[3], periods)


def check_local_charges():
    internal = 0
    for d in (4, 6):
        for chosen in product(range(2), repeat=d):
            # One randomly oriented hole per antidiagonal among antipodal choices.
            holes = set()
            for l, bit in enumerate(chosen):
                candidates = [(i, (l-i) % d) for i in range(d)
                              if (l-2*i) % d in (d//2, d//2+1)]
                assert len(candidates) == 2
                holes.add(candidates[bit])
            assert len(holes) == d
            for i in range(d):
                k = (i+d//2) % d
                for shift in range(2):
                    assert (i, (k+shift) % d) in holes or (k, (i+shift) % d) in holes
            internal += 1
    print("antipodal patterns", internal)


def check_lift():
    # Order-36 product, explicitly keep every cycle not meeting marked positions.
    n = len(M)
    N = n*n
    lifted = tuple(tuple(n*s[x]+t[y] for x, y in product(range(n), repeat=2))
                   for s, t in product(M, repeat=2))
    word_histograms(lifted)
    table = [[None]*N for _ in range(N)]
    for s, row in enumerate(lifted):
        for x, y in enumerate(row):
            table[x][y] = s
    holes = {(x, x) for x in range(N)}
    for x, y in holes:
        table[x][y] = None
    load4, load6 = Counter(), Counter()
    for s, t in permutations(lifted, 2):
        alive = {x for x in range(N) if (x, s[x]) not in holes and (x, t[x]) not in holes}
        for x in alive:
            orbit = [x]
            while True:
                u = s.index(t[orbit[-1]])
                if u not in alive or u == x:
                    break
                orbit.append(u)
            if u != x:
                continue
            d = len(orbit)
            for a in {2 % d, -1 % d}:
                if (x, s[orbit[a]]) in holes:
                    load4[x, s[orbit[a]], a == 2] += 1
            if d == 6:
                for a in (3, 4):
                    if (x, s[orbit[a]]) in holes:
                        load6[x, s[orbit[a]], a] += 1
    assert all(v <= N for v in load4.values())
    print("per hole and offset, max loads", max(load4.values()), max(load6.values()), "order", N)


if __name__ == "__main__":
    test_base()
    check_local_charges()
    check_lift()
