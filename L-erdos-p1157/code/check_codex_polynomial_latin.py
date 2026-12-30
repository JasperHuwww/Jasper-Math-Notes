"""Small tests of the projected swap, separability, trace normal form and degrees."""
from itertools import product
from random import Random
from math import comb

rng = Random(787788)


class Field:
    """Ternary fields using x^2=-1 and x^3=x+1 respectively."""
    def __init__(self, h):
        self.q = 3**h
        self.h = h
        self.all = range(self.q)
        def poly(x):
            return [(x//(3**i)) % 3 for i in range(h)]
        def packed(cs):
            return sum((c % 3)*3**i for i, c in enumerate(cs))
        def mul(x, y):
            a = [0]*(2*h-1)
            for i, v in enumerate(poly(x)):
                for j, w in enumerate(poly(y)):
                    a[i+j] += v*w
            for i in range(2*h-2, h-1, -1):
                a[i-h] += (-1 if h == 2 else 1)*a[i]
                if h == 3:
                    a[i-h+1] += a[i]
            return packed(a[:h])
        self.add = [[packed([a+b for a,b in zip(poly(x),poly(y))]) for y in self.all] for x in self.all]
        self.neg = [self.add[x][x] for x in self.all]
        self.mult = [[mul(x,y) for y in self.all] for x in self.all]
        for x in self.all:
            if x:
                assert set(self.mult[x]) == set(self.all)
        self.trace = [self.sum(self.power(x, 3**i) for i in range(h)) for x in self.all]
        assert set(self.trace) == {0, 1, 2}
    def power(self, x, a):
        v = 1
        for _ in range(a):
            v = self.mult[v][x]
        return v
    def sum(self, xs):
        v = 0
        for x in xs:
            v = self.add[v][x]
        return v
    def sub(self, x, y):
        return self.add[x][self.neg[y]]


def field_cases(h):
    f = Field(h)
    A, M, N, sub = f.add, f.mult, f.neg, f.sub
    def C(x,y):
        return M[M[x][x]][y]
    def twist(q,x,y):
        return sub(C(y,sub(q,x)),C(x,sub(q,y)))
    def label(x,u,y,v):
        return sub(x,y), sub(sub(u,v),C(x,y))
    def loop(x,u,y,v):
        return A[x][y], f.sum([u,v,C(x,y)])
    edges = defect = gram = traces = bad = bad_frob = 0
    for x,y,q in product(f.all,repeat=3):
        diff = twist(q,x,y)
        d = f.sum([M[q][sub(M[y][y],M[x][x])],C(x,y),N[C(y,x)]])
        assert diff == d
        u,v,w = (rng.randrange(f.q) for _ in range(3))
        v2 = sub(f.sum([u,v,d]),w)
        k,k2 = sub(q,x),sub(q,y)
        assert label(x,u,k2,v2) == label(y,w,k,v)
        if x != y or u != w:
            assert len({label(x,u,k2,v2),label(y,w,k2,v2),label(x,u,k,v)}) == 3
        edges += 1
        a = loop(*loop(x,u,y,v),q,w)
        b = loop(x,u,*loop(y,v,q,w))
        assert sub(a[1],b[1]) == N[M[M[x][y]][q]]
        defect += a != b
    assert defect == (f.q-1)**3
    # Squared modulus of a sum of third roots of unity by integer arithmetic.
    for alpha in range(1,f.q):
        q = rng.randrange(f.q)
        for x,y in product(f.all, repeat=2):
            c = [0]*3
            for z in f.all:
                c[f.trace[M[alpha][sub(twist(q,x,z),twist(q,y,z))]]] += 1
            v = sum(t*t for t in c)-c[0]*c[1]-c[1]*c[2]-c[0]*c[2]
            assert v == (f.q*f.q if x == y else f.q)
            gram += 1
    # Terms X^i Y^j, X^(3i) Y^(3j), X^(9i) Y^(9j).
    for _ in range(30):
        i,j = rng.choice([(1,1),(1,2),(2,3)])
        c = [rng.randrange(1,f.q),rng.randrange(f.q),rng.randrange(f.q)]
        zero = 0
        for alpha in f.all:
            coeff = f.sum(f.power(M[alpha][t],3**((-a) % h)) for a,t in enumerate(c))
            zero += coeff == 0
            naive = M[alpha][f.sum(c)]
            for _ in range(12):
                x,y = (rng.randrange(f.q) for _ in range(2))
                m = M[f.power(x,i)][f.power(y,j)]
                orig = f.sum(M[t][f.power(m,3**a)] for a,t in enumerate(c))
                assert f.trace[M[alpha][orig]] == f.trace[M[coeff][m]]
                traces += 1
                bad_frob += f.trace[M[alpha][orig]] != f.trace[M[naive][m]]
        assert zero <= 9
        bad += zero
    assert bad_frob
    return edges,defect,gram,traces,bad,bad_frob


def classification():
    # Normalized cochains on F3 and a carry cocycle of Z/9.
    total = assoc = nonsplit = 0
    for code in product(range(3), repeat=4):
        def c(x,y):
            return code[2*x+y-3] if x*y else 0
        triples = list(product(range(3),repeat=3))
        sep = all((c(y,(x+t)%3)-c(x,(y+t)%3)-c(y,t)+c(x,t)) % 3 == 0
                  for x,y,t in triples)
        ab = all(c(x,y)==c(y,x) and
                 (c(x,t)+c((x+t)%3,y)-c(t,y)-c(x,(t+y)%3)) % 3 == 0
                 for x,y,t in triples)
        assert sep == ab
        total += 1
        assoc += sep
        nonsplit += sep and (c(1,1)+c(2,1)) % 3 != 0
    assert nonsplit
    return total,assoc,nonsplit


def periods():
    import math
    ok = 0
    for n,d in product([3,5,9,15,25], range(1,8)):
        period = n*math.factorial(d)
        for a in range(1,d+1):
            for x in range(12):
                assert (comb(x+period,a)-comb(x,a)) % n == 0
                ok += 1
    return ok


if __name__ == "__main__":
    print("edges, nonassociative, Gram rows, traces, zero coefficients, wrong Frobenius")
    for h in (2,3):
        print(3**h, field_cases(h))
    print("cochains, abelian, nonsplit:", classification())
    print("periods:", periods())
