"""Finite accounting in return-powers. Probability kernels throughout."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

from check_codex_relative_innovations import mul, psd

rng = Random(1157268)
counts = Counter()


def avg(values):
    values = list(values)
    return sum(values, F(0)) / len(values)


def transpose(A):
    return [list(row) for row in zip(*A)]


def dot(a, b):
    return avg(x*y for x, y in zip(a, b))


def mm(A, B):
    return [[dot(a, b) for b in transpose(B)] for a in A]


def eye(n):
    return [[F(n*(i == j)) for j in range(n)] for i in range(n)]


def combine(A, B, k=1):
    return [[a + k*b for a, b in zip(row, col)] for row, col in zip(A, B)]


def power(A, h):
    B = eye(len(A))
    for _ in range(h):
        B = mm(B, A)
    return B


def check_sub(A):
    for row in A + transpose(A):
        assert min(row) >= 0 and avg(row) <= 1


def paths(T, ell):
    check_sub(T)
    P = mm(T, transpose(T))
    h = (ell+1)//2
    A = power(P, h)
    B = power(P, ell//2)
    if ell % 2:
        B = mm(B, T)
    Q = rng.choice([F(1, 5), F(3, 5), F(1), F(4, 3)])
    L = [[x if x <= Q else F(0) for x in row] for row in B]
    Lambda = mm(L, transpose(T)) if ell % 2 else L
    check_sub(Lambda)
    E = combine(A, Lambda, -1)
    assert min(map(min, E)) >= 0 and max(map(max, Lambda)) <= Q
    assert avg(map(avg, E)) <= avg(map(avg, combine(B, L, -1)))
    counts['returns'] += 1
    counts['lossy'] += int(max(map(max, E)) > 0)
    n = len(P)
    I = eye(n)
    X = combine(I, P, -1)
    b = rng.randrange(1, 5)
    poly = eye(n)
    for i in range(1, b):
        poly = combine(poly, power(X, i))
    f = power(poly, h)
    assert mm(A, f) == power(combine(I, power(X, b), -1), h)
    rem = mm(combine(I, mm(A, f), -1), T)
    psd(combine([[F(h*h, 2*b+1)*u for u in row] for row in I],
                mm(rem, transpose(rem)), -1))
    counts['filters'] += 1
    return Lambda


def gram(V):
    return mm(V, transpose(V))


def clipped(row, L):
    return [min(L, max(-L, v)) for v in row]


def check_advice(n, R, H):
    # Lambda((s1,s2),(s3,s4)) reshaped to lambda(s1,i).
    # All n^3 advice indices occur, including null ones.
    states = range(n)
    indices = list(product(states, repeat=3))
    L = [[H[n*a+c][n*d+f] for c,d,f in indices] for a in states]
    assert all(avg(row) <= 1 for row in L)
    m = list(map(avg, transpose(L)))
    counts['large_columns'] += sum(u>1 for u in m)
    counts['null_columns'] += m.count(0)
    w = [[dot(row, r)/u if u else F(0) for r in transpose(R)]
         for row,u in zip(transpose(L),m)]
    assert all(dot(row,row) <= 1 for row in w)
    cov = mm(transpose(w), [[u*t for t in row] for u,row in zip(m,w)])
    psd(combine(gram(transpose(R)), cov, -1))
    counts['covariances'] += 1
    M = F(1,2)
    V = [[x*y for x,y in zip(R[a],clipped(R[b], M))]
         for a,b in product(states,repeat=2)]
    lhs = avg(dot(v,z) for v,z in zip(V,mm(H,V)))
    rhs = avg(u*dot([x*y for x,y in zip(r,clipped(R[c],M))], V[n*d+f])
              for (c,d,f),u,r in zip(indices,m,w))
    assert lhs == rhs
    counts['changes_of_index'] += 1
    # The second pilot is clipped asymmetrically. Test the Gram square
    # and the bound on the final four independent advice indices by
    # integrating the pilots first.
    C = [clipped(r,M) for r in w]
    Cv = mm(transpose(C), [[u*t for t in row] for u,row in zip(m,C)])
    H2 = [[x*y for x,y in zip(a,b)] for a,b in zip(Cv,cov)]
    hs = avg(x*x for row in H2 for x in row)
    # A finite upper bound on the covariance operator norm via row sums.
    k_inv = max(avg(map(abs, row)) for row in gram(transpose(R)))
    assert hs <= M**4 * k_inv
    counts['pilot_bounds'] += 1
    if n <= 2:
        V2 = [([x*y for x,y in zip(u,v)], s*t)
              for u,s in zip(w,m) for v,t in zip(C,m)]
        assert hs == avg(s*t*dot(a,b)**2 for a,s in V2 for b,t in V2)
        counts['pilot_expansions'] += len(V2)**2

    # Integrate one row in the first of four pairs only.
    X = [[rng.choice([-1,1]),rng.choice([-1,1]),0,rng.choice([-1,1])]
         for _ in states]
    B = []
    for weight in transpose(L):
        rows = []
        for a in states:
            row = []
            for j in range(4):
                sel = [p for p in states if X[p][:j] == X[a][:j]]
                den = sum(weight[p] for p in sel)
                mean = sum(weight[p]*X[p][j] for p in sel)/den if den else 0
                row.append(X[a][j]-mean)
            rows.append(row)
        B.append(rows)
    for row, weight in zip(B,transpose(L)):
        coeff = [mul(rng.choice(rng.choice(B))[j] for _ in range(3)) for j in range(4)]
        val = [mul(1+b*c*F(1,40) for b,c in zip(x,coeff)) for x in row]
        assert min(val)>0 and dot(val,weight)==avg(weight)
        counts['normalizations'] += 1
    # Compare (16) with its paired-pilot expansion before the SVD step.
    d = len(R[0])
    Y = [rng.choice([-1,1]) for _ in range(n)]
    a1 = [[L[a][i]*B[i][a][0] for i in range(len(m))] for a in states]
    H1 = [[avg(x*y*z for x,y,z in zip(coeff,u,v))
           for u in transpose(w) for v in transpose(w)] for coeff in a1]
    Hc = [[avg(x*y*z for x,y,z in zip(coeff,u,v))
           for u in transpose(C) for v in transpose(C)] for coeff in a1]
    assert max(avg(map(abs,col)) for col in transpose(H1)) <= 2
    val = avg(dot(x,Y)*dot(y,Y) for x,y in zip(transpose(H1),transpose(Hc)))
    beta = [dot(col,Y) for col in transpose(a1)]
    assert val == avg(u*v*dot(x,y)**2 for u,x in zip(beta,w) for v,y in zip(beta,C))
    assert len(H1[0]) == d*d
    counts['pilot_identities'] += 1


def run():
    for n in range(1,6):
        for ell in range(1,7):
            for m in {n, n+1}:
                T = [[rng.randrange(4) for _ in range(m)] for _ in range(n)]
                scale = max([F(1,2)]+list(map(avg,T+transpose(T))))
                paths([[x/scale for x in row] for row in T],ell)
    for n in [2,3]:
        for ell in range(1,5):
            for step in range(3):
                # Permutations produce highly nonuniform advice column masses.
                perm = list(range(n*n))
                rng.shuffle(perm)
                T = [[F(n*n*(perm[a]==b)) for b in range(n*n)] for a in range(n*n)]
                if step:
                    T = combine([[x/2 for x in row] for row in T],
                                [[F(rng.randrange(3),4) for _ in perm] for _ in perm])
                H = paths(T,ell)
                R = [[F(rng.choice([-1,0,1])) for _ in range(3)] for _ in range(n)]
                check_advice(n,R, H if step else eye(n*n))
    assert counts['lossy'] and counts['large_columns'] and counts['null_columns']
    print(dict(counts))


if __name__ == '__main__':
    run()
