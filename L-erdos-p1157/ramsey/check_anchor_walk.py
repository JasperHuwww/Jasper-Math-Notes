"""Independent finite tests for anchor-walk.md. Only the standard library is needed."""
from collections import Counter
from fractions import Fraction as F
from math import atan2, cos, sin, sqrt
from random import Random


def mat(a, b):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*b)] for row in a]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def frame(cols, n):
    """Orthogonal Jacobi basis for the covariance sum, sorted in descending order."""
    a = [[sum(x[i]*x[j] for x in cols)/n for j in range(n)] for i in range(n)]
    u = [[float(i==j) for j in range(n)] for i in range(n)]
    for _ in range(60*n*n):
        i,j = max(((i,j) for i in range(n) for j in range(i)),key=lambda t:abs(a[t[0]][t[1]]))
        if abs(a[i][j]) < 1.e-11:
            break
        t = atan2(2*a[i][j],a[i][i]-a[j][j])/2
        c,s = cos(t),sin(t)
        for z in (a,u):
            u1,u2 = z[i],z[j]
            z[i] = [c*x+s*y for x,y in zip(u1,u2)]
            z[j] = [c*y-s*x for x,y in zip(u1,u2)]
        for row in a:
            x,y = row[i],row[j]
            row[i],row[j] = c*x+s*y,c*y-s*x
    else:
        raise ArithmeticError('No convergence')
    order = sorted(range(n),key=lambda i:-a[i][i])
    vals = [a[i][i] for i in order]
    assert min(vals) >= -1.e-8 and abs(sum(vals)-len(cols))<1.e-8
    return vals,[u[i] for i in order]


def projtest(g,f,rng,cnt):
    n = len(g)
    d = sum(dot(x,y)**2 for x in f for y in f)/n**4
    for _ in range(4):
        S = rng.sample(g,rng.randrange(1,n+1))
        k = rng.randint(1,n)
        vals,u = frame(S,n)
        signs = [rng.choice([0,1,-1]) for _ in range(n)]
        U = [[a*b for a,b in zip(x,signs)] for x in f]
        avg = sum(dot(x,w)**2 for x in U for w in u[:k])/n**2
        assert avg<=sqrt(k*d)+1e-8
        residuals = [[dot(x,w) for w in u[k:]] for x in S]
        gram = sum(dot(x,y)**2 for x in residuals for y in residuals)/n**2
        assert abs(gram-sum(t*t for t in vals[k:]))<1e-8
        assert gram<=len(S)**2/k+1e-8
        cnt['projection pairs']+=1


def trial(rng,n,cnt):
    V=range(n)
    g = [[rng.choice([-1,1]) for _ in V] for _ in V]
    f = [[rng.choice([-1,1]) for _ in V] for _ in V]
    projtest(g,f,rng,cnt)
    data = [[(i+r)%n for i in range(rng.randrange(1,n+1))]+
            [r]+[rng.randrange(n) for _ in range(rng.randrange(n+1))] for r in V]
    p = [[F(row.count(c),len(row)) for c in V] for row in data]
    pi = [sum(row[c] for row in p)/n for c in V]
    W = [[sum(row[c]*row[z] for row in p)/n for z in V] for c in V]
    P = [[a/pi[i] for a in row] for i,row in enumerate(W)]
    # Artificial good-pair predicate may be asymmetric and depend on the root.
    good = [[[dot(f[r], [a*b for a,b in zip(g[c],g[z])])>0 or z<r<c
              for z in V] for c in V] for r in V]
    joint = [[sum(p[r][c]*p[r][z]*good[r][c][z] for r in V)/n for z in V] for c in V]
    K = [[a/pi[i] for a in row] for i,row in enumerate(joint)]
    mu = lambda R: sum(pi[c]*R[c][z]*dot(g[c],g[z]) for c in V for z in V)/n
    loss = lambda R: 1-sum(pi[i]*sum(R[i]) for i in V)
    Q=P
    for j in range(1,6):
        assert mu(Q) >= mu(P)**j
        assert all(F(0)<=K[c][z]<=Q[c][z] for c in V for z in V)
        assert abs(mu(Q)-mu(K))<=loss(K)
        H = mat(P,K)
        a = mat(p,K)
        assert loss(H)==loss(K)
        for z in V:
            for c in V:
                assert pi[c]*H[c][z]==sum(p[r][c]*a[r][z] for r in V)/n
                for d in V:
                    prob=sum(p[r][c]*p[r][d]*a[r][z]*good[r][c][d] for r in V)/n
                    assert prob<=joint[c][d]*max(K[i][z] for i in V)
                    cnt['triple atoms']+=1
        xi=F(1,2)
        B=rng.randint(1,n)
        cap=n*max(pi)/(xi*B)
        keep=[[pi[c]>=xi/n and H[c][z]<=cap for z in V] for c in V]
        for z in V:
            assert sum(pi[c]>=xi/n and not keep[c][z] for c in V)<=B
        K=[[H[c][z]*keep[c][z] for z in V] for c in V]
        assert loss(K)==loss(H)+sum(pi[c]*H[c][z] for c in V for z in V if not keep[c][z])
        Q=mat(P,Q)
        cnt['walk steps']+=1


if __name__=="__main__":
    rng=Random(115722)
    cnt=Counter()
    for n in range(2,9):
        for _ in range(8):
            trial(rng,n,cnt)
    print(dict(cnt))
