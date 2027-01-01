"""Exact path and second moment tests on actual finite partial Latin tables."""
from collections import Counter
from itertools import product
from check_codex_transported import tables, pages, punctures

count = Counter()


def multiply(P,Q):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*Q)] for row in P]


def trace(A):
    return sum(row[i] for i,row in enumerate(A))


def mass(A):
    return sum(map(sum,A))


def dense(A,n):
    return [[A[i,j] for j in range(n)] for i in range(n)]


def eta(P,Q,f):
    return sum(a*b for x,row in enumerate(P) for s,a in enumerate(row) if a
               for y,col in enumerate(Q) for t,b in enumerate(col)
               if b and f[x][y]*f[s][y]*f[x][t]*f[s][t]<0)


def prefixes():
    unique4 = 0
    for word in product(range(4),repeat=4):
        path = [0]
        for k in word:
            path.append(path[-1]^k)
        if len(set(path[:4])) == 4:
            unique4 += 1
        assert any(path[i]==path[j] for i in range(5) for j in range(i))
        count['four-step words'] += 1
    assert unique4 == 24


def paths(n,T,A,B,f,den,explicit):
    S = range(n)
    all_eta = eta(A,B,f)
    assert eta(multiply(A,A),multiply(B,B),f) <= 4*all_eta*den**2
    total,returns = [0]*5,[0]*5
    k = min(trace(A),trace(B))
    genuine = 0
    for z in S:
        arms = [(x,y) for x,y,c in T if z==c]
        if not arms:
            continue
        C = [[min(A[x][s],B[y][t]) for s,t in arms] for x,y in arms]
        d = [[f[x][t] for s,t in arms] for x,y in arms]
        I = range(len(C))
        hit = {(i,j) for i,j in product(I,repeat=2) if d[i][j]==d[j][i]==1}
        genuine += len(hit)-len(arms)
        power = C
        for r in range(1,5):
            if r>1:
                power = multiply(power,C)
            total[r] += mass(power)
            returns[r] += sum(power[i][j] for i,j in hit)
            assert trace(power) <= k*den**(r-1)
            assert sum(a*a for row in power for a in row)<=k*den**(2*r-1)
            count['trace tests'] += 1
        if not explicit:
            continue
        direct = 0
        for path in product(I,repeat=5):
            w = 1
            for i,j in zip(path,path[1:]):
                w *= C[i][j]
            if not w:
                continue
            direct += w
            count['weighted paths'] += 1
            if any((path[a],path[b]) in hit for a in range(5) for b in range(a+1,5)):
                continue
            failed = False
            for a in range(3):
                for b in range(a+2,5):
                    i,j,k0 = path[a],path[a+1],path[b]
                    if (d[i][j]*d[j][k0]!=d[i][k0] or
                        d[k0][j]*d[j][i]!=d[k0][i]):
                        failed = True
            assert failed
            count['no-hit paths'] += 1
        assert direct == mass(power)
    assert total[1]**4 <= n**6*total[4]
    assert total[4] <= 20*all_eta*den**2+sum((5-r)*returns[r]*den**(4-r)
                                             for r in range(1,5))
    for r in range(1,5):
        assert max(0,returns[r]-n*k*den**(r-1))**2<=n*k*genuine*den**(2*r-1)
    count['matrix tests'] += 1


def covariance(n,T,C,P):
    S = range(n)
    g = [[2*int((i,a) in {(x,z) for x,y,z in T})-1 for i in S] for a in S]
    h = [[2*int((i,a) in {(y,z) for x,y,z in T})-1 for i in S] for a in S]
    rhs = 0
    for F in (g,h):
        for a,b in product(S,repeat=2):
            rhs += C[a][b]*sum(i*j for i,j in zip(F[a],F[b]))**2
    lhs = 0
    for z in S:
        m = sum(C[z])
        if not m:
            continue
        V = [[x*y for x,y in zip(g[z]+h[z],g[a]+h[a])] for a in S]
        H = range(2*n)
        D = [[sum(C[z][a]*V[a][i]*V[a][j] for a in S) for j in H] for i in H]
        sq = sum(x*x for row in D for x in row)
        lhs += sq
        assert trace(D)==2*n*m
        assert sq == sum(C[z][a]*C[z][b]*sum(V[a][i]*V[b][i] for i in H)**2
                         for a,b in product(S,repeat=2))
        assert sum(x**4 for row in D for x in row) <= m*m*sq
        for x,y in product(S,repeat=2):
            # One draw needs opposite entries at true incidences and equal
            # entries at punctured ones. Two draws require equality at both.
            for xi in (1,-1):
                bad = sum(C[z][a] for a in S if V[a][x] != xi*V[a][n+y])
                assert 2*bad == m-xi*D[x][n+y]
                assert m*m-D[x][n+y]**2 <= 4*m*bad
            if P[x,y,z]:
                count['punctured positions'] += 1
        count['covariance tests'] += 1
    assert lhs<=2*n**4*rhs


if __name__=="__main__":
    prefixes()
    for pos,(n,T) in enumerate(tables()):
        tabs = [[e[k:]+e[:k] for e in T] for k in range(3)]
        data = [pages(n,t) for t in tabs]
        mat = [dense(D[1],n) for D in data]
        for k,tab in enumerate(tabs):
            XY = {(x,y) for x,y,z in tab}
            sign = [[2*int((x,y) in XY)-1 for y in range(n)] for x in range(n)]
            A,B,C = mat[k],mat[(k+1)%3],mat[(k+2)%3]
            paths(n,tab,A,B,sign,n**4,k==0)
            covariance(n,tab,C,punctures(n,tab,data[k][0]))
        count['tables'] += 1
    # A full matched diagonal with all crosses absent supplies no-hit paths.
    n = 5
    tab = [(x,x,0) for x in range(n)]
    sign = [[2*int(i==j)-1 for i in range(n)] for j in range(n)]
    paths(n,tab,[[1]*n for _ in range(n)],[[1]*n for _ in range(n)],sign,n,True)
    assert count['no-hit paths']>0
    print(sorted(count.items()))
