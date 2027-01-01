"""Finite checks for sign lists, endpoint rigidity and abelian gluing."""
from collections import Counter
from itertools import product, permutations
from math import prod
from random import Random

rng = Random(11571193)


def sign_lists():
    nlists = 0
    tested = 0
    for h in range(2, 9):
        I = list(range(h))
        for law in [lambda x,y:(x+y)%h] + ([lambda x,y:x^y] if h in (4,8) else []):
            zperm = rng.sample(I,h)
            T = [[zperm[law(x,y)] for y in I] for x in I]
            found = []
            for signs in product([-1,1],repeat=2*(h-1)):
                p,q = (1,)+signs[:h-1], (1,)+signs[h-1:]
                r = [q[T[0].index(z)] for z in I]
                tested += 1
                if all(p[x]*q[y]*r[T[x][y]] == 1 for x,y in product(I,repeat=2)):
                    for old in found:
                        for a,b in zip((p,q,r),old):
                            assert sum(u*v for u,v in zip(a,b)) == 0
                    found.append((p,q,r))
            nlists += len(found)
            assert len(found) <= h
    assert 1-(5/8)**8-8*(8e-12)**2-180e-6 > .75
    return tested,nlists


def pair_orbits():
    S = list(permutations(range(3)))
    def mult(p,q):
        return tuple(p[i] for i in q)
    def inv(p):
        return tuple(p.index(i) for i in range(len(p)))
    tested = 0
    for pivot in [0,1]:
        C = Counter()
        for u,v in product(S,repeat=2):
            def label(x,y):
                return mult(inv(x),y) if pivot == 0 else mult(x,inv(y))
            C[label(u,v)] += 1
            for a,b in product(S,repeat=2):
                out = dict(zip(S,rng.sample(S,len(S))))
                def H(t,x):
                    return out[mult(t,x) if pivot == 0 else mult(x,t)]
                back = {H(b,x):x for x in S}
                assert label(back[H(a,u)],back[H(a,v)]) == label(u,v)
                tested += 1
        assert set(C.values()) == {6}
    return tested


def squares():
    total = 0
    for m,h in [(2,3),(3,4),(4,2),(5,3)]:
        M,H = range(m),range(h)
        # One random full Latin filling and output shuffle per box.
        T = {}
        for i,j in product(M,repeat=2):
            p,q,r = [rng.sample(list(H),h) for _ in range(3)]
            for x,y in product(H,repeat=2):
                T[i,j,x,y] = r[(p[x]+q[y])%h]
        def Y(i,j,x,z):
            return next(y for y in H if T[i,j,x,y] == z)
        def X(i,j,y,z):
            return next(x for x in H if T[i,j,x,y] == z)
        def signs():
            return {k:rng.choice([-1,1]) for k in product(M,M,H)}
        a,b,c,d = [signs() for _ in range(4)]
        def f(i,s,x,z):
            return a[i,s,x]*c[i,s,z]
        def g(j,s,y,z):
            return b[j,s,y]*d[j,s,z]
        for i,k,s in product(M,repeat=3):
            j,l = (i+s)%m,(k+s)%m
            t = (l-i)%m
            assert (j-t)%m == (k+2*(i-k))%m
            for x,w,u,v in product(H,repeat=4):
                y2,x2 = Y(i,l,x,u),X(i,l,w,v)
                residual = []
                for z in H:
                    y1,x1 = Y(i,j,x,z),X(k,l,w,z)
                    # Use separate endpoint readings for the matched arms.
                    # No compatibility is imposed to test formal cancellation.
                    qx = f(i,s,x,z)*f(i,t,x,u)*g(j,t,y1,u)*g(l,s,y2,z)
                    qy = g(l,s,w,z)*g(l,t,w,v)*f(i,s,x2,z)*f(k,t,x1,v)
                    residual.append(qx*qy*b[j,t,y1]*a[k,t,x1])
                    total += 1
                assert len(set(residual)) == 1
    return total


def reverse_steps():
    good = 0
    for mod in [(2,), (3,), (4,), (5,), (6,), (8,), (4,2), (4,4), (3,3)]:
        G = list(product(*(range(m) for m in mod)))
        n = len(G)
        zero = G[0]
        def add(a,b):
            return tuple((x+y)%m for x,y,m in zip(a,b,mod))
        def two(a):
            return add(a,a)
        E = [(a,b) for a,b in product(G,repeat=2) if two(add(a,b)) == zero]
        c = sum(two(a)==zero for a in G)
        k = sum(two(two(a))==zero for a in G)
        ties = sum(a==b for a,b in E)
        for t in (0,1):
            assert set(Counter(e[t] for e in E).values()) == {c}
        assert ties==k and ties**2*n <= len(E)**2
        if set(mod)=={4}:
            assert ties**2*n == len(E)**2
        for (a,b),(u,v) in product(E,repeat=2):
            if len({zero,a,b,u,v}) != 5:
                continue
            boxes = set()
            for start,s in [(zero,a),(two(a),b),(zero,u),(two(u),v)]:
                for i in (start,add(start,s)):
                    boxes.add((i,add(i,s)))
            assert len(boxes)==8
            good += 1
    return good


def correlation():
    tested = 0
    for h in range(2,7):
        for i,j in product(range(h+1),repeat=2):
            a = [1]*i+[-1]*(h-i)
            b = [1]*j+[-1]*(h-j)
            ab = [sum(x*y for x,y in zip(a,p)) for p in permutations(b)]
            assert sum(ab)*h == len(ab)*sum(a)*sum(b)
            assert sum((h*x-sum(a)*sum(b))**2 for x in ab)*(h-1) == (
                len(ab)*(h*h-sum(a)**2)*(h*h-sum(b)**2))
            tested += len(ab)
    return tested


def parity():
    # Formal translation masks, with independent signs in the four roles.
    counts = Counter()
    for D in range(16):
        for c in range(4):
            a,b = (6 & ~D),(12 & ~D)
            counts[c,a|(D if c in [1,2] else 0),b|(D if c>=2 else 0)] += 1
    assert len(counts)==32 and set(counts.values())=={2}
    n = 0
    for m in [2,3,4,5,8,12]:
        for _ in range(100):
            sign = {(x,y):rng.choice([-1,1]) for x,y in product(range(m),repeat=2)}
            e = [rng.randrange(m) for _ in range(4)]
            p,q = rng.randrange(m),rng.randrange(m)
            products = []
            for D in range(16):
                x = p+sum(e[i] for i in (1,2) if not D>>i&1)
                y = q+sum(e[i] for i in (2,3) if not D>>i&1)
                d = sum(e[i] for i in range(4) if D>>i&1)
                products.append(prod(sign[(x+a*d)%m,(y+b*d)%m]
                                     for a,b in product(range(2),repeat=2)))
            assert products[0]==prod(products)==1 and 1 in products[1:]
            n += 1
    return n


if __name__ == "__main__":
    for f in [sign_lists,pair_orbits,squares,reverse_steps,correlation,parity]:
        print(f.__name__,f())
