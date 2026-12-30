"""Integer checks for the extra inner-product weight and the one-branch proof."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157309)
stats = Counter()


def matrix_test(n):
    R = range(n)
    pairs = list(product(R, repeat=2))
    A, B, D, U, V = [{ij: rng.randrange(2) for ij in pairs} for _ in range(5)]
    d, e = [[rng.sample(R, n) for _ in R] for _ in range(2)]
    # Coarsen just D. Give every block a common integer denominator.
    I, L = [[{i for i in R if (i < n//2) == b} for b in (True, False)]
            for _ in range(2)]
    denom = (len(I[0])*len(I[1]))**2
    step = {}
    for S, T in product(I, L):
        avg = sum(D[i, l] for i in S for l in T)*denom//(len(S)*len(T))
        for i in S:
            for l in T:
                step[i, l] = avg
    residual = {ij: denom*D[ij]-step[ij] for ij in pairs}
    # Exact unnormalized cut norm by optimizing one side of each sign.
    cut = 0
    for m in range(1 << n):
        y = [sum(residual[i, l] for i in R if m >> i & 1) for l in R]
        cut = max(cut, sum(max(x, 0) for x in y), -sum(min(x, 0) for x in y))
    for j, k in pairs:
        C = {(i, l): A[j, i]*B[k, l]*U[d[j][i], k]*V[e[k][l], j] for i, l in pairs}
        actual = sum(C[z]*D[z]*denom for z in pairs)
        approx = sum(C[z]*step[z] for z in pairs)
        assert abs(actual-approx) <= cut
        val = 0
        for S, T in product(I, L):
            a = {d[j][i]: A[j, i] for i in S}
            b = {e[k][l]: B[k, l] for l in T}
            val += step[min(S), min(T)]*sum(a.get(r, 0)*U[r, k] for r in R)*sum(
                b.get(r, 0)*V[r, j] for r in R)
        assert val == approx
        stats["weighted positions"] += 1


def word_test():
    # Capital names are symbols, lowercase names are rows. p=y', s=r'.
    # W=u', Q=w, B=z', D=v'. A column label is the middle character.
    marked = "xjU yoU yiZ xdZ riT roV xkW poW plB xeB slT soD bdT ceT fdW geU pjQ aiD hkD"
    other = "mkU rlR akS nlQ qoQ aoC"
    G, M = {}, set()
    for flag, cells in [(True, marked), (False, other)]:
        for x, b, t in cells.split():
            for z, value in [(x, t), (t, x)]:
                assert (z, b) not in G
                G[z, b] = value
                if flag:
                    M.add((z, b))
    holes = {("W", "j"), ("s", "i")}

    def walk(v, w):
        for label in w:
            v = G[v, label]
        return v

    def branch(v, b, c):
        for i, j in ((b, c), (c, b)):
            if (v, i) in M and (v, j) in M:
                return True
            if (v, i) in M and (G[v, i], j) in G and (v, j) in G:
                return True  # Occupied cross selects the first marked edge.
            if (v, i) in M and (v, j) in holes and (G[v, i], j) in M:
                return True
        return False

    def swaps(word, recipe):
        for index, end in recipe:
            b, c = word[index:index+2]
            if end in ("left", "both"):
                left = walk("T", word[:index])
            if end in ("right", "both"):
                right = walk("x", word[index+2:][::-1])
            if end == "both":
                assert (left, right, b, c) in [("r", "Q", "o", "l"), ("a", "U", "k", "o")]
                assert all((v, i) in G for v in (left, right) for i in (b, c))
                stats["scalar swaps"] += 1
            else:
                assert branch(left if end == "left" else right, b, c)
                stats["marked swaps"] += 1
            word = word[:index]+c+b+word[index+2:]
        return word.replace("oo", ""), (-1)**len(recipe)

    assert walk("x", "joi") == walk("x", "d")
    assert walk("x", "kol") == walk("x", "e")
    assert swaps("de", [(0, "right")]) == ("ed", -1)
    for start, finish in [("dlok", "lokd"), ("eioj", "ioje")]:
        assert swaps(start, [(0, "left"), (1, "right"), (2, "right")]) == (finish, -1)
    assert swaps("iojlok", [(2, "right"), (1, "both"), (3, "right")]) == ("iljk", -1)
    assert swaps("lokioj", [(2, "left"), (3, "both"), (1, "left")]) == ("likj", -1)
    assert swaps("iljk", [(0, "left"), (2, "right")]) == ("likj", 1)


def skew_test(n):
    R = range(n)
    P = {(x, b): (x+b) % n for x, b in product(R, repeat=2) if rng.randrange(4)}
    M = {(x, t): b for (x, b), t in P.items()}
    T = {(b, t): x for (x, b), t in P.items()}
    g = lambda x, t: 2*((x, t) in M)-1
    keys = set()
    for (b, t), y in T.items():
        C = {a: P[y, M[a, t]] for a in R if (a, b) not in P and
             (a, t) in M and (y, M[a, t]) in P}
        for a, p in product(C, repeat=2):
            d, e = M[a, t], M[p, t]
            key = (d, e, t, y)
            assert key not in keys
            keys.add(key)
            assert (T[d, t], T[e, t], M[y, t]) == (a, p, b)
            assert (g(a, C[p]), g(p, C[a])) == (g(T[d, t], P[y, e]), g(T[e, t], P[y, d]))
            stats["common hole keys"] += 1


if __name__ == "__main__":
    word_test()
    for n in range(2, 10):
        for _ in range(16):
            matrix_test(n)
            skew_test(n+3)
    print(dict(stats))
