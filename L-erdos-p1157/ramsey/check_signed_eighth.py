"""Exact finite checks of signed-eighth. No nonstandard dependencies."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

from check_ambient_injective import tw

stats = Counter()


def tensor(A, sign):
    n = len(A)
    V = range(n)
    H = [[A[x].index(z) for x in V] for z in V]
    K = [[H[z].index(y) for y in V] for z in V]
    T = {}
    for x, y, z in product(V, repeat=3):
        a, b = K[z][y], H[z][x]
        T[x,y,z] = 0 if A[a][b] != A[x][y] else -(-1)**(
            sign[x][y]^sign[a][y]^sign[x][b]^sign[a][b])
    # Compute all common-input probabilities after summing out the bits.
    F = Q(0)
    for b,o,c in product(V, repeat=3):
        hits = 0
        for x in V:
            e, g = H[c][x], H[b][x]
            i, j = K[o][e], K[o][g]
            r, s = H[b][i], H[c][j]
            hits += (r == s and sign[x][e]^sign[i][e]^sign[i][r] ==
                     sign[x][g]^sign[j][g]^sign[j][s])
        F += Q(2*hits*(n-hits), n**5)
    stats["word inputs"] += n**4
    return T, F


def sl(M):
    n = len(M)
    V = range(n)
    assert all(M[i][j] == M[j][i] for i,j in product(V, repeat=2))
    t = c = 0
    S = Q(0)
    for i, j in product(V,repeat=2):
        a = sum(x*y for x,y in zip(M[i],M[j]))
        t += a*M[i][j]
        c += a*a
        S += Q((4*a+n*M[i][j]-3*n)**2, 8*n**4)
    return Q(t,n**3), Q(c,n**4), S


def axis(A, sign, T, F, n):
    V = range(n)
    tv = cv = cu = S = L = q = r = td = cd = p3 = Q(0)
    for z in V:
        h = [A[i].index(z) for i in V]
        M = [[T[i,h[j],z] for j in V] for i in V]
        U = [[abs(v) for v in row] for row in M]
        D = [[1-u for u in row] for row in U]
        tau, C, square = sl(M)
        tv += tau/n
        cv += C/n
        S += square/n
        cu += sl(U)[1]/n
        t,c,_ = sl(D)
        td += t/n
        cd += c/n
        deg = [Q(sum(row),n) for row in D]
        r += (sum(deg)/n)**2/n
        for i in V:
            d = deg[i]
            v = Q(sum(M[i]),n)
            loss = 3*(v-Q(3,4))**2-d*d+Q(9,32)*d
            assert loss >= 0
            L += loss/n**2
            q += d*d/n**2
            p3 += sum(d*D[i][j]*deg[j] for j in V)/n**3
    assert 4*p3-2*r <= 2*td
    ell = sum((n-2*sum(sign[x][A[x].index(z)] for x in V))**2 for z in V)
    return Counter(dict(F=F,tv=tv,cv=cv,cu=cu,S=S,L=L,q=q,r=r,td=td,cd=cd,
                        p3=p3,ell=Q(ell,n**3)))


def check(A, signs):
    n = len(A)
    cells = [(x,y,A[x][y]) for x,y in product(range(n),repeat=2)]
    tensors = []
    data = Counter()
    for perm in permutations(range(3)):
        B = [[None]*n for _ in range(n)]
        s = [[None]*n for _ in range(n)]
        for t in cells:
            x,y,z = [t[j] for j in perm]
            B[x][y] = z
            s[x][y] = signs[t[0]][t[1]]
        T, F = tensor(B,s)
        tensors.append({xyz:T[tuple(xyz[j] for j in perm)] for xyz in product(range(n),repeat=3)})
        data.update(axis(B,s,T,F,n))
    assert all(t == tensors[0] for t in tensors)
    T = tensors[0]
    D = Q(sum(z==0 for z in T.values()),n**3)
    eta = Q(sum(z==-1 for z in T.values()),n**3)
    a = {k:v/6 for k,v in data.items()}
    lhs = 2*a['cu']+2*a['cv']+a['tv']+3*D-9*a['q']+5*a['td']+a['F']
    assert lhs <= 3
    assert a['cu'] == 1-4*D+4*a['q']+2*a['r']-4*a['p3']+a['cd']
    excess = Q(21,2)*(D+eta-Q(1,8))
    budget = Q(3,32)*D+a['F']+a['S']+a['L']+a['td']+2*a['cd']
    assert excess-budget == 3-lhs+4*a['r']+4*a['td']-8*a['p3']
    assert excess >= budget >= 0
    if D == 0:
        mono = sum(signs[x][y]==signs[x][A[x].index(z)]==
                   signs[next(i for i in range(n) if A[i][y]==z)][y]==
                   signs[next(i for i in range(n) if A[i][y]==z)][A[x].index(z)] for x,y,z in T)
        assert Q(4*mono,n**3) == eta+3*a['ell']
    stats['boards'] += 1
    stats['slices'] += 6*n
    return D, eta


def rank(rows):
    pivots = {}
    for w in rows:
        while w:
            b = w.bit_length()
            if b not in pivots:
                pivots[b] = w
                break
            w ^= pivots[b]
    return len(pivots)


def gauge(n):
    V = range(n)
    entries = lambda x,y: 1 << (x*n+y)
    C = [entries(x,y)^entries(x^d,y)^entries(x,y^d)^entries(x^d,y^d)
         for x,y,d in product(V,repeat=3)]
    gauges = [sum(entries(x,y) for x,y in product(V,repeat=2)
                  if (x,y,x^y)[j] == z) for j in range(3) for z in V]
    assert rank(C)+rank(gauges)==n*n
    stats['gauge ranks'] += 1


def twist(n):
    V = range(n)
    s = [[tw(x % 8,y % 8)^(x>>3&1)^(y>>4&1) for y in V] for x in V]
    mono = 0
    for d in range(1,n):
        for x in V:
            if x >= x^d:
                continue
            for y in V:
                if y >= y^d:
                    continue
                mono += s[x][y]==s[x^d][y]==s[x][y^d]==s[x^d][y^d]
                stats['direct squares'] += 1
    assert mono == max(0,n*n*(n-32)//128)
    return mono


if __name__ == "__main__":
    for u,v in product(range(8),repeat=2):
        x1,x2,x3 = [v >> j & 1 for j in (2,1,0)]
        y1,y2,y3 = [u >> j & 1 for j in (2,1,0)]
        f = (x1*x2*y3+x1*y2*x3+y1*x2*x3+x1*(y1+y2+y3)+x2*(y2+y3)+x3*y3)
        assert f%2 == tw(u,v)
        stats['octonion entries'] += 1
    rng = Random(1129)
    for mask in range(64):
        e,f,a,b,c,d = [mask>>i&1 for i in range(6)]
        assert e*f*(2*(a+b+c+d)-4) <= e*(a*c+b*d)+f*(a*b+c*d)
    assert Q(39,32)**2 < 4*2*Q(3,16)
    for n in (1,2,3,4,5,6,7,8,10,12,16):
        for step in range(4):
            binary = n & (n-1) == 0 and step in (0,1)
            board = [[(i^j) if binary else (i+j)%n for j in range(n)] for i in range(n)]
            if step == 3 and n%2 == 0:
                for i,j in product((0,n//2),repeat=2):
                    board[i][j] = n//2-board[i][j]
            signs = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
            if binary and step == 0:
                a,b,c = [[rng.randrange(2) for _ in range(n)] for _ in range(3)]
                signs = [[tw(x%8,y%8)^a[x]^b[y]^c[x^y] for y in range(n)] for x in range(n)]
            out = check(board, signs)
            if binary and step==0:
                assert out == (0,Q(1,min(8,n)))
    print('finite checks', dict(stats))
    for n in (1,2,4,8,16,32):
        gauge(n)
    print('minimum examples', [(2**m,twist(2**m)) for m in range(8)])
    print(dict(stats))
