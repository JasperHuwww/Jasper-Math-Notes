"""Exact controls for reflection tests and normalized binary degrees."""
from collections import Counter
from itertools import product
from random import Random

out = Counter()
rng = Random(7658)


def trial(name,G,mul):
    n = len(G)
    idx = {x:i for i,x in enumerate(G)}
    op = [[idx[mul(x,y)] for y in G] for x in G]
    inv = [row.index(0) for row in op]
    square = {op[i][i] for i in range(n)}
    while True:
        S = square | {op[x][y] for x in square for y in square}
        if S == square:
            break
        square = S
    b = len(square)
    V = {tuple(sorted(op[i][j] for j in square)) for i in range(n)}
    assert b*len(V) == n
    R = [[op[op[i][inv[j]]][i] for j in range(n)] for i in range(n)]
    for i,k,a in product(range(n),repeat=3):
        assert R[R[i][k]][a] == R[i][R[k][R[i][a]]]
        out["braid"] += 1
    for i,k in product(range(n),repeat=2):
        assert R[i][R[i][k]] == k
        assert any(k in v and R[i][k] in v for v in V)
        out["involution"] += 1
        if R[i][k] != op[op[i][i]][inv[k]]:
            out["noncommuting_control"] += 1
    for k in range(n):
        assert sorted(row[k] for row in R) == sorted(op[op[q][q]][k] for q in range(n))
    # Multiply the probability-norm gap by n^2 b.
    def gap(f):
        residual = b*sum(x*x for x in f)-sum(sum(f[i] for i in v)**2 for v in V)
        errors = [sum((f[j]-f[l])**2 for j,l in enumerate(row)) for row in R]
        assert b*sum(errors) >= n*residual
        out["gap"] += 1
        if residual and b*sum(errors) == n*residual:
            out["gap_sharp"] += 1
        return residual, errors
    # Finite examples only. No small-coset assumption on the second test.
    for f in product((-1,1), repeat=n):
        residual,errors = gap(f)
        if sum(f)==0 and residual and not sum((1+x)*y for x,y in zip(f,errors)):
            out["weighted_only"] += 1
            if out["weighted_only"] == 1:
                print("weighted-only example",name,f)
    if n <= 9:
        for f in product((-1,0,1),repeat=n):
            if sum(f) or 0 not in f:
                continue
            residual,errors = gap(f)
            if residual and not sum((1+x)*y for x,y in zip(f,errors)):
                out["weighted_ternary"] += 1
                if out["weighted_ternary"] <= 4:
                    print("ternary example",name,f)
    for _ in range(25):
        f = tuple(rng.randrange(-7,8) for j in range(n))
        h = tuple(rng.randrange(-3,4) for j in range(n))
        gap(f)
        # Polynomial version of the pointwise braid estimate by Cauchy,
        # clearing the denominator 7 in r and taking h unnormalized.
        c = [sum((7*h[row[t]]-f[i]*h[t])**2 for t in range(n)) for i,row in enumerate(R)]
        for i,k in product(range(n),repeat=2):
            l = R[i][k]
            assert ((49*f[l]-f[i]**2*f[k])**2 * sum(t*t for t in h)
                    <= 4*49**2*(c[l]+2*c[i]+c[k]))
            out["vector_bound"] += 1


def q8(a,b):
    # i^u j^v with a sign bit.
    u,v,s = a
    x,y,t = b
    return (u^x,v^y,s^t^(v*x)^(u*x)^(v*y))


for q in range(2,11):
    trial("C%d"%q,list(range(q)),lambda i,j:(i+j)%q)
for d in range(3,7):
    trial("D%d"%(2*d),list(product(range(d),range(2))),
          lambda x,y:((x[0]+(-1)**x[1]*y[0])%d,x[1]^y[1]))
trial("Q8",list(product(range(2),repeat=3)),q8)
trial("E8",list(range(8)),lambda a,b:a^b)
for s in range(1,6):
    n = 1<<(2*s)
    mask = (1<<s)-1
    def parity(z):
        return bin(z).count("1")%2
    r = [(-1)**parity((x>>s)&x&mask) for x in range(n)]
    # Fast Walsh transform of the example in section 5.
    w = list(r)
    for k in range(2*s):
        for i in range(n):
            j = i^(1<<k)
            if i<j:
                w[i],w[j] = w[i]+w[j],w[i]-w[j]
    assert all(t*t==n for t in w)
    out["flat_coefficients"] += n
assert out["noncommuting_control"] and out["gap_sharp"]
print(sorted(out.items()))
