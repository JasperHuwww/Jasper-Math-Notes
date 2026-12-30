"""Explore necessary mixed conditions for direct class-three face lifts over F_2."""

from itertools import product, permutations


def solve(vertices, rank, mode, include_loop=True, include_partial=True):
    n = len(vertices)
    slots = ([(0, 0)] if include_loop else [])+[(i, (i+1) % n) for i in range(n)]
    slots += [e[::-1] for e in slots if e[0] != e[1]]
    keys = [(e, h) for e in slots for h in range(rank)]
    X = {(i, k): (vertices[i] ^ vertices[k[0][0]]) >> k[1] & 1
         for i in range(n) for k in keys}
    Y = {(i, k): (vertices[i] ^ vertices[k[0][1]]) >> k[1] & 1
         for i in range(n) for k in keys}
    variables = {}
    basis = {}
    def var(a, b, slot):
        return 1 << variables.setdefault((a, b, slot), len(variables)+1)
    def impose(v):
        while v > 1:
            i = v.bit_length()
            if i not in basis:
                basis[i] = v
                return True
            v ^= basis[i]
        return not v

    def delta(i, k):
        return X[i, k] ^ X[(i+1) % n, k]
    def label(i, k):
        return X[(i+1) % n, k] ^ Y[i, k]
    A, B = {}, {}
    for a, b in permutations(keys, 2):
        if a[0] == b[0]:
            continue
        H = var(a, b, -1)
        for i in range(n):
            if mode == "free":
                z = var(a, b, i)
            elif mode == "linear":
                z = var(a, b, -2)
                for j in range(rank):
                    if vertices[i] >> j & 1:
                        z ^= var(a, b, j)
            elif mode == "own":
                z = var(a, b, -2)
                for j in range(rank):
                    if vertices[i] >> j & 1:
                        z ^= var(a, b, j)
                z ^= var(a[1], b[1], 100+i)
            else:
                raise ValueError(mode)
            A[i, a, b] = z
            B[i, a, b] = z ^ H
            if (i in (a[0][0], b[0][0]) and not impose(z) or
                i in (a[0][1], b[0][1]) and not impose(z ^ H)):
                return "degree2", a, b
            H ^= label(i, a)*delta(i, b)
        assert H == var(a, b, -1)
    cnt = 0
    for A0, B0, C0 in permutations(slots, 3):
        hits = {i for i, j in (A0, B0, C0)} & {j for i, j in (A0, B0, C0)}
        for aa, bb, cc in product(range(rank), repeat=3):
            a, b, c = (A0, aa), (B0, bb), (C0, cc)
            h, h_at = 0, None
            for i in range(n):
                j = (i+1) % n
                if include_partial and i in hits:
                    if h_at is None:
                        h_at = h
                    elif not impose(h ^ h_at):
                        return "partial", a, b, c, i, cnt, len(basis)
                if label(i, a):
                    h ^= A[j, b, c] ^ A[i, b, c]
                if delta(i, c):
                    h ^= A[j, a, b] ^ B[i, a, b] ^ (label(i, a)*X[j, b])
            if not impose(h):
                return "closure", a, b, c, cnt, len(basis)
            cnt += 1
    return "consistent", cnt, len(basis), len(variables)


if __name__ == "__main__":
    for loop in (True, False):
        for partial in ((True, False) if loop else (True,)):
            for mode in ("linear", "own", "free"):
                print(loop, partial, mode, solve([0, 2, 1, 5, 3, 6, 7], 3, mode, loop, partial), flush=True)
