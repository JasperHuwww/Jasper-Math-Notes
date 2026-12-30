"""Exact finite checks for the two innovation notes. No external dependencies."""
from collections import Counter
from itertools import product
from math import gcd, lcm, prod
from random import Random

rng = Random(1157368)
stats = Counter()


def psd(A):
    """Integer Schur complements with removal of common factors."""
    while A:
        a = A[0][0]
        if a < 0:
            return False
        if a == 0:
            if any(A[0]) or any(r[0] for r in A):
                return False
            A = [r[1:] for r in A[1:]]
        else:
            B = [[a*A[i][j]-A[i][0]*A[0][j] for j in range(1,len(A))]
                 for i in range(1,len(A))]
            d = 0
            for row in B:
                for v in row:
                    d = gcd(d,v)
            A = [[v//max(1,d) for v in row] for row in B]
    return True


def innovations(strings, weight):
    strings = list(map(tuple,strings))
    n, m = len(strings), len(strings[0])
    count, sums = Counter(), Counter()
    for x,w in zip(strings,weight):
        for i,v in enumerate(x):
            count[x[:i]] += w
            sums[x[:i]] += v*w
    d = lcm(*(c for c in count.values() if c))
    b = [[d*v-sums[x[:i]]*(d//max(1,count[x[:i]])) for i,v in enumerate(x)]
         for x in strings]
    for x,row in zip(strings,b):
        for i,v in enumerate(x):
            mistake = bool(v and ((sums[x[:i]]>=0) != (v>0)))
            assert d*mistake <= row[i]*v <= 2*d
    stats["prefixes"] += len(count)
    return d,b


def subsets(m):
    return [tuple(i for i in range(m) if mask>>i & 1)
            for mask in range(1<<m)]


def board(n,repeat):
    S = range(n)
    pairs = list(product(S,repeat=2))
    symbols = rng.sample(list(S),n)
    P = {(x,j):symbols[(x+j)%n] for x,j in pairs if rng.randrange(5)}
    T = {(j,u):x for (x,j),u in P.items()}
    E = {(x,u):j for (x,j),u in P.items()}
    def g(a,z):
        return 2*((a,z) in E)-1
    J = {j for j in S if rng.randrange(4)}
    I = {e for e in S if rng.randrange(4)}
    rect = repeat%2 == 0
    D = {(j,e) for j in J for e in I if rect or rng.randrange(2)}
    m = 3+repeat%3
    Qs = subsets(m)
    es = [rng.randrange(n) for _ in range(m)]
    marks = {(x,a,j):rng.randrange(3) for x,a in pairs for j in J
             if (x,j) in P and (a,j) in P}
    b,den = {},1
    for x in S:
        strings = [[g(a,P[x,e]) if (x,e) in P else 0 for e in es] for a in S]
        d,bb = innovations(strings, [1]*n)
        den = lcm(den,d)
        for a in S:
            b[x,a] = (d,bb[a])
    b = {p:[z*(den//d) for z in row] for p,(d,row) in b.items()}
    B = {p:[prod(b[p][i] for i in q)*den**(m-len(q)) for q in Qs]
         for p in pairs}
    # BB* <= n^2 times the identity, in common integer scale den^m.
    A = [[int(p==r)*n*n*den**(2*m)-sum(u*v for u,v in zip(B[p],B[r]))
          for r in pairs] for p in pairs]
    assert psd(A)
    stats["Bessel all subsets"] += 1
    # Schur square of B*B in ordinary normalization.
    gram = [[sum(B[p][i]*B[p][j] for p in pairs) for i in range(len(Qs))]
            for j in range(len(Qs))]
    assert psd([[int(i==j)*n**4*den**(4*m)-u*u for j,u in enumerate(row)]
                for i,row in enumerate(gram)])
    stats["tensor squares"] += 1
    coeff = [0]*(m+1)
    direct = 0
    # Take t=1/5. Mark weights are in units of one half.
    for (x,a,j),mark in marks.items():
        u,w = P[x,j],P[a,j]
        ys = [-g(T[e,w],u) if (j,e) in D and (e,w) in T else 0 for e in es]
        direct += mark*prod(5*den+u*y for u,y in zip(b[x,a],ys))
        for i,q in enumerate(Qs):
            coeff[len(q)] += mark*B[x,a][i]*prod(ys[k] for k in q)
    assert direct == sum(y*5**(m-i) for i,y in enumerate(coeff))
    lifted = [0]*(m+1)
    for i,q in enumerate(Qs):
        for j in J:
            col = []
            for (x,a,jj),mark in marks.items():
                if j!=jj:
                    continue
                u,w = P[x,j],P[a,j]
                z = prod(-g(T[es[k],w],u) if (es[k],w) in T else 0 for k in q)
                col.append(B[x,a][i]*mark*z)
            lifted[len(q)] += sum(col)*all((j,es[k]) in D for k in q)
            assert sum(col)**2 == sum(u*v for u in col for v in col)
            stats["same label lifts"] += 1
    assert coeff == lifted
    stats["product expansions"] += 1

    line = []
    for j,o in product(J,repeat=2):
        for u,w in pairs:
            if all((e,z) in T for e in (j,o) for z in (u,w)) and rng.randrange(5):
                x,a,y,r = T[j,u],T[j,w],T[o,u],T[o,w]
                line.append((x,a,y,r,j,o,u,w))
    q = Counter((a,(x,y,r)) for x,a,y,r,*_ in line)
    xis = sorted({xi for _,xi in q})
    if not xis:
        return
    assert len({(x,y,a,w) for x,a,y,r,j,o,u,w in line}) == len(line)
    assert len({(x,y,r,w) for x,a,y,r,j,o,u,w in line}) == len(line)
    assert all(sum(q[a,xi] for a in S)<=n for xi in xis)
    assert all(sum(q[a,xi] for xi in xis)<=n**3 for a in S)
    assert all(sum(q[a,(x,y,r)] for r in S)<=n and
               sum(q[r,(x,y,a)] for r in S)<=n for x,y,a in product(S,repeat=3))
    stats["selected occurrences"] += len(line)
    zs = [rng.randrange(n) for _ in range(m)]
    def val(xi,z):
        x,y,r = xi
        e = E.get((x,z))
        return g(r,P[y,e]) if e in I and (y,e) in P else 0
    strings = [[g(a,z) for z in zs] for a in S]
    for i in [None]+rng.sample(xis,min(4,len(xis))):
        wt = [q[a,i] if i is not None else 1 for a in S]
        d,bb = innovations(strings,wt)
        for xi in xis:
            ys = [val(xi,z) for z in zs]
            p = [prod(5*d+u*y for u,y in zip(row,ys)) for row in bb]
            assert min(p)>0 and sum(u*v for u,v in zip(wt,p)) == sum(wt)*(5*d)**m
            stats["conditional products"] += 1
        for x,a,y,r,j,o,u,w in line:
            for k,z in enumerate(zs):
                e = E.get((x,z))
                if e not in I or (y,e) not in P:
                    continue
                X,V = g(a,z),g(r,P[y,e])
                H = (e,w) in T
                extra = not H and (e,u) in T and (a,e) in P and (r,e) in P
                mistake = bb[a][k]*X >= d
                loss = 0
                if H:
                    right = -g(T[e,w],u)
                    loss += int(X!=right)+int(V!=right)
                if extra:
                    xx,yy = g(x,P[a,e]),g(y,P[r,e])
                    right = -g(T[e,u],w)
                    loss += int(xx!=right)+int(yy!=right)+int(xx!=-X)+int(yy!=-V)
                assert bb[a][k]*V >= bb[a][k]*X*(2*H-1)+2*d*mistake*extra-4*d*loss
                stats["signed terms"] += 1
                stats["extra branches"] += int(extra)
    # Exact unnormalised matrix identities for T with denominator n^4 in TT*.
    D4 = n**4
    M = [[sum(q[a,xi]*q[r,xi] for xi in xis) for r in S] for a in S]
    assert psd([[int(a==r)*D4-M[a][r] for r in S] for a in S])
    U = [[rng.randrange(-2,3) for z in S] for a in S]
    def act(U):
        return [[sum(M[a][r]*U[r][z] for r in S) for z in S] for a in S]
    Y = U
    L = [[0]*n for _ in S]
    for h in range(1,5):
        L = [[D4*L[a][z]+Y[a][z] for z in S] for a in S]
        MY,ML = act(Y),act(L)
        Y = [[D4*Y[a][z]-MY[a][z] for z in S] for a in S]
        assert all(ML[a][z]+Y[a][z]==D4**h*U[a][z] for a,z in pairs)
        stats["endpoint filters"] += 1


for n in range(3,8):
    for rep in range(9):
        board(n,rep)
print(dict(sorted(stats.items())))
