"""Small exact checks for mixed-lifts.md and central-lifts.md."""
from collections import Counter
from itertools import product, permutations, combinations
from math import factorial
from random import Random


def coupling(r):
    # Enumerate both stages. Weight completions to one common denominator.
    counts = Counter()
    I = range(r)
    for p in permutations(range(2*r)):
        kept = tuple(i for i in I if p[i]<r)
        targets = set(I) - {p[i] for i in kept}
        for rest in permutations(targets):
            it = iter(rest)
            sig = tuple(p[i] if p[i]<r else next(it) for i in I)
            counts[kept, sig] += factorial(r) // factorial(len(rest))
    for k in range(r+1):
        for kept in combinations(I,k):
            assert len({counts[kept,s] for s in permutations(I)}) == 1
    for s in permutations(I):
        m = sum(q for (t,u),q in counts.items() if u==s)
        assert m == factorial(2*r)
        for i in I:
            assert 2*sum(q for (t,u),q in counts.items() if u==s and i in t)==m


def block_directions(p, rng, trials):
    # Q(y,z)=y+z. Block parametrized by pivot x, row y.
    inv = lambda a: pow(a,-1,p)
    for _ in range(trials):
        X = range(p)
        alpha = [[rng.randrange(1,p) for y in X] for x in X]
        beta = [[rng.randrange(1,p) for y in X] for x in X]
        e = [[rng.randrange(p) for y in X] for x in X]
        x, y, Y, z, Z = (rng.randrange(p) for j in range(5))
        s, t = (x-z)%p,(x-Z)%p
        a = rng.randrange(p)
        v = (alpha[x][y]*inv(beta[x][y]), alpha[x][Y]*inv(beta[x][Y]),
             -alpha[x][s],-alpha[x][t])
        h = lambda j,b,i: (alpha[x][j]*i + beta[x][j]*b + e[x][j])%p
        g = lambda j,c,i: ((c-alpha[x][j]*i-e[x][j])*inv(beta[x][j]))%p
        move = lambda b,B,c,C,i: (g(s,c,i), g(t,C,i), h(y,b,i), h(Y,B,i))
        point = tuple(rng.randrange(p) for i in range(4))
        moved = move(*point,a)
        shifted = tuple((w+a*d)%p for w,d in zip(point,v))
        assert moved == move(*shifted,0)
        assert (g(y,moved[2],a),g(Y,moved[3],a),h(s,moved[0],a),h(t,moved[1],a))==point


def shift_modes(r):
    # Exact phase exponents mod r for all characters, for a full swap.
    # Only the independence of four distinct blocks is used for centring.
    I = range(r)
    modes = list(product(I,repeat=4))
    for xi in modes:
        swapped = xi[2:]+xi[:2]
        if not any(xi):
            continue
        phase = Counter()
        for shifts in modes:
            c,d,e,f = shifts
            phase[(-xi[0]*c-xi[1]*d+xi[2]*e+xi[3]*f)%r] += 1
        assert len(set(phase.values())) == 1 and len(phase)>1
        offsets = (2,1,-1,3)
        for a,b,B,t,T in product(I,repeat=5):
            image = (t-a-2,T-a-1,b+a-1,B+a+3)
            naive = sum(u*v for u,v in zip(xi,image))
            factor = sum(u*v for u,v in zip(swapped,(b,B,t,T)))
            factor += sum(u*(v+a)*d for u,v,d in zip(xi,offsets,(-1,-1,1,1)))
            assert (naive-factor)%r == 0


def pole_test(p):
    # Check the polynomial root count without including poles.
    inv = lambda a: pow(a,-1,p)
    vectors = [tuple(inv((x-y)%p) for y in range(4)) for x in range(4,p)]
    for xi in product(range(p),repeat=4):
        if any(xi):
            assert sum(sum(a*b for a,b in zip(v,xi))%p==0 for v in vectors)<=3
    for y,Y in permutations(range(p),2):
        vs = [(inv((x+y)%p or 1), inv((x+Y)%p or 1)) for x in range(p)]
        for s,t in [(1,t) for t in range(p)]+[(0,1)]:
            hist = Counter((s*i+t*j)%p for i,j in vs)
            assert max(hist.values())<=4


def uniform_composition(r):
    # Label averaging of a permutation pair on a cyclic Latin block.
    I = range(r)
    for direction in [-1,1]:
        for start in I:
            hist = Counter((start+direction*(a-b))%r for a,b in permutations(I,2))
            assert hist==Counter({i:r for i in I if i!=start})
        for d in range(1,r):
            for start in I:
                hist = Counter()
                for perm in permutations(I):
                    hist[perm.index((perm[start]+direction*d)%r)] += 1
                assert hist==Counter({i:factorial(r)//(r-1) for i in I if i!=start})


def tensor_tests(r,rng):
    # Single-cell and row-only dummy-coordinate calculations with nonlinear labellings.
    I = range(r)
    A = [rng.sample(list(I),r) for _ in range(8)]
    def f(j,a,b):
        return A[4+j][(A[j][b]+a)%r]
    def g(j,a,c):
        return A[j].index((A[4+j].index(c)-a)%r)
    u,v,U,V = [[rng.randrange(-5,6) for x in I] for _ in range(4)]
    e = sum(u[b]*v[f(0,a,b)]*U[B]*V[f(1,a,B)] for a,b,B in product(I,repeat=3))
    assert e == sum(u[b]*V[t]*U[g(1,a,t)]*v[f(0,a,b)] for a,b,t in product(I,repeat=3))
    # Take 4D pushforward for three test types. Two classes are orthogonal after averaging.
    val = Counter()
    val2 = Counter()
    val3 = Counter()
    for b,B,t,T in product(I,repeat=4):
        for a in I:
            tgt=(g(2,a,t),g(3,a,T),f(0,a,b),f(1,a,B))
            val[tgt]+=u[b]*U[B]
            val2[tgt]+=v[t]*V[T]
            val3[tgt]+=(r*u[b]-sum(u))*U[B]*v[t]*V[T]
    assert sum(val2[k]*val3[k] for k in val2)==0
    assert sum(v[j]*V[k]*w for (a,b,j,k),w in val.items()) == r*r*e
    assert all(val[a,b,j,k]==val[0,0,j,k] for a,b,j,k in val)


if __name__=="__main__":
    rng=Random(1157117)
    for r in range(1,5):
        coupling(r)
        shift_modes(r)
    for p in [2,3,5,7,11,101]:
        block_directions(p,rng,50)
    for p in [7,11]:
        pole_test(p)
    for r in range(2,7):
        uniform_composition(r)
        for _ in range(8):
            tensor_tests(r,rng)
    print("couplings and translation phases through r=4, 300 direction identities, pole tests mod 7 and 11,")
    print("composition averages through r=6 and 40 tensor checks passed")
