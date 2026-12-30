"""Local exact tests of the independent-label reductions, plus Gaussian formulas."""
from collections import Counter
from itertools import permutations, product
from math import exp
from random import Random

rng = Random(1157518)
stats = Counter()


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def box(f):
    return sum(dot(p,q)**2 for p in f for q in f)


def pairs(n):
    return list(product(range(n),repeat=2))


def inv(D):
    return {v:k for k,v in D.items()}


def slices(M):
    n = len(M)
    I = range(n)
    P = pairs(n)
    g = [[rng.choice([-1,0,1]) for y in I] for x in I]
    W = [inv(a) for a in M]
    b,c = [],[]
    for a in M:
        for i,j in P:
            b.append([g[v][a[i]]*g[v][a[j]] if i in a and j in a else 0 for v in I])
            c.append([g[i][v]*g[j][v] if i in a and j in a else 0 for v in I])
    E = len(b)
    for h in (b,c):
        assert sum(dot(x,y)**2 for x,y in product(h,repeat=2))*n**2 <= box(g)*E**2
    d = {(x,y):[r[x]*t[y] for r,t in zip(b,c)] for x,y in P}
    K = {(p,q):dot(d[p],d[q]) for p,q in product(P,repeat=2)}
    for x,X in P:
        for axis in (0,1):
            t = sum(K[((x,y),(X,Y)) if not axis else ((y,x),(Y,X))]**2 for y,Y in P)
            assert t*n*n <= E**2*box(g)
            stats["slice Gram"] += 1
    Z = {(s,t):[[g[x][y]*g[W[t][y]][M[s][x]]
                 if x in M[s] and y in W[t] else 0 for y in I] for x in I] for s,t in P}
    l0 = sum(box(z) for z in Z.values())
    rhs = sum(sum(u[x]*v[y] for x,y in a.items())**2 for a in M for u,v in zip(b,c))
    assert rhs == l0
    assert sum(K[(x,y1),(x1,y)] for a in M
               for (x,y),(x1,y1) in product(a.items(),repeat=2))==rhs
    for _ in range(24):
        points = rng.choices(P,k=4)
        terms = []
        for e in product((-1,1),repeat=4):
            q = e[0]*e[1]*e[2]*e[3]
            base = -(e[0]*e[1]*K[points[0],points[1]]+
                     e[2]*e[3]*K[points[2],points[3]])/E
            cross = -sum(e[i]*e[j]*K[points[i],points[j]]/E
                         for i,j in product((0,1),(2,3)))
            terms.append((q*exp(base),cross))
        assert abs(sum(u*v for u,v in terms))<1e-10
        original = exp(-2)*sum(u*(exp(v)-1) for u,v in terms)/16
        bound = 2*exp(4)*sum((K[points[i],points[j]]/E)**2
                              for i,j in product((0,1),(2,3)))
        assert abs(original)<=bound+1e-10
        stats["variance"] += 1
    # Telescoping between true and model F, keeping the domain outside P.
    F = [[int(any(a.get(x)==y for a in M)) for y in I] for x in I]
    R = [[2*v-1 for v in row] for row in F]
    for s,t in P:
        xmask,ymask = [[rng.choice((-1,1)) for i in I] for _ in (1,2)]
        a = M[s]
        b1 = W[t]
        term = sum(xmask[x]*ymask[y]*(4*F[x][y]*F[b1[y]][a[x]]-1)
                   for x,y in product(a,b1))
        mixed = sum(xmask[x]*ymask[y]*(R[x][y]+R[b1[y]][a[x]])
                    for x,y in product(a,b1))
        D = [[R[x][y]*R[b1[y]][a[x]] if x in a and y in b1 else 0
              for y in I] for x in I]
        assert term-mixed==sum(xmask[x]*ymask[y]*D[x][y] for x,y in P)
        assert (term-mixed)**4<=box(D)*n**4
        stats["two crosses"] += 1


