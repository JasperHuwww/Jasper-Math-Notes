"""Exact per-library inequalities in pin-collisions, with real logarithm audits."""
from collections import defaultdict, Counter
from itertools import product
from math import log2, factorial
from fractions import Fraction as Q
from check_codex_transported import tables, pages, punctures
from check_codex_pins import signs

stats = Counter()


def grouped(n, colors):
    parts = defaultdict(list)
    for i,c in enumerate(colors):
        parts[c].append(i)
    return list(parts.values())


def predictor(n,matrix,split,den):
    ans = 0
    for part in split:
        if len(part)<den:
            continue
        for tests,w in matrix:
            u = sum(tests[i] for i in part)
            ans += Q(2*u*(len(part)-u)*w,len(part))
    return ans


def chains():
    # Compute expected errors at each depth by merging identical partitions.
    for mask in range(512):
        n = 3
        matrix = [([(mask >> (3*i+t))&1 for i in range(n)],t+1) for t in range(n)]
        for den in range(1,n+1):
            stack = Counter({(0,)*n:1})
            total = Q()
            for l in range(9):
                nxt = Counter()
                for colors,mass in stack.items():
                    split = grouped(n,colors)
                    total += Q(mass,n*6**(l+1))*predictor(n,matrix,split,den)
                    for tests,w in matrix:
                        code = list(zip(colors,tests))
                        sig = tuple(code.index(c) for c in code)
                        nxt[sig] += mass*w
                        for part in split:
                            if len(part)<den:
                                continue
                            p = Q(sum(tests[i] for i in part),len(part))
                            charge = sum(float(x)*min(1,-log2(x)) for x in (p,1-p) if x)
                            assert charge+1e-12>=float(2*p*(1-p))
                            stats["clipped increments"] += 1
                stack = nxt
                assert sum(stack.values()) == 6**(l+1)
                assert float(total)<=1+log2(n/den)+1e-12
                stats["library budgets"] += 1


def test(n,T,B,scale,G):
    f,_,_ = signs(T,n)
    arms = [[(x,y) for x,y,z in T if z==c] for c in range(n)]
    matrix = [([int(f[x,y]==f[x,t]) for x in range(n)],k) for (y,t),k in B.items() if k]
    # One sample per distinct partition induced by zero, one or two tests.
    keys = {(0,)*n}
    tests = {tuple(row) for row,w in matrix}
    for l in (1,2):
        for words in product(tests,repeat=l):
            code = list(zip(*words))
            keys.add(tuple(code.index(c) for c in code))
    A = Counter()
    hits = 0
    for r in arms:
        for (x,y),(s,t) in product(r,repeat=2):
            A[x,s] += B[y,t]
            if f[x,t]==f[s,y]==1:
                hits += B[y,t]
    owner = {(y,z):x for x,y,z in T}
    # Keep the actual page laws. We only need masses of differing answers.
    pins = Counter()
    for (s,y,z),k in G.items():
        if (y,z) in owner:
            x = owner[y,z]
            for t in range(n):
                if f[x,y]*f[x,t]!=f[s,y]*f[s,t]:
                    pins[x,s] += k*B[y,t]
    for code in keys:
        partitions = grouped(n,code)
        threshold = 1+sum(code)%n
        err = predictor(n,matrix,partitions,threshold)
        heavy, light = 0,0
        for group in partitions:
            v = sum(A[x,s] for x,s in product(group,repeat=2))
            if len(group)<threshold:
                light += v
                continue
            heavy += v
            for r in arms:
                r0 = [(x,y) for x,y in r if x in group]
                if not r0:
                    continue
                for rep in group:
                    val = sum(B[y,t]*f[rep,y]*f[rep,t] for (x,y),(s,t) in product(r0,repeat=2))
                    assert val>=0
                    stats["PSD blocks"] += 1
        assert heavy<=2*hits+4*err
        assert light**2<=n*threshold*sum(v*v for v in A.values())
        if G:
            # Expected error in raw normalization is err/(n^2*scale).
            flip = sum(pins[x,s] for g in partitions if len(g)>=threshold
                       for x,s in product(g,repeat=2))
            assert flip<=2*n**3*err
            stats["page flips"] += 1
        stats['common-word inequalities'] += 1
    # Lower moments and (3), independently of explicit library enumeration.
    atom = Counter()
    for row,w in matrix:
        for i,j in product(range(n),repeat=2):
            if row[i]!=row[j]:
                atom[i,j] += w
    den = scale*n
    r = sum(v*v for v in A.values())/den**2
    for l in (1,4,50,1000,100000):
        val = sum(k*(1-atom[x,s]/den)**l for (x,s),k in A.items())/(den*n)
        a = 1/((1+r)*l*l)
        assert val <= 2*hits/(den*n)+(a*r)**0.5+4*(1-log2(a))/l+1e-10
        stats["moment checks"] += 1


if __name__=="__main__":
    chains()
    for n,T in tables():
        X,_,_ = pages(n,T)
        _,B,_ = pages(n,[(y,z,x) for x,y,z in T])
        G = punctures(n,T,X)
        test(n,T,B,n**4,G)
        for k in (1,2,n):
            p = [list(range(i,n,k)) for i in range(k)]
            unit = factorial(n)
            C = Counter({(y,z):unit//len(g) for g in p for y,z in product(g,repeat=2)})
            test(n,T,C,unit,{})
        stats["tables"] += 1
    print(sorted(stats.items()))
