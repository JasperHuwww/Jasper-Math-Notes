"""Finite audit of the two pin experiments. Local checks, no asymptotic claims."""
from collections import Counter
from itertools import product
from math import log2, factorial
from random import Random
from check_codex_transported import tables, pages, punctures

counts = Counter()
rng = Random(2601011008)


def sign(value):
    return 2*int(value)-1


def entropy(w):
    total = sum(w)
    return sum((n/total)*log2(total/n) for n in w if n)


def information(A, size):
    rows = [sum(A[i,j] for j in range(size)) for i in range(size)]
    assert [sum(A[j,i] for j in range(size)) for i in range(size)] == rows
    return 2*entropy(rows)-entropy(A.values())


def predictor():
    # Every Boolean three-by-three matrix. Nonuniform query and input laws.
    # Enumerate unordered libraries, including all possible repetitions.
    n = 3
    for mask in range(512):
        B = [[(mask >> (i*n+j)) & 1 for j in range(n)] for i in range(n)]
        A = Counter()
        for i in range(n):
            for j in range(i,n):
                A[i,j] = A[j,i] = rng.randrange(1,11)
        p = [sum(A[i,j] for j in range(n)) for i in range(n)]
        I = information(A,n)
        Z = sum(p)
        weights = [rng.randrange(1,6) for _ in range(n)]
        m = sum(weights)
        d = sum(A[i,j]*weights[q] for i,j,q in product(range(n),repeat=3)
                if B[i][q]!=B[j][q])
        e = d/(Z*m)
        # Pin every possible disagreeing query up to both marginal budgets.
        W, L, R = Counter(), Counter(), Counter()
        for i,j in product(range(n),repeat=2):
            left = A[i,j]*n*m
            for q in range(n):
                if B[i][q] == B[j][q]:
                    continue
                t = min(left,Z*weights[q]-L[i,q],Z*weights[q]-R[j,q])
                left -= t
                L[i,q] += t
                R[j,q] += t
                W[i,j,q] += t
        tau = sum(W.values())/(n*m*Z)
        prev = 1.0
        word_h = 0.0
        for ell in range(5):
            H, err, flip, lost, bad = 0.0, 0, 0, 0, 0
            for l0 in range(ell+1):
                for l1 in range(ell-l0+1):
                    lib = [l0,l1,ell-l0-l1]
                    w = factorial(ell)
                    for j,k in enumerate(lib):
                        w = w//factorial(k)*weights[j]**k
                    words = [tuple(B[i][j] for j in range(n) if lib[j]) for i in range(n)]
                    pred = {}
                    for u in set(words):
                        for q in range(n):
                            a,b = [sum(p[i] for i in range(n) if words[i]==u and B[i][q]==bit)
                                   for bit in (0,1)]
                            H += w*(a+b)*weights[q]*entropy([a,b])
                            err += w*min(a,b)*weights[q]
                            pred[u,q] = int(b>a)
                    for (i,j,q),val in W.items():
                        if words[i]!=words[j]:
                            lost += w*val
                        else:
                            bad += w*val*((pred[words[i],q]!=B[i][q])+
                                          (pred[words[j],q]!=B[j][q]))
                        flip += w*val
                    counts["libraries"] += 1
            step = H/(m**(ell+1)*Z)
            assert 2*err <= H+1e-6 and step <= prev+1e-12
            assert flip == lost+bad and lost <= ell*d*n*m**ell
            assert bad*min(p) <= 2*Z*err
            if ell:
                assert step*ell <= word_h+1e-10
                assert word_h <= I+ell*entropy([d,Z*m-d])+1e-10
                for a in (1,0.2,0.01):
                    assert tau <= ell*e+2*a+(I/ell+entropy([d,Z*m-d]))/a+1e-10
                    counts["entropy trials"] += 1
            prev = step
            word_h += step


def signs(T,n):
    return tuple({(u,v):sign((u,v) in support) for u,v in product(range(n),repeat=2)}
                 for support in ({(x,y) for x,y,z in T},
                                 {(x,z) for x,y,z in T},
                                 {(y,z) for x,y,z in T}))


