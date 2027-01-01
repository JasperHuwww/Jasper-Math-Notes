"""Exact finite checks of paired overlaps and permutation-list lifting."""
from collections import Counter
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from math import factorial
from random import Random


def matmul(A,B):
    C = []
    for row in A:
        z = [0]*len(B[0])
        for a,b in zip(row,B):
            if a:
                for j,t in enumerate(b):
                    z[j] += a*t
        C.append(z)
    return C


def trans(A):
    return list(zip(*A))


def power_traces(A, n):
    G = matmul(A,trans(A))
    H = G
    for i in range(n):
        if i:
            H = matmul(H,G)
        yield sum(r[j] for j,r in enumerate(H))


def latin(h,rng):
    a,b,c = [rng.sample(range(h),h) for i in range(3)]
    return [[c[(a[z]+b[x])%h] for x in range(h)] for z in range(h)]


def move(h,blocks,kind,p):
    # Scale the unprojected move by h and centre the first factor
    # by h I - J on its output, giving total scale h^2.
    H = range(h)
    D = list(product(H,repeat=len(blocks)))
    n = len(D)
    pos = dict(zip(D,range(n)))
    A = [[0]*n for _ in D]
    for j,x in enumerate(D):
        for a in H:
            y = tuple(T[p[a] if kind=="pivot" and i==0 else a]
                      [p[v] if kind=="source" and i==0 else v]
                      for i,(T,v) in enumerate(zip(blocks,x)))
            A[pos[y]][j] += h
            for b in H:
                A[pos[(b,)+y[1:]]][j] -= 1
    return A


def test_move(h,d,rng):
    H = range(h)
    perms = list(permutations(H))
    blocks = [latin(h,rng) for i in range(d)]
    others = [latin(h,rng) for i in range(d)]
    # For the inner product in (2), slices in each input coordinate
    # have pairwise orthogonal columns, with h unit entries per column.
    for T in (blocks,others):
        for u in H:
            A = Counter()
            for rest in product(H,repeat=d-1):
                for a in H:
                    A[tuple(B[a][v] for B,v in zip(T,(u,)+rest))]+=1
            assert len(A)==h**d and max(A.values())==1
    N = move(h,others,"fixed",H)
    checks = Counter()
    for kind in ("pivot","source","both"):
        Fs = {}
        powers = [0]*5
        for p in perms:
            M = move(h,blocks,kind if kind!="both" else "pivot",p)
            F = M if kind=="pivot" else matmul(M,trans(N))
            scale = h**(2 if kind=="pivot" else 4)
            Fs[p] = F
            for i,t in enumerate(power_traces(F,5)):
                powers[i] += Q(t,scale**(2*i+2))
        if kind!="pivot":
            assert powers[0] <= Q(2*h**d*len(perms),h*h)
        for k in range(1,5):
            assert powers[k] <= Q((2*k+1)*4,h)*powers[k-1]
            checks["recursions"]+=1
        for p,F in Fs.items():
            qs = []
            for i,j in combinations(H,2):
                q = list(p)
                q[i],q[j] = q[j],q[i]
                qs.append(Fs[tuple(q)])
            for i,row in enumerate(F):
                for j,v in enumerate(row):
                    assert sum(G[i][j] for G in Fs.values())==0
                    assert sum(v-G[i][j] for G in qs)==h*v
                    checks["regression entries"]+=1
    return checks


def even(p):
    return sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0


def templates(h,limited):
    # The alternating group at h=4 has uniform ordered pair images.
    H = range(h)
    I = range(2*h)
    perms = [p for p in permutations(H) if not limited or even(p)]
    out = Counter()
    retained = Counter()
    for S in combinations(I,h):
        J = [x for x in S if x>=h]
        K = [x for x in I if x not in S]
        for X in permutations([x for x in H if x not in S]):
            for Y in permutations(range(h,2*h)):
                r = list(I)
                for i,x in zip(J+K,X+Y):
                    r[i] = x
                for p in perms:
                    f = tuple(p[i] if i<h else i for i in r)
                    w = factorial(h)//factorial(len(J))
                    out[f]+=w
                    for i in H:
                        if f[i]==p[i]:
                            retained[p,i]+=w
    mass = sum(out.values())
    assert len(retained)==len(perms)*h
    assert all(2*t*len(perms)==mass for t in retained.values())
    if not limited:
        assert len(out)==factorial(2*h) and len(set(out.values()))==1
    for i,j in combinations(I,2):
        law = Counter()
        for f,w in out.items():
            law[f[i],f[j]]+=w
        assert len(law)==2*h*(2*h-1) and len(set(law.values()))==1
    return len(out),len(retained),len(list(combinations(I,2)))


def patterns(h,rng):
    # Use integer stationary edge weights for (4) of pruned returns.
    H = range(h)
    D = list(product(H,repeat=2))
    def gram():
        a,b = latin(h,rng),latin(h,rng)
        A = [[sum((a[z][i],b[z][j])==(x,y) for z in H)
             for i,j in D] for x,y in D]
        return matmul(A,trans(A))
    P,R = gram(),gram()
    def tp(t):
        return tuple(tuple(col.index(x) for x in col) for col in zip(*[D[i] for i in t]))
    def counts(G,shift):
        law = Counter()
        edges = [(i,j,v) for i,row in enumerate(G) for j,v in enumerate(row) if v]
        for i,j,v in edges:
            for k,l,w in edges:
                law[tp((l,i,j,k) if shift else (i,j,k,l))]+=v*w
        assert sum(law.values())==h**8
        return law
    A,B = counts(P,False),counts(R,True)
    total = Q()
    for t in A:
        x,y = (len(set(s)) for s in t)
        ways = factorial(h)**2//(factorial(h-x)*factorial(h-y))
        if x==y<4:
            assert min(A[t],B[t])<=h**(8-(4-x)-1)
        total += Q(A[t]*B[t],ways)
    direct = 0
    for p,q in product(permutations(H),repeat=2):
        U = [D.index((p[x],q[y])) for x,y in D]
        S = matmul(P,[[R[i][j] for j in U] for i in U])
        direct += sum(a*b for r,c in zip(S,trans(S)) for a,b in zip(r,c))
    assert direct == total*factorial(h)**2
    return len(A),str(total/h**8-1)


if __name__=="__main__":
    rng = Random(11571356)
    c = Counter()
    for h,d in ((2,4),(3,2),(3,3),(3,4),(4,2),(5,2)):
        c += test_move(h,d,rng)
    print(c)
    print("couplings", [templates(h,h==4) for h in (2,3,4)])
    print("paired patterns", [patterns(h,rng) for h in (2,3,4)])

