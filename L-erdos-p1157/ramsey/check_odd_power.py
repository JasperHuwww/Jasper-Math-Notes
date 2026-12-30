"""Exact endpoint counts for reduced Latin arrays. No numerical optimization."""
from collections import Counter
from itertools import permutations
from math import gcd
from check_odd_short import M


def reduced_latin(n):
    rows = [tuple(range(n))]
    options = [[] for _ in range(n)]
    for p in permutations(range(n)):
        if all(i != x for i, x in enumerate(p)):
            options[p[0]].append(p)

    def visit():
        i = len(rows)
        if i == n:
            yield tuple(rows)
            return
        for p in options[i]:
            if all(all(x != y for x, y in zip(q, p)) for q in rows):
                rows.append(p)
                yield from visit()
                rows.pop()
    yield from visit()


def endpoint_data(table):
    n = len(table)
    cycles = Counter()
    for s in table:
        for t in table:
            p = tuple(s.index(z) for z in t)
            for x in range(n):
                y = x
                seq = []
                while not seq or y != x:
                    seq.append(s[y])
                    y = p[y]
                cycles[x, tuple(seq)] += 1
    period = 1
    for _, seq in cycles:
        period *= len(seq) // gcd(period, len(seq))
    hist = []
    for r in range(period):
        counts = [0]*(n*n)
        for (x, seq), v in cycles.items():
            counts[n*x+seq[r % len(seq)]] += v
        assert min(counts) >= 1 and sum(counts) == n**3
        hist.append(tuple(counts))
    for r, h in enumerate(hist):
        assert h == hist[(1-r) % period]
        if r in {0, 1, 2, period-1}:
            assert set(h) == {n}
    return period, hist


def ratio_num(h):
    # exp(n**3 * D) = ratio_num(h)/n**(n**3).
    result = 1
    for v, count in Counter(h).items():
        result *= v**(v*count)
    return result


def test_all(n):
    count = 0
    data = Counter()
    max_info = {}
    witness = {}
    for table in reduced_latin(n):
        count += 1
        period, hist = endpoint_data(table)
        if 6 % period:
            continue
        endpoint = hist[3 % period]
        data[period, tuple(sorted(Counter(endpoint).items()))] += 1
        num = ratio_num(endpoint)
        if num > max_info.get(period, 0):
            max_info[period] = num
            witness[period] = table
        assert num**2 < n**(3*n**3-n*n)
    expected = [0, 1, 1, 1, 4, 56, 9408]
    assert count == expected[n]
    print("order", n, "reduced", count, "period divides 6", sum(data.values()))
    for key, value in sorted(data.items()):
        print(key, value)
    if n == 6:
        print("extremizer", witness[6])
        print("example optimal", ratio_num(endpoint_data(M)[1][3]) == max_info[6])
        print("max law", Counter(endpoint_data(witness[6])[1][3]))


if __name__ == "__main__":
    for order in range(2, 7):
        test_all(order)
