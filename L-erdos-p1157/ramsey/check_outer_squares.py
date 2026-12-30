"""Exact finite checks of shared-unaries, common-unaries and outer-squares."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157917)


def B(x, y):
    return x if x == y else x ^ y


def table(b):
    alphabet = range(1, b+1)
    special = Counter()
    ordinary = Counter()
    for x, u, y in product(alphabet, repeat=3):
        v = B(x, B(u, y))
        if x == y:
            assert u == v
            continue
        p, q = x ^ y, u ^ v
        assert p and q
        if u == y:
            assert x == q and u == p ^ q
            special[0, p, q] += 1
        elif v == x:
            assert x == p ^ q and u == p
            special[1, p, q] += 1
        else:
            assert p == q
            ordinary[p, x, u] += 1
    assert special == Counter((i, p, q) for i in range(2) for p, q in permutations(alphabet, 2))
    assert ordinary == Counter((p, x, u) for p, x, u in product(alphabet, repeat=3)
                               if x != p and u != p and u != x ^ p)
    return b**3


def full(n):
    V = range(n)
    def sample(i, t, r):
        x, y, u, v, s = [(t, t, r, r, t ^ r), (r, t, t, r ^ t, t),
                         (t, r, r ^ t, t, t)][i]
        assert s == (u if i == 1 else u ^ y) == (x if i == 2 else x ^ v)
        if i:
            assert (x ^ y, u ^ v) == (t ^ r, r)
        return x, y, u, v
    for i in range(3):
        cells = [sample(i,t,r) for t,r in product(V, repeat=2)]
        for a,b,skip in ((0,1,0), (2,3,0), (2,1,1), (0,3,2)):
            if i != skip:
                assert len({(z[a],z[b]) for z in cells}) == n*n
    return 3*n*n


def updates(b, n):
    alphabet = range(1, b+1)
    words = list(product(alphabet, repeat=n))
    def transition(mask):
        z = [i for i in range(n) if mask >> i & 1]
        w = {t: rng.randrange(-8,9) for t in product(alphabet, repeat=len(z))}
        rows = {}
        for p in words:
            rows[p] = {q: w[tuple(p[i] ^ q[i] for i in z)] for q in words
                       if all((x != y) == (i in z) for i,(x,y) in enumerate(zip(p,q)))}
            assert len(rows[p]) == (b-1)**len(z)
        assert all(rows[q][p] == v for p in words for q,v in rows[p].items())
        return rows
    cnt = 0
    for _ in range(6):
        matrices = [transition(mask) for mask in range(1 << n)]
        g = {x:rng.randrange(-5,6) for x in words}
        images = [{p:sum(c*g[q] for q,c in mat[p].items()) for p in words} for mat in matrices]
        for j,k in product(range(1 << n), repeat=2):
            if j & k:
                continue
            lhs = sum(images[j][p]*images[k][p] for p in words)
            rhs = 0
            for p in words:
                for q,v in matrices[j|k][p].items():
                    r = tuple(q[i] if j >> i & 1 else p[i] for i in range(n))
                    s = tuple(q[i] if k >> i & 1 else p[i] for i in range(n))
                    x = matrices[j][p][r]*matrices[k][r][q]
                    assert x == matrices[k][p][s]*matrices[j][s][q]
                    rhs += g[p]*g[q]*x
                    cnt += 1
            assert lhs == rhs
    return cnt


def anchors():
    # A two-anchor cover with arbitrary noise supported on the two masks.
    cnt = 0
    d = 48
    for _ in range(1000):
        masks = [0]*7
        for bit in range(d):
            masks[rng.randrange(7)] |= 1 << bit
        I, J, S, T, U, W, outside = masks
        left = [rng.getrandbits(d) for _ in range(3)]
        right = [rng.getrandbits(d) for _ in range(3)]
        xi = {(i,j): left[i] ^ right[j] ^ (rng.getrandbits(d) & (s | t))
              for i,s in enumerate([I,S,U]) for j,t in enumerate([J,T,W])}
        first = xi[0,1] ^ xi[1,0] ^ xi[1,1]
        second = xi[0,2] ^ xi[2,0] ^ xi[2,2]
        joined = (first & ~(S | T)) | (second & (S | T))
        assert not ((joined ^ xi[0,0]) & ~(I | J))
        cnt += 1
    return cnt


def freezes():
    # Unnormalized U^2 formula and the independent-to-common freeze step.
    V = range(4)
    cnt = 0
    for _ in range(100):
        F = [[[rng.choice((-1,1)) for x in V] for z in V] for t in V]
        def D(a,x,g,h):
            return a[x]*a[x ^ g]*a[x ^ h]*a[x ^ g ^ h]
        independent = common = 0
        for x,g,h in product(V,repeat=3):
            values = [sum(D(F[t][z],x,g,h) for t in V) for z in V]
            independent += sum(values)**2
            common += 4*sum(v*v for v in values)
            cnt += 1
        assert independent <= common
    return cnt


if __name__ == "__main__":
    print("table", sum(table(b) for b in (3,7,15,31)))
    print("full", sum(full(n) for n in (2,4,8,16)))
    print("updates", updates(3,3)+updates(7,2))
    print("anchors", anchors())
    print("freezes", freezes())
