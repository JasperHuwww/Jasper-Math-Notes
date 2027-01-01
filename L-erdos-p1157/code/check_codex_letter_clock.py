"""Compressed clock checks and exact affine ranks on generic address patterns."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(421005)
counts = Counter()


def complete(vertices, addr, one):
    # one is either 1 on numerical bits or the constant monomial in a mask.
    X = vertices.index(None)
    Y,Z = (X+1)%3,(X+2)%3
    a,b,c = addr[X],addr[Y],addr[Z]
    y,z = vertices[Y],vertices[Z]
    t = y[Z][c]^z[Y][b]^y[Y][b]
    xx = y[Y][b]^z[Z][c]
    xy = t^y[X][a]^xx
    xz = t^z[X][a]^z[Z][c]
    d = one^xy^xz^z[Z][c]
    base = [y[X][j]^z[X][j]^d^(one if j in addr else 0)
            for j in range(len(y[X]))]
    assert base[a] == xx
    x = [None]*3
    x[X] = base
    x[Y] = [v^base[b]^xy for v in base]
    x[Z] = [v^base[c]^xz for v in base]
    full = vertices[:]
    full[X] = x
    ds = []
    for u in range(3):
        v,w = (u+1)%3,(u+2)%3
        assert t == full[u][v][addr[v]]^full[v][u][addr[u]]^full[u][u][addr[u]]
        off = one^full[u][v][addr[v]]^full[u][w][addr[w]]^full[w][w][addr[w]]
        ds.append(off)
        for j in range(len(base)):
            assert x[u][j]^y[u][j]^z[u][j] == off^(one if j in addr else 0)
    assert ds[0]^ds[1]^ds[2] == one^t
    return x,t,ds


def rank(rows):
    basis = {}
    for value in rows:
        a = value
        while a > 1:
            i = a.bit_length()
            if i not in basis:
                basis[i] = a
                break
            a ^= basis[i]
        if a == 1:
            return None
    return len(basis)


def symbolic(mode):
    # Consecutive corners along Y0-Z0-Y1-Z1-Y0.
    # A repeated address means exactly the same coordinate symbol.
    names = {}
    def idx(u,p,i):
        if u == 0 and mode == 'starts':
            p = 0
        if u == 1 and mode == 'Y':
            i = (0,1,1,0)[i]
        if u == 2 and mode == 'Z':
            i = (0,0,1,1)[i]
        return names.setdefault((u,p,i),len(names))
    def vertex(u, n):
        base = [1 << (1+26*n+j) for j in range(24)]
        b = iter([1 << (25+26*n),1 << (26+26*n)])
        return [[a^off for a in base]
                for off in [0 if i==u else next(b) for i in range(3)]]
    keys = [vertex(0,i) for i in range(3)]
    rows = []
    constant = 0
    for p in range(2):
        y = vertex(1,p+3)
        letters = [keys[0],y,None]
        for j in range(4):
            addr = [idx(u,p,j) for u in range(3)]
            result,t,ds = complete(letters,addr,1)
            rows.append(t)
            constant ^= ds[2]
            if j == 0:
                letters = [keys[1],None,result]
            if j == 1:
                letters = [keys[2],result,None]
            if j == 2:
                letters = [None,y,result]
            counts["symbolic slots"] += 1
    result = []
    for bit in (0,1):
        eq = [r^bit for r in rows]
        result.append((rank(eq),rank(eq+[constant]),rank(eq+[constant^1])))
    return len(names), result


def minor(pattern):
    # Independent solution modulo constant vectors. Normalize coordinate 0
    # to zero, then use just the three active bits to set the constants.
    def address(page, j):
        a,b,c = (page*12+3*j+i for i in range(3))
        if pattern == 'starts':
            a = 3*j
        if pattern == 'Y':
            b = page*12+3*(0,1,1,0)[j]+1
        if pattern == 'Z':
            c = page*12+3*(0,0,2,2)[j]+2
        return a,b,c

    def bit(w,i):
        return w>>i & 1

    def solve(u, data, idx):
        v,w = (u+1)%3,(u+2)%3
        r = data[v][0]^data[w][0]
        for j in set(idx):
            r ^= 1<<j
        def a(p,q):
            return bit(data[p][q],idx[q])
        t = a(v,w)^a(w,v)^a(v,v)
        act = [0]*3
        act[u] = a(v,v)^a(w,w)
        act[v] = t^a(v,u)^act[u]
        act[w] = t^a(w,u)^a(w,w)
        answer = [r^((-1)*(bit(r,idx[j])^act[j])) for j in range(3)]
        data[u] = answer
        cd = 1^a(2,0)^a(2,1)^a(1,1)
        return answer,t,cd

    outputs = set()
    for mask in range(512):
        key = 0
        start = [0,0]
        for p in (0,1):
            for j in range(3):
                start[p] ^= bit(mask,p*4+j)<<address(p,j)[0]
            if pattern == 'Z':
                key ^= bit(mask,p*4+3)<<address(p,0)[1]
            else:
                start[p] ^= bit(mask,p*4+3)<<address(p,0)[2]
        start[0] ^= bit(mask,8)<<address(0,3)[0]
        codes = 0
        for p in (0,1):
            l = [key]*3
            f = [start[p]]*3
            zero = [0]*3
            vs = [l,f,None]
            for j,u in enumerate((2,1,2,0)):
                nxt,t,c = solve(u,vs,address(p,j))
                codes ^= t<<(4*p+j)
                codes ^= c<<8
                vs = ([zero,None,nxt],[zero,nxt,None],[None,f,nxt],None)[j]
        outputs.add(codes)
        if mask == 0:
            baseline = codes
        if mask in [1<<i for i in range(9)]:
            j = mask.bit_length()-1
            if j < 8:
                nibble = (9,10,12,7 if pattern=='Z' else 14)[j%4]
                assert (codes^baseline)&255 == nibble<<(4*(j//4))
            else:
                assert codes^baseline == 256
        counts["minor assignments"] += 1
    assert len(outputs) == 512


def numeric():
    def vertex(u):
        v = [rng.randrange(2) for _ in range(8)]
        return [[x^b for x in v] for b in [0 if j==u else rng.randrange(2)
                                             for j in range(3)]]
    for addr in product(range(8),repeat=3):
        for _ in range(8):
            full = [None,vertex(1),vertex(2)]
            full[0],bit,ds = complete(full,addr,1)
            for i in range(3):
                vs = full[:]
                vs[i] = None
                assert (full[i],bit,ds) == complete(vs,addr,1)
                counts["inversions"] += 1
            new = rng.randrange(8)
            e = [rng.randrange(2) for _ in range(8)]
            a,b = rng.randrange(2),rng.randrange(2)
            c = [a,b,a^b]
            w = [[x^e[j]^c[u] for j,x in enumerate(v)] for u,v in enumerate(full[0])]
            left = w[1][addr[1]]^full[1][0][new]^w[0][new]
            right = full[2][0][new]^w[2][addr[2]]^full[2][2][addr[2]]
            assert left^right == 1^int(new in addr)^e[new]^e[addr[1]]^e[addr[2]]
            counts["shift equations"] += 1


def clocks():
    for q,poly in [(4,7),(8,11),(16,19)]:
        def mul(x,y):
            z = 0
            while y:
                if y&1:
                    z ^= x
                y >>= 1
                x <<= 1
                if x&q:
                    x ^= poly
            return z
        M = [[mul(x,y) for y in range(q)] for x in range(q)]
        cube = [M[M[x][x]][x] for x in range(q)]
        for U in range(3):
            def twist(a,b):
                xyz = [a^b,a,b]
                return M[cube[xyz[(1-U)%3]]][xyz[(2-U)%3]]
            equal = 0
            for a,d,k in product(range(q),repeat=3):
                law = Counter(twist(j,j^k)^twist(j^a,j^k)^twist(j^a,j^k^d)^twist(j,j^k^d)
                              for j in range(q))
                equal += sum(x*x for x in law.values())
                counts["clock keys"] += 1
            assert equal == q**5-q*q*(q-1)**2*(q-2)
            bad = 0
            for k in range(q):
                law = [twist(y,k^y)^y for y in range(q)]
                if max(Counter(law).values())>4 or max(Counter(l^y for y,l in enumerate(law)).values())>4:
                    bad += 1
            assert bad <= 4


if __name__ == "__main__":
    for pattern in ('generic','Y','Z','starts'):
        value = symbolic(pattern)
        assert value[1] == [(8,9,9)]*2
        print(pattern,value)
        minor(pattern)
    numeric()
    clocks()
    print(dict(counts))
