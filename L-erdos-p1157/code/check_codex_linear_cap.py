"""Finite spot checks of the common-label bound, independent of asymptotic comparison."""
from itertools import product
from random import Random
from math import pi
from cmath import exp

rng = Random(89233)
tol = 1e-10
trials = 0


def phase(t):
    return exp(2j*pi*t)


def box(g):
    n = len(g)
    return sum(abs(sum(a*b.conjugate() for a,b in zip(u,v)))**2
               for u in g for v in g)/n**4


def test(R,K,f,g):
    # Sparse or fractional R on slots 1,2. A second measure K on 3,4.
    n = len(g)
    indices = range(n)
    pairs = list(product(indices,repeat=2))
    actual = 0.
    for i,a in pairs:
        for j,b in pairs:
            if R[i][a]*R[j][b]:
                val = sum(K[u][y]*f[u][a].conjugate()*f[u][b]
                          *g[i][y]*g[j][y].conjugate() for u,y in pairs)
                actual += R[i][a]*R[j][b]*abs(val)**2/n**8
    bound = sum(abs(sum(g[i][y]*g[i][z].conjugate() for i in indices))**2
                *sum(K[u][y]*K[u][z] for u in indices)
                for y,z in pairs)/n**5
    C = max(map(max,K))
    assert actual <= bound+tol
    assert bound <= C*box(g)+tol
    return actual


def random_case(n):
    def model():
        # A convex combination of partial permutation densities.
        M = [[0.]*n for _ in range(n)]
        for _ in range(4):
            perm = list(range(n))
            rng.shuffle(perm)
            for i,j in enumerate(perm):
                if rng.randrange(5):
                    M[i][j] += n/4
        return M
    f,g = [[[phase(rng.random())*rng.random() for _ in range(n)] for _ in range(n)]
           for _ in range(2)]
    R,K = model(),model()
    test(R,K,f,g)
    value = test(K,K,f,g)
    assert abs(value-test(K,K,g,f)) < tol
    fine = [[n*int(i==j) for j in range(n)] for i in range(n)]
    test(fine,K,f,g)
    # This identity check uses random, possibly very unbalanced classes.
    X,Y = [[rng.randrange(2) for _ in range(n)] for _ in range(2)]
    B = [[[phase(rng.random()) for _ in range(2)] for _ in range(2)] for _ in range(2)]
    U,V = [[[W[i][j] for j in Y] for i in X] for W in B]
    Z = [[sum(K[i][j] for i in range(n) for j in range(n) if X[i]==a and Y[j]==b)
          /(X.count(a)*Y.count(b)) for b in Y] for a in X]
    assert abs(test(Z,Z,U,V)-test(K,K,U,V)) < tol


for n in range(2,7):
    for _ in range(30):
        random_case(n)
        trials += 1
print("mixed slot and partition trials",trials)
cases = 0
for q in range(1,10):
    g = [[phase(i*j/q) for j in range(q)] for i in range(q)]
    assert abs(box(g)-1/q) < tol
    for s in range(q):
        K = [[q*int((i+j)%q==s) for j in range(q)] for i in range(q)]
        assert abs(test(K,K,g,g)-1) < tol
        for i,j in product(range(q),repeat=2):
            assert abs(g[(s-j)%q][(s-i)%q]/g[i][j]-phase((s*s-s*i-s*j)/q)) < tol
        cases += 1
print("sharp label tests",cases)
