"""Exact cell and triangle checks for swap-rims sections 7 and 8."""
from collections import Counter
from itertools import product
from random import Random

counts = Counter()
rng = Random(405)


def triangle(x, y, z):
    p, q, r = (frozenset(j for j in range(3) if v[j]==w[j])
               for v,w in [(x,y),(y,z),(z,x)])
    assert len(p)==len(q)==len(r)==1 and len(p|q|r)==3
    counts["internal triangles"] += 1
    return {x,y,z}


def check(rim, repeat):
    # Addition in Z cross F_2. The two components allow both types of repetitions.
    left = sorted({x for x,y in rim})
    right = sorted({y for x,y in rim})
    q,p = 400,2000
    def a(i):
        if repeat and i in left:
            return i//2,i%2
        return i,0
    def plus(i,j):
        x,u = a(i)
        y,v = a(j)
        return x+y,u^v
    def cell(i,j):
        return a(i),a(j),plus(i,j)
    def swap(i,j):
        return triangle(cell(i,j),cell(j,i),cell(i,i))
    r = len(rim)
    t = len(left)+len(right)
    if t>r or len(left)<4:
        return None
    z = len({plus(i,j) for i,j in rim})
    s = len({plus(i,i) for i in [q]+left})
    if z<r and s<1+len(left):
        counts["two repetitions"] += 1
    d = (r-t)+(r-z)+(1+len(left)-s)
    f = swap(q,p)
    for i in left:
        f |= swap(i,p)
    for j in right:
        f |= swap(q,j)
    for i,j in rim:
        f |= swap(i,j)
    assert len(f)==3+2*t+2*r+len(left)
    assert sum(len(set(x)) for x in zip(*f))==len(f)+3-d
    for j in range(d):
        f |= swap(q,10000+j)
    size = 5+6*r-2*z+3*len(left)-2*s
    assert len(f)==size
    def verify(extra):
        assert len(f)==size+extra
        assert sum(len(set(x)) for x in zip(*f))==len(f)+3
        assert len({(x,y) for x,y,z in f})==len(f)
        assert len({(x,z) for x,y,z in f})==len(f)
        assert len({(y,z) for x,y,z in f})==len(f)
        words = {plus(i,j) for i,j in rim}
        assert {(x,y) for x,y,v in f if x not in {a(q),a(p)}
                and y not in {a(q),a(p)} and v in words} == {
                    (a(x),a(y)) for i,j in rim for x,y in ((i,j),(j,i))}
        counts["covered sets"] += 1
    verify(0)
    for step,i in enumerate(left[:4]):
        x,u = plus(p,i)
        w = (x-q,u)
        o = (w,a(q),plus(p,i))
        assert o[0][0]+o[1][0]==o[2][0]
        f |= triangle(o,cell(p,q),cell(p,i))
        verify(2*step+1)
        f |= triangle(cell(i,q),o,cell(i,p))
        verify(2*step+2)
    return size


def part(j):
    L = list(range(2+8*j,10+8*j))
    R = list(range(100+j*8,108+j*8))
    g = [(x,R[0]) for x in L]+[(L[0],y) for y in R[1:]]
    h = list(product(L[1:],R[1:]))
    rng.shuffle(h)
    return g+h


for rep in (True,False):
    order = sum((part(j) for j in range(3)),[])
    prev = None
    for r in range(16,len(order)+1):
        value = check(order[:r],rep)
        if prev is not None:
            assert 4<=value-prev<=9
            counts["gap "+str(value-prev)] += 1
        prev = value
print(dict(counts))
