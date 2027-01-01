"""Small exact checks for crossed-tensors and crossed-comparison. No asymptotic inference."""
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

rng = Random(1221)


def grid(n, k=2):
    return product(range(n), repeat=k)


def board(n):
    return {(i, j): rng.randrange(-1, 2) for i, j in grid(n)}


def table(n, shift=0, signed=False):
    return {(x, y, (x + y + shift) % n): rng.choice((-1, 1)) if signed else 1
            for x, y in grid(n) if rng.randrange(5)}


def d(a, b, f, g, distinct=False):
    return sum(wa * wb * f[x, v] * g[u, y]
               for (x, y, s), wa in a.items() for (u, v, t), wb in b.items()
               if s == t and (not distinct or x != u))


def averaged(n, a, p, q, arms=True):
    """Average two endpoint variables, retaining every pivot separately."""
    out = {}
    for x, y in grid(n):
        block = [(i, j) for i, j in grid(n) if p[i] == p[x] and q[j] == q[y]]
        for k in ([(s,) for s in range(n)] if arms else [()]):
            out[(x, y)+k] = Q(sum(a.get(e+k, 0) for e in block), len(block))
    return out


def box(n, f):
    return Q(sum(sum(f[i, j] * f[k, j] for j in range(n)) ** 2
                 for i, k in grid(n)), n**4)


def pull(n, a, f, s):
    h = {x: y for x, y, t in a if s == t}
    inv = {y: x for x, y in h.items()}
    return {(i, j): f[inv[j], h[i]] if i in h and j in inv else 0
            for i, j in grid(n)}


def check_arm_tests(n):
    a, b = table(n, signed=True), table(n, 1, True)
    p, q, r, w = [[rng.randrange(2) for _ in range(n)] for _ in range(4)]
    f, g = board(n), board(n)
    assert d(averaged(n, a, p, q), averaged(n, b, r, w), f, g) == d(
        a, b, averaged(n, f, p, w, False), averaged(n, g, r, q, False))
    moves = [pull(n, a, f, s) for s in range(n)]
    walk = Q(sum(sum(h[i,j]*h[k,j]*h[i,l]*h[k,l] for h in moves)**2
                 for i, k, j, l in grid(n, 4)), n**6)
    assert walk == sum(box(n, {e: f[e]*b for e, b in pull(n,a,h,s).items()})
                       for h in moves for s in range(n))/n**2
    assert walk == sum(box(n, {e: h[e]*k[e] for e in f}) for h in moves for k in moves)/n**2
    a = {e: 1 for e in a if rng.randrange(2)}
    b = {e: 1 for e in table(n) if rng.randrange(2)}
    total = 0
    for bits in grid(2, n):
        w = {e: 1 for e in a if bits[e[0]]}
        w.update({e: 1 for e in b if not bits[e[0]]})
        x = {e: bits[e[0]] * f[e] for e in f}
        y = {e: (1 - bits[e[0]]) * g[e] for e in g}
        z = {e: x[e] + y[e] for e in f}
        total += d(w,w,z,z) - d(w,w,x,x) - d(w,w,y,y)
    assert 2*total == 2**n * d(a,b,f,g,True)


def check_sampling(n, m):
    f = board(n*m)
    samples = list(grid(m, 2*n))
    mean = sum(box(n, {(x,v): f[x*m+s[x],v*m+s[n+v]] for x,v in grid(n)})
               for s in samples)/len(samples)
    assert mean <= box(n*m, f) + Q(2,n) - Q(1,n*n)
    # Condition on the pivot and both arguments of the other cross.
    a = {(x,y,(x+y)%n): [rng.randrange(-2,3) for _ in range(m)] for x,y in grid(n)}
    b = {e: [rng.randrange(-2,3) for _ in range(m)] for e in a}
    g = board(n)
    target = sum(i*j*f[e[0]*m+k,l[1]*m+h]*g[l[0],e[1]]
                 for e in a for l in b if e[2] == l[2]
                 for k,i in enumerate(a[e]) for h,j in enumerate(b[l]))
    actual = sum(d({e: a[e][s[e[0]]] for e in a}, {e: b[e][s[n+e[1]]] for e in b},
                   {(x,v): f[x*m+s[x],v*m+s[n+v]] for x,v in grid(n)}, g)
                 for s in samples)
    assert actual*m*m == target*len(samples)


def group_test():
    g = list(permutations(range(3)))
    def mul(x,y):
        return tuple(x[i] for i in y)
    def inv(x):
        return tuple(x.index(i) for i in range(3))
    wrong = 0
    for x,y,u in product(g,repeat=3):
        s = mul(x,y)
        v = mul(inv(u),inv(s))
        assert mul(inv(x),inv(v)) == mul(y,u)
        wrong += mul(x,v) != inv(mul(u,y))
        v = mul(inv(u),s)
        assert mul(inv(u),x) == mul(v,inv(y))
    assert wrong
    mean = 0
    for signs in product([-1,1],repeat=6):
        r = dict(zip(g,signs))
        mean += box(6,{(i,j): r[mul(inv(g[i]),inv(g[j]))] for i,j in grid(6)})
    assert mean/64 <= Q(3,6)
    return wrong, mean/64


def boxes(a, repeats):
    find = {(x,y): (x,y,s) for x,y,s in a}
    return [(e,h,find[e[0],h[1]],find[h[0],e[1]]) for e in a for h in a
            if (e != h or repeats) and e[2] == h[2]
            and (e[0],h[1]) in find and (h[0],e[1]) in find]


def check_colours(n=4,m=3):
    a,b = table(n),table(m)
    if not b:
        return 0
    colours = {(e,h): rng.randrange(3) for e in a for h in b}
    all_words = list(grid(3,4))
    lower = [m**3+1]*(len(b)+1)
    for bits in grid(2,len(b)):
        c = [e for i,e in enumerate(b) if bits[i]]
        lower[sum(bits)] = min(lower[sum(bits)],len(boxes(c,True)))
    for i in reversed(range(1,len(b))):
        lower[i] = min(lower[i],lower[i+1])
    v = ev = count = 0
    for edges in boxes(a,False):
        bad = {w for w in all_words if rng.randrange(2)}
        words = {h: tuple(colours[e,h] for e in edges) for h in b}
        seen = set(words.values()) & bad
        ev += Q(sum(words[h] in bad for h in b),len(b))
        actual = sum(tuple(colours[e,h] for e,h in zip(edges,inner)) in bad
                     for inner in boxes(b,True))
        v += actual
        expansion = sum(len(boxes([h for h in b if words[h] == w],True)) for w in seen)
        assert actual >= expansion >= sum(lower[list(words.values()).count(w)] for w in seen)
        count += 1
    for i in range(1,len(b)+1):
        assert ev/n**3 <= 3**4*Q(i,len(b)) + Q(v,n**3*lower[i])
    return count


if __name__ == "__main__":
    for n in (2,3,4,5):
        for _ in range(20):
            check_arm_tests(n)
    for n,m in [(2,2),(2,3),(3,2),(3,3)]:
        for _ in range(8):
            check_sampling(n,m)
    print("80 signed projection, walk and polarization tests, 32 lift laws")
    print("S3 reversed-order failures and mean box",group_test())
    print("forbidden-word base boxes",sum(check_colours() for _ in range(60)))
