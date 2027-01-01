"""Finite checks for the two shift examples and the radius selection."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(83981)
counts = Counter()


def cyclic(m):
    def entry(a,b,x,y):
        return (a+b)%4,(x+y+int(a==b==0))%m

    y0 = set(product(range(4),range(m)))
    assert all({entry(a,b,x,y) for b,y in y0}==y0 for a,x in y0)
    # Mark sparse holes before normalizing the differences.
    holes = set()
    for _ in range(m):
        holes.add((rng.randrange(4),rng.randrange(4),rng.randrange(m),rng.randrange(m)))
    dense = set(range(m))
    for w in range(m):
        if 4*sum((0,0,x,(w-1-x)%m) in holes for x in range(m)) >= m:
            dense.remove(w)
    assert 4*len(dense)>3*m
    shifts = set()
    singles = set()
    for w in dense:
        for x in range(m):
            xs = [x,rng.randrange(m)]
            ys = [(w-1-x)%m,rng.randrange(m)]
            if any((u+offset,v+offset,xs[u],ys[v]) in holes
                   for u,v,offset in product(range(2), range(2), [0,2])):
                continue
            tab = [[entry(u+offset,v+offset,xs[u],ys[v])
                    for u,v in product(range(2),repeat=2)] for offset in (0,2)]
            assert tab[0][1:] == tab[1][1:]
            assert tab[0][0] == (0,w) and tab[1][0] == (0,(w-1)%m)
            if (w-1)%m in dense:
                singles.add(w)
            counts['surviving cyclic comparisons']+=1
    assert singles
    for d in range(m):
        legal = [w for w in dense if (w+d)%m in dense]
        assert legal
        for w in legal:
            for z in legal:
                assert any(all((0,0,(x+delta)%m,(a-x-1)%m) not in holes
                               for a,delta in product((w,z),(0,d))) for x in range(m))
                counts['common row choices']+=1
            shifts.add(d)
        for t in range(m):
            assert any(all((w+h)%m in dense for h in (0,t,t+d)) for w in dense)
            counts['telescoping tests']+=1
    assert len(shifts)==m and m//2 in shifts


def binary(l):
    def shift(a,b):
        i,v,c = a
        j,w,d = b
        return 1 << (i*l+j) if c==d==0 and (v+w)%l<=i else 0
    A = list(product(range(l),range(l),range(4)))
    hits = Counter()
    degrees = Counter()
    for a,b in product(A,repeat=2):
        i,v,c = a
        j,w,d = b
        aux = (i+j)%l,(v+w)%l,(c+d)%4
        t = shift(a,b)
        if t:
            hits[t]+=1
            for ax,x in enumerate((a,b,aux)):
                degrees[ax,x,t]+=1
        counts['auxiliary pairs']+=1
    for i,j in product(range(l),repeat=2):
        t = 1 << (i*l+j)
        assert hits[t]==l*(i+1)
        assert all(not (q&t) for q in hits if q!=t)
        counts['basis deletions']+=1
    assert max(degrees.values()) <= len(A)//l
    for _ in range(500):
        rows = [(rng.randrange(l),rng.randrange(l),u) for u in (0,1)]
        cols = [(rng.randrange(l),rng.randrange(l),v) for v in (0,1)]
        x,y = [[rng.getrandbits(l*l) for _ in range(2)] for _ in range(2)]
        for u,v in product(range(2),repeat=2):
            c,d = rows[u], cols[v]
            p,q = (c[0],c[1],u+2), (d[0],d[1],v+2)
            assert (u+v)%4 == (p[2]+q[2])%4
            z0 = x[u]^y[v]^shift(c,d)
            z1 = x[u]^y[v]^shift(p,q)
            assert z0^z1 == (shift(rows[0],cols[0]) if u==v==0 else 0)
            counts['translated corners']+=1


def gaps():
    # Path metrics with random edge lengths and point masses.
    for _ in range(200):
        xs = [0]
        for j in range(1,80):
            xs.append(xs[-1] + rng.choice((1,2,7,1300,500000)))
        weights = [rng.randrange(1,9) for x in xs]
        r = rng.choice((1,5,21,11000))
        D = 50
        balls = [[{j for j,y in enumerate(xs) if abs(x-y)<=s}
                  for s in (r,D*r,3*r)] for x in xs]
        mass = lambda S: sum(weights[i] for i in S)
        good = [i for i,(b,big,_) in enumerate(balls) if 9*mass(big)<=10*mass(b)]
        rng.shuffle(good)
        chosen = []
        for i in good:
            if all(i not in balls[j][-1] for j in chosen):
                chosen.append(i)
        assert all(i==j or abs(xs[i]-xs[j])>(D-1)*r for i,j in product(chosen,repeat=2))
        assert 10*sum(mass(balls[i][0]) for i in chosen)>=9*mass(good)
        counts['gap samples']+=1


for m in (8,12,16,24,32):
    cyclic(m)
for l in (2,4,8,16):
    binary(l)
gaps()
print(dict(counts))
