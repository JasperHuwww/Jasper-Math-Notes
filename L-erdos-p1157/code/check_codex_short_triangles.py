"""Exact local checks of short-triangles and short-triangle-loads."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd
from random import Random

rng = Random(797124)
stats = Counter()


def key_law(n, table, i):
    # The output axis i is first and the other two axes are cyclic.
    inv = {(e[(i+1)%3], e[(i+2)%3]): e for e in table}
    assert len(inv) == len(table)
    pages = defaultdict(list)
    h = Counter()
    for p, w, l, v in product(range(n), repeat=4):
        try:
            page = inv[p,w], inv[p,v], inv[l,v], inv[l,w]
        except KeyError:
            continue
        key = tuple(a[i] for a in page[1:])
        pages[key].append(page)
        h[page[0][i]] += 1
    j = Counter()
    load = [Counter() for _ in range(8)]
    law = Counter()
    for key, pp in pages.items():
        assert len(pp) <= n
        mass = sum(Q(1, n*h[p[0][i]]) for p in pp)
        for p, q in product(pp, repeat=2):
            s, x = p[0][i], q[0][i]
            j[s,x] += 1
            law[s,x] += 1/(mass*n*n*h[s]*h[x])
            for k, e in enumerate(p+q):
                load[k][s,x,e] += 1
            stats["ordered page pairs"] += 1
    for s in range(n):
        if not h[s]:
            law[s,s] += Q(1,n)
        assert sum(law[s,x] for x in range(n)) == Q(1,n)
    assert all(law[x,s] == law[s,x] for x,s in product(range(n), repeat=2))
    cube = sum(j[s,s] for s in range(n))
    assert sum(t*t for t in j.values()) <= n**4*cube
    for k, L in enumerate(load):
        assert sum(v*v for v in L.values()) <= cube*n**(2+int(k in (0,4)))
    return law, cube, j, load


def denominator(law):
    m = 1
    for q in law.values():
        m = m*q.denominator//gcd(m, q.denominator)
    return m


def random_law(n):
    k = rng.randrange(1, n+1)
    P = [rng.choices(range(1,6), k=k) for _ in range(n)]
    # Uniform starting distribution and random integer choice of key.
    R = [[Q(v,sum(row)) for v in row] for row in P]
    return {(x,s): sum(R[x][a]*R[s][a]/sum(v[a] for v in R) for a in range(k))/n
            for x,s in product(range(n),repeat=2)}


def test_mixture(n, T, D, B):
    zmap = {(x,y):z for x,y,z in T}
    g = {(x,z) for x,y,z in T}
    h = {(y,z) for x,y,z in T}
    d = Q(len(T), n*n)
    dx,dy = denominator(D),denominator(B)
    px,py,pxy,U,A,C,gb,hb,lx,ly = [0]*10
    other_y = {(s,z):p for s,p,z in T}
    other_x = {(t,z):u for u,t,z in T}
    M,R,Ropp,W,V,diag = [0]*6
    for (x,s), p in D.items():
        v = int(dx*p)
        if not v:
            continue
        for (y,t), q in B.items():
            w = v*int(dy*q)
            if not w or (x,y) not in zmap:
                continue
            z = zmap[x,y]
            r = (s,t) in zmap
            a,b = (s,y) in zmap,(s,z) in g
            c,k = (x,t) in zmap,(t,z) in h
            if b and k:
                p0,u = other_y[s,z], other_x[t,z]
                back = (u,p0) in zmap
                M += w
                R += w*r
                Ropp += w*back
                W += w*(r and back)
                V += w*(not r and not back)
                diag += w*(u==s)
            px += w*(a and b)
            py += w*(c and k)
            pxy += w*(r and not a and not c and b and k)
            U += w*(r and not a and not c)
            A += w*a
            C += w*c
            gb += w*b
            hb += w*k
            lx += w*(not a and not b)
            ly += w*(not c and not k)
            if r and not a and not c and b and k and (s,t,z) not in T:
                stats["missing two-shift targets with repeats"] += 1
    px,py,pxy,U,A,C,gb,hb,lx,ly = (Q(v,dx*dy) for v in
                                      (px,py,pxy,U,A,C,gb,hb,lx,ly))
    assert min(A,C,gb,hb) >= d*d
    assert U <= pxy+lx+ly
    assert U >= (d-A)**2-(C-d*d)/2
    assert U >= (d-C)**2-(A-d*d)/2
    assert px+py+pxy >= d*d*(1-d)**2-2*d*(1-2*d)
    m = d*(1-d)
    assert (px+py)/2+pxy >= m*m-d*(1-2*d)+(Q(1,2)-2*m)*((A+C)/2-d*d)+(gb+hb-2*d*d)/2
    matM,matR,matL,matW,matV,matD = [0]*6
    for z in range(n):
        arms = sorted((x,y) for x,y,z0 in T if z0==z)
        def Cij(row,col):
            return sum(int(D[row,x0]*dx)*int(B[y0,col]*dy) for x0,y0 in arms)
        for (i,p0),(j,t) in product(arms,repeat=2):
            c,back_c = Cij(i,t),Cij(j,p0)
            a1,a2 = (i,t) in zmap,(j,p0) in zmap
            matM += c
            matR += c*a1
            matL += (c-back_c)*a1
            matW += c*(a1 and a2)
            matV += c*(not a1 and not a2)
            matD += c*(i==j)
            stats["matrix positions"] += 1
    assert (M,R,R-Ropp,W,V,diag)==(matM,matR,matL,matW,matV,matD)
    assert W==2*R-M-matL+V
    stats["nonzero signed comparisons"] += int(matL!=0)
    stats["exact mixture tests"] += 1


def test_conflicts(n,T,X,Y):
    value = [{(a[(i+1)%3],a[(i+2)%3]):a[i] for a in T} for i in range(3)]
    assert X[1] == Y[1]
    cube = X[1]
    cost9, cost17 = Counter(), Counter()
    for E in T:
        sets = [set() for _ in range(3)]
        a,b,c = E
        for d,e,f in T:
            try:
                s,t,z = value[0][b,f],value[1][c,d],value[2][a,e]
            except KeyError:
                continue
            if (s,t,z) in T:
                continue
            q = s,t,z
            stats["five-slot deletions"] += 1
            for i in range(3):
                pair = q[(i+1)%3],q[(i+2)%3]
                assert pair not in sets[i]
                sets[i].add(pair)
                assert E[i] != q[i] and E[i] != value[i].get(pair)
            if (t,z) in value[0]:
                x = value[0][t,z]
                for k,L in enumerate(X[3]):
                    cost9[k] += L[s,x,E]
            for x in range(n):
                y = value[1].get((z,x))
                if y is None:
                    continue
                for k,L in enumerate(X[3]):
                    cost17[k] += L[s,x,E]*Y[2][t,y]
    assert cost9[0] == cost9[4] == 0
    assert max(cost9.values(), default=0)**2 <= n**7*cube
    assert max(cost17.values(),default=0) <= n**6*max(Y[2].values(),default=0)
    stats["one-branch incidences lost"] += sum(cost9.values())
    stats["two-branch incidences lost"] += sum(cost17.values())


def test(n,T):
    table = sorted(T)
    X,Y = (key_law(n, table, i) for i in range(2))
    test_mixture(n,T,X[0],Y[0])
    test_mixture(n,T,random_law(n),random_law(n))
    test_conflicts(n,T,X,Y)
    stats["tables"] += 1


for n in range(1,8):
    base = [(a,b,(a+b)%n) for a,b in product(range(n), repeat=2)]
    test(n,set(base))
    for j in range(12):
        T = {e for e in base if rng.random() < Q(j+1, 13)}
        if j%2 == 0:
            rest = list(product(range(n),repeat=3))
            rng.shuffle(rest)
            for e in rest:
                if all(sum(x==y for x,y in zip(e,f))<2 for f in T):
                    T.add(e)
        test(n,T)

# A genuinely noncommutative full table and its subtable.
S = list(permutations(range(3)))
mul = {(i,j,S.index(tuple(a[b[k]] for k in range(3))))
       for i,a in enumerate(S) for j,b in enumerate(S)}
test(6,mul)
test(6,{e for e in mul if rng.randrange(4)})
for a in range(41):
    for b in range(41-a):
        v,w = Q(a,40),Q(b,40)
        S = v*w-v*max(0,w-Q(1,2))-w*max(0,v-Q(1,2))
        for t in range(11):
            m = Q(t,40)
            assert S+(v-w)**2/4 >= m*(v+w)-m*m
            stats["clipped tangent comparisons"] += 1
d = Q(43016,100000)
assert d*d*(1-d)**2-d*(1-2*d)>0
print(stats)
