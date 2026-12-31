"""Integer checks for the local flattening and counting tests."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_latin_tensors import octs
from check_codex_crossing_rank import rank

rng = Random(86015)
tot = Counter()


def multiply(S, T):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*T)] for row in S]


def signs(L, m):
    return [[rng.choice([-1, 1]) if L.get(x) == y else 0
             for x in range(m)] for y in range(m)]


def local_rank(S, T):
    m = len(S)
    zero = [0]*m
    rows = [list(map(int, (j == i for j in range(m)))) for i in range(m)]
    block = [zero+u+v for u, v in zip(rows, S)]
    block += [[-a for a in u]+zero+v for u, v in zip(rows, T)]
    block += [[-a for a in u+v]+zero for u, v in zip(S, T)]
    A, B = multiply(S, T), multiply(T, S)
    C = [[a-b for a, b in zip(x, y)] for x, y in zip(A, B)]
    r = rank(C)
    assert rank(block) == 2*m+r
    assert sum(any(col) for col in zip(*C)) <= 2*r
    return r


def board(n, H, M):
    N = octs(n, M)
    full = len(H) == n*n
    allw = Counter()
    seen = Counter()
    lost = Counter()
    for o in range(n):
        base = [(x, y) for (x, y), z in H.items() if z == o]
        m = len(base)
        L = [{i: j for i, (x, _) in enumerate(base) for j, (_, y) in enumerate(base)
              if H.get((x, y)) == s} for s in range(n)]
        mark = [{i for i, (x, _) in enumerate(base) for j, (_, y) in enumerate(base)
                 if M.get((x, y)) == s} for s in range(n)]
        joint = sums = both = cap = sum_meet = both_meet = 0
        for s, t in product(range(n), repeat=2):
            r = local_rank(signs(L[s], m), signs(L[t], m))
            w = h = q = u = 0
            for i, j in L[t].items():
                if j not in L[s]:
                    continue
                a, b = i in mark[t], j in mark[s]
                same = L[t].get(L[s].get(i)) == L[s][j]
                w += a or b
                h += a and b
                q += same and (a or b)
                u += same and a and b
            assert max(w-2*r, 0) <= q and max(h-2*r, 0) <= u
            allw[s, t] += w
            seen[s, t] += q
            lost[s, t] += 2*r
            joint += h
            sums += max(w-2*r, 0)
            both += max(h-2*r, 0)
            sum_meet += q
            both_meet += u
            cap += 2*r
            tot["triples of labels"] += 1
            if len({s, t, o}) < 3:
                tot["repeated labels"] += 1
            if w > q:
                tot["paths missing the reverse"] += w-q
                if w-q == 2*r:
                    tot["tight nonzero support bounds"] += 1
        check_joint = sum(sum((x, v) in M for _, v in base)*sum((v, y) in M for v, _ in base)
                          for x, y in base)
        assert joint == check_joint
        assert sums <= sum_meet and sum_meet**8 <= 2**8*N*n**19
        assert both <= both_meet and both_meet**4 <= N*n**7
        assert max(0, joint-cap)**4 <= N*n**7
        tot["pivots"] += 1
    if full:
        sizes = Counter(M.values())
        for s, t in product(range(n), repeat=2):
            assert allw[s, t] == n*n-(n-sizes[s])*(n-sizes[t])
        assert sum(allw.values()) == n**4-(n*n-len(M))**2
        assert max(sum(allw.values())-sum(lost.values()), 0)**8 <= 2**8*N*n**27
    tot["full" if full else "partial"] += 1


if __name__ == "__main__":
    for n in (2, 3):
        H = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
        for mask in range(1 << (n*n)):
            M = {j: s for k, (j, s) in enumerate(H.items()) if mask >> k & 1}
            board(n, H, M)
            board(n, M, M)
    # Twisted additive boards of order 4 and 6, including nonassociative loops.
    for a, b in ((2, 2), (2, 3), (3, 2)):
        for _ in range(15):
            off = [[rng.randrange(b) for _ in range(a)] for _ in range(a)]
            H = {(i*b+x, j*b+y): (i+j) % a*b+(x+y+off[i][j]) % b
                 for i, j in product(range(a), repeat=2)
                 for x, y in product(range(b), repeat=2)}
            M = {xy: s for xy, s in H.items() if rng.randrange(2)}
            B = {xy: s for xy, s in H.items() if xy in M or rng.randrange(3)}
            board(a*b, H, M)
            board(a*b, B, M)
    assert tot["paths missing the reverse"] and tot["tight nonzero support bounds"]
    print(dict(tot))
