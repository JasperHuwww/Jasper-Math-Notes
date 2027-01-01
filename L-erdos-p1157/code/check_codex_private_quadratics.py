"""Finite algebra tests for quadratic-fibres, quadratic-diagonal and private-quadratics."""
from itertools import product,combinations
from random import Random
from collections import Counter

rng = Random(800528)
out = Counter()


def dot(x,y):
    return bin(x&y).count("1") & 1


def chi(x,y):
    return 1-2*dot(x,y)


def poly(k,code,x):
    val = (code&1)^dot(x,code>>1)
    for t,(i,j) in enumerate(combinations(range(k),2)):
        val ^= ((code>>(1+k+t)) & (x>>i) & (x>>j) & 1)
    return 1-2*val


def walsh(f):
    return [sum(val*chi(x,s) for x,val in enumerate(f)) for s in range(len(f))]


def dual(f):
    n = len(f)
    # Product over all nonzero formal subsets, with multiplicity.
    return [sum(f[t^a]*f[t^b]*f[t^c]*f[t^a^b]*f[t^b^c]*f[t^a^c]*f[t^a^b^c]
                for a,b,c in product(range(n),repeat=3)) for t in range(n)]


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            t = x.bit_length()
            if t not in basis:
                basis[t] = x
                break
            x ^= basis[t]
    return len(basis)


for k in range(5):
    n = 1<<k
    for code in range(1<<(1+k+k*(k-1)//2)):
        sign = [poly(k,code,x) for x in range(n)]
        r = rank([sum((1<<j) for j in range(k)
                      if sign[(1<<i)^(1<<j)]*sign[1<<i]*sign[1<<j]*sign[0] < 0)
                  for i in range(k)])
        F = walsh(sign)
        assert r%2==0 and set(v*v*(1<<r) for v in F) <= {0,n*n}
        for a,b,c in product(range(n),repeat=3):
            assert (sign[a^b^c] ==
                    sign[a^b]*sign[b^c]*sign[c^a]*sign[a]*sign[b]*sign[c]*sign[0])
            out["split"] += 1
        out["ranks"] += 1

for k in range(4):
    n = 1<<k
    for f in product((-1,1), repeat=n):
        d = dual(f)
        assert sum(x*y for x,y in zip(f,d))*n**4 >= max(abs(x) for x in walsh(f))**8
        out["dual_energy"] += 1
    for _ in range(60):
        f = [rng.randrange(-3,4) for x in range(n)]
        h = [rng.randrange(-3,4) for x in range(n)]
        d,dh = dual(f),dual(h)
        q = rng.getrandbits(1+k+k*(k-1)//2)
        a = rng.randrange(n)
        mask = [poly(k,q,x^a) for x in range(n)]
        assert dual([x*y for x,y in zip(f,mask)]) == [x*y for x,y in zip(d,mask)]
        assert max(abs(x-y) for x,y in zip(d,dh)) <= 7*n*n*3**6*sum(abs(x-y) for x,y in zip(f,h))
        out["dual_changes"] += 1

# Test the transfer in a coset of a d-dimensional multiplier span. The
# compact coefficients carry the signs of fixed-level frequency differences
# and a row shift. Keep two extra coset bits in every test.
for d in range(4):
    m=1<<d
    n=m*4
    for _ in range(80):
        row_names = [rng.randrange(16) for a in range(n)]
        col_names = [rng.randrange(16) for a in range(n)]
        fixed = rng.randrange(16)
        shift = rng.randrange(n*16)
        gamma_code = rng.getrandbits(1+d+d*(d-1)//2)
        gamma_offset = rng.randrange(m)
        gamma = [poly(d,gamma_code,t^gamma_offset) for t in range(m)]
        v = walsh(gamma)
        M = [[v[t^s] for s in range(m)] for t in range(m)]
        for a,b in product(range(m),repeat=2):
            assert sum(M[a][j]*M[b][j] for j in range(m)) == (m*m if a==b else 0)
        right = [rng.randrange(-3,4) for s in range(n)]
        left = [0]*n
        for base in range(0,n,m):
            for a in range(m):
                s = base+a
                left[s] = sum(M[a][j]*right[base+j]*chi(col_names[base+j],fixed)
                              for j in range(m))
                left[s] *= chi(s*16+row_names[s],shift)*chi(row_names[s],fixed)
            out["coefficient_blocks"] += 1
        for point in range(n):
            x = point*16 + fixed
            actual = sum(c*chi(s*16+row_names[s],x^shift) for s,c in enumerate(left))
            rhs = sum(c*chi(s*16+col_names[s],x) for s,c in enumerate(right))
            assert actual == m*gamma[point%m]*rhs
            if sum(c*chi(s*16+row_names[s],x) for s,c in enumerate(left)) != actual:
                out["shift_control"] += 1
            if sum(c*chi(s,point^shift//16) for s,c in enumerate(left)) != actual:
                out["fixed_control"] += 1
            out["prescribed_points"] += 1

# The factor at zero ceases to be covariant for the two-difference dual.
s = [poly(2,8,x) for x in range(4)]
assert s[0] == 1
assert sum(s[a]*s[b]*s[a^b] for a,b in product(range(4),repeat=2)) != 16
# A cubic phase also invalidates the three-difference covariance.
s = [1]*7+[-1]
assert dual(s)[0] != 8**3
assert out["shift_control"] and out["fixed_control"]
print(sorted(out.items()))
