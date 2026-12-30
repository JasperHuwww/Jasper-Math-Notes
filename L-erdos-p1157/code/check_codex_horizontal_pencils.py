"""Integral spectral checks on the horizontal group with m=p=3."""

from itertools import product, combinations
from random import Random
from collections import Counter

p = 3
V = list(product(range(p),repeat=3))
n = len(V)
points = list(product(V,V))
rng = Random(11570759)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) % p


def vec(a,b,k=1):
    return tuple((x+k*y)%p for x,y in zip(a,b))


def cross(a,b):
    return tuple((a[i-2]*b[i-1]-a[i-1]*b[i-2])%p for i in range(3))


def line(a):
    for x in a:
        if x:
            return tuple((x*y)%p for y in a)
    raise ValueError("zero vector")


lines = sorted(set(line(a) for a in V if any(a)))
assert len(lines)==13
# Central vectors use coordinates (23,31,12).
translations = [[idx[(s,vec(z,cross(r,s)))] for s in V]
                for idx in [{x:i for i,x in enumerate(points)}] for r,z in points]


def walk(f):
    return [sum(f[j] for j in js) for js in translations]


def hproj(f,q):
    # n times the projection onto nonzero central multiples of q.
    by = Counter()
    tot = Counter()
    for (r,z),x in zip(points,f):
        by[r,dot(q,z)] += x
        tot[r] += x
    return [p*by[r,dot(q,z)]-tot[r] for r,z in points]


def negative(f):
    # Input has no zero frequency. On each plane, nonzero eigenvalues
    # of the unnormalized walk are +/- n/p.
    a=walk(f)
    b=walk(a)
    return [y-(n//p)*x for x,y in zip(a,b)]


def pencil(f,l):
    s,t = next((s,t) for s,t in combinations(lines,2) if dot(l,cross(s,t)))
    q,r=cross(l,s),cross(l,t)
    by=Counter()
    tot=Counter()
    coords=[]
    for (x,z),val in zip(points,f):
        a=dot(l,x)
        tot[a]+=val
        ws=[((dot(q,z)-b*dot(s,x))%p,(dot(r,z)-b*dot(t,x))%p) for b in range(p)]
        coords.append((a,ws))
        for b,w in enumerate(ws):
            by[a,b,w]+=val
    def d(a,b,w):
        return p*p*by[a,b,w]-tot[a]
    return [sum(d(a,b,w)-d(b,a,w) for b,w in enumerate(ws)) for a,ws in coords]


def run(f):
    pieces = {q:negative(hproj(f,q)) for q in lines}
    full = [sum(x) for x in zip(*pieces.values())]
    assert any(full) and walk(full)==[-(n//p)*x for x in full]
    cube = lambda vals: sum(x**3 for x in vals)
    assert cube(full) == sum(map(cube,pieces.values()))
    for l in lines:
        members=[a for q,a in pieces.items() if not dot(l,q)]
        assert len(members)==4
        F=[sum(x) for x in zip(*members)]
        # Two denominators: n*2*(n/p)^2 vs 2*n^2/p.
        assert F==[(n//p)*x for x in pencil(f,l)]
        assert cube(F)==sum(map(cube,members))
    return cube(full)


if __name__=="__main__":
    values=[run([rng.randrange(7)<k for pt in points]) for k in range(1,7)]
    assert all(v==0 for v in values)
    print("full cubes",values)
    print("pointwise pencil equalities",len(values)*len(lines)*len(points))
    print("pencil + global cubic identities",len(values)*(len(lines)+1))
    for p0 in range(3,101):
        assert p0**2+p0**8+2*p0**2*(p0+1)**2+2*p0**4*(p0-1)<=2*p0**8

if __name__=="__main__":
    # Symbolic contraction on a single plane in characteristic three.
    A=list(product(range(3),repeat=2))
    def det(x,y):
        return x[0]*y[1]-x[1]*y[0]
    for i,j,k in product(A,repeat=3):
        m=[0,0,0]
        m[0]+=27*(i==j==k)-9*(not any(vec(i,vec(j,k))))
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            m[det(a,c)%3]-=9*(a==b)
            m[det(a,vec(b,c))%3]+=3
        assert m[0]==m[1]==m[2]
    print("trilinear contractions",len(A)**3)
    # Characteristic five comparison. The same cancellation need not hold.
    A=list(product(range(5),repeat=2))
    G=list(product(A,range(5)))
    f={x:rng.randrange(2) for x in G}
    h={(x,z):5*f[x,z]-sum(f[x,y] for y in range(5)) for x,z in G}
    F={(x,z):5*h[x,z]-sum(h[y,(z+det(x,y))%5] for y in A) for x,z in G}
    total=sum(v**3 for v in F.values())
    assert total!=0
    print("characteristic five unnormalized cube",total)
