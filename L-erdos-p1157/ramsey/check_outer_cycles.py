"""Finite checks for the two injections in outer-cycles.md.

Planted configurations test the sign bookkeeping. They need not be
asymptotic half hosts. Random partial Latin boards also test reconstruction
in the presence of discarded angles.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def planted(U, V, W, S):
    a, r, x, i, k = range(5)
    s, b, d, j = range(4)
    t, c, w, u, v = range(5)
    P = {(a,s):t, (r,b):t, (r,s):c, (x,d):w, (i,b):w,
         (i,d):c, (i,s):u, (k,b):u, (k,j):t, (a,j):v}
    for l, (row, z, value) in enumerate([(k,c,U), (r,w,V), (a,u,V),
                                         (i,t,-V), (x,u,W), (r,v,S)]):
        if value == 1:
            P[row,4+l] = z
    return P, (a,b,c,s,t,r), (x,b,c,d,w,i)


def matching_tests(P, T, labels, counts):
    """Unnormalized moments, retaining all finite errors."""
    for s in labels:
        rows = [i for i,b in P if b==s]
        J = {}
        for i in rows:
            for d in labels:
                f = 2*int((i,d) in P)-1
                h = 2*int((d,P[i,s]) in T)-1
                J[i,d] = f*h
                assert 4*int(f==1 and h==-1) == 1-J[i,d]+f-h
        means = {b:sum(J[i,b] for i in rows) for b in labels}
        for i in rows:
            mu = sum(J[i,b]*means[b] for b in labels)
            gram = {r:sum(J[i,b]*J[r,b] for b in labels) for r in rows}
            assert sum(gram.values()) == mu
            assert sum((1-J[i,b])*means[b] for b in labels)==sum(means.values())-mu
            counts["matching means"] += 1
        if rows and len(labels)<=9:
            for power in (0,1,2):
                lhs = sum(sum(J[i,b]*J[r,b] for b in labels)**power
                          for i in rows for r in rows)
                rhs = 0
                for cols in product(labels,repeat=power):
                    val = 0
                    for i in rows:
                        z = 1
                        for b in cols:
                            z *= J[i,b]
                        val += z
                    rhs += val*val
                assert lhs==rhs
                counts["separated powers"] += 1


def board(P, counts, planted_case=None):
    T = {(b,z):p for (p,b),z in P.items()}
    M = {(p,z):b for (p,b),z in P.items()}
    assert len(T) == len(M) == len(P)
    g = lambda p,z: 2*int((p,z) in M)-1
    lists = defaultdict(list)
    tri = set()
    for (r,b),t in P.items():
        for (p,s),c in P.items():
            if p != r or (s,t) not in T:
                continue
            a = T[s,t]
            if (a,b) in P or (a,c) in M or (b,c) in T:
                continue
            arc = (a,b,c,s,t,r)
            assert arc not in tri
            tri.add(arc)
            lists[b,c].append(arc)
    images = [set() for _ in range(5)]
    labels = sorted({b for i,b in P})
    matching_tests(P,T,labels,counts)
    for r,d,u,s,c,i in tri:
        # All lower terms retained before asymptotic cut bounds.
        n = len(labels)
        gram = count = proper = 0
        for b in labels:
            signs = [2*int((r,b) in P)-1, 1-2*int((b,c) in T),
                     2*int((i,b) in P)-1, 2*int((b,u) in T)-1]
            count += int(all(t==1 for t in signs))
            gram += (2*int((r,b) in P)-1)*(2*int((i,b) in P)-1)*(
                2*int((b,c) in T)-1)*(2*int((b,u) in T)-1)
            for mask in range(1,15):
                sign = 1
                for j in range(4):
                    if mask & (1<<j):
                        sign *= signs[j]
                proper += sign
        assert 16*count == n-gram+proper
        counts["Gram expansions"] += 1
    found = {}
    counts["boards"] += 1
    for (b,c), L in lists.items():
        assert len(L) == len({tau[3] for tau in L}) == len({tau[4] for tau in L})
        for tau, other in product(L,repeat=2):
            a,_,_,s,t,r = tau
            x,_,_,d,w,i = other
            if (i,s) not in P or (s,w) in T:
                continue
            counts["candidate"] += 1
            u = P[i,s]
            if (b,u) not in T:
                continue
            k = T[b,u]
            if ((k,s) in P or g(a,u) != -g(i,t) or g(r,w) != -g(i,t)
                    or g(k,t) != -g(r,u) or g(r,u) != -g(i,c)):
                continue
            j = M[k,t]
            assert M[i,c] == d
            if (a,j) not in P:
                continue
            v = P[a,j]
            if not {(r,j,u,b,t,k), (k,s,v,j,t,a), (k,s,w,b,u,i),
                    (r,d,u,s,c,i)} <= tri:
                continue
            assert len({k,r,a}) == len({u,w,c}) == 3
            # Decode independently from each ordered cycle.
            def decode(X):
                if X:
                    b1,s1 = M[r,t], M[a,t]
                    u1 = P[k,b1]
                    i1 = T[s1,u1]
                    c1,w1 = P[r,s1], P[i1,b1]
                    d1 = M[i1,c1]
                    return (a,b1,c1,s1,t,r), (T[d1,w1],b1,c1,d1,w1,i1)
                s1,b1,d1 = M[i,u], M[i,w], M[i,c]
                r1 = T[s1,c]
                t1 = P[r1,b1]
                return (T[s1,t1],b1,c,s1,t1,r1), (T[d1,w],b1,c,d1,w,i)
            assert decode(True) == decode(False) == (tau,other)
            last = (r,d,u,s,c,i)
            assert all([(r,b) in P, (b,c) not in T, (i,b) in P, (b,u) in T])
            assert (x,c) not in M and (s,w) not in T
            assert (k,w) not in M and (r,u) not in M
            for rec, seen in zip([(t,k,r,a), (i,u,w,c), (tau,k), (other,k),
                                  (tau,last)],images):
                assert rec not in seen
                seen.add(rec)
            signsX = (g(a,P[k,b]), g(k,P[r,s]), g(r,P[a,j]))
            signsZ = (g(T[b,u],c), g(T[d,w],u), g(T[s,c],w))
            V,U,S = signsX
            W = signsZ[1]
            assert signsZ == (U,W,V)
            assert (U == V) == (g(a,P[k,b]) == g(k,c))
            assert (U == W) == (g(x,P[k,b]) == g(k,c))
            assert (V == W) == (g(x,u) == g(r,P[x,d]))
            counts["paired"] += 1
            counts["X fail" if U != V else "Z fail" if U != W else "mono"] += 1
            found[tau,other] = U,V,W,S
    if planted_case:
        tau,other,signs = planted_case
        assert found[tau,other] == signs


def main():
    rng = Random(1157526)
    counts = Counter()
    for signs in product((-1,1), repeat=4):
        P,tau,other = planted(*signs)
        board(P,counts,(tau,other,signs))
        for _ in range(9):
            X,Y,Z = [rng.sample(range(12),12) for _ in range(3)]
            perm = {(X[i],Y[b]):Z[z] for (i,b),z in P.items()}
            board(perm,counts)
            board({(z,b):i for (i,b),z in perm.items()},counts)
    for n in range(6,19):
        for _ in range(16):
            X,Y,Z = [rng.sample(range(n),n) for _ in range(3)]
            P = {(i,b): Z[(X[i]+Y[b])%n] for i,b in product(range(n),repeat=2)
                 if rng.randrange(2)}
            board(P,counts)
    assert counts["paired"] == counts["X fail"]+counts["Z fail"]+counts["mono"]
    assert counts["paired"] >= 160
    print(dict(counts))


if __name__ == "__main__":
    main()
