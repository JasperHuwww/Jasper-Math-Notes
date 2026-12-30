"""Independent finite tests for character-decoding.md."""
from cmath import exp, pi
from collections import Counter
from itertools import product
from math import log, prod
from random import Random

rng = Random(1157684)
tol = 1e-8


def chars(q):
    return [exp(2j*pi*i/q) for i in range(q)]


def fourier():
    checked = 0
    two = 0
    for q in range(2, 12):
        roots = chars(q)
        for mask in range(1, 1 << q):
            I = [i for i in range(q) if (mask >> i) & 1]
            m = len(I)
            if 2*m > q:
                continue
            L = [sum((a-i) % q in I for i in I) for a in range(q)]
            for k in range(1, q):
                A = sum(roots[(k*i) % q] for i in I)
                if abs(A) < tol:
                    continue
                c = -A.conjugate()/A
                X = [abs(1-c*roots[(k*a) % q])**2/4 for a in range(q)]
                for a in range(q):
                    assert 4*abs(A)**2*X[a] <= (q-2*m+2*L[a])**2+tol
                diag = sum(X[(t+u) % q] for t,u in product(I,repeat=2))/m**2
                assert abs(2*diag-1-abs(A/m)**2) < tol
                two += int((2*k) % q == 0)
                checked += 1
    print("nonzero coefficients",checked,"order two",two)


def receiver():
    checked = 0
    for q in range(2, 11):
        roots = chars(q)
        for l in range(1, 12):
            for rep in range(7):
                # G=(Z/q)^2 with arbitrary characters and arbitrary phase offsets.
                # Include highly dependent lists.
                n = rng.randrange(1,l+1)
                pool = [(rng.randrange(q),rng.randrange(q)) for _ in range(n)]
                w = rng.choices(pool,k=l)
                s = [(rng.randrange(q),rng.randrange(q),rng.randrange(2*q)) for _ in range(l)]
                codes = {}
                for B in product((0,1),repeat=l):
                    T = (sum(B), sum(b*x for b,(x,y) in zip(B,w))%q,
                         sum(b*y for b,(x,y) in zip(B,w))%q)
                    if T not in codes:
                        codes[T] = [0]+[0]*l
                    codes[T][0] += 1
                    for j,b in enumerate(B):
                        codes[T][j+1] += 2*b-1
                H = sum((v[0]/2**l)*log(2**l/v[0]) for v in codes.values())
                C = 0
                for h,(a,b,r) in enumerate(s):
                    c = exp(1j*pi*r/q)
                    X = [abs(1-c*roots[(a*x+b*y)%q])**2/4 for x,y in w]
                    corr = sum(v[h+1]*c**k*roots[(a*x+b*y)%q] for (k,x,y),v in codes.items())/2**l
                    analytic = X[h]*prod(1-t for j,t in enumerate(X) if j!=h)
                    assert abs(abs(corr)**2-analytic)<tol
                    C += analytic
                bias = sum(sum(t*t for t in v[1:])/v[0] for v in codes.values())/2**l
                assert C <= bias+tol and bias <= 2*H+tol
                checked += 1
    print("coding matrices", checked)


if __name__ == "__main__":
    fourier()
    receiver()

def lazy_tests():
    checked = 0
    for q in range(2, 14):
        roots = chars(q)
        for mask in range(1,1<<q):
            n = bin(mask).count("1")
            if 4*n<q or 2*n>q:
                continue
            b = rng.randrange(q)
            directions = [rng.randrange(q) for i in range(4)]
            Z = directions+[-z for z in directions]
            a = [(b+z)%q for z in Z]
            g = min(1-abs(sum(roots[(k*t)%q] for t in a)/8)**2 for k in range(1,q))
            f = [(mask>>i)&1 for i in range(q)]
            L = [sum(f[x]*f[(t-x)%q] for x in range(q)) for t in range(q)]
            F = f[:]
            for r in range(7):
                PF = [(F[x]+sum(F[(x+z)%q] for z in Z)/8)/2 for x in range(q)]
                U = sum(f[x]*(F[x]-PF[x]) for x in range(q))
                V = sum((1-f[x])*f[(x+z)%q]*(F[(x+z)%q]-F[x])
                        for x in range(q) for z in Z)/16
                assert abs(U-V)<tol
                assert all(sum((F[(x+z)%q]-F[x])**2 for z in Z)*(r+1) <= 32+tol
                           for x in range(q))
                F = PF
            assert g*n*(q-n) <= q*(q-2*n+2*sum(L[t] for t in a)/8)-(q-2*n)**2+tol
            checked += 1
    print("lazy laws",checked)


if __name__=="__main__":
    lazy_tests()
