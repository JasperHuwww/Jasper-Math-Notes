"""Finite checks for marked-mantel, four-charts, and the one-projection reduction."""
from collections import Counter
from itertools import combinations, product, permutations

stats = Counter()

def graph_check(n):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        graph = [set() for _ in range(n)]
        for i, (x,y) in enumerate(edges):
            if mask >> i & 1:
                graph[x].add(y)
                graph[y].add(x)
        if any(graph[x] & graph[y] for x in range(n//2) for y in graph[x]):
            continue
        d = sum(map(len, graph))
        t = sum(len(graph[x] & graph[y]) for x in range(n) for y in graph[x])
        assert 18*d*n**4 + 4*t*t <= 9*n**6
        if d*2 == n*n:
            assert len(graph[0]) == n//2
            assert all(graph[x] == (set(range(n))-graph[0] if x in graph[0] else graph[0])
                       for x in range(n))
            stats['tight graphs'] += 1
        stats['admissible marked graphs'] += 1

def double(elements, mul):
    n = len(elements)
    e = elements[0]
    inv = {x:next(y for y in elements if mul(x,y)==e) for x in elements}
    assert all(mul(inv[x],x)==e for x in elements)
    X = list(product(range(2),elements))
    paths = {}
    tab = {}
    for i,x in X:
        for j,s in X:
            a = inv[s] if i else s
            y = (j^i, mul(a,x) if j else mul(x,a))
            paths[(j,s),(i,x),0] = y
            paths[(j,s),y,1] = (i,x)
            tab[(i,x),y] = (j,s)
    assert len(tab)==len(X)**2 and len(paths)==2*len(tab)
    w = 0
    for a,b in permutations(X,2):
        for x in X:
            r,s = paths[a,x,0], paths[b,x,0]
            z = paths[b,r,1]
            returns = z == paths[a,s,1]
            assert returns == (tab[z,s] == a)
            w += returns
            if a[0]!=b[0]:
                assert returns
            stats['pair starts'] += 1
    t = sum(x!=e and mul(x,x)==e for x in elements)
    assert 2*n*w == len(X)**3*(n+t)
    projected = [(x,y,z) for (x,y),z in tab.items()]
    for p,q,r in permutations(range(3)):
        T = {(u[p],u[q]):u[r] for u in projected}
        R = {(x,T[x,y]):y for x,y in T}
        if not t:
            for x,y in T:
                a = T[x,y]
                for b in X:
                    assert (T[next(z for z in X if T[z,y]==b),R[x,b]]==a and a!=b) == (a[0]!=b[0])
        for i,j in product(range(2),repeat=2):
            D = [x for x in X if x[0]==i]
            A = [x for x in X if x[0]==j]
            B = [x for x in X if x[0]!=j]
            for a0,b0 in (product(A,B) if n<=8 else zip(A,B)):
                inv0 = {R[x,a0]:x for x in D}
                inv1 = {R[x,b0]:x for x in D}
                U = {(a,x):inv0[R[x,a]] for a in A for x in D}
                V = {(b,x):inv1[R[x,b]] for b in B for x in D}
                assert all(U[a,V[b,x]]==V[b,U[a,x]] for a,b,x in product(A,B,D))
                o = D[(A.index(a0)+B.index(b0))%n]
                name = {U[c,o]:c for c in A}
                table = {(a,c):name[U[a,U[c,o]]] for a,c in product(A,repeat=2)}
                assert all(U[a,U[c,x]]==U[table[a,c],x] for a,c,x in product(A,A,D))
                assert all(name[inv0[R[x,a]]] == table[a,name[x]] for a,x in product(A,D))
                stats['anchor charts'] += 1
    stats['doubles'] += 1

def odd_paths(n):
    # All balanced bipartite regular supports at n=4, and translation supports at n=6.
    h = n//2
    for pat in (product(list(combinations(range(n),h)),repeat=n) if n==4 else
                (tuple(tuple((i+j)%n for j in c) for i in range(n))
                 for c in combinations(range(n),h))):
        if any(sum(j in a for a in pat)!=h for j in range(n)):
            continue
        def cube(x,y,bit):
            return sum(((z in pat[x])==bit) and ((z in pat[u])==bit) and ((y in pat[u])==bit)
                       for z,u in product(range(n),repeat=2))
        losses = 0
        for x,y in product(range(n),repeat=2):
            assert cube(x,y,True)+cube(x,y,False)==h*h
            losses += cube(x,y,y not in pat[x])
        assert (losses==0) == all(len(set(pat[i]) & set(pat[j])) in (0,h)
                                  for i,j in product(range(n),repeat=2))
        stats['balanced masks']+=1

def reversal(n):
    # Every bipartition in a cyclic table. Test all three local swaps, including
    # when the two classes do not commute in general.
    for A in combinations(range(n),n//2):
        B = set(range(n))-set(A)
        for z,a,h,c in product(range(n), A,A,A):
            s = (a-h+c)%n
            if s not in A:
                continue
            W = lambda x:(c-(h-(a-x)))%n
            assert W(z)==(s-z)%n
            for b0,b1 in product(B,repeat=2):
                v0,v1 = (b0-z)%n, (b1-b0+z)%n
                b2=(W(z)+v1)%n
                if b2 not in B:
                    continue
                assert (a-h+c-(b2-v1))%n==z
                stats['recovered closing steps']+=1
                for b,v in zip((b0,b1,b2),(z,v0,v1)):
                    assert (W((b-v)%n)==(b-W(v))%n) == ((s-(b-v))%n==(b-(s-v))%n)

for n in [2,4,6]:
    graph_check(n)
for n in [4,6]:
    odd_paths(n)
for n in [4,6,8]:
    reversal(n)
for n in [3,4,5,7]:
    double(list(range(n)),lambda x,y:(x+y)%n)
for n in [3,4]:
    double(list(product(range(2),range(n))),lambda x,y:(x[0]^y[0],(x[1]+(-1)**x[0]*y[1])%n))
double(list(product(range(3),range(7))), lambda x,y:((x[0]+y[0])%3,(x[1]+2**x[0]*y[1])%7))
print(dict(stats))
