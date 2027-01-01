"""Exact finite tests of the composition-direction and cycle identities."""
from itertools import product, combinations
from collections import Counter


def latin(n):
    """Reduced Latin tables with unit 0."""
    rows = [tuple(range(n))]

    def rec(row):
        i = len(rows)
        if i == n:
            yield tuple(rows)
        elif len(row) == n:
            rows.append(tuple(row))
            yield from rec([i+1])
            rows.pop()
        else:
            for a in set(range(n)).difference(row, (r[len(row)] for r in rows)):
                yield from rec(row+[a])
    if n == 1:
        yield tuple(rows)
    else:
        yield from rec([1])


def star(n):
    f = (0, 1, 7, 2, 5, 6, 3, 4)
    triples = {}
    for a,y in product(range(n),repeat=2):
        i,d = divmod(a,8)
        j,v = divmod(y,8)
        if not i:
            z = y ^ d
            bit = bin(f[v] & d).count("1") ^ (j if d else 0)
        else:
            z = 8*(1-j) + f.index(f[v] ^ d)
            bit = bin(v & d).count("1") ^ (j if not d else 0)
        triples[a,y,z] = (-1)**bit
    return triples


def graph(n,t,i):
    cyc = (i,(i+1)%3,(i+2)%3)
    idx = {(e[cyc[1]],e[cyc[2]]): (e[i],s) for e,s in t.items()}
    assert len(idx)==n*n
    P = [{y:z for (y,z),(a,_) in idx.items() if a==x} for x in range(n)]
    adj = [[] for _ in P]
    odd = True
    for p in P:
        assert sorted(p)==sorted(p.values())==list(range(n))
        for y,b in combinations(range(n),2):
            c,u = idx[y,p[b]]
            d,v = idx[b,p[y]]
            sign = -u*v*idx[y,p[y]][1]*idx[b,p[b]][1]
            odd &= sign==1
            adj[c].append((d,sign))
            adj[d].append((c,sign))
    parts = []
    active = []
    seen = set()
    for x in range(n):
        if x in seen:
            continue
        signs = {x:1}
        todo = [x]
        ok = True
        while todo:
            a = todo.pop()
            for b,d in adj[a]:
                if b not in signs:
                    signs[b] = d*signs[a]
                    todo.append(b)
                ok &= signs[b]==d*signs[a]
        seen.update(signs)
        parts.append(sorted(signs))
        if ok:
            active.append(signs)
    return parts,active,odd,P


def check(n,t):
    g = [graph(n,t,i) for i in range(3)]
    A = [a for p,a,o,L in g]
    if sum(map(bool,A))>=2:
        assert len(A[0])==len(A[1])==len(A[2]) in (1,2,4,8)
        for i in range(3):
            j,k = (i+1)%3,(i+2)%3
            for b,c in product(A[j],A[k]):
                x = [0]*n
                for e,s in t.items():
                    x[e[i]] += s*b.get(e[j],0)*c.get(e[k],0)
                assert sum(h*h for h in x)==len(b)*len(c)
                assert sum(len(a)*x[min(a)]**2 for a in A[i])==len(b)*len(c)
                for a in A[i]:
                    assert all(x[h]==a[h]*x[min(a)] for h in a)
    if not (g[1][2] and g[2][2]):
        return None
    H = {(x,y):s for (x,y,z),s in t.items()}
    K = {(x,z):s for (x,y,z),s in t.items()}
    r = range(n)
    k = [sum(H[x,y] for y in r) for x in r]
    assert sum(a*a for a in k)==n*n
    for (x,y,z),s in t.items():
        assert k[x]*s==2-sum(H[a,y]*K[a,z] for a in r)
    for i in (1,2):
        for p,q in combinations(g[i][3],2):
            inv = {v:u for u,v in q.items()}
            left = set(r)
            while left:
                a = next(iter(left))
                h = 0
                while a in left:
                    left.remove(a)
                    a = inv[p[a]]
                    h += 1
                assert h%4==2
    if len(A[0])==len(g[0][0]):
        alpha = {x:s for a in A[0] for x,s in a.items()}
        fixed = {e:s*alpha[e[0]] for e,s in t.items()}
        assert all(graph(n,fixed,i)[2] for i in range(3))
    else:
        assert all(len(b)%2==0 for i in (1,2) for b in A[i])
    return tuple(tuple(sorted(map(len,p))) for p,_,_,_ in g), sorted(map(len,A[0])), k


if __name__=="__main__":
    total = shared = 0
    histogram = Counter()
    for n in range(1,5):
        for sq in latin(n):
            entries = [(x,y,sq[x][y]) for x,y in product(range(n),repeat=2)]
            # Whole X switches preserve both requested tests.
            free = [e for e in entries if e[1]]
            for signs in product([-1,1],repeat=len(free)):
                t = dict.fromkeys(entries,1)
                t.update(zip(free,signs))
                result = check(n,t)
                total += 1
                if result:
                    shared += 1
                    histogram[n,len(result[1])] += 1
    print("reduced, X switched",total,"common pairs",shared,sorted(histogram.items()))
    for n in (8,16):
        ans = check(n,star(n))
        print("star",n,ans)
        if n==16:
            assert ans[0]==((1,1,7,7),(8,8),(8,8))
            assert ans[1]==[1,1] and ans[2]==[16]+[0]*15
