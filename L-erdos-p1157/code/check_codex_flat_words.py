"""Independent finite tests for flat words, inverse agreement and repeated patterns."""
from collections import Counter
from itertools import permutations, product, combinations
from math import gcd
from random import Random
from check_codex_odd_lists import board, paley, double, search, verify_list

counts = Counter()
rng = Random(1120)


def compose(a,b):
    # The image of row e_i under A B has signed index a then b.
    return tuple((b[k][0],s*b[k][1]) for k,s in a)


def inv(a):
    t = [None]*len(a)
    for i,(j,s) in enumerate(a):
        t[j] = (i,s)
    return tuple(t)


def one(m):
    return tuple((i,1) for i in range(m))


def lcm(a,b):
    return a*b//gcd(a,b)


def types(a):
    todo = set(range(len(a)))
    t = []
    while todo:
        i = min(todo)
        size,s = 0,1
        while i in todo:
            todo.remove(i)
            i,u = a[i]
            size += 1
            s *= u
        t.append((size,size if s==1 else 2*size))
    return t


def check_flat(a,b):
    m = len(a)
    laws = [types(a),types(b)]
    orders = []
    for law in laws:
        L = 1
        for _,k in law:
            L = lcm(L,k)
        orders.append(L)
        assert L*sum(j for j,k in law if k==L) >= m*sum(gcd(i,L)==1 for i in range(L))
        for h in range(1,2*m+1):
            assert L*sum(j for j,k in law if h%j==0)<=m*gcd(2*h,L)
    assert orders[0]==orders[1]
    counts['unequal unsigned spectra'] += sorted(laws[0])!=sorted(laws[1])
    counts['exact flat pairs'] += 1


def dot(x,y):
    return bin(x & y).count('1') % 2


def lin(basis,x):
    y = 0
    for i,b in enumerate(basis):
        if (x >> i) & 1:
            y ^= b
    return y


def check_joint(pairs):
    m = len(pairs[0][0])
    fixed = {i for i in range(m) if all(a[i]==(i,1) for a,b in pairs)}
    if not fixed:
        return
    todo = set(range(m))
    while todo:
        root = todo.pop()
        queue = [root]
        signs = {root:1}
        for v in queue:
            for a,b in pairs:
                j,s = b[v]
                if j not in signs:
                    todo.remove(j)
                    queue.append(j)
                    signs[j] = s*signs[v]
                else:
                    assert signs[j]==s*signs[v]
        assert len(signs)*len(fixed)<=m
        counts['joint orbit bounds'] += 1


def walsh(d):
    m = 1<<d
    H = [[(-1)**dot(x,y) for y in range(m)] for x in range(m)]
    pairs = []
    # Affine permutations and character switches on one side.
    for basis in permutations(range(1,m),d):
        if len(set(lin(basis,x) for x in range(m)))!=m:
            continue
        for t,u in product(range(m), repeat=2):
            a = tuple((lin(basis,x)^t,(-1)**dot(u,x)) for x in range(m))
            # W H = H V. Read off V^t from its action on the columns.
            c = tuple((u^sum(dot(q,y)<<i for i,q in enumerate(basis)),(-1)**dot(t,y)) for y in range(m))
            assert all(s*H[i][y]==v*H[x][j] for x,(i,s) in enumerate(a)
                       for y,(j,v) in enumerate(c))
            check_flat(a,inv(c))
            if any(a[i]==(i,1) for i in range(m)):
                pairs.append((a,inv(c)))
    for _ in range(1600):
        check_joint(rng.choices(pairs,k=rng.randint(2,4)))


def check_window(H,lists):
    m = len(H)
    # Complete randomly after discarding up to three letters.
    for it in range(160):
        ms = []
        for p in rng.choices(lists,k=2*rng.randint(1,4)):
            a = [(j,H[i][j]) for i,j in enumerate(p)]
            S = rng.sample(range(m),rng.randrange(4))
            J = [p[i] for i in S]
            rng.shuffle(J)
            for i,j in zip(S,J):
                a[i] = (j,rng.choice([-1,1]))
            ms.append(tuple(a))
        W,V = one(m),one(m)
        for a,b in zip(ms[::2],ms[1::2]):
            W = compose(W,compose(a,inv(b)))
            V = compose(V,compose(inv(a),b))
        err = sum((s*H[i][y]-v*H[x][j])**2 for x,(i,s) in enumerate(W)
                  for y,(j,v) in enumerate(inv(V)))
        for h in (1,2,3):
            a = sum(j for j,k in types(W) if h%j==0)
            for t in (2,3,4):
                b = sum(j for j,k in types(V) if j>2*h*(t-1))
                # (a/m-1/t)b/m <= 2 h(t-1) sqrt(err)/m
                assert max(0,(a*t-m)*b)**2 <= (2*h*(t-1)*t*m)**2*err
                counts['windows'] += 1


