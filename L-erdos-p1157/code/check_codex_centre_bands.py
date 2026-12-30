"""Exact slot, transpose, sign and cutoff accounting for centre-bands."""
from itertools import product
from random import Random


def transposed(E):
    return {(z, b, x) for x, b, z in E}


def signs(E, n):
    xz = {(x, z) for x, b, z in E}
    return [[2*int((p, t) in xz)-1 for t in range(n)] for p in range(n)]


def transpose(C):
    return list(zip(*C))


def pairing(E, w, A):
    n = len(w)
    g = signs(E, n)
    P = {(b, x): z for x, b, z in E}
    T = {(b, z): x for x, b, z in E}
    actual = constant = signed = mixed = records = 0
    for b, s in product(range(n), repeat=2):
        unweighted = [0, 0]
        biases = [0, 0]
        singles = cross = 0
        for p, t in product(range(n), repeat=2):
            if (b, p) in P and (s, p) in P and (b, t) in T and (s, t) in T:
                gl = g[T[b, t]][P[s, p]]
                gr = g[T[s, t]][P[b, p]]
                v = g[p][t]
                actual += w[b][s]*v*A[T[b, t]][P[s, p]]
                singles += gl + gr
                cross += v*(gl+gr)
                for i, sign in enumerate((1, -1)):
                    if v == sign:
                        unweighted[i] += int(gl == gr == 1) - int(gl == gr == -1)
            if (b, t) in T and (s, p) in P and (b, p) in P:
                records += 1
                x = T[b, t]
                term = g[p][t]*A[x][P[s, p]]*w[b][s]
                constant += term
                signed += term*(2*int((s, t) in T)-1)
        for i, sign in enumerate((1, -1)):
            biases[i] = singles + sign*cross
            assert biases[i] == 4*unweighted[i]
            mixed += int(biases[i] != 0)
    assert 2*actual == constant+signed
    return actual, records, mixed


def checks():
    rng = Random(741261)
    boards = tests = records = nonzero = imbalanced = 0
    for n in range(2, 11):
        for trial in range(14):
            choices = list(range(n))
            rng.shuffle(choices)
            E = {(x, b, (x+choices[b]) % n) for x, b in product(range(n), repeat=2)
                 if rng.randrange(3)}
            w = [[rng.randrange(-1, 2) for _ in choices] for _ in choices]
            g = signs(E, n)
            # Splitting the second slot is linear. Unbounded parts need
            # no pointwise estimate in the change of variables.
            A = [[rng.randrange(-4, 5) for _ in choices] for _ in choices]
            B = [[g[p][t]-A[p][t] for t in range(n)] for p in range(n)]
            charges = []
            for matrix in g, A, B:
                val, rec, both = pairing(E, w, matrix)
                other, rec_t, both_t = pairing(transposed(E), transpose(w), transpose(matrix))
                assert val == other and both == both_t
                charges.append(val)
                tests += 1
                records += rec+rec_t
                nonzero += (val != 0)
                imbalanced += both+both_t
            assert charges[0] == charges[1]+charges[2]
            boards += 1
    print("Boards, transposes, nonzero, terms, imbalances:",
          boards, tests, nonzero, records, imbalanced)


if __name__ == "__main__":
    checks()
