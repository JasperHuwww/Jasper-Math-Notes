"""Independent finite tests for three-factor-traces, including diagonal terms."""
from collections import Counter
from itertools import product
from random import Random
from check_matching_traces import latin, inv


def pairing(matrix, x, y):
    return sum(y[i]*a*x[j] for i,r in enumerate(matrix) for j,a in r.items())


def trace(matrix,k):
    # Sparse Gram powering by rows, with all matrix entries integral.
    n = len(matrix)
    gram = [Counter() for _ in range(n)]
    for row in matrix:
        for i,a in row.items():
            for j,b in row.items():
                gram[i][j] += a*b
    ans = 0
    for i in range(n):
        v = {i:1}
        for _ in range(k):
            p = Counter()
            for u,a in v.items():
                for j,b in gram[u].items():
                    p[j] += a*b
            v = p
        ans += v[i]
    return ans


def main(h,n,m,k,rng):
    # n incident blocks, denominator m. X is the column, z is the row.
    I = range(n)
    H = range(h)
    F = [latin(h,rng) for i in I]
    R = [[inv(row) for row in T] for T in F]
    def signs(*axes):
        return {key:rng.choice([-1,1]) for key in product(*axes)}
    u = signs(I,H,H)
    v = signs(I,H,H)
    f = signs(I,I,H,H)
    g = signs(I,I,H,H)
    stats = Counter()
    # Enumerate signed and unsigned words independently of matrix powering.
    def ret(i,word,reverse=False,mask=False):
        ans = 0
        for start in H:
            x,b = start,1
            for t,a in enumerate(word):
                if mask and t%2==0:
                    b *= u[i,a,x]
                x = (R if (t%2)^reverse else F)[i][a][x]
                if mask and t%2==1:
                    b *= u[i,a,x]
            ans += b*(x==start)
        return ans
    words = []
    for w in product(H,repeat=2*k):
        r = [ret(i,w) for i in I]
        c = [ret(i,w,True) for i in I]
        b = [ret(i,w,mask=True) for i in I]
        assert all(abs(q)<=z for q,z in zip(b,r))
        words.append((w,r,c,b))
    assert Counter(sum(r) for _,r,c,b in words)==Counter(sum(c) for _,r,c,b in words)
    stats["words"] += len(words)
    # First square and independent common z.
    def W(j,a,y,z):
        return sum(u[i,a,x]*f[i,j,x,y]*g[i,j,F[i][a][x],z]
                   for i,x in product(I,H))
    N = sum(v[j,a,y]*W(j,a,y,R[j][a][y]) for j,a,y in product(I,H,H))
    S = sum(W(j,a,y,R[j][a][y])**2 for j,a,y in product(I,H,H))
    M = sum(W(j,a,y,z)**2 for j,a,y,z in product(I,H,H,H))
    assert N*N<=m*h*h*S
    triples = list(product(H,repeat=3))
    pos = {p:i for i,p in enumerate(triples)}
    diff,tmean = 0,0
    for i,t,j in product(I,repeat=3):
        # Entries are scaled by h^2, one h for a and one for the mean.
        A = [Counter() for _ in triples]
        for x,r,y in triples:
            idx = pos[x,r,y]
            for a,z in product(H,H):
                e = pos[F[i][a][x],F[t][a][r],z]
                A[e][idx] += u[i,a,x]*u[t,a,r]*(h*(R[j][a][y]==z)-1)
        p = [f[i,j,x,y]*f[t,j,r,y] for x,r,y in triples]
        q = [g[i,j,X,z]*g[t,j,T,z] for X,T,z in triples]
        diff += pairing(A,p,q)
        power = trace(A,k)
        exact = sum(b[i]*b[t]*(c[j]-1) for w,r,c,b in words)
        assert power==h**(2*k)*exact
        tmean += exact
        stats["signed traces"] += 1
        stats["repeated cells"] += len({i,t,j})<3
    assert diff==h*S-M
    assert tmean==sum(sum(b)**2*(sum(c)-n) for w,r,c,b in words)
    assert 0<=tmean<=sum(sum(r)**2*abs(sum(c)-n) for w,r,c,b in words)
    # Second Cauchy and independent common X.
    def D(i,a,x,X):
        return sum(W(j,a,y,z)*f[i,j,x,y]*g[i,j,X,z] for j,y,z in product(I,H,H))
    dual = sum(u[i,a,x]*D(i,a,x,F[i][a][x]) for i,a,x in product(I,H,H))
    assert dual==M
    T = sum(D(i,a,x,F[i][a][x])**2 for i,a,x in product(I,H,H))
    assert M*M<=m*h*h*T
    U = sum(D(i,a,x,X)**2 for i,a,x,X in product(I,H,H,H))
    diff = 0
    L = sum(abs(sum(r)-n) for w,r,c,b in words)
    for j,t,y,z,Y,Z in product(I,I,H,H,H,H):
        om = [W(j,a,y,z)*W(t,a,Y,Z) for a in H]
        for i in I:
            A = [Counter() for _ in H]
            for a,x,X in product(H,repeat=3):
                A[X][x] += om[a]*(h*(F[i][a][x]==X)-1)
            p = [f[i,j,x,y]*f[i,t,x,Y] for x in H]
            q = [g[i,j,X,z]*g[i,t,X,Z] for X in H]
            diff += pairing(A,p,q)
        if rng.randrange(20)==0:
            s = 0
            for w,r,c,b in words:
                v0 = sum(r)-n
                for a in w:
                    v0 *= om[a]
                s += v0
            assert 0<=s<=(m*h)**(4*k)*L
            stats["adaptive word bounds"] += 1
    assert diff==h*T-U
    # Jensen and the explicit cut witness at every frozen a,x,y.
    raw = 0
    for a,x,y in product(H,repeat=3):
        B = {(i,X):sum(W(j,a,y,z)*f[i,j,x,y]*g[i,j,X,z] for j,z in product(I,H))
             for i,X in product(I,H)}
        sq = sum(b*b for b in B.values())
        assert sq==sum(B[i,X]*W(j,a,y,z)*f[i,j,x,y]*g[i,j,X,z]
                       for i,X,j,z in product(I,H,I,H))
        assert max(abs(b) for b in B.values())<=(m*h)**2
        raw += sq
        stats["cut witnesses"] += 1
    assert U<=h*raw
    stats["tables"] += 1
    stats["nonzero first errors"] += h*S!=M
    stats["nonzero second errors"] += h*T!=U
    return stats


if __name__=="__main__":
    rng = Random(11571369)
    print(sum((main(*test,rng) for test in
               [(2,3,4,4),(2,2,2,4),(3,3,4,2),(3,2,2,3)]*3), Counter()))