def cube_pins(n,T,J,B,G,X,Y):
    f,g,h = signs(T,n)
    V = range(n)
    owner = {(y,z):x for x,y,z in T}
    match = {(x,y):z for x,y,z in T}
    rev = {(x,z):y for x,y,z in T}
    L,R,W = Counter(), Counter(), Counter()
    neg, pos, ok, wrong, quad, others, rw = 0,0,0,0,0,0,0
    sy, yz = Counter(), Counter()
    for (s,y,z),k in G.items():
        sy[s,y] += g[s,z]*k
        yz[y,z] += g[s,z]*k
        for t in V:
            a,b,c = f[s,t],g[s,z],h[t,z]
            q = k*B[y,t]
            if not q:
                continue
            pos += q*(a*b*c==1)
            ok += q*(a==b==c==1)
            quad += q*a*c
            others += q*(a+b+c+a*b+b*c)
            rw += q*b*(a+c)
            if (y,z) not in owner:
                continue
            x = owner[y,z]
            L[x,y,t] += q
            R[s,y,t] += q
            W[x,s] += q
            diff = (f[x,y]*f[x,t]!=f[s,y]*f[s,t])
            if not diff:
                assert f[s,y]*b*h[y,z]==1 or a*b*c==1 or f[x,t]==c
                wrong += q
            else:
                neg += q
            counts["physical pins"] += 1
    assert 2*pos+quad+others == 8*ok
    assert sum(W.values()) == neg+wrong
    assert all(v<=n**3*B[y,t] for (x,y,t),v in (L|R).items())
    assert all(v<=J[x,s]*n**4 for (x,s),v in W.items())
    assert rw == sum(k*B[y,t]*f[s,t] for (s,y),k in sy.items() for t in V)+sum(
        k*B[y,t]*h[t,z] for (y,z),k in yz.items() for t in V)
    # Equation (11) and both squared factors, all before normalizing.
    expr = u2 = v2 = 0
    for (a,b,c),r in X.items():
        path = {}
        for y in V:
            try:
                path[y] = match[c,rev[b,match[a,y]]]
            except KeyError:
                continue
        for t in V:
            u = sum(k*f[s,t] for s,k in r.items())
            v = sum(B[t,y]*h[t,z] for y,z in path.items())
            expr += u*v
            u2 += u*u
            v2 += v*v
            counts["mixed factors"] += 1
    assert expr == quad and expr**2<=u2*v2
    counts["negative mixed terms"] += int(quad<0)
    # Closing on each coordinate of a rotated cube and (7).
    assert sum(k for (s,y,z),k in G.items() if g[s,z]>0)==sum(B.values())
    assert sum(v*v for v in J.values())<=n*sum(v*v for v in G.values())
    assert sum(k*k for k in yz.values())<=n**2*sum(
        sum(w*g[s,z] for s,w in r.items())**2 for r in X.values() for z in V)
    if J:
        assert information(J,n)<=log2(n*n*sum(v*v for v in J.values())/sum(J.values())**2)+1e-10
    counts['cube orientations'] += 1


def paths(n,T,B,den,partition=None):
    f,_,_ = signs(T,n)
    arms = [[(x,y) for x,y,c in T if z==c] for z in range(n)]
    A = Counter()
    W = [Counter() for _ in range(2)]
    q, hits1, hits2 = 0,0,0
    for r in arms:
        for (x,y),(s,t) in product(r,repeat=2):
            a = B[y,t]
            A[x,s] += a
            W[0][x,s,y,t] += a
            hit = (f[x,t]==f[s,y]==1)
            q += hit*(x!=s)
            hits1 += hit*a
            for u,v in r:
                w = a*B[t,v]
                if not w:
                    continue
                W[1][x,s,t,v] += w
                h = (f[x,v]==f[u,y]==1)
                hits2 += h*w
                sym = f[x,t]==f[s,y] and f[s,v]==f[u,t]
                good = f[x,v]==f[x,t]*f[s,v] and f[u,y]==f[u,t]*f[s,y]
                if sym and good:
                    assert hit or h or f[s,v]==f[u,t]==1
                counts["two-step paths"] += 1
    fails = []
    for j in (0,1):
        left,right,ends = Counter(),Counter(),Counter()
        bad = 0
        for (x,s,y,t),k in W[j].items():
            left[x,y,t] += k
            right[s,y,t] += k
            ends[x,s] += k
            bad += k*(f[x,y]*f[x,t]!=f[s,y]*f[s,t])
        assert all(v<=B[y,t]*den**j for (x,y,t),v in (left|right).items())
        assert all(v<=A[x,s]*den**j for (x,s),v in ends.items())
        fails.append(bad)
    P = sum(W[1].values())
    assert sum(A.values())**2<=n*n*P
    assert P<=2*fails[0]*den+2*fails[1]+2*hits1*den+hits2
    k = sum(B[i,i] for i in range(n))
    for j,num in enumerate([hits1,hits2]):
        assert max(0,num-n*k*den**j)**2<=n*k*q*den**(2*j+1)
    if A and sum(A.values()):
        I = information(A,n)
        assert I<=log2(n**2*sum(w*w for w in A.values())/sum(A.values())**2)+1e-10
        assert sum(w*w for w in A.values())<=n*n*k*den
    if partition:
        num = sum(v*w for (x,s),v in A.items() for (y,t),w in B.items()
                  if f[x,y]*f[x,t]!=f[s,y]*f[s,t])
        assert 2*num==sum(v*(len(r)**2-sum(f[x,y]*f[s,y] for y in r)**2)
                           *(den//len(r)) for (x,s),v in A.items() for r in partition)
    counts['transport tests'] += 1


if __name__=="__main__":
    predictor()
    for n,T in tables():
        tabs = [[e[i:]+e[:i] for e in T] for i in range(3)]
        data = [pages(n,t) for t in tabs]
        for j,t in enumerate(tabs):
            X,J,_ = data[j]
            Y,B,_ = data[(j+1)%3]
            G = punctures(n,t,X)
            cube_pins(n,t,J,B,G,X,Y)
            paths(n,t,B,n**4)
            for k in (1,2,n):
                p = [list(range(i,n,k)) for i in range(k)]
                den = factorial(n)
                C = Counter({(y,z):den//len(r) for r in p for y,z in product(r,repeat=2)})
                paths(n,t,C,den,p)
        counts["tables"] += 1
    print(sorted(counts.items()))
