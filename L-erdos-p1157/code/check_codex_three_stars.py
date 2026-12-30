"""Direct construction and independent counts for a two-colouring of Latin lifts."""
from itertools import product, combinations
from random import Random

rng = Random(1157657)


def pack(a, c, o, m):
    return a | (c << m) | (o << (2*m))


def unpack(x, m):
    k = (1 << m)-1
    return x & k, (x >> m) & k, x >> (2*m)


def bit(x, i):
    return (x >> i) & 1


def create(B, i, j, x, y):
    m = len(B)
    s = B[i][j]
    xy, xz, xo = unpack(x, m)
    yz, yx, yo = unpack(y, m)
    t = bit(xy, j) ^ bit(yx, i)
    zx = (bit(xz, s) ^ t) << i
    zy = (bit(yz, s) ^ t) << j
    # X apex, second column l. Y apex, second label r.
    for l in range(m):
        if l != j:
            zy |= (bit(yz, B[i][l]) ^ bit(xo, j) ^ bit(xo, l) ^ (j < l)) << l
    for k in range(m):
        if k != i:
            r = B[k][j]
            zx |= (bit(xz, r) ^ bit(yo, s) ^ bit(yo, r) ^ (s < r)) << k
    # Z apex, first form the potential with zero at i, then zero at m-1.
    zo = 0
    for k in range(m):
        if k != i:
            l = B[k].index(s)
            zo |= (bit(xy, l) ^ bit(yx, k) ^ (i < k)) << k
    if bit(zo, m-1):
        zo ^= (1 << m)-1
    return pack(zx, zy, zo, m), t


def check_clauses(B, i, j, x, y, z, t):
    m = len(B)
    s = B[i][j]
    # Three cyclic readings, verifications independent of the solving order.
    labels = [i,j,s]
    data = [unpack(a, m) for a in (x,y,z)]
    for h in range(3):
        a,b,c = h, (h+1)%3, (h+2)%3
        assert bit(data[a][0],labels[b]) ^ bit(data[b][1],labels[a]) == t
        for u in range(m):
            if u == labels[b]:
                continue
            if a == 0:
                v = B[i][u]
            elif a == 1:
                v = next(r for r in range(m) if B[r][j] == u)
            else:
                v = B[u].index(s)
            assert bit(data[b][0],v) ^ bit(data[c][1],u) == (
                bit(data[a][2],labels[b]) ^ bit(data[a][2],u) ^ (labels[b] < u))


def cyclic(m):
    return [[(i+j)%m for j in range(m)] for i in range(m)]


def full(B):
    m = len(B)
    b = 1 << (3*m-1)
    n = m*b
    L = [[-1]*n for _ in range(n)]
    colour = [bytearray(n) for _ in range(n)]
    for r,c in product(range(n),repeat=2):
        i,x = divmod(r,b)
        j,y = divmod(c,b)
        z,t = create(B,i,j,x,y)
        L[r][c] = b*B[i][j]+z
        colour[r][c] = t
    U = list(range(n))
    assert all(sorted(row)==U for row in L)
    assert all(sorted(col)==U for col in zip(*L))
    assert all(sum(row)*2==n for row in colour)
    assert all(sum(col)*2==n for col in zip(*colour))
    return [(x,y,L[x][y],colour[x][y]) for x in range(n) for y in range(n)]


