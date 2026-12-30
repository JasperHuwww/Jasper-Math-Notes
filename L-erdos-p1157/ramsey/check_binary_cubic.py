"""Integer checks for binary-cubic.md. No estimates are inferred from samples."""
from collections import Counter
from itertools import product, permutations
from random import Random
from math import prod

rng = Random(1157884)


def op(x, s):
    return x ^ s if x != s else x


def parity(z):
    return (-1)**bin(z).count("1")


def triple_local(b):
    letters = range(1, b+1)
    count = 0
    for r, t in permutations(letters, 2):
        bases = set(letters)-{r, t}
        for x in bases:
            w = x, x^r, x^t
            moved = set()
            for s in letters:
                image = tuple(op(y, s) for y in w)
                p, q, z = image
                assert len(set(image)) == 3
                if s in w:
                    assert image[w.index(s)] == s
                    assert tuple(op(y, s) for y in image) == w
                    if s == w[1]:
                        assert (p^q, p^z) == (x, t)
                    if s == w[2]:
                        assert (p^q, p^z) == (r, x)
                else:
                    assert p not in moved and (p^q, p^z) == (r, t)
                    moved.add(p)
                count += 1
            assert moved == bases-{x}
    return count


def squared_identity(b):
    r = range(1, b+1)
    triples = list(product(r, repeat=3))
    tests = 0
    for _ in range(5):
        h, g = [{p: rng.randint(-3, 3) for p in product(r, repeat=2)}
                for _ in range(2)]
        left = sum(sum(g[y, x]*h[u, op(x,op(u,y))] for x in r)**2
                   for u, y in product(r, repeat=2))
        right = sum(h[u,v]*h[u,w]*g[op(u,s),op(v,s)]*g[op(u,s),op(w,s)]
                    for u, v, w in triples for s in r)
        assert left == right
        tests += 1
    return tests


def multiplier(b):
    r = range(1, b+1)
    for k in r:
        total = 0
        for s in r:
            z = sum(parity(k & (x ^ op(x,s))) for x in r)
            assert z == parity(k&s)*(b-1+parity(k&s))
            total += z*parity(k&s)
        assert total == b*b-b-1
    return b*b


def projected_norm(b):
    # Direct average on equality patterns with the first variable held fixed.
    r = range(1, b+1)
    for _ in range(20):
        u = rng.choice(r)
        a = {x: rng.randint(-4, 4) for x in r}
        a[u] = 0
        mean_num = sum(a.values())
        a = {x: (b-1)*a[x]-mean_num if x != u else 0 for x in r}
        assert sum(a.values()) == 0
        diag = sum(x*x for x in a.values())
        off = sum(a[x]*a[y] for x,y in permutations(r,2) if u not in (x,y))
        assert off == -diag
        # The normalized squared norm on all ordered pairs is
        # (diag^2/(b-1)+off^2/((b-1)(b-2)))/b^2.
        assert (b-2)*diag**2+off**2 == (b-1)*diag**2
    return 20


def words(bases):
    return product(*(range(1,b+1) for b in bases))


def copied_expansion(bases):
    alphabet = list(words(bases))
    group = list(product(*(range(b+1) for b in bases)))
    d = len(bases)
    sets = list(product((0,1), repeat=d))
    f, g, h = [{p: rng.randint(-4,4) for p in product(alphabet,repeat=2)}
               for _ in range(3)]
    weights = {k: rng.randint(-2,2) for k in sets}
    true = synthetic = 0
    for u,y in product(alphabet, repeat=2):
        J = tuple(w==z for w,z in zip(u,y))
        s = tuple(op(w,z) for w,z in zip(u,y))
        for x in alphabet:
            if any(w==z==v for w,z,v in zip(u,y,x)):
                continue
            v = tuple(op(w,z) for w,z in zip(x,s))
            K = tuple(w==z for w,z in zip(x,v))
            true += f[u,y]*g[x,y]*h[u,v]*weights[K]
        for K in sets:
            if any(a and b for a,b in zip(K,J)):
                continue
            for p in group:
                if any(k and w!=z for k,w,z in zip(K,p,u)):
                    continue
                q = tuple(y[i] if K[i] else p[i] ^ (y[i] if J[i] else 0)
                          for i in range(d))
                x = tuple(w^z for w,z in zip(y,p))
                v = tuple(w^z for w,z in zip(u,q))
                synthetic += f[u,y]*g.get((x,y),0)*h.get((u,v),0)*weights[K]
    assert true == synthetic
    return len(alphabet)**3


def main():
    for b in (3,7,15,31):
        print("order", b, "triple moves", triple_local(b),
              "squared", squared_identity(b), "multipliers", multiplier(b),
              "projections", projected_norm(b))
    print("order 63 multipliers", multiplier(63))
    for bases in [(3,), (7,), (3,7), (3,3,3)]:
        print("expansion", bases, "base draws", copied_expansion(bases))


if __name__ == "__main__":
    main()

