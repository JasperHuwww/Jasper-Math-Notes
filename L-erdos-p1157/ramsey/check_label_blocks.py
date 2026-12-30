"""Exact finite counts for label-blocks. All angle errors are kept."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157324)
stats = Counter()


def board(n, keep):
    v = range(n)
    perm = [rng.sample(v, n) for _ in range(3)]
    p, q, z = perm
    # row and col give both partial steps at each symbol.
    F = [[0]*n for _ in v]
    row = [[None]*n for _ in v]
    col = [[None]*n for _ in v]
    cell = {}
    for a,b in product(v,repeat=2):
        if rng.randrange(8) < keep:
            x,s,u = p[a],q[b],z[(a+b) % n]
            F[x][s] = 1
            row[u][x] = s
            col[u][s] = x
            cell[x,s] = u

    def advance(table):
        return [[sum(table[col[u][s]][row[u][x]] for u in v
                     if col[u][s] is not None and row[u][x] is not None)
                 for s in v] for x in v]

    def step(start, w, from_label):
        for u in w:
            start = (col if from_label else row)[u][start]
            if start is None:
                break
            from_label = not from_label
        return start

    def size(table):
        return sum(abs(value) for r in table for value in r)

    def combine(a, u, b, w):
        return [[a*u[x][s]+b*w[x][s] for s in v] for x in v]

    one = [[1]*n for _ in v]
    g = combine(2,F,-1,one)
    A, G = one, g
    err1 = size(combine(4,advance(one),-n,one))
    errg = size(combine(4,advance(g),n,g))
    U = {p for p in v if rng.getrandbits(1)}
    h = min(n, rng.choice((2,3)))
    B = rng.sample(v, rng.randint(h,n))
    tuples = list(product(B, repeat=h))
    distinct = list(permutations(B,h))
    hits = {t:1 for t in tuples}
    boxes = {t:1 for t in distinct}
    prob = {s:1 for s in B}
    lost = {}
    denom = 1
    for L in range(1,4):
        A, G = advance(A), advance(G)
        for a,b,e,sign in ((A,one,err1,1),(G,g,errg,-1)):
            assert size(combine(4**L,a,-(sign*n)**L,b)) <= e*sum(
                (4*n)**k*n**(L-1-k) for k in range(L))
            stats["telescopes"] += 1
        if L%2 == 0:
            continue
        total = n**(L+1)
        C, missing, marginal = Counter(), Counter(), Counter()
        common, success, failures = Counter(), Counter(), Counter()
        for w in product(v, repeat=L):
            x = {s:step(s,w,True) for s in B}
            J = {step(p,w,False) for p in U}-{None}
            for s in B:
                a = x[s]
                if a is not None:
                    C[s] += len(J)
                    missing[s] += sum(1-F[a][y] for y in J)
            for u in v:
                y = {s:row[u][x[s]] if x[s] is not None else None for s in B}
                good = [s for s in B if y[s] in J]
                marginal.update(good)
                common.update(product(good,repeat=h))
                for t in distinct:
                    if any(y[s] is None for s in t):
                        continue
                    if not all(F[x[s]][y[q]] for s in t for q in t):
                        failures[t] += int(all(y[s] in J for s in t))
                        continue
                    success[t] += 1
                    if h == 2:
                        cells = {(x[s],y[q],cell[x[s],y[q]]) for s in t for q in t}
                        assert len(cells) == 4 and sum(len(set(a)) for a in zip(*cells)) <= 7
                        stats["four-cell boxes"] += 1
            stats["words"] += 1
        for s in B:
            assert C[s] == sum(A[p][s] for p in U)
            assert 2*missing[s] == sum(A[p][s]-G[p][s] for p in U)
            assert marginal[s] == C[s]-missing[s]
            prob[s] *= marginal[s]
            stats["single-label tests"] += 1
        for t in tuples:
            hits[t] *= common[t]
        for t in distinct:
            assert failures[t] <= (h-1)*sum(missing[s] for s in t)
            assert common[t]-failures[t] <= success[t]
            boxes[t] *= success[t]
            lost[t] = lost.get(t,0)*total+denom*(h-1)*sum(missing[s] for s in t)
            stats["charges"] += 1
        denom *= total
    assert denom**(h-1)*sum(hits.values()) >= sum(prob.values())**h
    lower_cost = sum(lost.values())+(len(tuples)-len(distinct))*denom
    assert denom**(h-1)*(sum(boxes.values())+lower_cost) >= sum(prob.values())**h
    for t in distinct:
        assert hits[t] <= boxes[t]+lost[t]
    stats["joint distinct tests"] += len(distinct)
    stats["hosts"] += 1


def common_tip(n, P, _unused):
    # Exercise both orientations and the tensor pairing, keeping bad flips.
    v = range(n)
    T = {(s,t):p for (p,s),t in P.items()}
    G = {(p,t) for (p,s),t in P.items()}
    tips = {}
    for (a,s),t in P.items():
        for b in v:
            if (a,b) in P or (b,t) not in T:
                continue
            x = T[b,t]
            if (x,s) not in P:
                continue
            c = P[x,s]
            if (b,c) in T or (a,c) in G:
                continue
            reps = tips.setdefault((a,b,c), {})
            assert s not in reps
            reps[s] = x,t
    for (a,b,c), reps in tips.items():
        U = {p for p in v if (p,b) in P and ((p,c) in G) != ((a,P[p,b]) in G)}
        Z = {z for z in v if (b,z) in T and ((a,z) in G) != ((T[b,z],c) in G)}
        assert Z == {P[p,b] for p in U} and len(Z) == len(U)
        if not U:
            continue
        stats["nonempty discrepancy"] += 1
        stats["multiple representations"] += len(reps) > 1
        for s,(x,t) in reps.items():
            assert T[s,c] == x and P[a,s] == P[x,b] == t
            l = sum((p,s) in P for p in U)
            r = sum((s,z) in T for z in Z)
            total = sum((2*((p,s) in P)-1)*(2*((s,z) in T)-1)
                        for p in U for z in Z)
            assert total == (2*l-len(U))*(2*r-len(U))
            assert total >= len(U)**2-2*len(U)*(l+r)
            stats["tensor tests"] += 1


if __name__ == "__main__":
    for n in range(2,7):
        for keep in (2,4,6,8):
            for _ in range(3):
                board(n,keep)
    from check_local_completion import boards
    for data in boards():
        common_tip(*data)
    print(stats)
