"""Direct one-way graph search and independent reconstruction of Meet.I and Meet.H."""
from array import array
from math import gcd, isqrt
from pathlib import Path
import re


def returns():
    q, cap = 1181895, 92160
    cost = array("I", [cap+1]) * q
    bucket = [[] for _ in range(cap+1)]
    # A virtual start leaves by j >= 2. First return is a target.
    for j in range(2, cap+1):
        x = (2*j-1) % q
        if gcd(x, q) == 1 and j < cost[x]:
            cost[x] = j
            bucket[j].append(x)
    for c in range(2, cap+1):
        # j=1 stays in this bucket. Use a growing queue.
        i = 0
        while i < len(bucket[c]):
            x = bucket[c][i]
            i += 1
            if cost[x] != c:
                continue
            if x == 1:
                assert c == cap
                print("first return product", c)
                return
            for j in range(1, cap//c + 1):
                y = (2*j*x-1) % q
                if c*j < cost[y] and gcd(y, q) == 1:
                    cost[y] = c*j
                    bucket[c*j].append(y)
    raise AssertionError("no return")


def windows(q, t, cap):
    residues = [a for a in range(q)
                if all(gcd(1+2**j*a, q) == 1 for j in range(t+1))]
    starts = {(1 + 2**t*a) % q for a in residues}
    goals = {(1+a) % q for a in residues}
    frontier = [set() for _ in range(cap+1)]
    for x in starts:
        for j in range(2, cap+1):
            y = (2*j*x-1) % q
            if gcd(y, q) == 1:
                frontier[j].add(y)
    seen = set()
    for c in range(2, cap+1):
        while frontier[c]:
            x = frontier[c].pop()
            if x in seen:
                continue
            if x in goals:
                assert c == cap
                print("modulus, length, possible starts, minimum", q, t, len(starts), c)
                return
            seen.add(x)
            for j in range(1, cap//c + 1):
                y = (2*j*x-1) % q
                if y not in seen and gcd(y, q) == 1:
                    frontier[c*j].add(y)
    raise AssertionError("no bridge")


def sweep_primes(n):
    factor = list(range(n+1))
    for p in range(2, isqrt(n)+1):
        if factor[p] == p:
            for a in range(p*p, n+1, p):
                factor[a] = p
    yield 2
    for p in range(3, n+1, 2):
        if factor[p] == p:
            a = p-1
            while a > 1:
                f = factor[a]
                if pow(2, (p-1)//f, p) == 1:
                    break
                while a % f == 0:
                    a //= f
            else:
                yield p


def recurrence(flank):
    source = Path(__file__).with_name("OrbitFlankGrid.lean" if flank else "OrbitMeetCost.lean").read_text()
    packed = [int(re.search(r"def "+name+r" .*?\((0x[0-9a-fA-F]+)", source)[1], 16)
              for name in ("I", "H")]
    limit, n = (121547, 648) if flank else (121501, 600)
    primes = iter(sweep_primes(limit))
    count, prod = 0, 1
    I = [0]
    H = [0, 0, 2, 2, 8] + [10]*4 + [16]*3 + [26]*4
    if flank:
        H = [0, 0, 1, 2, 7] + [9]*3 + [10] + [16]*3 + [26]*4
    for w in range(1, n):
        I.append(max((I[a] + I[w-a] + min(H[a], H[w-a])
                      for a in range(1, w)), default=0))
        if w >= 16:
            while prod < (1 << (I[w]+2*w+1)):
                p = next(primes)
                prod *= p
                count += 1
            H.append(p-2)
    for values, expected in zip((I, H), packed):
        assert sum(v << (18*i) for i, v in enumerate(values)) == expected
    assert count == (4288 if flank else 4284) and p == limit
    print("verified", n, "pairs with", count, "primes through", p)
    for k in sorted({0, 2, 3, 7, 15, 255, 344, 382, 599, n-1}):
        print(k, I[k], H[k], I[k]+H[k], "loss", k+I[k]+H[k])


if __name__ == "__main__":
    returns()
    for test in [(105, 2, 10), (165, 8, 46), (2145, 10, 496)]:
        windows(*test)
    recurrence(False)
    recurrence(True)
