"""Check the field address rule without relying on third-party finite-field code."""
from collections import Counter
from itertools import product
from random import Random

q = 8
E = range(q)
V = range(1<<q)
rng = Random(26010318)
tests = Counter()


def mul(x,y):
    z = 0
    while y:
        if y&1:
            z ^= x
        x <<= 1
        if x&q:
            x ^= 0b1011
        y >>= 1
    return z


def syn(x):
    s = 0
    for i in E:
        if x>>i&1:
            s ^= i
    return s


R = tuple(max(1,a) for a in E)
M = [[mul(i,j) for j in E] for i in E]
D = [[next(z for z in E if M[R[i]][z] == j) for j in E] for i in E]
S = [syn(i) for i in V]
C = [v for v in V if S[v]==0]
L = [bin(v).count("1")&1 for v in V]
h = q*len(V)
assert len(C)*q*q == h


def W(p,b):
    v,r = p
    c,j,t = b
    i = M[R[r]][j]
    return v^c^(1<<i), r^t


def B(p,w):
    v,r = p
    u,s = w
    i = S[u^v]
    return u^v^(1<<i), D[r][i], r^s


def P(b,w):
    c,j,t = b
    u,s = w
    r = s^t
    return u^c^(1<<M[R[r]][j]), r


def col(p,b):
    return ((p[0] >> M[R[p[1]]][b[1]]) & 1)^L[b[0]]


def full():
    board = [0]*h
    rows = [0]*h
    out = [0]*h
    for b in product(C,E,E):
        count = 0
        for p in product(V,E):
            v,r = p
            w = W(p,b)
            u,s = w
            assert B(p,w)==b and P(b,w)==p
            t = col(p,b)
            i = S[v^u]
            assert ((v>>i)&1)^L[v^u]^1 == t
            assert ((u>>i)&1)^((b[0]>>i)&1)^1^L[b[0]] == t
            board[u*q+s] |= t << (v*q+r)
            rows[v*q+r] += t
            out[u*q+s] += t
            count += t
        assert count==h//2
    assert min(rows+out)==max(rows+out)==h//2
    tests["full cells"] += h*h
    groups = [[x*q+r for x in V if S[x] == s for r in E] for s in E]
    assert all(len(group)==h//q for group in groups)
    restricted=sum(bin(board[x]&board[y]).count("1")**2 for group in groups
                   for x,y in product(group,repeat=2))
    assert 16*q*restricted>=h**4
    # The other colour has identical codegrees by the half degree check.
    tests["same-syndrome pairs"] += h*h//q


def bletter():
    return rng.choice(C),rng.choice(E),rng.choice(E)


def side():
    return rng.choice(V),rng.choice(E)


def check_pages():
    for _ in range(5000):
        a,b,c = bletter(),bletter(),bletter()
        def closeB(p):
            x = B(p,W(P(b,W(p,a)),c))
            r = p[1]
            assert x[1] == a[1]^D[r][M[R[r^a[2]^b[2]]][b[1]^c[1]]]
            if b[1]==c[1]:
                assert x==(a[0]^b[0]^c[0],a[1],a[2]^b[2]^c[2])
                tests["fixed closures"] += 1
            return x
        x,y = closeB(side()),closeB(side())
        assert x[2]==y[2] and bin(x[0]^y[0]).count("1")<=8
        p = side()
        w = W(p,x)
        i = M[R[p[1]]][y[1]]
        assert col(p,y)^col(P(y,w),y) == 1^(x[1]==y[1])^(((x[0]^y[0])>>i)&1)
        a,b,c = side(),side(),side()
        def closeP(k):
            x = P(k,W(c,B(b,W(a,k))))
            j = k[1]
            j2 = D[b[1]][S[a[0]^b[0]]^M[R[a[1]]][j]]
            assert S[x[0]] == S[c[0]]^M[R[x[1]]][j]^M[R[c[1]]][j2]
            return x
        p,p2 = closeP(bletter()),closeP(bletter())
        assert p[1]==p2[1] and bin(p[0]^p2[0]).count("1")<=8
        k = bletter()
        w = W(p,k)
        i = M[R[p[1]]][k[1]]
        f = p[0]^p2[0]
        d = S[f]
        assert col(p,k)^col(p2,k) == (f>>i)&1
        assert col(p,k)^col(p2,B(p2,w)) == ((p[0]>>i)&1)^((p2[0]>>(i^d))&1)^L[f]
        def closeW(k):
            x = W(P(B(P(k,a),b),c),k)
            r = a[1]^k[2]
            assert S[x[0]] == S[c[0]]^D[r][M[R[r^b[1]^c[1]]][S[a[0]^b[0]]]]
            return x
        w,w2 = closeW(bletter()),closeW(bletter())
        assert w[1]==w2[1] and bin(w[0]^w2[0]).count("1")<=8
        p = P(k,w)
        i = M[R[p[1]]][k[1]]
        f = w[0]^w2[0]
        d = S[f]
        assert col(p,k)^col(P(k,w2),k) == (f>>i)&1
        if d:
            y = w[0]^k[0]
            assert col(p,k)^col(p,B(p,w2)) == ((y>>i)&1)^((y>>(i^d))&1)^1^L[f]
        tests["page pairs"] += 3
        tests["signed differences"] += 4+int(d!=0)


def pairs():
    for i,j in product(E, repeat=2):
        if i==j:
            continue
        a = Counter((S[v],L[v],v>>i&1,v>>j&1) for v in V)
        b = Counter(((v>>i&1)^L[v],(v>>i&1)^(v>>j&1)) for v in C)
        assert len(a)==q*8 and len(b)==4 and len(set(a.values()))==len(set(b.values()))==1
        tests["conditional pair laws"] += 2


pairs()
check_pages()
full()
print(dict(tests))
