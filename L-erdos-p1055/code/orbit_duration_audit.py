"""Independent arithmetic checks of the local Duration certificates."""
from pathlib import Path
from math import gcd
import re

ROOT = Path(__file__).parent
DATA = (ROOT / 'OrbitDurationData.lean').read_text()
GRID = (ROOT / 'OrbitDurationNumbers.lean').read_text()


def unpack(src, name, size):
    token = r'def ' + name + r' \(\w : ℕ\) := \(0x([0-9a-f]+) >>> \((\d+)\*\w\)\) % (\d+)'
    raw, width, base = re.search(token, src).groups()
    value, k, b = int(raw, 16), int(width), int(base)
    assert b == 1 << k and value < b**size
    return [(value >> (k*i)) % b for i in range(size)]


def caps(q, a, b, src, minimum, last):
    v = unpack(DATA, 'v'+str(q), q)
    f = unpack(DATA, 'f'+str(q), last+1)
    assert (1 << (last+1)) <= minimum**2
    checks = 0
    peak = max(v)
    for x, val in enumerate(v):
        if gcd(q, x) != 1:
            assert val == 0
            continue
        assert val > 0
        # Derive the stopping point instead of reading the packed j-table.
        cost = src if x == 1 else val
        d = 2 if x == 1 else 1
        while d**a * cost < b*peak:
            assert b*v[(2*d*x-1) % q] <= d**a * cost
            checks += 1
            d += 1
    for w, bound in enumerate(f):
        lim = 1 << (w+1)
        assert lim <= minimum or (lim-1)**a * src < b**(bound+1) * v[1]
    print('modulus', q, 'label tests', checks, 'caps', f)
    return f


def full_primes(n):
    smallest = list(range(n+1))
    for p in range(2, n+1):
        if smallest[p] != p:
            continue
        for j in range(p*p, n+1, p):
            if smallest[j] == j:
                smallest[j] = p
        t = p-1
        while t > 1:
            q = smallest[t]
            if pow(2, (p-1)//q, p) == 1:
                break
            while t % q == 0:
                t //= q
        else:
            yield p  # includes the separate Sweep modulus 2


def main():
    F = [caps(*params) for params in [
        (15, 3, 6, 27, 16, 7), (165, 2, 2, 16, 48, 10),
        (2145, 2, 2, 32768, 540, 17)]]
    G, H = (unpack(GRID, name, 764) for name in ('G', 'H'))
    T = [g+h+(w == 8) for w, (g, h) in enumerate(zip(G, H))]
    assert all(seq == sorted(seq) for seq in (G, H, T))
    assert (G[-1], H[-1], T[-1]) == (64436, 121137, 185573)

    def side(w, h):
        for fl, threshold in zip(reversed(F), (11, 9, 3)):
            if h >= threshold and w < len(fl):
                return min(fl[w], G[w])
        return G[w]

    count = 0
    for w in range(764):
        for i in range(w+1):
            j = w-i
            assert T[i]+T[j] <= T[w]
            h = min(H[i], H[j])
            for t in (min(2, h), min(8, h), min(10, h), h):
                a, b = side(i, t), side(j, t)
                assert a == 0 or b == 0 or a+b+t <= G[w]
                count += 1
    print('ordered split tests', count)

    # Recompute all available sweep products, even where Lean reuses Flank.
    ps = list(full_primes(H[-1]+2))
    index, product = 0, 1
    for w in range(16, 764):
        while index < len(ps) and ps[index] <= H[w]+2:
            product *= ps[index]
            index += 1
        assert product >= 1 << (G[w]+w+1)
    print('sweep moduli through', H[-1]+2, len(ps))
    thresholds = {12:58, 44:781, 132:7289, 388:49859, 478:74714, 644:152761, 760:185577}
    for w, t in thresholds.items():
        assert T[w+3]+4 == t
    print('finite gains and strict cutoffs', sorted(thresholds.items()))


if __name__ == '__main__':
    main()
