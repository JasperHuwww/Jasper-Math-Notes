"""Independent scalar elimination for the loop and all forward faces."""
from itertools import product
from check_third_cycle import vertices


def eliminate(bits, p):
    # Coefficients J_i(f) at 13 and L_i(h) at 24. Integers mod p.
    n = len(bits)
    assert not bits[0]
    A = bits+[0]
    d = [y-x for x, y in zip(A, A[1:])]
    l = [y+x for x, y in zip(A, A[1:])]
    piv = {}
    def reduce_row(eq):
        eq = {i:v % p for i, v in eq.items() if v % p}
        while eq:
            a = max(eq)
            if a == 0:
                return False
            if a not in piv:
                inv = pow(eq[a], -1, p)
                piv[a] = {i:(v*inv) % p for i, v in eq.items()}
                return True
            scale = eq[a]
            for i, v in piv[a].items():
                eq[i] = (eq.get(i, 0)-scale*v) % p
                if not eq[i]:
                    del eq[i]
        return True

    def j(i, face):
        return 1+(i % n)*n+face
    def m(i, face):
        return n*n+j(i, face)
    for f in range(n):
        U, W = 0, 0
        for i in range(n):
            if i == 0 or i == f:
                assert reduce_row({j(i, f):1})
                assert reduce_row({m(i, f):1})
            if i == (f+1) % n:
                assert reduce_row({j(i, f):1, 0:-U})
                assert reduce_row({m(i, f):1, 0:-W})
            U += (l[i]-l[f])*d[i]
            W += l[i]*d[i]
        assert U == W == 0

    for f, h in product(range(n), repeat=2):
        if f == h:
            continue
        row = {0:0}
        U = 0
        for i in range(n):
            if (i == f and i == (h+1) % n) or (i == h and i == (f+1) % n):
                if not reduce_row(row):
                    return False
            for key, coef in [(m(i+1, h), l[i]-l[f]), (m(i, h), l[f]-l[i]),
                              (j(i+1, f), d[i]), (j(i, f), d[i])]:
                row[key] = row.get(key, 0)+coef
            row[0] -= (U+(l[i]-l[f])*A[i+1])*d[i]
            U += (l[i]-l[f])*d[i]
        if not reduce_row(row):
            return False
    return True


def alternating(bits):
    return sum((-1)**i*x*y for i, (x, y) in enumerate(zip(bits, bits[1:]+[0])))


if __name__ == "__main__":
    v = vertices([23, 15, 25, 28, 26])
    for bit in range(5):
        seq = [x >> bit & 1 for x in v]
        print(bit, alternating(seq), [eliminate(seq, p) for p in (2, 3, 5)])
    total = excluded = extra = 0
    for n in range(3, 9):
        for x in product((0, 1), repeat=n-1):
            seq = [0]+list(x)
            for p in (2, 3, 5):
                success = eliminate(seq, p)
                total += 1
                if (2*alternating(seq)) % p:
                    assert not success
                    excluded += 1
                else:
                    extra += not success
    print("systems, forced contradictions, further failed systems", total, excluded, extra)
