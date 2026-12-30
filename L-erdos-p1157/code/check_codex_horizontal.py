"""Finite tests for horizontal-squares.md and central-cap.md. Python 3.9."""

from itertools import product, combinations
from random import Random
from collections import Counter

rng = Random(11570758)


def dot(a, b, p):
    return sum(x*y for x,y in zip(a,b)) % p


def vec(p, *args):
    return tuple(sum(t) % p for t in zip(*args))


def mul(x, a, p):
    return tuple(x*t % p for t in a)


def wedge(x, y, p):
    return (x[0]*y[1]-x[1]*y[0]) % p


def negate(x, p):
    return mul(-1, x, p)


def times(x, y, p):
    a,u = x
    b,v = y
    return (vec(p,a,b), (u+v+wedge(a,b,p))%p)


def inv(x,p):
    return (negate(x[0],p), (-x[1])%p)


def lab(x,y,p):
    return times(x,inv(y,p),p)


def read(x,y,p):
    return (vec(p,x[0],negate(y[0],p)), 2*(x[1]+y[1])%p)


def adjacent(x,y,p):
    return x[0] != y[0] and (y[1]-x[1]-wedge(x[0],y[0],p))%p == 0


def check_lower():
    p = 3
    G = list(product(product(range(p),repeat=2),range(p)))
    pairs = Counter(read(x,y,p) for x,y in product(G,repeat=2))
    assert len(pairs) == len(G) and set(pairs.values()) == {len(G)}
    n = wrong = 0
    for x,y,g in product(G,repeat=3):
        if g[0] == (0,0):
            continue
        r = read(x,times(y,g,p),p)
        s = read(times(x,g,p),y,p)
        assert adjacent(r,s,p)
        wrong += not adjacent((r[0],-r[1]),(s[0],-s[1]),p)
        n += 1
    assert wrong
    return n, wrong


def template(p):
    r = [(0,0),(1,0),(0,1),(0,2),((p+1)//2,1)]
    b = [0]
    for i in range(5):
        j = (i+1)%5
        b.append((b[-1]+wedge(r[i],r[j],p))%p)
        assert wedge(vec(p,r[i-1],negate(r[i],p)),vec(p,r[j],negate(r[i],p)),p)
    assert b[-1] == b[0]
    return r,b[:-1]


def draw(p):
    return rng.randrange(p), rng.randrange(p)


def check_graph(p):
    r,b = template(p)
    n = wrong = 0
    for trial in range(500):
        A,C,a,v0 = [draw(p) for _ in range(4)]
        determinant = wedge(A,C,p)
        u,v = rng.randrange(p),rng.randrange(p)
        ts = [rng.randrange(p) for i in range(5)]
        def inputs(scale):
            X,Y = [],[]
            for i, (s,t) in enumerate(r):
                d = vec(p,mul(s,A,p),mul(t,C,p))
                X.append(times((a,u),(d,ts[i]),p))
                Y.append(times((v0,v),(negate(d,p),(scale*b[i]*determinant-ts[i])%p),p))
            return X,Y
        X,Y = inputs(2)
        U,V = inputs(1)
        for i in range(5):
            j = (i+1)%5
            assert lab(X[i],Y[j],p) == lab(X[j],Y[i],p)
            wrong += lab(U[i],V[j],p) != lab(U[j],V[i],p)
            n += 1
    assert wrong
    return n,wrong


def check_proj(p):
    # Assignment into one dimension U. The same laws tensorize.
    r,_ = template(p)
    samples = list(product(range(p),repeat=4))
    n = 0
    for i in range(5):
        j=(i+1)%5
        results = [Counter() for _ in range(4)]
        for a,b,h,k in samples:
            X=[(a+dot((h,k),x,p))%p for x in r]
            Y=[(b-dot((h,k),x,p))%p for x in r]
            results[0][X[i],Y[i],Y[i-1],Y[j]] += 1
            results[1][Y[i],X[i],X[i-1],X[j]] += 1
            results[2][(X[i]-Y[j])%p,X[i],X[j]] += 1
            results[3][X[i],Y[j],(X[j]-X[i])%p] += 1
        for index,hist in enumerate(results):
            assert len(hist)==p**(4-(index>=2)) and len(set(hist.values()))==1
            n += 1
    # Central variables with arbitrary fixed translations, here zero.
    hist = Counter(((u+s)%p,(v-t)%p,(t-s)%p)
                   for u,v,s,t in samples)
    assert len(hist) == p**3 and set(hist.values())=={p}
    return n+1


def check_cs(p,n):
    # A complete graph checks every form that can occur on n vertices.
    base = [tuple(int(i==j) for j in range(n+1)) for i in range(n+1)]
    w=base[0]
    z=base[1:]
    forms={}
    residuals=[]
    for i in range(n):
        X,Y=vec(p,w,z[i]),vec(p,w,negate(z[i],p))
        forms[X]=[w,z[i],X]
        forms[Y]=[w,z[i],Y]
        dirs=[z[i]]+[(c,)+tuple(1 if i==j else -1 for j in range(n)) for c in (1,-1)]
        forms[mul(2,z[i],p)]=dirs
        residuals.append((X,Y,[w]+dirs[1:]))
    for i,j in combinations(range(n),2):
        forms[vec(p,z[i],z[j])]=[z[i],z[j],z[i]]
    assert len(forms) == 3*n+n*(n-1)//2
    for f,ds in forms.items():
        assert all(dot(f,d,p) for d in ds)
        assert all(h==f or any(not dot(h,d,p) for d in ds) for h in forms)
    for X,Y,ds in residuals:
        assert all(any(not dot(h,d,p) for d in ds) for h in forms)
        assert [(dot(X,d,p),dot(Y,d,p)) for d in ds]==[(1,1),(2,0),(0,p-2)]
    # Single crossed residual, in the coordinates of central-cap section 2.
    ds=[(1,0,1),(0,1,-1),(1,1,0)]
    assert all(any(not dot(h,d,p) for d in ds) for h in
               [(1,0,0),(0,1,0),(1,0,-1),(0,1,1),(1,-1,0),(1,-1,-1),(1,-1,-2)])
    return len(forms)+n+1


def check_spectrum(p):
    # Integer multiplicities of roots of unity in the two-step kernel.
    T = list(product(range(p),repeat=2))
    for a,c in product(T,repeat=2):
        counts = Counter((wedge(a,b,p)+wedge(b,c,p))%p for b in T)
        assert counts == (Counter({0:p*p}) if a==c else Counter({i:p for i in range(p)}))
    return len(T)**2


if __name__ == "__main__":
    print("horizontal lower, wrong-sign misses",check_lower())
    for p in (3,5,7,11):
        print(p, "edge equalities and wrong factor failures",check_graph(p),
              "projection laws",check_proj(p),
              "CS tests",sum(check_cs(p,n) for n in (2,5,7,12)),
              "square kernel",check_spectrum(p))
