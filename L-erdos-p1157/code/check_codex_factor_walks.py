"""Exact connectivity tests for the five finite product kernels."""
from itertools import permutations
from random import Random


def latin(n, rng):
    # Successive perfect matchings via alternating paths.
    available = [list(range(n)) for _ in range(n)]
    result = []
    for _ in range(n):
        pos = {}
        def grow(x):
            rng.shuffle(available[x])
            for y in available[x]:
                if y in seen:
                    continue
                seen.add(y)
                if y not in pos or grow(pos[y]):
                    pos[y] = x
                    return True
            return False
        for i in range(n):
            seen = set()
            assert grow(i)
        row = [-1]*n
        for j, i in pos.items():
            row[i] = j
            available[i].remove(j)
        result.append(tuple(row))
    return result


def connects(rows):
    # Input vertex i is adjacent to output vertices in rows[i].
    owner = {}
    parent = list(range(len(rows)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, adj in enumerate(rows):
        for e in adj:
            parent[find(i)] = find(owner.setdefault(e, i))
    return len(set(find(i) for i in range(len(rows)))) == 1


def inv(p):
    u = [None]*len(p)
    for i, j in enumerate(p):
        u[j] = i
    assert sorted(u) == list(range(len(p)))
    return u


def signatures(table):
    n = len(table)
    I = range(n)
    out = []
    for perm in permutations(range(3)):
        H = [[None]*n for _ in I]
        for r in I:
            for j in I:
                e = (r, j, table[r][j])
                w, x, y = [e[k] for k in perm]
                H[w][x] = y
        G = [inv(t) for t in H]
        for j in I:
            assert sorted(h[j] for h in H) == list(I)
        K = [ [(G[w][j], H[w][i]) for w in I] for i in I for j in I]
        D = [[], [], []]
        lag7 = []
        for w in I:
            rows = [[[] for _ in I] for _ in range(3)]
            for x in I:
                seventh = []
                for z in I:
                    u = x
                    for j in range(1, 5):
                        u = G[z][H[w][u]]
                        if j == 1:
                            rows[2][x].append((G[w][H[z][x]], u))
                        if j in (2, 3):
                            rows[j-2][x].append(u)
                    seventh.append((z, u))
                lag7.append(seventh)
            for i in range(3):
                D[i].append(connects(rows[i]))
        out.append((connects(K), *(sum(t) for t in D), connects(lag7)))
    return out


if __name__ == "__main__":
    for n in (5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 17, 21):
        tab = latin(n, Random(4112+n))
        scores = signatures(tab)
        print(n, tuple(min(t) for t in zip(*scores)))

def determinant(a):
    """Fraction-free elimination for a positive definite minor."""
    a = [list(row) for row in a]
    prev = 1
    for i in range(len(a)):
        p = a[i][i]
        assert p > 0
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                num = a[j][k]*p - a[j][i]*a[i][k]
                assert num % prev == 0
                a[j][k] = num // prev
        prev = p
    return prev


def independent_table():
    # Build the relations from triples again and certify by integer minors.
    table = [list(map(int, row)) for row in
             "412053 201534 025341 543102 130425 354210".split()]
    assert all(t == (True, 6, 6, 6, True) for t in signatures(table))
    assert tuple(table[1].index(t) for t in table[0]) == (5, 2, 0, 1, 3, 4)
    triples = [(r, j, table[r][j]) for r in range(6) for j in range(6)]
    mins = []
    def test(relation):
        states = list(relation)
        a = [[0]*len(states) for i in states]
        for i, x in enumerate(states):
            for j, y in enumerate(states):
                if i != j and relation[x] & relation[y]:
                    a[i][j] -= 1
                    a[i][i] += 1
        mins.append(determinant([row[:-1] for row in a[:-1]]))
    for R, C, S in permutations(range(3)):
        def col(r, s):
            v, = [e[C] for e in triples if e[R] == r and e[S] == s]
            return v
        def row(c, s):
            v, = [e[R] for e in triples if e[C] == c and e[S] == s]
            return v
        I = range(6)
        test({(x,y): {(row(y,t),col(x,t)) for t in I} for x in I for y in I})
        V = {}
        for w in I:
            D2, D3, U = ({x: set() for x in I} for _ in range(3))
            for x in I:
                V[w,x] = set()
                for z in I:
                    path = [x]
                    for _ in range(4):
                        path.append(row(col(path[-1],w),z))
                    D2[x].add(path[2])
                    D3[x].add(path[3])
                    U[x].add((row(col(x,z),w),path[1]))
                    V[w,x].add((z,path[4]))
            for test_case in (D2,D3,U):
                test(test_case)
        test(V)
    assert len(mins) == 120
    print(len(mins), "positive Laplacian cofactors, minimum", min(mins))


def local_lags():
    from collections import Counter
    from itertools import product
    law = Counter()
    for a,b,c,A,B,C in product(range(2),repeat=6):
        i,j,h = a+b+c,A+B+C,a*A+b*B+c*C
        weight = 2 if (i,j) in ((0,0),(3,0)) else int(j==2 and h==1)
        if weight:
            law[''.join(map(str,(A,b,c,a,B)))] += weight
    assert sum(law.values()) == 16 and len(law) == 14
    assert law['00000'] == law['01110'] == 2
    g = "00000 11001 10010 01011 11010".split()
    h = "00000 00101 10100 11100 11101 10010 00111 10111".split()
    def rhs(a,b,c):
        return (a in g)+(a in h)+(c=="10011")+2*(b=="11101")
    assert sum(n*rhs(x,x,x) for x,n in law.items()) == 18
    strings = []
    for t in map(''.join,product('01',repeat=8)):
        windows = [t[j:j+5] for j in range(4)]
        if all(w in law for w in windows):
            assert (t[0]==t[6])+(t[0]==t[7]) >= rhs(*windows[:3])
            strings.append(t)
    assert len(strings) == 25
    print(len(strings), "local eight-bit inequalities, exact RHS 18/16")


if __name__ == "__main__":
    independent_table()
    local_lags()
