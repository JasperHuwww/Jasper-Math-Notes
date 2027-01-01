"""Exact finite checks for the fifteen-slot arguments, without external libraries."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(1589017)
stats = Counter()


def rotated(e, k):
    return e[k:] + e[:k]


def pages(n, T):
    bypair = {(y, z): x for x, y, z in T}
    assert len(bypair) == len(T)
    H, J = defaultdict(Counter), Counter()
    d = Counter()
    corners = defaultdict(list)
    for p, w, l, v in product(range(n), repeat=4):
        try:
            a, b, c = bypair[p, v], bypair[l, v], bypair[l, w]
            s = bypair[p, w]
        except KeyError:
            continue
        H[a,b,c][s] += 1
        corners[a,b,c].append((s, p, w))
        d[s] += 1
    pin = Counter()
    for key, pp in corners.items():
        for (x,y,z), (s,_,_) in product(pp, repeat=2):
            J[x,s] += 1
            pin[x,s,y,z] += 1
            stats["page pairs"] += 1
    assert sum(J.values()) == sum(sum(p.values())**2 for p in H.values())
    assert sum(J[i,i] for i in range(n)) == sum(v*v for p in H.values() for v in p.values())
    return H, J, pin, d


def paths(n, T, H):
    M, inv = {(x,y): z for x,y,z in T}, {(x,z): y for x,y,z in T}
    assert len(M) == len(inv) == len(T)
    G = Counter()
    for a,b,c,y in product(range(n), repeat=4):
        try:
            z = M[c, inv[b, M[a,y]]]
        except KeyError:
            continue
        for s, w in H.get((a,b,c), {}).items():
            G[s,y,z] += w
            stats["punctures"] += w
    return G


def sixth(n, T, G):
    # Direct simultaneous matrix calculation, independent of the key list.
    L = defaultdict(list)
    for s, p, w in T:
        L[s].append((p,w))
    A, At = defaultdict(list), defaultdict(list)
    for ll in L.values():
        for (p,w),(y,z) in product(ll, repeat=2):
            A[p,y].append((w,z))
            At[w,z].append((p,y))
    trace = 0
    check = Counter()
    X = {(p,w):s for s,p,w in T}
    for (p,y), nb in A.items():
        counts = Counter(j for a in nb for i in At[a] for j in A[i])
        trace += sum(u*u for u in counts.values())
        for (w,z), num in counts.items():
            if (p,w) in X:
                check[X[p,w],y,z] += num
    assert G == check
    return trace


def calibration(n, T, H, J, d):
    # Use a nontrivial active cutoff and exact rational posterior weights.
    gamma = Q(1,8)
    active = {x for x in range(n) if d[x] >= gamma*n**3}
    m = {x: Q(n*n,d[x]) for x in active}
    A = Counter()
    weight = Counter()
    total = Q()
    for p in H.values():
        law = {x:m[x]*p[x] for x in p if x in active}
        b = sum(law.values())
        if b:
            for x,s in product(law, repeat=2):
                A[x,s] += law[x]*law[s]/n**3
                weight[x,s] += law[x]*law[s]/(b*n**3)
    for x,s in product(range(n), repeat=2):
        if x in active and s in active:
            assert A[x,s] == Q(J[x,s]*n, d[x]*d[s])
        else:
            assert A[x,s] == 0
    for x in active:
        assert sum(weight[x,s] for s in range(n)) == Q(1,n)
    # Use a random target subset to check the off-private Cauchy step.
    W = Counter()
    for x,y,z in T:
        for s in range(n):
            if rng.randrange(5) == 0:
                W[x,s] += 1
    K = Q(sum(J[i,i] for i in range(n)), n**4)
    for tau in [Q(1,16),Q(1,4),Q(1,2)]:
        total = sum(weight[k]*a/n for k,a in W.items())
        assert (max(total-tau,0)*gamma)**2 * tau <= K*sum(W.values())/n**3
        stats["posterior bounds"] += 1
    # Retain low-cutoff and high-cutoff posterior key pairs independently.
    for tau in [Q(), Q(1,4), Q(3,4)]:
        C = Counter()
        for pp in H.values():
            law = {x:m[x]*pp[x] for x in pp if x in active}
            den = sum(law.values())
            if den > 0 and den >= tau:
                for x,s in product(law, repeat=2):
                    C[x,s] += law[x]*law[s]/(den*n**3)
        trace = sum(C[x,x] for x in range(n))
        assert trace**2 * gamma**2 * n <= K
        assert n*sum(z*z for z in C.values()) <= trace
        assert n*n*sum(z*z for z in C.values())*tau*gamma**2 <= K
        assert sum(C[k]*J[k] for k in C) <= n**4 * trace
        for x in range(n):
            assert sum(C[x,s] for s in range(n)) <= Q(1,n)
        stats["cutoff matrices"] += 1
    return active, A


def verify(n, table):
    stats["hosts"] += 1
    data = {}
    for k in range(3):
        T = sorted(rotated(e,k) for e in table)
        H,J,pin,d = pages(n,T)
        G = paths(n,T,H)
        global_G = Counter({rotated(t,-k): v for t,v in G.items()})
        N = sum(J[x,x] for x in range(n))
        if k:
            assert global_G == common and N == original_N
        else:
            common, original_N = global_G, N
        # Upper rational enclosures for the square roots in overlap (5).
        from math import isqrt
        overlap = sum(min(a, Q(J[x,s],n)) for (x,s,y,z),a in pin.items())
        root_sum = sum(Q(num*num*10**10,isqrt(J[x,x]*J[s,s]*10**20))
                       for (x,s),num in J.items() if num)
        assert root_sum**2 <= 8*n**5*overlap
        stats["Gram overlaps"] += 1
        sixth_trace = sixth(n,T,G)
        assert sum(w*w for w in G.values()) <= n*sixth_trace <= N*n**3
        for s in range(n):
            assert sum(G[s,y,z]**2 for y,z in product(range(n), repeat=2)) <= n**3 * J[s,s]
        for x,y,z in T:
            for s in range(n):
                assert pin[x,s,y,z] == G[s,y,z]
                stats["corner identities"] += 1
        active, A = calibration(n,T,H,J,d)
        data[k] = (T,H,J,pin,d,G,active,A)
    for k in range(3):
        T,H,J,pin,d,G,active,A = data[k]
        _,Hp,B,_,_,_,_,Bcal = data[(k+1)%3]
        V = Counter()
        for (s,y,z),v in G.items():
            for t in range(n):
                V[s,t,z] += v*B[y,t]
        assert sum(V[e] for e in T) == sum(w*w for w in B.values())
        assert sum(w*w for w in V.values()) <= n**7 * sum(w*w for w in B.values())
        # Physical normalization and sign comparison at the same actual edge.
        signs = [{(a,b) for a,b,c in T}, {(a,c) for a,b,c in T}, {(b,c) for a,b,c in T}]
        f = lambda i,x,y: 2*int((x,y) in signs[i])-1
        overlap = neg_loss = pos_loss = Q()
        for x,y,z in T:
            for s,t in product(range(n),repeat=2):
                if x not in active or s not in active:
                    continue
                pv = Q(G[s,y,z],n*d[s])*Bcal[y,t]
                qv = A[x,s]*Bcal[y,t]
                if pv:
                    assert qv and pv*J[x,s]*n**2 == qv*d[x]*G[s,y,z]
                overlap += min(pv,qv)
                sign = f(0,s,t)*f(1,s,z)*f(2,t,z)
                neg_loss += pv*(sign>0)
                pos_loss += qv*(sign<0)
                stats["pin weights"] += 1
        assert overlap <= neg_loss+pos_loss
        # The conditional label second moment has two independent readings.
        observed = 0
        small = n <= 4
        if small:
            for hd,he in product(H.values(), Hp.values()):
                masses = Counter()
                for x,y,z in T:
                    masses[z] += hd[x]*he[y]
                observed += sum(a*a for a in masses.values())
                stats["label laws"] += 1
            assert observed == sum(J[x,s]*B[y,t] for (x,y,z),(s,t,w) in product(T,repeat=2) if z==w)
        stats["trace and pin systems"] += 1


def signs():
    for a,b,c in product([-1,1],repeat=3):
        boards = ((1,b,a,a*b),(1,c,-a,-a*c),(1,-c,-b,b*c))
        two = 0
        for x,y,z in product(range(2),repeat=3):
            u,v,w = boards[0][2*x+y],boards[1][2*x+z],boards[2][2*y+z]
            assert u*v*w == (-1)**(x+y+z)
            two += (x+y+z==2 and u==v==w==1)
            stats["signed positions"] += 1
        assert two <= 1
    for board in product([-1,1],repeat=9):
        neg = sum(board[3*x+y]*board[3*x+t]*board[3*s+y]*board[3*s+t] < 0
                  for x,y,s,t in product(range(3),repeat=4))
        dist = min(sum(board[3*x+y] != a[x]*a[3+y] for x,y in product(range(3),repeat=2))
                   for a in product([-1,1],repeat=6))
        assert dist*9 <= neg <= 36*dist
        stats["rank boards"] += 1


if __name__ == "__main__":
    signs()
    for n in range(2,7):
        full = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        if n == 6:
            perm = list(permutations(range(3)))
            full = [(i,j,perm.index(tuple(p[t] for t in q)))
                    for i,p in enumerate(perm) for j,q in enumerate(perm)]
        for k in [0,2,4,5,6,7,9,10]:
            verify(n,[e for e in full if rng.randrange(10)<k])
    for n in range(3,6):
        for trial in range(5):
            p = list(product(range(n),repeat=3))
            rng.shuffle(p)
            table = []
            for t in p:
                if all(sum(a==b for a,b in zip(s,t)) < 2 for s in table):
                    table.append(t)
            verify(n,table)
    print(sorted(stats.items()))
