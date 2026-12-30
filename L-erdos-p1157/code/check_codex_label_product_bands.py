"""Exact finite checks for label-product-bands.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


rng = Random(1157294)
stats = Counter()


def bit():
    return rng.choice((-1, 1))


def grid_check(n):
    R, I = range(n), range(3)
    cells = list(product(R, repeat=2))
    marks = {e: int(rng.random() < .83) for e in cells}
    signs = {(k,i): bit() for k in R for i in I}
    f = {(i,y,z): Q(marks[y,z] * signs[(y+z)%n,i])
         for i in I for y,z in cells}
    classes = [dict() for _ in range(2)]
    xy = {(i,x): rng.randrange(3) for i in I for x in R}
    xz = {(i,x): rng.randrange(3) for i in I for x in R}
    for i,y,z in f:
        classes[0][i,y,z] = marks[y,z], xy[i,y]//2, xz[i,z]//2
        classes[1][i,y,z] = marks[y,z], xy[i,y], xz[i,z]
    def conditional(part):
        bucket = defaultdict(list)
        for t in f:
            bucket[part[t]].append(f[t])
        return {t: sum(bucket[b])/len(bucket[b]) for t,b in part.items()}
    a,s = map(conditional, classes)
    assert sum((s[t]-a[t])**2 for t in f) == sum(
        s[t]**2-a[t]**2 for t in f)
    terms = [((i,), (o,), (i,o)) for i,o in product(I,repeat=2)]
    def val(M,e,word):
        return prod(M[i,e[0],e[1]] for i in word)
    for words in terms:
        # Signs, a rational three-direction unit vector or the zero mask.
        base = rng.choice([(2,2,1), (3,0,0), (0,0,0)])
        coeff = [Q(t * bit(), 3) for t in base]
        rng.shuffle(coeff)
        def combo(M,e):
            return sum(c*val(M,e,w) for c,w in zip(coeff, words))
        gram = [[sum(val(s,e,u)*val(s,e,w) for e in cells)
                 for w in words] for u in words]
        lhs = sum(combo(s,e)**2 for e in cells)
        assert lhs == sum(coeff[j]*coeff[k]*gram[j][k]
                          for j,k in product(range(3),repeat=2))
        if any(coeff):
            assert lhs >= min(gram[j][j]-sum(abs(gram[j][k])
                for k in range(3) if j!=k) for j in range(3))
        diff = sum((combo(f,e)-combo(s,e))*combo(a,e) for e in cells)
        rhs = 0
        for c,w in zip(coeff, words):
            for j,i in enumerate(w):
                rhs += sum(c*val(f,e,w[:j])*(f[i,e[0],e[1]]-s[i,e[0],e[1]])*
                           val(s,e,w[j+1:])*combo(a,e) for e in cells)
        assert diff == rhs
        stats['nonzero replacement differences'] += bool(diff)
        stats['conditional tests'] += 1


def character(k, label):
    return (-1)**bin(k & label).count("1")


def trace(n, edges):
    t = defaultdict(Counter)
    for z,b in product(range(n),repeat=2):
        pairs = [(edges[x,z],edges[x,b]) for x in range(n)
                 if (x,z) in edges and (x,b) in edges]
        for (k,l),(v,u) in product(pairs,repeat=2):
            t[k,u][l,v] += 1
    return Q(sum(sum(s * y[k] for k,s in x.items())**2
                 for x,y in product(t.values(),repeat=2)), n**8)


def band_check(n, h):
    R, I = range(n), range(rng.randint(2,4))
    labels = [rng.randrange(n) for _ in I]
    words = list(product(I,repeat=h))
    codes = {}
    counts = Counter({k:0 for k in R})
    d = 2**h-1
    B = {(y,z): y ^ z for y,z in product(R,repeat=2) if rng.random()<.85}
    tau = min(trace(n,B),trace(n,{(z,y):k for (y,z),k in B.items()}))
    U = {e: bit() for e in B}
    coefficients = {}
    P,T = {},{}
    for w in words:
        cc = rng.choice([(1,2,2), (3,0,0), (0,0,0)])+(0,)*(d-3)
        beta = [bit()*a for a in cc]
        rng.shuffle(beta)
        coefficients[w] = beta
        code = []
        for mask in range(1,d+1):
            t = 0
            for j,i in enumerate(w):
                if mask & (1<<j):
                    t ^= labels[i]
            code.append(t)
        counts.update(code)
        codes[w] = code
        P[w] = [bit() for _ in R]
        T[w] = [bit() for _ in R]
    order = sorted(R,key=counts.get,reverse=True)
    for w in words:
        mass = 0
        for j in range(n.bit_length()):
            idx = set(order[(1<<j)-1:(2<<j)-1])
            num = sum(sum(a for a,r in zip(coefficients[w],codes[w])
                          if r==l)**2 for l in idx)
            assert num <= 9*sum(r in idx for r in codes[w])
            mass += num
            stats['band charges'] += 1
        assert mass <= d*9
    for r in range(n+1):
        kept = set(order[r:])
        lam = Q(max((counts[k] for k in kept),default=0),d*len(words))
        assert lam*(r+1) <= 1
        num = 0
        for w in words:
            b = [sum(a*character(k,j) for a,j in zip(coefficients[w],codes[w])
                     if j in kept) for k in R]
            num += sum(s*P[w][x]*T[w][z]*b[B[x,z]] for (x,z),s in U.items())
        score = Q(num,3*len(words)*n*n)
        assert score**16 <= d**8 * tau * lam
        stats['trace tails'] += 1
        stats['nonzero proper tails'] += int(bool(score) and 0<r<n)


for n in (2,3,4,5):
    for _ in range(12):
        grid_check(n)
for n in (2,4,8):
    for h in (2,3):
        for _ in range(9):
            band_check(n,h)
print(dict(stats))
