"""Independent finite tests for seven-flattenings and seven-tip-tests.

Integer kernels divided by h. An n-by-n operator has the additional
probability normalization 1/n. No singular-value approximations.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import product, permutations
from random import Random

stats = Counter()
rng = Random(237014)
sign = lambda: rng.choice((-1, 1))


def grid(n, k):
    return product(range(n), repeat=k)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def trans(A):
    return list(zip(*A))


def mul(A,B):
    Bt = trans(B)
    return [[dot(a,b) for b in Bt] for a in A]


def norm2(A):
    return sum(dot(a,a) for a in A)


def fourth(A):
    return norm2(mul(A,trans(A)))


def cap(n, M, h):
    for k in range(3):
        q = Counter()
        for u,w in M.items():
            q[u[:k]+u[k+1:]] += abs(w)
        assert max(q.values()) <= h*n


def path(n,F,G,H):
    # Four inner labels in the face. Two inner labels in the path.
    return {(a,b,c,y,z):sum(F[a,y,t]*G[b,l,t]*H[c,l,z]
                             for l,t in grid(n,2)) for a,b,c,y,z in grid(n,5)}


def face(n,M,P):
    return {(s,a,b,c):sum(M[s,y,z]*P[a,b,c,y,z] for y,z in grid(n,2))
            for s,a,b,c in grid(n,4)}


def paired(n,M):
    return [[sum(M[x,y,z]*M[x,v,w] for x in range(n))
             for z,w in grid(n,2)] for y,v in grid(n,2)]


def moment(n,M):
    A = face(n,M,path(n,M,M,M))
    b = sum(x*x for x in A.values())
    assert b == fourth(paired(n,M))
    stats['individual cube traces'] += 1
    return b


def mixed(n,Ms,h,Ks):
    # Slot order 1,3,7,5 on the face, then 2,6,4.
    F,G,H = Ms[4:]
    V = path(n,F,G,H)
    U = face(n,Ms[0],path(n,*Ms[1:4]))
    assert sum(x*x for x in U.values())**4 <= Ks[0]*Ks[1]*Ks[2]*Ks[3]
    A,B,C = [paired(n,M) for M in (F,G,H)]
    P = mul(mul(A,trans(B)),C)
    assert norm2(P)**2 <= Ks[4]*Ks[6]*(n*h)**12
    for i,(y,v) in enumerate(grid(n,2)):
        for j,(z,w) in enumerate(grid(n,2)):
            assert P[i][j] == sum(V[D+(y,z)]*V[D+(v,w)] for D in grid(n,3))
            stats['rearranged Gram entries'] += 1
    W = {(s,y,z):sum(U[(s,)+D]*V[D+(y,z)] for D in grid(n,3))
         for s,y,z in grid(n,3)}
    den = n**9*h**7
    cap(n,W,den)
    K = Fr(max(Ks), n**12*h**8)
    for k in range(3):
        L = {q: sign() for q in W}
        B = [[L[q[k:]+q[:k]] for q in ((x,)+v for v in grid(n,2))] for x in range(n)]
        assert Fr(sum(W[q]*L[q] for q in W),den*n**3)**4 <= K**3*Fr(fourth(B),n**6)
        stats['three-view signed inequalities'] += 1
    return W,den


def d3(n,M):
    signs = list(product((-1,1), repeat=n))
    return max(sum(abs(sum(M[x,y,z]*a[x]*b[y] for x,y in grid(n,2)))
                   for z in range(n)) for a,b in product(signs,repeat=2))


def average(n,M):
    # Average independently over the transposition 0 <-> 1 on each part.
    return {q:sum(M[tuple(1-x if x<2 and f else x for x,f in zip(q,flags))]
                  for flags in grid(2,3)) for q in M}


def tips(n,W,A,B):
    return {(p,u):sum(W[s,y,z]*A[s,p,z]*B[s,y,u] for s,y,z in grid(n,3))
            for p,u in grid(n,2)}


def physical(n,M,K):
    W,h = mixed(n,[M]*7,1,[K]*7)
    d = sum(M.values())//n
    err = {q:W[q]*n**14-d**7*h for q in W}
    assert d3(n,err)*n**2 <= 7*h*n**14*d3(n,{q:M[q]*n**2-d for q in M})
    stats['constant telescopes'] += 1
    assert sum(W[q]**2 for q in W)*n**12 <= K*n**3*h**2
    for _ in range(3):
        M = {(y,z,x):w for (x,y,z),w in M.items()}
        W = {(y,z,x):w for (x,y,z),w in W.items()}
        f = {(s,y):z for (s,y,z),v in M.items() if v}
        g = {(s,z):y for (s,y,z),v in M.items() if v}
        H = {(y,z) for (s,y,z),v in M.items() if v}
        raw,closed = Counter(), Counter()
        same = 0
        for (s,y,z),w in W.items():
            if (s,y) not in f or (s,z) not in g:
                continue
            t = (g[s,z],f[s,y])
            raw[t] += w*n*n
            closed[t] += w*n*n*((y,z) in H)
            same += w*n*n*(((y,z) in H)==(t in H))
            stats['physical pivot records'] += 1
        D = tips(n,W,M,M)
        assert all(raw[t]==w for t,w in D.items())
        assert sum(abs(closed[t]-(t not in H)*raw[t]) for t in D)==same
        stats['tip and equal-sign identities'] += 1
        P = average(n,M)
        cap(n,P,8)
        assert moment(n,P)<=K*8**8
        delta = d3(n,{q:8*M[q]-P[q] for q in M})
        change = sum(abs(v) for v in tips(n,W,{q:8*M[q]-P[q] for q in M},P).values())
        # Truncation by D^(-1/4) gives the unit test bound 7D^(1/4).
        assert Fr(change,n**5*h*64)**8 <= Fr(K,n**12)**6*14**4*Fr(delta,8*n**3)
        stats['joint tip inequalities'] += 1


def signs():
    # A concrete diagonal spectrum times a signed permutation contraction.
    n = 3
    for _ in range(20):
        roots = [[rng.randrange(4) for _ in range(n)] for _ in range(3)]
        M = []
        for t in range(3):
            perm = list(range(n))
            rng.shuffle(perm)
            M.append([[roots[t][i]*roots[(t+1)%3][j]*sign()*int(perm[i]==j)
                       for j in range(n)] for i in range(n)])
        C = mul(mul(*M[:2]),M[2])
        total = 0
        for w in product((-1,1),repeat=9):
            def form(t):
                return sum(w[3*t+i]*w[(3*t+3)%9+j]*M[t][i][j] for i,j in grid(n,2))
            total += form(0)*form(1)*form(2)
            stats['shared sign assignments'] += 1
        assert total==512*sum(C[i][i] for i in range(n))


def biased():
    n = 3
    f = [-1,-1,2]
    h = 32
    M = {(i,j,k):16+f[i]*f[j]*f[k] for i,j,k in grid(n,3)}
    cap(n,M,h)
    W,H = mixed(n,[M]*7,h,[moment(n,M)]*7)
    D = tips(n,W,M,M)
    for (s,y,z),w in W.items():
        assert Fr(w,H)==Fr(1,2**7)+Fr(2**9*f[s]*f[y]*f[z],h**7)
    for (p,u),v in D.items():
        assert Fr(v,H*h**2*n**3)==Fr(1,2**9)+Fr(2**12*f[p]*f[u],h**9)
        stats['biased tip values'] += 1


def groups():
    # Include the multiplication table of S3.
    for n in (2,3,4,5,6):
        group = list(permutations(range(3)))
        def op(i,j):
            if n==6:
                return group.index(tuple(group[i][x] for x in group[j]))
            return (i+j)%n
        M = {(x,y,z):n*int(op(x,y)==z) for x,y,z in grid(n,3)}
        K = moment(n,M)
        assert K==n**13
        W,H = mixed(n,[M]*7,1,[K]*7)
        assert all(w==H*M[q] for q,w in W.items())
        assert set(tips(n,W,M,M).values())=={n**3*H}
        stats['group targets'] += len(W)


def main():
    signs()
    biased()
    groups()
    for n in (2,3,4,5):
        for trial in range(6):
            def draw():
                cols = list(range(n))
                rng.shuffle(cols)
                return {(x,y,z):n*int(cols[(x+y)%n]==z and rng.random()<0.76)
                        for x,y,z in grid(n,3)}
            M = draw()
            physical(n,M,moment(n,M))
            def slot():
                if rng.randrange(3)==0:
                    return {q:sign() for q in M}
                a = draw()
                return {q:sign()*v for q,v in a.items()}
            a = [slot() for i in range(7)]
            b = [{q:abs(v) for q,v in u.items()} for u in a]
            mixed(n,a,1,[moment(n,u) for u in b])
    print(dict(stats))


if __name__ == '__main__':
    main()
