"""Integer support-rank and two-colour checks, using actual partial tables."""
from random import Random
from itertools import product, combinations
from check_codex_three_stars import cyclic, full

rng = Random(1157671)


def rank(M,p):
    basis = {}
    for z in M:
        a = [v%p for v in z]
        for j in range(len(a)):
            if not a[j]:
                continue
            if j in basis:
                a = [(x-a[j]*y)%p for x,y in zip(a,basis[j])]
            else:
                basis[j] = [(x*pow(a[j],p-2,p))%p for x in a]
                break
    return len(basis)


def occupied(M):
    return sum(a!=0 for row in M for a in row)


def test(board,labels,p,U):
    n = len(board)
    h = sum(t is None for w in board for t in w)
    e = sum(t is not None and U[i][j]!=t for i,w in enumerate(board) for j,t in enumerate(w))
    d = sum(t is not None and U[i][j]!=0 for i,w in enumerate(board) for j,t in enumerate(w))
    z = occupied(U)-d
    r = rank(U,p)
    Q = B = C = 0
    for A in labels:
        for i,j in A:
            for k,l in A:
                a,b,c,w = board[i][j],board[k][l],board[i][l],board[k][j]
                if c is None or w is None:
                    continue
                C += 1
                Q += a==b==c==w
                B += a==b!=c==w
    assert B<=Q+2*n*h
    assert (Q+2*n*h+n*e)*4*n*(2*r+1)>=(n*n-h-e)**2
    assert (C+2*n*z)*n*r*r>=d*d
    return Q,C,r


def random_test(n,p):
    labels = [[] for _ in range(n)]
    B = [[None]*n for _ in range(n)]
    for i,j in product(range(n),repeat=2):
        if rng.randrange(10):
            B[i][j] = rng.randrange(2)
            labels[(i+j)%n].append((i,j))
    U = [[0 if t is None else t for t in row] for row in B]
    for _ in range(3):
        test(B,labels,p,U)
        i,j = rng.randrange(n),rng.randrange(n)
        U[i][j] = rng.randrange(p)
    # Store separate compressions at each label and its true crossing cost.
    T = 0
    for A in labels:
        D = len(A)
        if not D:
            continue
        def rep():
            r = rng.randint(1,3)
            X = [[rng.randrange(p) for _ in range(r)] for _ in range(D)]
            Y = [[rng.randrange(p) for _ in range(r)] for _ in range(D)]
            Z = [[sum(x*y for x,y in zip(u,v))%p for v in Y] for u in X]
            for i in range(D):
                if not Z[i][i]:
                    Z[i][i]=1
            return Z
        V,W = rep(),rep()
        r,s = rank(V,p),rank(W,p)
        b = q = 0
        for i,(x,y) in enumerate(A):
            for j,(u,v) in enumerate(A):
                q += B[x][v] is not None and B[u][y] is not None
                if B[x][v] is None:
                    b += (V[i][j]!=0)+(W[i][j]!=0)
        assert (q+2*b)*r*s>=D*D
        T += 1
    return T


def fano():
    n = 7
    triples = [B for B in combinations(range(n),3)
               if (B[0]+1)^(B[1]+1)^(B[2]+1)==0]
    assert len(triples)==7
    for mask in range(128):
        E = [t for i,t in enumerate(triples) if mask>>i & 1]
        A = [[] for _ in range(n)]
        F = [[0]*n for _ in range(n)]
        for t in E:
            for z in t:
                a,b = [x for x in t if x!=z]
                A[z].extend([(a,b),(b,a)])
                F[a][b]=F[b][a]=1
        N = sum(len(set().union(*C))<=7 for C in combinations(E,4))
        Q = sum(F[a][d]*F[c][b] for L in A for a,b in L for c,d in L)
        assert Q<=6*len(E)+24*N
        for p in (2,3,5):
            r = rank(F,p)
            assert Q*n*r*r>=(6*len(E))**2
    return 128


if __name__=="__main__":
    total = sum(random_test(n,p) for n in range(2,15) for p in (2,3,5) for _ in range(20))
    print("local tests",total,"Fano subfamilies",fano())
    n=3
    labels=[[(i,(s-i)%n) for i in range(n)] for s in range(n)]
    for value in range(1<<9):
        F = [[value>>(3*i+j)&1 for j in range(n)] for i in range(n)]
        test(F,labels,2,F)
    print("complete ternary colourings",512)
    for m in (1,2):
        E = full(cyclic(m))
        n = int(len(E)**0.5)
        for h in range(3):
            U = [[0]*n for _ in range(n)]
            A = [[] for _ in range(n)]
            for e in E:
                i,j,s = [e[(h+d)%3] for d in range(3)]
                U[i][j] = e[3]
                A[s].append((i,j))
            Q,_,r = test(U,A,2,U)
            assert r<=2*m and Q==n**3//(4*m)
            print("base, pivot, binary rank, Q",m,h,r,Q)
