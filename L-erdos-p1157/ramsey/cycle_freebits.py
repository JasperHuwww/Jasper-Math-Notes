"""Search the UT4 mixed obstruction without degree constraints."""

from itertools import product


def system(v, stack):
    n = len(v)
    N = len(stack)
    def projections(i, x, row):
        w = [0, 0, 0]
        for j, (e, k, bit) in enumerate(stack):
            if (x >> j & 1) and bin((v[i] ^ v[e[0 if row else 1]]) & bit).count("1") % 2:
                w[k] ^= 1
        return w

    variables = {}
    def var(i, x, row, layer):
        for j, (e, k, bit) in enumerate(stack):
            if e[0 if row else 1] == i:
                x &= ~(1 << j)
        return 1 << variables.setdefault((i, x, row, layer), len(variables)+1)

    for x in range(2**N):
        for i in range(n):
            l = (i+1) % n
            A = projections(i, x, True)
            B = projections(l, x, True)
            C = projections(i, x, False)
            for k in (0, 1, 2):
                v0 = var(i, x, True, k) ^ var(i, x, False, k)
                v1 = var(l, x, True, k) ^ var(l, x, False, k)
                if k < 2:
                    rhs = (B[k]^C[k])*(A[k+1]^B[k+1])
                else:
                    rhs = ((B[0]^C[0])*(var(i, x, True, 1)^var(l, x, True, 1)) ^
                           (A[2]^B[2])*(var(l, x, True, 0)^var(i, x, False, 0)^
                                         ((B[0]^C[0])*B[1])))
                yield (x, i, k), v0^v1^rhs


def reduce(v, stack):
    piv = {}
    for key, row in system(v, stack):
        used = {key}
        while row > 1:
            i = row.bit_length()
            if i not in piv:
                piv[i] = row, used
                break
            u, w = piv[i]
            row ^= u
            used ^= w
        if row == 1:
            return False, sorted(used)
    return True, len(piv)


if __name__ == "__main__":
    v = [0, 2, 1, 5, 3, 6, 7]
    s = [((3, 2), 0, 1), ((4, 3), 0, 1), ((0, 0), 1, 2),
         ((4, 3), 2, 6), ((5, 4), 2, 6)]
    for mask in range(1, 1 << len(s)):
        ok, data = reduce(v, [e for i, e in enumerate(s) if (mask >> i & 1)])
        if not ok:
            print(mask, len(data), data)
            break
    else:
        print("all consistent")
