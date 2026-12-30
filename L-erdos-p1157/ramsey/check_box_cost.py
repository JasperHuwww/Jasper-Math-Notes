"""Independent rational checks for box-cost.md, including the two frozen coordinates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

rng = Random(1157864)
stats = Counter()


def matching(h):
    rows = list(permutations(range(h)))
    n = len(rows)**2
    triples, pairs = Counter(), Counter()
    # Fix the X order by simultaneously permuting the roles.
    for y,z in product(rows, repeat=2):
        words = list(zip(range(h),y,z))
        triples.update(words)
        for j,k in ((0,1),(0,2),(1,2)):
            for a,b in permutations(words,2):
                pairs[j,k,a[j],b[k]] += 1
    assert len(triples) == h**3 and len(pairs) == 3*h*h
    assert all(v*h*h == n for v in triples.values())
    assert all(v*h == n*(h-1) for v in pairs.values())
    stats["matching orders"] += n


def energy():
    for L0 in range(2,9):
        L = Q(L0,2)
        phi = lambda z: z*z if z <= 2*L else 4*L*(z-L)
        for i,j,k in product(range(9), range(41), range(1,9)):
            s,t,tau = L*i/8, L*j/8, L*k/16
            assert phi(t)-phi(s)-2*s*(t-s) >= 4*tau*abs(t-s)-4*tau*tau
            stats["tangent checks"] += 1


def pair(w, V):
    r = Counter()
    for e in w:
        for i,j in permutations(range(3),2):
            r[i,j,e[i],e[j]] += w[e]/len(V)
    assert max(r.values()) <= 1
    return r


def board(n):
    V = range(n)
    T = list(product(V,repeat=3))
    marks = {(i,j,(i+j)%n) for i,j in product(V,repeat=2) if rng.randrange(5)}
    a = {e:Q(n if e in marks else 0) for e in T}
    tags = [[rng.randrange(2) for x in V] for k in range(3)]
    def key(e):
        return tuple(tags[j][e[j]] for j in range(3))
    size = Counter(map(key,T))
    total = Counter(map(key,marks))
    b = {e:Q(n*total[key(e)],size[key(e)]) for e in T}
    L = max(Q(1),max(b.values()))
    q,r = pair(a,V),pair(b,V)
    m = Q(len(marks),n*n)
    links = list(permutations(range(3),2))
    rng.shuffle(links)
    def terms(e,t):
        return b[e]*b[t]*prodq(r[i,j,e[i],t[j]] for i,j in links)
    lower = sum(terms(e,t) for e,t in product(T,repeat=2))/n**6
    assert lower >= m**14 / L**6
    stats["model counts"] += 1
    for s,(i,j) in enumerate(links):
        k = 3-i-j
        current = {l:(r if v<s else q) for v,l in enumerate(links)}
        M = {(x,y):q[i,j,x,y]-r[i,j,x,y] for x,y in product(V,repeat=2)}
        cut = Q(0)
        for mask in range(1<<n):
            v = [sum(M[x,y] for x in V if (mask>>x)&1) for y in V]
            cut = max(cut,Q(max(sum(max(0,z) for z in v),sum(max(0,-z) for z in v)))/n**2)
        for z,w in product(V,repeat=2):
            def cell(x,u,t):
                return tuple({i:x,j:u,k:t}[l] for l in range(3))
            first = {(x,u):b[cell(x,u,z)]*current[i,k][i,k,x,w]*current[j,k][j,k,u,w]
                     for x,u in product(V,repeat=2)}
            second = {(y,u):sum(b[cell(v,y,w)]*current[k,i][k,i,z,v]*
                            current[k,j][k,j,z,y]*current[j,i][j,i,u,v] for v in V)/n
                      for y,u in product(V,repeat=2)}
            assert all(sum(first[x,u]**2 for u in V)<=L*n for x in V)
            assert all(0<=t<=1 for t in second.values())
            val = Q(0)
            for x,y in product(V,repeat=2):
                raw = Q(0)
                for u,v in product(V,repeat=2):
                    e,t = cell(x,u,z),cell(v,y,w)
                    raw += b[e]*b[t]*prodq(current[a1,a2][a1,a2,e[a1],t[a2]]
                                           for a1,a2 in links if (a1,a2)!=(i,j))
                K = sum(first[x,u]*second[y,u] for u in V)/n
                assert K == raw/n**2
                val += K*M[x,y]/n**2
                stats["frozen kernels"] += 1
            assert val**2 <= 64*L*cut**2
            stats["cut estimates"] += 1


def prodq(seq):
    ans = Q(1)
    for v in seq:
        ans *= v
    return ans


if __name__ == "__main__":
    for h in range(2,6):
        matching(h)
    energy()
    for n in (2,3,4):
        for _ in range(3):
            board(n)
    print(dict(stats))
