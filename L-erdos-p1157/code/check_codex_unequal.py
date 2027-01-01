"""Exact finite calibration for unequal-name-trace and spectral-name-cost."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(7394321)
counts = Counter()


def group(kind):
    if kind == "S3":
        names = list(permutations(range(3)))
        mult = [[names.index(tuple(x[t] for t in y)) for y in names] for x in names]
    elif kind == "D8":
        mult = [[(x % 4 + (-1)**(x//4)*(y % 4)) % 4 + 4*((x//4) ^ (y//4))
                 for y in range(8)] for x in range(8)]
    else:
        mult = [[(x+y) % kind for y in range(kind)] for x in range(kind)]
    g = range(len(mult))
    inv = [mult[x].index(0) for x in g]
    return g, lambda x, y: mult[x][y], inv


def fourth(rows):
    return sum(sum(x*y for x,y in zip(s,t))**2 for s in rows for t in rows)


def test(kind, fibres, mark, split=False):
    G, mul, inv = group(kind)
    m = len(G)
    k = sum(mul(i,j)==mul(j,i) for i in G for j in G)//m
    out = lambda i,j: inv[mul(i,j)]
    pair_hits = Counter()
    legal = set()
    for i,ip,j,jp in product(G,repeat=4):
        word = (out(i,j),out(i,jp),out(ip,j),out(ip,jp))
        legal.add(word)
        a,b,c,d = [inv[t] for t in word]
        assert d == mul(c,mul(inv[a],b))
        if d == mul(b,mul(inv[a],c)):
            for pos,pair in enumerate(((i,j),(i,jp),(ip,j),(ip,jp))):
                pair_hits[(pos,pair)]+=1
    assert len(legal) == m**3
    assert len(pair_hits)==4*m*m and set(pair_hits.values())=={k*m}
    for t in G:
        assert sum(mul(u,mul(mul(inv[s],mul(t,inv[u])),s))==t
                   for s,u in product(G,repeat=2))==k*m
    counts['group arrays'] += m**4
    if split:
        axes = [[(i,0) for i in G] for _ in range(3)]
        axes[0].append((0,1))
        T = [((out(i,j),int(i==j==0)),(i,0),(j,0)) for i,j in product(G,repeat=2)]
    else:
        axes = [[(i,t) for i in G for t in range(r)] for r in [fibres]*3]
        if mark == "unequal":
            axes = [[x for x in part if rng.randrange(5)] for part in axes]
        T = []
        for i,j in product(G,repeat=2):
            shift = rng.randrange(fibres)
            for u,v in product(range(fibres),repeat=2):
                t = ((out(i,j),(shift-u-v)%fibres),(i,u),(j,v))
                if all(t[a] in axes[a] for a in range(3)) and (
                    mark == "full" or rng.randrange(4)):
                    T.append(t)
    M = len(T)
    if not M:
        return
    Ns = set()
    ratios = []
    for axis in range(3):
        X,Y,Z = axes
        a,b,c = map(len,axes)
        assert all(mul(mul(x[0],y[0]),z[0])==0 for x,y,z in T)
        tab = {(y,z): x for x,y,z in T}
        assert len(tab)==M
        T = [(y,z,x) for x,y,z in T]
        axes = [Y,Z,X]
        cx,cy,cz = [Counter(x[0] for x in P) for P in [X,Y,Z]]
        E = Counter((y[0],z[0]) for y,z in tab)
        F = [[int((y,z) in tab) for z in Z] for y in Y]
        r = Q(fourth([[m*cx[out(i,j)]-a for j in G] for i in G]), (m*a)**4)
        R = Q(fourth(F)*(b*c)**2,M**4)-1
        assert min(r,R)>=0
        if split and axis == 0:
            assert R==0 and r>0
            counts['single axis failures'] += 1
        S = sum(cx[w]*cx[x]*cx[y]*cx[z] for w,x,y,z in legal)
        assert S*m == a**4*(1+r)
        N = Counter()
        for y,yp in product(Y,repeat=2):
            full = [z for z in Z if (y,z) in tab and (yp,z) in tab]
            for z,zp in product(full,repeat=2):
                N[tab[y,z],tab[y,zp],tab[yp,z],tab[yp,zp]] += 1
        N4 = sum(i*i for i in N.values())
        Ns.add(N4)
        assert sum(N.values()) == fourth(F)
        trans = sum(j*N[(s,u,t,v)] for (s,t,u,v),j in N.items())
        I = sum(j for (s,t,u,v),j in N.items()
                if (s[0],u[0],t[0],v[0]) in legal)
        assert I >= 1
        adj = {(y,z): [] for y,z in product(Y,Z)}
        for y,z in adj:
            for yp,zp in tab:
                if (y,zp) in tab and tab[y,zp]==tab.get((yp,z)):
                    assert mul(y[0],zp[0])==mul(yp[0],z[0])
            for zp in Z:
                if (y,zp) in tab:
                    for yp in Y:
                        if tab[y,zp]==tab.get((yp,z)):
                            adj[y,z].append((yp,zp))
        assert trans == sum(sum(i*i for i in Counter(t for w in adj[u] for t in adj[w]).values())
                            for u in adj)
        assert Q(sum(map(len,adj.values()))) >= Q(M*M,a)
        delta = Q(M,b*c)
        q = sum(t in tab for u in tab for t in adj[u])
        rmax = max(m*sum(cy[i]*cz[mul(inv[i],h)] for i in G) for h in G)
        ratios.append((R,r))
        assert rmax>=b*c
        # The compressed matrix has entries H_ij=E_ij sqrt(bc)/(M sqrt(b_i c_j)).
        # Twirling the two weighted inputs cancels the denominators.
        for i,j in product(G,repeat=2):
            assert sum(E[mul(i,g),mul(inv[g],j)] for g in G) == sum(
                x[0]==out(i,j) for x in tab.values())
        if not split and mark != "unequal":
            n = a
            assert b==c==n
            den = fibres*fibres
            cross = Q(sum(E[i,j]*E[mul(i,g),mul(g,j)]
                          for i,j,g in product(G,repeat=3)),m**3*den**2)
            v = Q(N4,n**4)
            assert v >= m*delta**8
            # Verify the fourth powers of both alternatives without extracting roots.
            e = (v-m*delta**8)/k
            err4 = (Q(q,n**3)-delta**2*cross)**4
            assert err4 <= 3*(v/k-delta**8)
            assert max(Q(0),err4/3-e)**2 <= 4*delta**8*e
            # Both nonabelian examples have no nonlinear degrees above 2.
            gap = max(Q(0),delta**2-cross)
            if kind in ("S3","D8"):
                assert gap**4 <= (Q(fourth(F),n**4)-delta**4)
                assert gap <= delta*(1-delta)/2
            else:
                assert gap == 0
            counts['balanced inequalities'] += 1
        counts['axis tests'] += 1
        counts['rectangles'] += sum(N.values())
    assert len(Ns)==1
    assert max(r for R,r in ratios)==0 or max(R for R,r in ratios)>0


for group_name in (2,3,4,"S3","D8"):
    test(group_name,1,None,True)
    for rep in range(3):
        for size in (1,2):
            for mode in ("full","partial","unequal"):
                test(group_name,size,mode)
print(dict(counts))
