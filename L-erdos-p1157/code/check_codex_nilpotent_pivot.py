"""Finite change of variables, central weights, and an exact coset test."""
from itertools import product, permutations
from collections import Counter
from random import Random

rng = Random(616)
tests = Counter()


class Group:
    def __init__(self, elems, multiplication):
        self.items = list(elems)
        lookup = {g: i for i, g in enumerate(self.items)}
        self.n = len(elems)
        self.r = range(self.n)
        self.m = [[lookup[multiplication(a, b)] for b in self.items] for a in self.items]
        self.inv = [row.index(0) for row in self.m]
        assert all(self.m[self.inv[i]][i] == 0 for i in self.r)

    def mul(self, *args):
        p = 0
        for a in args:
            p = self.m[p][a]
        return p

    def comm(self, x, y):
        return self.mul(x, y, self.inv[x], self.inv[y])


def central(p):
    def law(a, b):
        return ((a[0]+b[0]) % p, (a[1]+b[1]) % p, (a[2]+b[2]+a[0]*b[1]) % p)
    group = Group(list(product(range(p), repeat=3)), law)
    mul, inv = group.mul, group.inv
    u, v = p*p, p
    z = group.comm(u, v)
    assert group.items[z] == (0, 0, 1)
    for t in group.r:
        c = group.comm(v, inv[t])
        # T = (v,v^-1 [v,t^-1]), and T' = D_t^-1 T D_t.
        q = mul(inv[v], c)
        h = mul(inv[t], v, t)
        k = mul(t, q, inv[t])
        assert mul(u, v, inv[u]) == mul(z, v)
        assert mul(u, k, inv[u]) == mul(inv[z], k)
        assert group.comm(h, v) == group.comm(k, v) == 0
        for b in range(p):
            x = mul(*([v] * b), t)
            assert inv[x] == mul(*([q] * b), inv[t])
            tests["central multiplier"] += 1


def coset_check(group, K):
    mul, inv = group.mul, group.inv
    cosets = sorted(set(tuple(sorted(mul(i, k) for k in K)) for i in group.r))
    for g in group.r:
        def alpha(x):
            return mul(inv[g], x, g)
        assert {alpha(x) for x in K} == set(K)
        for a, b, k in product(K, repeat=3):
            h = mul(g, k, inv[g])
            assert mul(a, g, k) == mul(g, alpha(mul(a, h)))
            assert mul(b, inv[k], inv[g]) == mul(inv[g], g, mul(b, inv[alpha(h)]), inv[g])
            tests["coset kernels"] += 1
    for A, B in product(cosets, repeat=2):
        law = Counter((inv[i], mul(inv[i], j)) for i, j in product(A, B))
        assert set(law.values()) == {1}
        assert len({u for u, v in law}) == len(K) == len({v for u, v in law})
        tests["lift bijections"] += 1
    f = [[rng.choice([-1, 1]) for _ in group.r] for _ in group.r]
    def R(x, y, i, j):
        return f[x][y]*f[mul(x,i)][y]*f[x][mul(y,j)]*f[mul(x,i)][mul(y,j)]
    for _ in range(5000):
        x, y, t, i, j = (rng.randrange(group.n) for _ in range(5))
        y0 = mul(y,inv[t])
        def A(p,q):
            a, b = mul(x,p), mul(x,q)
            c, d = mul(y0,p), mul(y0,q)
            return f[a][c]*f[b][d]*f[a][d]*f[b][c]
        assert R(x,y,i,j)*R(mul(x,t),y0,j,i) == A(0,t)*A(i,t)*A(0,mul(t,j))*A(i,mul(t,j))
        tests["four crossings"] += 1
    # Compare iterated conditional moments with moments on each original label.
    if group.n > 12:
        return
    n = group.n
    a1 = a3 = a4 = 0
    for s in group.r:
        def entry(i, j):
            return f[mul(s,i)][i]*f[mul(s,j)][j]*f[mul(s,i)][j]*f[mul(s,j)][i]
        A = [[entry(i, j) for j in group.r] for i in group.r]
        for i,j in product(group.r,repeat=2):
            c = sum(A[i][l]*A[j][l] for l in group.r)
            a1 += A[i][j]
            a3 += c*A[i][j]
            a4 += c*c
    d3 = d4 = 0
    for I,J in product(cosets,repeat=2):
        for i,j in product(I,J):
            for x,y in product(group.r,repeat=2):
                r = R(x,y,i,j)
                d3 += r*R(x,y,j,i)
                for T in cosets:
                    d4 += sum(r*R(mul(x,t),mul(y,inv[t]),j,i) for t in T)
    assert (d3, d4) == (a3, a4)
    assert a4*n**7 >= a1**4
    tests["iterated samples"] += n**5


for p in (2,3,5,7):
    central(p)
for n in (3,4):
    g = Group(list(permutations(range(n))), lambda a,b: tuple(a[i] for i in b))
    if n == 3:
        coset_check(g, [0,3,4])
    else:
        coset_check(g, [i for i in g.r if g.inv[i] == i and
                        (not i or all(g.items[i][j] != j for j in range(4)))])
for n in (4,5,6):
    g = Group(list(product(range(2), range(n))),
              lambda a,b: (a[0]^b[0], (a[1]+(-1)**a[0]*b[1]) % n))
    coset_check(g, list(range(n)))
assert 7**4 == 2401 and 2048 + 2048*3//16 - 2048*6//256 == 2384
print(dict(tests))
