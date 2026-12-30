"""Independent finite tests for signed-stability.md and balanced-twists.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_ambient_injective import tw

rng = Random(1132)
stats = Counter()


def parity(x):
    return bin(x).count("1") & 1


def cocycles(n, nonabelian):
    V = range(n)
    def mul(x,y):
        if not nonabelian:
            return x ^ y
        return (((x + (-y if x >= n//2 else y)) % (n//2))
                + ((x ^ y) & (n//2)))
    table = [[mul(x,y) for y in V] for x in V]
    g = [0] + [rng.randrange(2) for _ in range(n-1)]
    # Include a nonsplit cocycle on the binary example.
    C = [[g[x]^g[y]^g[table[x][y]]^((x&y)&1 if not nonabelian else 0)
          for y in V] for x in V]
    F = [row[:] for row in C]
    for _ in range(2):
        x,y = rng.randrange(1,n),rng.randrange(1,n)
        F[x][y] ^= 1
    def defects(F):
        return [[sum(F[x][y]^F[table[x][y]][t]^F[y][t]^F[x][table[y][t]]
                     for t in V) for y in V] for x in V]
    D = defects(F)
    U = list(map(sum,D))
    e = Q(sum(U), n**3)
    assert e < Q(1,72)
    S = []
    for x in V:
        opts = [(a,b) for a,b in product(V,repeat=2) if table[a][b] == x
                and (U[a]+U[b])*n <= 6*sum(U)]
        assert len(opts)*3 >= 2*n
        a,b = min(opts, key=lambda ab:D[ab[0]][ab[1]]) if x else (0,0)
        S.append([F[a][b]^F[b][t]^F[a][table[b][t]] for t in V])
    assert 2*sum(S[x][y]^F[x][y] for x,y in product(V,repeat=2)) <= 3*n*n*e
    rec = [[None]*n for _ in V]
    for x,y in product(V,repeat=2):
        r = sum(S[y][t]^S[x][table[y][t]]^S[table[x][y]][t] for t in V)
        rec[x][y] = int(2*r>n)
        assert min(r,n-r) <= 18*e*n
    assert sum(map(sum,defects(rec))) == 0
    assert 3*sum(rec[x][y]^F[x][y] for x,y in product(V,repeat=2)) <= 22*e*n*n
    stats["cocycle triples"] += n**3


def seven():
    # Test the seven-square filling as an identity on all formal entries.
    def f(x,y):
        return ((1<<(8*x+y))^(1<<(8*x))^(1<<y)^1)
    def square(x,y,d):
        return f(x,y)^f(x^d,y)^f(x,y^d)^f(x^d,y^d)
    for x,y,z in product(range(8),repeat=3):
        v=x^y
        s = square(x,y,x^z)^square(x,y^z,x)
        s ^= square(z,y,z)^square(z,z^y,z^y)^square(y,z^y,y)
        s ^= square(z,v^z,v^z)^square(v,v^z,v)
        assert s == f(x,y)^f(v,z)^f(y,z)^f(x,y^z)
        stats["formal fillings"] += 1


def counts(n, marks, sharp=False):
    # Marked residual relative to the fixed twist on the low three bits.
    V = range(n)
    A = [[int((x,y) in marks) for y in V] for x in V]
    pos = []
    slices = [[[0]*n for _ in V] for _ in range(3)]
    for d in V:
        this = 0
        for x,y in product(V,repeat=2):
            odd = A[x][y]^A[x^d][y]^A[x][y^d]^A[x^d][y^d]
            this += odd ^ int((d&7)==0)
            if odd ^ int((d&7)==0):
                for i,u in enumerate((x,y,x^y)):
                    slices[i][u][d] += 1
        pos.append(this)
    stats["direct parity samples"] += n**3
    mu = Q(sum(pos),n**3)
    eps = mu-Q(1,8)
    r = Q(len(marks),n*n)
    assert eps >= 0
    var = Q(sum(p*(n*n-p) for p in pos),n**5)
    R = Q(2*sum(t*(n-t) for tab in slices for line in tab for t in line),3*n**4)
    assert var <= 3*R/4 <= 21*eps
    vals = [Q(sum((-1)**parity(ch&d)*pos[d] for d in V),n**3) for ch in V]
    assert sum(a*a for a in vals)==mu-var
    if eps<=Q(1,10**5):
        assert sum((a*a-a/8)**2 for a in vals)<=eps/2
        high = [c for c,a in enumerate(vals) if a>Q(1,10)]
        assert len(high)==8 and all(x^y in high for x,y in product(high,repeat=2))
    if sharp:
        assert eps==Q(3,4*n) and r==2*eps/3
    def indices(x,y):
        return (x,y,x^y)
    deg = [[0]*n for _ in range(3)]
    selected = [[0]*n for _ in range(3)]
    cosets = [[0]*(8*n) for _ in range(3)]
    selected_cosets = [[0]*(8*n) for _ in range(3)]
    for x,y in marks:
        for i,k in enumerate(indices(x,y)):
            deg[i][k] += 1
            cosets[i][8*k+((y if i==0 else x)&7)] += 1
    for x,y in marks:
        w = indices(x,y)
        i = max(range(3),key=lambda j:deg[j][w[j]])
        selected[i][w[i]] += 1
        selected_cosets[i][8*w[i]+((y if i==0 else x)&7)] += 1
    def moment(tbl):
        return Q(sum(t*t for row in tbl for t in row),n**3)
    s,b = moment(deg), moment(selected)
    assert eps>=3*r-4*s+4*(moment(cosets)+moment(selected_cosets))>=3*r-7*s/2+b/2
    if max(map(max,deg))<=n//2:
        assert 3*r-7*s/2+b/2>=3*r/2-36*r*r
        stats["local sharp bounds"] += 1


def balanced(h, kind):
    n = 8*h
    V = range(n)
    if kind == "bent":
        t = int(h**0.5)
        assert t*t==h
        axes = [[(-1)**parity((x//8%t)&(x//(8*t))) for x in V] for _ in range(3)]
    elif kind == "exact":
        axes = [[(-1)**parity((x>>3)&i) for x in V] for i in range(3)]
    else:
        axes = [[rng.choice([-1,1]) for x in V] for _ in range(3)]
    P = [[Q(sum(sum(D[u+8*s]*(-1)**parity(s&c) for s in range(h))**2
                for u in range(8)),8*h*h) for c in range(h)] for D in axes]
    assert all(sum(p)==1 for p in P)
    F = [[(-1)**tw(x&7,y&7)*axes[0][x]*axes[1][y]*axes[2][x^y]
          for y in V] for x in V]
    bias = [[0]*n for _ in range(3)]
    for x,y in product(V,repeat=2):
        for i,t in enumerate((x,y,x^y)):
            bias[i][t] += F[x][y]
    for i in range(3):
        ell = Q(sum(t*t for t in bias[i]),n**3)
        assert 8*ell==sum(v*w for v,w in zip(P[i-1],P[i-2]))
        if kind=="bent":
            assert ell==Q(1,n)
        if kind=="exact":
            assert ell==0
        stats["Fourier line identities"] += 1
    mono = 0
    for d in range(1,n):
        for x in V:
            if x>x^d:
                continue
            for y in V:
                if y<y^d and F[x][y]==F[x^d][y]==F[x][y^d]==F[x^d][y^d]:
                    mono += 1
    excess = mono-n*n*(n-32)//128
    overlap = sum(v*w for i in range(3) for v,w in zip(P[i-1],P[i-2]))
    lost = 3-sum(max(p) for p in zip(*P))
    assert 128*excess==n**3*overlap and n*n*lost*lost <= 32*excess
    stats["direct unordered squares"] += n*n*(n-1)//4
    if kind=="bent":
        assert 16*excess==3*n*n
        print("bent example",n,mono,excess)


def fitted(n, binary):
    V = range(n)
    A = [[x^y if binary else (x+y)%n for y in V] for x in V]
    for i,j in product((0,n//2),repeat=2):
        A[i][j] = n//2-A[i][j]
    H = [[A[x].index(z) for x in V] for z in V]
    inv = [[H[z].index(y) for y in V] for z in V]
    I = 0
    E = 0
    for o in V:
        P = [[inv[o][H[s][x]] for x in V] for s in V]
        I += sum(P[s][P[s][x]]!=x for s,x in product(V,repeat=2))
        for a in V:
            name = {P[s][a]:s for s in V}
            assert len(name)==n
            for s,t in product(V,repeat=2):
                k = name[P[s][P[t][a]]]
                assert A[P[t][a]][H[o][P[k][a]]]==s
                E += sum(P[k][x]!=P[s][P[t][x]] for x in V)
    assert E <= 9*I*n*n
    stats["fitted inputs"] += n**5


def constants():
    e = Q(1,10**5)
    assert Q(99,14*512)<Q(1,72) and Q(22,3)*Q(99,14)<52
    assert Q(22,21)*Q(99,512)<Q(1,4)
    assert Q(21,64)<Q(58,100)**2 and 22**2*e<Q(7,100)**2
    assert Q(65,100)**2<Q(1,2) and e/2<Q(1,400)**2
    assert Q(110,32)*Q(21,2)+1100*22**2*e < 42
    assert 42*e<Q(1,512) and Q(3,2)-36*52*42*e>Q(1,2)
    assert 4*(Q(1,8)+e)**2+50*e<Q(1,8)-21*e
    d = Q(1,10**6)
    assert (1-1000*d)**(-3) < 1+4000*d
    assert ((1+1200*d)**2-1+3040*d) < 5500*d*(1-1000*d)**2
    assert (1+26000*112)*Q(3,10**12)<=e
    assert Q(1000,918)<Q(109,100) and Q(1040,1)/Q(9,10)<1200


if __name__=="__main__":
    constants()
    seven()
    for flag in (True,False):
        cocycles(32,flag)
        for n in (4,8,12) if not flag else (4,8,16):
            fitted(n,flag)
    for n in (8,16,32,64):
        counts(n,{(0,y) for y in range(n) if y&8},sharp=n>=16)
        for t in (0,1,2,4,8,12,16,20,24,28,32):
            counts(n,{(x,y) for x,y in product(range(n),repeat=2) if rng.randrange(64)<t})
    for h in (4,8,16):
        for kind in ("exact","random","random","bent"):
            if h!=8 or kind!="bent":
                balanced(h,kind)
    print(dict(stats))
