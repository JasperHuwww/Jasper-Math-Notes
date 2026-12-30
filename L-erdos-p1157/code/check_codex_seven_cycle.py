"""Independent exact tests for the seven-square path and the face construction."""

from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(637)
tests = Counter()
r = [(0,0,0),(0,1,0),(1,0,0),(1,0,1),(1,1,0),(0,1,1),(1,1,1)]
faces = [(0,0)] + [(i,(i+d)%7) for i in range(7) for d in (1,-1)]


def sub(x,y):
    return [a-b for a,b in zip(x,y)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def solve(a,b,c,d):
    for i,j in combinations(range(3),2):
        det = a[i]*b[j]-a[j]*b[i]
        if abs(det)==1:
            w = [0]*3
            w[i] = det*(b[j]*c-a[j]*d)
            w[j] = det*(a[i]*d-b[i]*c)
            return w
    l,m = (a,c) if any(a) else (b,d)
    i = next(i for i,e in enumerate(l) if e)
    w = [0]*3
    w[i] = m*l[i]
    return w


def pairs():
    for (i,j),(k,l) in combinations(faces,2):
        a,b = sub(r[i],r[k]),sub(r[l],r[j])
        if i==k or j==l:
            assert max(map(abs,a+b))==1
            tests['shared'] += 1
        elif i==l and j==k:
            assert a==b and max(map(abs,a))==1
            tests['reversal'] += 1
        else:
            assert any(abs(a[p]*b[q]-a[q]*b[p])==1
                       for p,q in combinations(range(3),2))
            tests['unit minor'] += 1
    for a,b in combinations(range(3),2):
        assert not sum(x[a]*y[b]-x[b]*y[a] for x,y in zip(r,r[1:]+r[:1]))


def model(m,n):
    # A=C_n x C_m x C_m.  The centre used has order m and is generated
    # by n/m in the first factor.  The extension need not split additively.
    assert n%m==0
    M = (n,m,m)
    zero = (0,0,0)
    def add(x,y):
        return tuple((a+b)%d for a,b,d in zip(x,y,M))
    def neg(x):
        return tuple(-a%d for a,d in zip(x,M))
    def central(s):
        return ((n//m*s)%n,0,0)
    def beta(x,y):
        return (x[1]*y[2]+2*x[2]*y[2]+x[1]*y[1])%m
    def mul(x,y):
        return add(add(x,y),central(beta(x,y)))
    def inv(x):
        return add(neg(x),central(beta(x,x)))
    def draw():
        return tuple(rng.randrange(d) for d in M)
    def form(z,t):
        out = zero
        for b,v in zip(z,t):
            if b: out = add(out,v)
        return out
    def path(x,y,t):
        R = [form(h,t) for h in r]
        X,Y = [mul(x,a) for a in R],[y]
        steps = []
        for i in range(7):
            j = (i+1)%7
            g = mul(inv(R[i]),R[j])
            steps.append(g)
            Y.append(mul(Y[-1],inv(g)))
            assert mul(X[i],inv(Y[-1]))==mul(X[j],inv(Y[-2]))
        assert Y[-1]==y
        return X,Y,steps
    if n==m==2:
        pts = list(product(*map(range,M)))
        counts = [Counter() for _ in range(7)]
        for t in product(pts,repeat=3):
            X,Y,steps = path(zero,zero,t)
            for i,g in enumerate(steps): counts[i][g] += 1
        for c in counts: assert set(c.values())=={len(pts)**2} and len(c)==len(pts)
        tests['uniform step triples'] += len(pts)**3

    # For each array aggregate the mixed contributions by the explicit
    # bilinear expression in (4), then verify the omissions by multiplication.
    def compute(x0,y0,T):
        t = [zero]*3
        x,y = x0,y0
        parts = []
        for (i,j),q in zip(faces,T):
            h = [form(b,q) for b in r]
            a,b = neg(h[i]),h[j]
            x,y = add(x,a),add(y,b)
            t = [add(u,v) for u,v in zip(t,q)]
            parts.append((a,b,h))
        def terms(A,B):
            a,b,h = A
            g = B[2]
            s,z = [],[]
            acc = 0
            for i in range(7):
                s.append(beta(a,g[i]))
                z.append(acc-beta(b,g[i]))
                j = (i+1)%7
                acc += beta(add(h[i],h[j]),add(g[j],neg(g[i])))
            assert acc%m==0
            return s,z
        u,v,w = 0,0,[0]*3
        for i,((a,b),A) in enumerate(zip(faces,parts)):
            s,z = terms(A,A)
            u -= s[a]+beta(x0,A[2][a])
            v -= z[b]-beta(y0,A[2][b])
            for j in range(i):
                c,d = faces[j]
                q,h = terms(A,parts[j])
                p,l = terms(parts[j],A)
                row,col = sub(r[a],r[c]),sub(r[d],r[b])
                e,f = q[c]+p[c]-q[a]-p[a], h[d]+l[d]-h[b]-l[b]
                W = solve(row,col,e,f)
                assert (dot(row,W)-e)%m==0 and (dot(col,W)-f)%m==0
                w = [x+y for x,y in zip(w,W)]
                u -= q[a]+p[a]+dot(r[a],W)
                v -= h[b]+l[b]-dot(r[b],W)
                tests['mixed solves'] += 1
        X,Y,G = path(add(x,central(u)),add(y,central(v)),
                     [add(a,central(b)) for a,b in zip(t,w)])
        return [(X[i],Y[j]) for i,j in faces],w
    for _ in range(3):
        x,y = draw(),draw()
        T = [[draw() for _ in range(3)] for e in faces]
        original = compute(x,y,T)[0]
        for j in range(15):
            L = T[:]
            L[j] = [draw() for _ in range(3)]
            assert compute(x,y,L)[0][j]==original[j]
            tests['omissions'] += 1
            L[j] = [zero]*3
            for i,q in enumerate(L):
                if i!=j:
                    L[j] = [add(a,neg(b)) for a,b in zip(L[j],q)]
            w = compute(x,y,L)[1]
            L[j] = [add(a,central(-b)) for a,b in zip(L[j],w)]
            roots,W = compute(x,y,L)
            assert len(set(roots))==1 and roots[j]==original[j] and w==W
            tests['root completions'] += 1


if __name__=="__main__":
    pairs()
    for m,n in [(2,2),(2,4),(3,3),(4,16),(6,12),(7,49)]:
        model(m,n)
    print(dict(tests))
