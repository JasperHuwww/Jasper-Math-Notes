"""Exact checks for the prediction, evaluation and higher contraction arguments."""
from collections import Counter
from itertools import combinations, product
from math import comb, gcd, lcm, prod
from random import Random

rng = Random(1157363)
stats = Counter()


def psd(A):
    """Integer Schur complements with positive scale, including zero pivots."""
    while A:
        a = A[0][0]
        if a < 0:
            return False
        if not a:
            if any(A[0]) or any(row[0] for row in A):
                return False
            A = [row[1:] for row in A[1:]]
        else:
            B = [[a*A[i][j]-A[i][0]*A[0][j] for j in range(1,len(A))]
                 for i in range(1,len(A))]
            d = 0
            for row in B:
                for v in row:
                    d = gcd(d,v)
            A = [[v//max(1,d) for v in row] for row in B]
    return True


def check(strings):
    n,m = len(strings),len(strings[0])
    count, sums = Counter(), Counter()
    for x in strings:
        for i,v in enumerate(x):
            count[x[:i]] += 1
            sums[x[:i]] += v
    d = lcm(*count.values())
    mistakes = set()
    errors = []
    for x in strings:
        b = [v*d-sums[x[:i]]*(d//count[x[:i]]) for i,v in enumerate(x)]
        wrong = tuple(i for i,v in enumerate(x) if (sums[x[:i]] >= 0) != (v == 1))
        assert all(x[i]*b[i] >= (i in wrong)*d for i in range(m))
        assert wrong not in mistakes
        mistakes.add(wrong)
        y = ()
        for i in range(m):
            y += ((1 if sums[y]>=0 else -1)*(-1 if i in wrong else 1),)
        assert y == x
        errors.append(b)
        stats["reconstructions"] += 1
    for q in range(1,min(4,m)+1):
        subsets = list(combinations(range(m),q))
        L = len(subsets)
        B = [[prod(b[i] for i in I) for b in errors] for I in subsets]
        X = [[prod(x[i] for i in I) for x in strings] for I in subsets]
        s = d**q
        def dot(a,b):
            return sum(x*y for x,y in zip(a,b))
        pairing = sum(dot(b,x) for b,x in zip(B,X))
        assert pairing >= s*sum(comb(len(v),q) for v in mistakes)
        if L <= 21:
            assert psd([[n*s*s*int(i==j)-dot(B[i],B[j]) for j in range(L)]
                        for i in range(L)])
            stats["Bessel PSD checks"] += 1
        for _ in range(4):
            coef = [rng.randrange(-5,6) for _ in subsets]
            z = [dot(coef,col) for col in zip(*B)]
            assert dot(z,z) <= n*s*s*dot(coef,coef)
            stats["Bessel directions"] += 1
        # Orthogonal projection onto disjoint normalized block indicators.
        classes = [rng.randrange(1+L//2) for _ in subsets]
        blocks = [[i for i in range(L) if classes[i]==c] for c in set(classes)]
        den = lcm(*(len(g) for g in blocks))
        keep = cost = 0
        for g in blocks:
            bsum = [sum(B[i][j] for i in g) for j in range(n)]
            xsum = [sum(X[i][j] for i in g) for j in range(n)]
            keep += dot(bsum,xsum)*(den//len(g))
            cost += dot(xsum,xsum)*(den//len(g))
            assert dot(bsum,bsum) <= n*s*s*len(g)
        loss = den*n*L-cost
        assert loss >= 0
        assert keep**2 <= cost*den*n*s*s*len(blocks)
        assert (den*pairing-keep)**2 <= loss*den*n*s*s*L
        stats["projected tests"] += 1
        stats["nonzero projection losses"] += int(loss>0)
    stats["codes"] += 1


for m in range(1,4):
    words = list(product((-1,1),repeat=m))
    for mask in range(1,1<<len(words)):
        check([x for i,x in enumerate(words) if (mask>>i)&1])
for m in range(4,9):
    words = list(product((-1,1),repeat=m))
    check([x for x in words if prod(x)==1])
    for _ in range(8):
        check(rng.sample(words,rng.randrange(2,min(len(words),32)+1)))

# With repeated sampled symbols, subsets of distinct positions still have
# the exact full product law. Use arbitrary, order-dependent evaluator costs.
for v,m in ((2,7),(3,5),(4,4)):
    for q in range(1, min(m,4)+1):
        costs = {t:rng.randrange(50) for t in product(range(v),repeat=q)}
        for I in combinations(range(m),q):
            got = sum(costs[tuple(sample[i] for i in I)]
                      for sample in product(range(v),repeat=m))
            assert got == v**(m-q)*sum(costs.values())
            stats["tensor sampling laws"] += 1

# Coordinate projections P on tensor products of arbitrary sign vectors.
# Use probability units on d coordinates. Q drops a fixed set of coordinates.
for d in range(2,7):
    points = [tuple(rng.choice((-1,1)) for _ in range(d)) for i in range(7)]
    for q in range(1,5):
        suffix = list(product(range(d),repeat=q))
        retain = {s:[a for a in range(d) if rng.randrange(5)] for s in suffix}
        Q = list(range(1,d))
        for x,y in product(points,repeat=2):
            c = sum(x[a]*y[a] for a in Q)
            lost = err = 0
            for s in suffix:
                w = prod(x[i] for i in s)
                got = w*sum(x[a]*y[a] for a in retain[s] if a in Q)
                err += (got-c*w)**2
                lost += d-len(retain[s])
            assert err <= d*lost
            stats["contractions"] += 1
            stats["nonzero correlations"] += int(c!=0)

# Walk coefficient and signed errors in (17). Enumerate with replacement,
# including degrees greater than the order. The strip estimates themselves
# are analytic, so retain every scalar error before averaging.
for n in (2,3,4):
    R = range(n)
    for trial in range(3):
        a,b,c = (rng.sample(R,n) for _ in range(3))
        E = [(a[x],b[j],c[(x+j)%n]) for x,j in product(R,repeat=2)
             if not trial or rng.randrange(4)>=trial]
        P = {(j,x):u for x,j,u in E}
        T = {(j,u):x for x,j,u in E}
        G = {(x,u) for x,j,u in E}
        J = rng.sample(R,n if trial==0 else max(1,n-1))
        def sign(x,z):
            return 2*int((x,z) in G)-1
        for degree in range(1,7):
            for es in product(R,repeat=degree):
                for x,y in product(R,repeat=2):
                    occupied = all((e,x) in P for e in es)
                    V = prod(sign(y,P[e,x]) for e in es) if occupied else 0
                    output = coefficient = removed = incorrect = 0
                    for j in J:
                        domains = [int((j,x) in P),int((j,y) in P)]
                        masks = [int((j,y) in P and (e,P[j,y]) in T)
                                 for e in es] + domains
                        bits = prod(masks)
                        coefficient += bits
                        # Replace coordinates in order by one half.
                        term = 0
                        for i,mask in enumerate(masks):
                            if all(masks[i+1:]):
                                term += (2*mask-1)*(1<<(degree+1-i))
                        assert term == (1<<(degree+2))*bits - 1
                        removed += term
                        if occupied and bits:
                            u,v = P[j,x],P[j,y]
                            terms = [sign(T[e,v],u) for e in es]
                            output += prod(terms)
                            failures = sum(t == sign(y,P[e,x]) for t,e in zip(terms,es))
                            incorrect += failures
                            assert prod(terms) == (-1)**(degree+failures)*V
                    assert removed == (1<<(degree+2))*coefficient-len(J)
                    assert (output-(-1)**degree*V*coefficient)**2 <= 4*n*incorrect
                    stats["walk coefficient tests"] += 1
                    stats["repeated probe tests"] += len(set(es)) < degree
                    stats["nonzero walk error bounds"] += incorrect > 0
print(dict(stats))

