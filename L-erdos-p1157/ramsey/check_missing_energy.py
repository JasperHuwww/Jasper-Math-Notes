"""Small numerical and sign audits for missing-energy.md, with no external packages."""
from collections import Counter
from itertools import product
from math import sqrt
from check_isolated_arcs import systems, dot

tol = 1.e-6


def transpose(A):
    return [list(z) for z in zip(*A)]


def combine(A, B, sign=1):
    return [[x+sign*y for x,y in zip(a,b)] for a,b in zip(A,B)]


def norm2(A):
    return sum(dot(r,r) for r in A)


def decompose(A):
    # Jacobi rotations diagonalize the left Gram matrix.
    n = len(A)
    K = [[dot(a,b) for b in A] for a in A]
    rows = [[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(100*n*n):
        p,q = max(((i,j) for i in range(n) for j in range(i)),key=lambda ij:abs(K[ij[0]][ij[1]]))
        if abs(K[p][q]) < 1.e-11:
            break
        t = (K[q][q]-K[p][p])/(2*K[p][q])
        v = (1 if t>=0 else -1)/(abs(t)+sqrt(1+t*t))
        c = 1/sqrt(1+v*v)
        s = c*v
        for B in (K,rows):
            a,b = B[p],B[q]
            B[p] = [c*x-s*y for x,y in zip(a,b)]
            B[q] = [s*x+c*y for x,y in zip(a,b)]
        for row in K:
            a,b = row[p],row[q]
            row[p],row[q] = c*a-s*b,s*a+c*b
    else:
        raise AssertionError('no convergence')
    coeff = [[dot(r,col) for col in transpose(A)] for r in rows]
    for i,j in product(range(n),repeat=2):
        assert abs(dot(rows[i],rows[j])-(i==j)) < tol
        assert abs(dot(coeff[i],coeff[j])-(K[i][i] if i==j else 0)) < tol
    return K,rows,coeff


def low(dec, cutoff):
    K,rows,coeff = dec
    n = len(K)
    idx = [j for j in range(n) if K[j][j] <= cutoff*cutoff+1.e-9]
    W = [[sum(rows[r][i]*coeff[r][j] for r in idx) for j in range(n)] for i in range(n)]
    assert abs(norm2(W)-sum(K[j][j] for j in idx)) < tol
    return W,n-len(idx)


def audit(n,E,stats):
    X = range(n)
    P = [dict() for _ in X]
    Q = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in E:
        P[b][i]=t
        Q[b][t]=i
        g[i][t]=1
    f = [[2*(i in P[s])-1 for s in X] for i in X]
    H = [[2*(i in Q[s])-1 for s in X] for i in X]
    sigma = [[1 if sum(f[i][s]*H[t][s] for i,t in P[b].items()) >= 0 else -1
              for s in X] for b in X]
    cutoff = .82*sqrt(n)
    cutoff2 = 1.24*sqrt(n)
    (R,_),(S,_) = [low(decompose(A),cutoff) for A in (f,H)]
    (R2,r1),(S2,r2) = [low(decompose(A),cutoff2) for A in (f,H)]
    for A,B in ((R,f),(S,H)):
        assert abs(sum(dot(r,row) for r,row in zip(A,B))-norm2(A))<tol
    def clip(x):
        return min(.7,max(-.7,x))
    r,z = [[[clip(v) for v in row] for row in A] for A in (R,S)]
    w = [(dot(a,a)+dot(b,b))/n for a,b in zip(transpose(r),transpose(z))]
    J = [[w[b] if (i,b,t) in E else 0 for t in X for b in
           [next((v for v in X if P[v].get(i)==t),-1)]] for i in X]
    xterm = baseline = actual = upper = loss = 0.
    clipped_cross = 0.
    for b in X:
        def transform(A,B):
            return [[A[i][s]+B[P[b][i]][s] if i in P[b] and sigma[b][s]>0 else 0
                     for s in X] for i in X]
        V = [[v/2 for v in row] for row in transform(f,H)]
        dV = decompose(V)
        W,_ = low(dV,cutoff)
        V2,r3 = low(dV,cutoff2)
        for a,v in zip(transpose(W),transpose(V)):
            assert abs(dot(a,v)-dot(a,a)) < tol
        mid = transform(combine(R2,R,-1),combine(S2,S,-1))
        err = combine(combine(V2,V2),mid,-1)
        assert norm2(transform(R,S)) <= (r1+r2+r3)*4*cutoff**2+norm2(err)+tol
        assert norm2(transform(r,z)) <= norm2(transform(R,S))+tol
        stats['rank_bounds'] += 1
        for s in X:
            irow = list(P[b])
            a = [r[i][s] for i in irow]
            v = [z[P[b][i]][s] for i in irow]
            L = (dot(a,a)+dot(v,v))/n
            I = dot(a,v)/n
            direct = sum((x+sigma[b][s]*y)**2 for x,y in zip(a,v))/n
            assert abs(direct-L-2*sigma[b][s]*I)<tol
            assert L+tol >= 2*abs(I)
            xterm += w[b]*sum(R[i][s]*S[P[b][i]][s] for i in irow)/n
            clipped_cross += w[b]*I
            baseline += w[b]*(L+2*I)
            actual += w[b]*direct
            if sigma[b][s]<0:
                upper += w[b]*2*L
                loss += w[b]*(L+2*I)
            stats['weighted'] += 1
            if sigma[b][s]<0 or b==s:
                continue
            for k,t in P[b].items():
                if k not in P[s] or t not in Q[s]:
                    continue
                a0,c0 = Q[s][t],P[s][k]
                if a0 in P[b] or c0 in Q[b] or g[a0][c0]==1:
                    continue
                v0 = [g[p][c0]*g[a0][P[b][p]] if p in P[b] else 0 for p in X]
                cols = transpose(W)
                assert sum(dot(v0,col)**2 for col in cols) <= cutoff**2*dot(v0,v0)+tol
                rem = pred = 0.
                for p,u in P[b].items():
                    same = f[p][s]==H[u][s]
                    val = f[p][s] if same else -g[p][t]*f[p][s]
                    assert val == (f[p][s] if g[p][t]<0 else H[u][s])
                    rem += W[p][s]*(v0[p]-val)
                    pred += 0 if same else W[p][s]*val
                    stats['branches'] += 1
                assert abs(dot(v0,cols[s])-dot(cols[s],cols[s])-pred-rem)<tol
                stats['bessel'] += 1
    assert abs(actual-(baseline+upper-2*loss)) < tol
    for A,B,term in ((R,S,xterm),(r,z,clipped_cross)):
        separated = sum(J[p][t]*dot(A[p],B[t]) for p,t in product(X,repeat=2))
        assert abs(separated/n-term)<tol
    assert abs(xterm) <= sqrt(norm2(J)*norm2(S))*cutoff/n+tol
    stats['systems'] += 1


if __name__ == '__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    print(dict(stats))