def check_table(H,lists):
    m = len(lists)
    assert all(len(set(p[i] for p in lists))==m for i in range(m))
    for p in lists:
        verify_list(H,p)
    check_window(H,lists)
    for o in range(m):
        p0 = lists[o]
        P = [[H[i][p0[j]]*H[j][p0[j]] for j in range(m)] for i in range(m)]
        L = [tuple(p0.index(p[i]) for i in range(m)) for p in lists]
        T = [[next(a for a in range(m) if L[a][i]==j) for j in range(m)] for i in range(m)]
        for a,b in permutations([j for j in range(m) if j!=o],2):
            pi,sig = L[a],L[b]
            A,B = [tuple((j,P[i][j]) for i,j in enumerate(p)) for p in (pi,sig)]
            V = compose(inv(A),inv(B))
            Vt = inv(V)
            Z = compose(A,inv(B))
            D = {x for x in range(m) if sig[pi[x]]==x}
            assert D.isdisjoint(pi[x] for x in D)
            assert 4*len(D)<=m+24
            counts['three-list tests'] += 1
            for x in D:
                z,sign = Z[x]
                assert z not in (x,V[x][0],V[V[x][0]][0],Vt[x][0])
                assert 6*len(D)<=m+60
                for j,(k,s) in enumerate(Vt):
                    assert P[x][j]+s*P[x][k]==2*((j==x)-sign*(j==z))
                    counts['return row entries'] += 1
            seen = Counter()
            records = []
            for x in range(m):
                r,s = pi[x],sig[x]
                u = sig[r]
                if pi[s]!=u:
                    continue
                d = T[x][u]
                assert d!=o
                c = P[x][u]*P[x][r]*P[r][u]
                assert c==-P[x][u]*P[x][s]*P[s][u]
                seen[d,c] += 1
                counts['closing paths'] += 1
                records.append((x,r,s,u,d,c))
            assert max(seen.values(), default=0)<=4
            if len(seen)==2 and len(set(k[0] for k in seen))==1 and sum(seen.values())==8:
                counts['sharp triples'] += 1
            for (x,r,s,u,d,c),(y,R,S,U,e,C) in permutations(records,2):
                if x!=S and r!=S and r!=y:
                    assert P[x][U]==-P[x][r]*P[S][U]*P[r][u]*P[y][S]*P[y][u]
                    if d==e:
                        assert c!=C
                    counts['separated comparisons'] += 1


def switch(H):
    n = len(H)
    # L is a Latin square of labels. Every connected component must have
    # a parity conflict. Test independently by a graph traversal.
    L = H
    sets = {i:[] for i in range(n)}
    for x,row in enumerate(L):
        for j,c in enumerate(row):
            sets[c].append((x,j))
    adj = {v:set() for v in product(range(n),repeat=2)}
    for group in sets.values():
        for (x,j),(y,k) in combinations(group,2):
            adj[x,k].add((y,j))
            adj[y,j].add((x,k))
    todo = set(adj)
    while todo:
        start = todo.pop()
        queue = [start]
        values = {start:1}
        clash = False
        for x in queue:
            for y in adj[x]:
                if y in values:
                    clash |= values[y]==values[x]
                else:
                    values[y] = -values[x]
                    queue.append(y)
                    todo.remove(y)
        assert clash == (n>=3)
        counts['switch components'] += 1


if __name__ == '__main__':
    for d in (1,2,3):
        walsh(d)
    for n in range(2,31):
        switch([[(i+j)%n for j in range(n)] for i in range(n)])
        if n>2:
            switch([[(i-j)%n for j in range(n)] for i in range(n)])
    for H in (paley(3),paley(7),paley(11),double(paley(7))):
        lists,_ = search(H,0)
        check_table(H,lists)
        switch([[next(a for a,p in enumerate(lists) if p[i]==j)
                 for j in range(len(H))] for i in range(len(H))])
    check_table(board([51,90,15,105,60,102,85,0]),[tuple(i^a for i in range(8)) for a in range(8)])
    assert counts['sharp triples']>=8*7*6
    print(counts)
