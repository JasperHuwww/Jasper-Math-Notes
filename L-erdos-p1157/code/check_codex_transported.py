"""Exact local identities for the degree, overlap and concentration estimates."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

counts = Counter()
rng = Random(260101999)


def tables():
    for mask in range(512):
        yield 3, [(i, j, (i+j) % 3) for i, j in product(range(3), repeat=2)
                  if mask & (1 << (3*i+j))]
    for n in (2, 4, 5, 6):
        group = [(x, y, (x+y) % n) for x, y in product(range(n), repeat=2)]
        if n == 6:
            a = list(permutations(range(3)))
            group = [(x, y, a.index(tuple(p[k] for k in q)))
                     for x,p in enumerate(a) for y,q in enumerate(a)]
        for t in (4, 5, 6, 8, 10):
            yield n, [e for e in group if rng.randrange(10) < t]
        for _ in range(3):
            pool = list(product(range(n), repeat=3))
            rng.shuffle(pool)
            chosen = []
            for item in pool:
                if all(sum(x==y for x,y in zip(e,item)) < 2 for e in chosen):
                    chosen.append(item)
            yield n, chosen


def pages(n, tab):
    by_input = {(y,z):x for x,y,z in tab}
    assert len(by_input) == len(tab)
    law = defaultdict(Counter)
    for (p,w),(l,v) in product(by_input, repeat=2):
        if (p,v) in by_input and (l,w) in by_input:
            D = by_input[p,v], by_input[l,v], by_input[l,w]
            law[D][by_input[p,w]] += 1
    J, a = Counter(), Counter()
    for r in law.values():
        assert sum(r.values()) <= n
        a.update(r)
        for i,j in product(r, repeat=2):
            J[i,j] += r[i]*r[j]
    return law, J, a


def punctures(n, tab, law):
    f = {(x,y):z for x,y,z in tab}
    g = {(x,z):y for x,y,z in tab}
    G = Counter()
    for (a,b,c),r in law.items():
        for y in range(n):
            try:
                z = f[c, g[b, f[a,y]]]
            except KeyError:
                continue
            for s, w in r.items():
                G[s,y,z] += w
    return G


def check_degree(n, tab, ly, ay):
    # Laws use integer entries n*lambda. All signed tests below have been
    # multiplied by 4 n^3. delta[x] is 2 n times the degree deviation.
    Fx = {(x,y) for x,y,z in tab}
    Gx = {(x,z) for x,y,z in tab}
    xy = {(y,z):x for x,y,z in tab}
    d = Counter(x for x,y,z in tab)
    delta = [2*d[x]-n for x in range(n)]
    plus = [max(0,k) for k in delta]
    w = max(sum(abs(2*t[i]-n) for i in range(n))
            for t in (Counter(e[j] for e in tab) for j in range(3)))
    signed, pos = Counter(), Counter()
    for x,y,z in tab:
        for i in range(n):
            a,b = int((i,y) in Fx),int((i,z) in Gx)
            signed[x,i] += a+b-1
            pos[x,i] += a*b
    inn = {(x,i):sum((2*int((x,j) in F)-1)*(2*int((i,j) in F)-1)
                       for F in (Fx,Gx) for j in range(n))
           for x,i in product(range(n), repeat=2)}
    for x,i in product(range(n),repeat=2):
        assert inn[x,i] + 2*delta[i] == 4*signed[x,i]
    # Choose epsilon on the mass scale and test both types of clipping.
    for eps in (Q(1,8),Q(1,2)):
        a0, a1 = 0, 0
        l0, l1 = Q(), Q()
        bad, small = 0, 0
        domain2 = 0
        s_all = 0
        for r in ly.values():
            b = sum(r.values())
            for z in range(n):
                vals = {xy[y,z]:c for y,c in r.items() if (y,z) in xy}
                p = sum(vals.values())
                domain2 += (2*p-b)**2
                t = sum(c*delta[x] for x,c in vals.items())
                tp = sum(c*plus[x] for x,c in vals.items())
                a0 += t
                a1 += tp
                scale = min(1,Q(p,n)/eps)
                l0 += t*(1-scale)
                l1 += tp*(1-scale)
                if scale < 1 and p:
                    counts['clipped nonzero laws'] += 1
                if b < 3*n*eps:
                    small += sum(c*abs(delta[x]) for x,c in vals.items())
                elif p < n*eps:
                    bad += 1
                succ = sum(c*k*pos[x,i] for x,c in vals.items() for i,k in vals.items())
                s_all += succ
                for restrict in (False,True):
                    rho = {x:c for x,c in vals.items() if not restrict or delta[x]>0}
                    mix = sum(c*k*inn[x,i] for x,c in vals.items() for i,k in rho.items())
                    rhs = 4*sum(c*k*signed[x,i] for x,c in vals.items() for i,k in rho.items())
                    assert mix+2*p*(tp if restrict else t) == rhs <= 4*succ
                    if restrict:
                        norm = sum(c*k*inn[x,i] for x,c in rho.items() for i,k in rho.items())
                        assert 0 <= norm <= 4*succ
                    counts["mixed tests"] += 1
        assert bad*(n*eps)**2 <= domain2
        assert small <= 3*n*eps*n**3*w
        assert max(abs(l0),abs(l1)) <= small+bad*eps*n*n
        assert a0 == sum(ay[y]*delta[x] for x,y,z in tab)
        assert a1 == sum(ay[y]*plus[x] for x,y,z in tab)
        assert s_all == sum(pos[x,i]*sum(r[y]*r[t] for r in ly.values())
                            for z in range(n) for (x,y,k),(i,t,l) in product(tab,repeat=2)
                            if k==l==z)
        counts["clipping budgets"] += 1


def check_rank(n, tab, px, py, G):
    X,A,_ = px
    Y,B,_ = py
    D = range(n)
    F = {(x,y) for x,y,z in tab}
    H = {(y,z) for x,y,z in tab}
    f = [[2*int((x,y) in F)-1 for y in D] for x in D]
    C = {(x,s):sum(B[y,t]*f[x][y]*f[s][y]*f[x][t]*f[s][t]
                   for y,t in B) for x,s in product(D,repeat=2)}
    success = sum(B[y,t] for x,y,z in tab for t in D if (x,t) in F and (t,z) in H)
    d = Counter(y for x,y,z in tab)
    w = sum(abs(2*d[y]-n) for y in D)
    for s in D:
        for x in D:
            assert C[x,s] == sum(sum(c*f[x][y]*f[s][y] for y,c in r.items())**2
                                  for r in Y.values())
            assert 0 <= C[x,s] <= n**5
        assert sum(C[x,s] for x in D) <= 16*success+8*w*n**4
        counts["signed row restrictions"] += 1
    raw = sum(A[k]*C[k] for k in C)
    wrong = sum(A[x,s]*B[y,t] for x,s in A for y,t in B
                if f[x][y]*f[s][y]*f[x][t]*f[s][t]<0)
    assert raw+2*wrong == sum(A.values())*sum(B.values())
    row = Counter()
    pin = Counter()
    g2 = sum(v*v for v in G.values())
    K4 = sum(A[x,x] for x in D)
    assert sum(v*v for v in A.values()) <= min(n*g2, n**4*K4)
    for y,t in B:
        row[y] += B[y,t]
    # Compare total overlap by summing t explicitly and by the row sum.
    both = 0
    pulled = 0
    for x,y,z in tab:
        for s in D:
            p, q = n*G[s,y,z], A[x,s]
            pin[x,s] += G[s,y,z]
            both += sum(min(p*B[y,t],q*B[y,t]) for t in D)
            pulled += min(p,q)*row[y]
            counts["pin positions"] += 1
    assert both == pulled
    assert all(pin[x,s] == A[x,s] for x,s in product(D,repeat=2))
    assert sum(G[s,y,z]*B[y,t] for s,t,z in tab for y in D) == sum(v*v for v in B.values())
    # Check the injection and the reversed orientation of the common record.
    if n <= 4:
        neg = 0
        for r in X.values():
            for u in Y.values():
                for x,s in product(r,repeat=2):
                    for y,t in product(u,repeat=2):
                        if f[x][y]*f[s][y]*f[x][t]*f[s][t] < 0:
                            neg += r[x]*r[s]*u[y]*u[t]
        assert neg == wrong
        counts["direct four-draw checks"] += 1


if __name__ == "__main__":
    for size, T in tables():
        tabs = [[e[k:]+e[:k] for e in T] for k in range(3)]
        data = [pages(size, tab) for tab in tabs]
        Gs = [punctures(size, t, p[0]) for t,p in zip(tabs,data)]
        for k,t in enumerate(tabs):
            j = (k+1)%3
            assert Gs[j] == Counter({(y,z,x):val for (x,y,z),val in Gs[k].items()})
            check_degree(size,t,data[j][0],data[j][2])
            check_rank(size,t,data[k],data[j],Gs[k])
        counts["tables"] += 1
    print(sorted(counts.items()))