def group(G,mul,one):
    n = len(G)
    I = range(n)
    P = pairs(n)
    t = [[G.index(mul(x,y)) for y in G] for x in G]
    r = [row.index(G.index(one)) for row in t]
    M = [{x:t[r[x]][s] for x in I} for s in I]
    W = [inv(a) for a in M]
    for _ in range(8):
        f = [[rng.choice([-1,1]) for y in I] for x in I]
        R = {(a,b):sum(f[x][y]*f[t[x][a]][y]*f[x][t[b][y]]*f[t[x][a]][t[b][y]]
                       for x,y in P) for a,b in P}
        l0 = sum(box([[f[x][y]*f[W[z][y]][M[s][x]] for y in I] for x in I])
                 for s,z in P)
        assert l0 == sum(R[a,b]*R[r[b],r[a]] for a,b in P)
        assert l0 <= sum(a*a for a in R.values())
        stats["group relative"] += 1
    for a in M:
        for x,y in P:
            cases = [(s,u) for s,u in P if (M[s][x],M[s][u])==(a[x],y)]
            assert len(cases)==1
            stats["separate"] += 1


def cyclic(n):
    I = range(n)
    P = pairs(n)
    A = [{x:(s-x)%n for x in I if rng.randrange(3)} for s in I]
    for s,t in P:
        for x,v in product(A[s],A[t]):
            y = A[t][v]
            phase = (x*y-v*A[s][x])%n
            assert phase == (-s*t+s*y+t*x)%n
            stats["quotient"] += 1
    slices(A)


def quotient_intersections():
    # A5 squared. Kernels of projections and automorphism twists.
    G = [p for p in permutations(range(5))
         if sum(p[i]<p[j] for i in range(5) for j in range(i))%2==0]
    def mul(p,q):
        return tuple(p[j] for j in q)
    C = [next(q for q in G if mul(p,q)==G[0]) for p in G]
    comm = {mul(mul(p,q),mul(C[i],C[j])) for i,p in enumerate(G)
            for j,q in enumerate(G)}
    assert len(comm)==len(G)==60
    # Good joint maps on A5^3 include repeated other coordinates.
    for pattern in product(range(3),repeat=4):
        if pattern[0] in pattern[1:]:
            continue
        assert {tuple(g if x==pattern[0] else G[0] for x in pattern)
                for g in G} == {(g,G[0],G[0],G[0]) for g in G}
        stats["commutator"]+=1


for n in range(2,7):
    for j in range(4):
        cyclic(n)
group(list(permutations(range(3))),lambda a,b:tuple(a[j] for j in b),(0,1,2))
group(list(product(range(4),range(2))),
      lambda a,b:((a[0]+(-1)**a[1]*b[0])%4,(a[1]+b[1])%2),(0,0))
group(list(range(5)),lambda a,b:(a+b)%5,0)
quotient_intersections()

def fano_pairs():
    I = range(7)
    P = pairs(7)
    M = [[x if x==s else ((x+1)^(s+1))-1 for x in I] for s in I]
    # The diagonal and its complement are invariant. Use the eighth trace
    # to bound the remaining squared singular values of this one factor.
    A = [Counter(7*m[x]+m[y] for m in M) for x,y in P]
    B = [[sum(v*d[j] for j,v in a.items()) for d in A] for a in A]
    for _ in range(3):
        B = [[dot(x,y) for y in B] for x in B]
    assert (sum(B[i][i] for i in range(49))-2*49**8)*3**8 < (2*49)**8
    for _ in range(20):
        U = [[rng.randrange(-3,4) for j in I] for i in I]
        row,col = list(map(sum,U)),list(map(sum,zip(*U)))
        u = [49*U[i][j]-7*(row[i]+col[j])+sum(row) for i,j in P]
        assert all(sum(u[7*i+j] for i in I)==0 for j in I)
        assert all(sum(u[7*i+j] for j in I)==0 for i in I)
        moved = [[u[7*M[s][x]+M[t][y]] for x,y in P] for s,t in P]
        e = sum(dot(x,y)**2 for x in moved for y in moved)
        assert 36*e <= 25*49**2*dot(u,u)**2
        stats["Fano square"]+=1
        a = rng.choice(I)
        v = [M[a][x]-3 for x,y in P]
        assert all(sum(moved[7*s+t][7*i+j]*v[7*M[s][r]+M[t][q]]
                       for s,t in P)==0 for i,j,r,q in rng.choices(list(product(I,repeat=4)),k=20))
        stats["unequal"]+=20


fano_pairs()
print(dict(stats))
