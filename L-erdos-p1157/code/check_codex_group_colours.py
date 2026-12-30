"""Exact finite tests for group-colours.md. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

rng = Random(1157484)
counts = Counter()


class Group:
    def __init__(self, elems, op):
        a = list(elems)
        self.n = len(a)
        pos = {e:i for i, e in enumerate(a)}
        self.t = [[pos[op(x,y)] for y in a] for x in a]
        self.inv = [r.index(0) for r in self.t]
        self.sq = [self.t[x][x] for x in range(self.n)]
        assert self.t[0] == list(range(self.n))
        assert all(self.t[self.inv[x]][x] == 0 for x in range(self.n))


def dihedral(m):
    return Group(product(range(m), range(2)),
                 lambda a,b: ((a[0]+(-1)**a[1]*b[0])%m, a[1]^b[1]))


def symmetric(m, even):
    def ok(p):
        return not even or sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2 == 0
    return Group(filter(ok, permutations(range(m))),lambda p,q:tuple(p[i] for i in q))


def quaternion():
    # Normal form (-1)^s i^a j^b
    return Group(product(range(2),repeat=3),
                 lambda v,w: ((v[0]+w[0]+v[2]*w[1]+v[1]*w[1]+v[2]*w[2])%2,
                              v[1]^w[1],v[2]^w[2]))


def check(g, q, d2, d3, maxd):
    n,t,iv,sq = g.n,g.t,g.inv,g.sq
    a = range(n)
    pairs = list(product(a,repeat=2))
    basis = [1]+[0]*(n*n-1)
    def idx(x,y):
        return n*x+y
    def rotate(v):
        return [v[idx(y,iv[t[x][y]])] for x,y in pairs]
    moves = []
    for x,y in pairs:
        z = iv[t[x][y]]
        sums = Counter()
        for h in a:
            y1 = t[iv[h]][y]
            y2 = t[iv[sq[h]]][y]
            x1,x2 = t[x][h],t[x][sq[h]]
            assert t[x1][y1] == t[x][y] == t[x2][y2]
            # Switch y,z at x1, and x,z at y1, starting at xyz=1.
            z1 = iv[t[x1][y]]
            assert t[x2][y1] == iv[z1] == t[x1][y]
            assert t[x1][y2] == t[x][y1]
            # The two opposite signs A,B on the line z have a shift by h^2.
            xp,yp = t[x][iv[h]],t[h][y]
            assert t[xp][yp] == iv[z] and t[xp][sq[h]] == x1 and t[iv[sq[h]]][yp] == y1
            sums[idx(x2,y2)] += 1
            sums[idx(x2,y1)] -= 1
            sums[idx(x1,y2)] -= 1
            counts['moves'] += 1
        moves.append([(i,c) for i,c in sums.items() if c])
    def op(v):
        return [sum(c*v[i] for i,c in row) for row in moves]
    # Check an annihilating polynomial on the delta at (1,1).
    # All other columns are obtained by translating x on the left and y on the right.
    values = {Fraction(j,d) for d in range(1,maxd+1) for j in range(-3,min(d,3)+1)}
    def proj(v):
        divisor = 1
        for r in sorted(values-{1}):
            k = r*n
            assert k.denominator == 1
            c = k.numerator
            divisor *= n-c
            v = [x-c*y for x,y in zip(op(v),v)]
        assert op(v) == [n*x for x in v]
        return v,divisor
    v,b = proj(basis)
    assert n*n*v[0] == b*(q*(n-2)+1+8*d2+27*d3)
    v1,b1 = proj(rotate(v))
    v2,b2 = proj(rotate(v1))
    v3 = rotate(v2)
    assert n*n*v3[0] == b*b1*b2*((q-1)*(q-2)+12*d2+27*d3)
    w = v3
    for _ in range(3):
        assert op(w)==[n*i for i in w]
        w = rotate(w)
    counts['spectral_degrees'] += len(values)
    counts['column_orbits'] += n*n
    # Finite orientation identities from the four signs on three adjacent boxes.
    for _ in range(4):
        f = [rng.choice((-1,1)) for xy in pairs]
        for j in range(3):
            rz,rx,ry = 0,0,0
            samples = 0
            for x,y in pairs:
                for z in a:
                    xp = t[iv[z]][iv[y]]
                    yp = t[iv[x]][iv[z]]
                    zp = iv[t[x][y]]
                    aa,bb,cc = f[idx(xp,y)], f[idx(x,yp)], f[idx(x,y)]
                    A = f[idx(t[iv[zp]][iv[yp]],yp)]
                    B = f[idx(xp,t[iv[xp]][iv[zp]])]
                    rx += aa*A
                    ry += bb*B
                    rz += A*B
                    samples += 1
            assert rz-rx-ry == sum(x*y for x,y in zip(op(f),f))
            counts['sign_samples'] += samples
            f = rotate(f)
    counts['groups'] += 1


def cube():
    for k in range(4,8):
        for _ in range(250):
            vs = [rng.getrandbits(k) for _ in range(16)]
            hs = [rng.getrandbits(k) for _ in range(4)]
            def bit(i,j):
                return sum(bin(vs[i]&h).count('1')*((i^j)>>l&1) for l,h in enumerate(hs))%2
            rows = [sum((bit(i,j)^bit(j,i))<<j for j in range(16)) for i in range(16)]
            piv = {}
            for r in rows:
                while r and r.bit_length() in piv:
                    r ^= piv[r.bit_length()]
                if r:
                    piv[r.bit_length()] = r
            assert len(piv)<=10
            assert any(r != 65535^(1<<i) for i,r in enumerate(rows))
            counts['cubes'] += 1


def boundary():
    # Exhaust all signs on fibres of orders 1..4. Retain the pairwise sums and threshold tests.
    for n in range(1,5):
        for signs in product((-1,1), repeat=n*n):
            sets = [[[] for _ in range(n)] for _ in range(3)]
            for i,j in product(range(n),repeat=2):
                for a,l in enumerate((i,j,(-i-j)%n)):
                    sets[a][l].append(signs[n*i+j])
            lines = [[sum(s) for s in axis] for axis in sets]
            if any(len({s for s in axis if abs(s)<n})>1 for axis in lines):
                continue
            if any(n*n*signs[n*i+j]!=n*(lines[0][i]+lines[1][j]+lines[2][(-i-j)%n])-2*sum(signs)
                   for i,j in product(range(n),repeat=2)):
                continue
            varying = sum(len(set(v))>1 for v in lines)
            assert varying != 2
            if varying == 3:
                for v in lines:
                    assert 2*sum(abs(x)==n for x in v) == n
                    assert all(v[i]==v[(i+2)%n] for i in range(n))
                counts['mixed_cells'] += 1
            counts['threshold_cells'] += 1
        counts['boolean_cells'] += 2**(n*n)


if __name__ == '__main__':
    for n in (1,2,3,4,5,8,11):
        check(Group(range(n),lambda x,y:(x+y)%n),1+int(n%2==0),0,0,1)
    for n in (3,4,5,6,8,11):
        check(dihedral(n), 2+2*int(n%2==0), (n-1)//2,0,2)
    check(quaternion(),4,0,0,2)
    check(symmetric(4,True),1,0,1,3)
    check(symmetric(4,False),2,1,1,3)
    check(symmetric(5,True),1,0,2,5)
    cube()
    boundary()
    print(dict(counts))