def counts(B):
    m = len(B)
    b = 1 << (3*m-1)
    n = m*b
    E = full(B)
    total = mono = 0
    for h in range(3):
        # Directly enumerate ordered matched pairs via Python integer bit sets.
        # Row indices in each actual label matching are bit positions.
        labels = [[0]*n for _ in range(n)]
        signs = [0]*n
        for e in E:
            r, c, z = (e[(h+d)%3] for d in range(3))
            labels[z][r] = c
            signs[r] |= e[3] << c
        whole = (1<<n)-1
        Q = [0,0]
        groups = [((1<<b)-1) << (b*i) for i in range(m)]
        for z, cols in enumerate(labels):
            assert sorted(cols) == list(range(n))
            # Direct cross-colour matrix with column coordinates permuted to the matching.
            rows = []
            diagonal = [0, 0]
            target = [0]*n
            for r, c in enumerate(cols):
                diagonal[bit(signs[r],c)] |= 1 << r
                target[c] = 1 << r
            assert bin(diagonal[0]).count("1") == n//2
            # Repeated row strings can share the same permutation output.
            cache = {}
            for r,word in enumerate(signs):
                if word not in cache:
                    cache[word] = sum(target[c] for c in range(n) if bit(word,c))
                rows.append(cache[word])
            # Plain pair comparison for small orders. Use bit-sliced transpose at 768.
            trans = transpose(rows,n)
            for r in range(n):
                t = bit(rows[r],r)
                same = diagonal[t]
                remote = whole ^ groups[r//b]
                assert (rows[r]^trans[r]) & remote == remote
                assert (rows[r]^trans[r]) & groups[r//b] == diagonal[1-t] & groups[r//b]
                hit = same & ((rows[r] & trans[r]) if t else (whole ^ (rows[r] | trans[r])))
                Q[t] += bin(hit).count("1")
                if n <= 64:
                    for p in range(n):
                        assert bit(trans[r],p) == bit(signs[p],cols[r])
                        if h == 0 and ((hit>>p)&1) and p!=r:
                            assert lookup(B, r,cols[p],b) == lookup(B,p,cols[r],b)
            total += n*n
        assert Q == [n**3//(8*m)]*2, (m,h,Q)
        mono += sum(Q)
    return total,mono


def lookup(B, r, c, b):
    # Only for the original XY direction.
    i,x = divmod(r,b)
    j,y = divmod(c,b)
    return B[i][j]*b+create(B,i,j,x,y)[0]


def transpose(rows,n):
    size = 1 << (n-1).bit_length()
    a = rows+[0]*(size-n)
    d = 1
    while d < size:
        mask = ((1<<size)-1)//((1<<d)+1)
        for start in range(0,size,2*d):
            for i in range(start,start+d):
                x = ((a[i]>>d) ^ a[i+d]) & mask
                a[i] ^= x<<d
                a[i+d] ^= x
        d *= 2
    return a[:n]


def raw_four(B):
    E = full(B)
    n = int(len(E)**0.5)
    b = n//len(B)
    for t in (0,1):
        T = [e[:3] for e in E if e[3]==t]
        actual = set()
        for h in range(3):
            tab = {(e[h],e[(h+1)%3]):i for i,e in enumerate(T)}
            match = [[] for _ in range(n)]
            for i,e in enumerate(T):
                match[e[(h+2)%3]].append(i)
            for M in match:
                for i,j in combinations(M,2):
                    a,c = T[i],T[j]
                    u = tab.get((a[h],c[(h+1)%3]))
                    v = tab.get((c[h],a[(h+1)%3]))
                    if u is not None and v is not None:
                        ids = tuple(sorted((i,j,u,v)))
                        actual.add(ids)
                        assert len(set(ids))==4
                        points = [{T[x][d] for x in ids} for d in range(3)]
                        assert [len(S) for S in points]==[2,2,2]
                        assert all(len({x//b for x in S})==1 for S in points)
        assert len(actual)==n*n*(b//4-1)//8
        if n==4:
            brute={I for I in combinations(range(len(T)),4)
                   if sum(len({T[x][d] for x in I}) for d in range(3))<=7}
            assert brute==actual
        print("n, colour, distinct Pasches, exact sevens", n,t,len(actual),0)


if __name__ == "__main__":
    for m in (1,2):
        raw_four(cyclic(m))
    for m in (1,2,3):
        print("m, all ordered angles, monochromatic", m, *counts(cyclic(m)), flush=True)
    for m in (4,5,8,11,30):
        B = cyclic(m)
        if m==8:
            for i,j in product((0,4),repeat=2):
                B[i][j] ^= 4
        for _ in range(1200):
            i,j = rng.randrange(m),rng.randrange(m)
            x,y = rng.getrandbits(3*m-1),rng.getrandbits(3*m-1)
            z,t = create(B,i,j,x,y)
            check_clauses(B,i,j,x,y,z,t)
    print("extra full-parameter clause tests",6000)
