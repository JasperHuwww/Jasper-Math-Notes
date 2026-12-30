"""Checks of the word stencil and the simultaneous square law in three-four."""
from itertools import product,combinations
from random import Random
from math import gcd

SEED = 11571177


def add(a,b,t=1):
    return tuple(x+t*y for x,y in zip(a,b))


def neg(a):
    return tuple(-x for x in a)


def axes(w):
    # Axes A, B, C in order, letters C, A, B in order.
    return tuple(tuple(int(x==j)-int(x==(j-1)%3) for x in w) for j in range(3))


def degree_checks():
    nwords = pairs = 0
    words = [w for w in product(range(3),repeat=6) if all(w.count(i)==2 for i in range(3))]
    for x in words:
        nwords += 1
        for d in range(3):
            new = set()
            for y in words:
                if x==y or any((a==d)!=(b==d) for a,b in zip(x,y)):
                    continue
                left,right = axes(x),axes(y)
                z = neg(add(left[d], right[(d+1)%3]))
                assert z == neg(add(right[d],left[(d+1)%3]))
                assert set(z) <= {-1,0,1} and z.count(0)>2
                assert z not in new
                new.add(z)
                pairs += 1
    return nwords,pairs


def star(m,rng):
    # Projected rank three with alternating form in a cyclic centre.
    n = 3*m
    def vec(x):
        return tuple(v%n for v in x)
    def det(x,y):
        return sum(x[j]*y[(j+1)%3]-x[(j+1)%3]*y[j] for j in range(3))
    def prod(x,y):
        a,b = x[0],y[0]
        return vec(add(a,b)),(x[1]+y[1]+det(a,b))%m
    def inv(x):
        return vec(neg(x[0])),(-x[1])%m
    def point():
        return tuple(rng.randrange(n) for _ in range(3)),rng.randrange(m)
    def line(t):
        return tuple(rng.randrange(t) for _ in range(3))
    def project(x):
        return tuple(sum(a*b for a,b in zip(x,col)) for col in L)
    def dot(z):
        return sum(a*b for a,b in zip(z,psi))
    def cell(i,j,U,V,word):
        p,q,r = axes(word)
        x = prod(g,(vec(project(i)),(U+dot(p))%m))
        y = prod(h,(vec(project(j)),(V-dot(q))%m))
        return x,inv(y),prod(y,inv(x))

    passed = bad = directions = 0
    for _ in range(160):
        g,h = point(),point()
        L = [line(n) for _ in range(3)]
        psi = [rng.randrange(m) for _ in range(18)]
        x = list(range(3))*6
        rng.shuffle(x)
        u,v = line(7),line(7)
        i,j = add(add(u,u),v),add(u,v,-1)
        U,V = rng.randrange(m),rng.randrange(m)
        a = cell(i,j,U,V,x)
        assert prod(prod(a[0],a[1]),a[2]) == ((0,0,0),0)
        forms = [[axis] for axis in axes(x)]
        vertices = [axes(x)]
        for d in range(3):
            diff = tuple(int(jj==d) for jj in range(3))
            u1 = u if d==0 else add(u,diff)
            v1 = v if d==1 else add(v,diff,1 if d==0 else -1)
            i1,j1 = add(add(u1,u1),v1),add(u1,v1,-1)
            r,s = add(i,j,-1),add(i1,j1,-1)
            assert gcd(m,*add(s,r,-1)) == 1
            q = (2,1,-2)[d]
            t = (2,-2,1)[d]
            V1 = rng.randrange(m)
            U1 = (U+pow(q,-1,m)*((1,2,2)[d]*det(project(r),project(s))+t*(V-V1)))%m
            y = x[:]
            j0 = rng.choice([l for l,z in enumerate(x) if z==(d+1)%3])
            j1x = rng.choice([l for l,z in enumerate(x) if z==(d+2)%3])
            y[j0],y[j1x] = y[j1x],y[j0]
            b = cell(i1,j1,U1,V1,y)
            e,f = d,(d+1)%3
            # Reconstruct the genuine four positions from just the two crosses.
            step = prod(inv(a[e]),b[e])
            assert prod(inv(b[f]),step) == inv(a[f])
            assert prod(a[e],b[f]) == prod(b[e],a[f])
            assert add(axes(y)[e],axes(x)[e],-1)[j0] in (-1,1)
            alt = cell(i1,j1,U1,V1,x[1:]+x[:1])
            bad += prod(a[e],alt[f]) != prod(alt[e],a[f])
            passed += 1
            vertices.append(axes(y))
            for axis,new in zip(forms,axes(y)):
                axis.append(new)
            z = neg(add(axes(x)[e],axes(y)[f]))
            forms[(d+2)%3].append(z)
        for vertex in vertices:
            for coeff,axis in zip(vertex,forms):
                assert len(set(axis)) == 5
                for other in axis:
                    if coeff == other:
                        continue
                    dz = add(other,coeff,-1)
                    assert gcd(m,*dz)==1
                    # Force arbitrary change at the vertex and kill the competing form.
                    h1,h2 = rng.randrange(m),rng.randrange(m)
                    j0 = next(i for i,z in enumerate(dz) if gcd(m,z)==1)
                    target = (h1,-h2,h2-h1)[forms.index(axis)]
                    shi = -target*pow(dz[j0],-1,m)%m
                    du = h1-shi*vertex[0][j0]
                    dv = h2+shi*vertex[1][j0]
                    assert ((du,-dv,dv-du)[forms.index(axis)]+shi*other[j0])%m == 0
                    directions += 1
    return passed,bad,directions


if __name__ == "__main__":
    rng = Random(SEED)
    print("words, oriented pairs",degree_checks())
    results = [star(m,rng) for m in (3,9,15,21,27,45,81)]
    print("true squares, invalid alternatives, directions",tuple(map(sum,zip(*results))))
