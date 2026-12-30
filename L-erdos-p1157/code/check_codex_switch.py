"""Exact finite checks for the two switch arguments and odd returns."""
from collections import Counter
from itertools import product
from random import Random


def sign_check(table, masks):
    n = len(table)
    I = range(n)
    pairs = list(product(I, repeat=2))
    triples = list(product(I, repeat=3))
    col = {(x, table[x][y]): y for x, y in pairs}
    row = {(y, table[x][y]): x for x, y in pairs}
    assert len(col) == len(row) == n*n
    records = []
    for x, y, z in triples:
        X, Y, Z = row[y, z], col[x, z], table[x][y]
        records.append((X*n+y, x*n+Y, x*n+y, row[Y, Z]*n+Y, X*n+col[X, Z], X*n+Y))
    for mask in masks:
        f = [1-2*((mask >> i) & 1) for i in range(n*n)]
        m, r, e, ell = ([0]*3 for _ in range(4))
        d = common = 0
        dsum = moment = p3 = red = 0
        for record in records:
            a, b, c, A, B, C = [f[i] for i in record]
            for i, (q, u, v, Q) in enumerate(((a,b,c,A), (b,c,a,B), (c,a,b,C))):
                m[i] += q == u == v == Q
                r[i] += q*Q
                e[i] += a*b*c == Q
                ell[i] += u*v
            common += A == B == a*b*c
            d += A*B
            dsum += A*B + B*C + C*A
            i = (3+a+b+c)//2
            k = (3+A+B+C)//2
            moment += (k-i)*(k-i-1)
            p3 += i == 3
            red += k if i == 3 else 0
        assert 2*moment == 3*n**3 + dsum - sum(r) - sum(ell)
        assert moment >= 12*(p3-red)
        for i in range(3):
            assert 2*e[i] == 8*m[i] - r[i] + ell[i] - 2*sum(ell)
        assert 8*(m[0]+m[1]) == n**3-d+r[0]+r[1]+3*sum(ell)+ell[2]+4*common
        D = row_test = column_test = 0
        for u, z, w in triples:
            v = row[col[u,w],z]
            t = row[col[v,w],z]
            a, b, c, h, k = (f[i*n+col[i,j]] for i,j in ((u,w),(u,z),(v,w),(v,z),(t,z)))
            D += a*f[t*n+col[t,w]]
            column_test += a*b*c*h == 1
            row_test += a*h*c*k == 1
        assert (D, row_test, column_test) == (d, e[0], e[1])
    return len(masks)


def walk_check(table, mask):
    n = len(table)
    I = range(n)
    col, row, moves = {}, {}, {}
    for x, y in product(I, repeat=2):
        s = table[x][y]
        if mask >> (x*n+y) & 1:
            col[x,s], row[y,s] = y, x
    for x, y in product(I, repeat=2):
        moves[x,y] = [(row[y,s], col[x,s]) for s in I if (y,s) in row and (x,s) in col]
        assert len(set(moves[x,y])) == len(moves[x,y])
    def bit(v):
        return (mask >> (v[0]*n+v[1])) & 1
    bad = sum(bit(u)==bit(v) for u, nbr in moves.items() for v in nbr)
    returns = Counter()
    for u in moves:
        freq = {u: 1}
        for j in range(1,6):
            nxt = Counter()
            for v, k in freq.items():
                for w in moves[v]:
                    nxt[w] += k
            freq = nxt
            returns[j] += freq[u]
    for j in [3,5]:
        assert returns[j] <= j*bad*n**(j-2)
    patterns = 0
    for u in moves:
        for v in moves[u]:
            for w in moves[v]:
                if u not in moves[w]:
                    continue
                X = [u[0],v[0],w[0]]
                Y = [u[1],v[1],w[1]]
                Z = [table[X[(j+1)%3]][Y[(j+2)%3]] for j in range(3)]
                for i, j in product(range(3), repeat=2):
                    if i != j:
                        assert col[X[i], Z[3-i-j]] == Y[j]
                patterns += 1
    assert patterns == returns[3]


def main():
    rng = Random(741157)
    total = checks = 0
    for n in (2,3,4,5,6,7,8):
        tables = [[[(i+j)%n for j in range(n)] for i in range(n)]]
        if n in (4,8):
            tables.append([[i^j for j in range(n)] for i in range(n)])
        if n == 6:
            tables.append([[(3*((i//3+j//3)%2)+(i+(-1)**(i//3)*j)%3) for j in range(n)] for i in range(n)])
        for table in tables:
            masks = range(1 << (n*n)) if n<=3 else [rng.getrandbits(n*n) for _ in range(100)]
            total += sign_check(table, masks)
            for _ in range(8):
                walk_check(table, rng.getrandbits(n*n))
                checks += 1
    print(total, "sign colourings and", checks, "partial-square return checks passed")


if __name__ == "__main__":
    main()
