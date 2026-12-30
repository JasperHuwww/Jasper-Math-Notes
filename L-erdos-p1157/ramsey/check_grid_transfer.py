"""Independent finite checks for grid-transfer.md. Standard library only."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random
from math import comb

from check_joint_box_labels import profiles

rng = Random(1157243)
totals = Counter()


def inverses(T):
    U = {(y, z): x for (x, y), z in T.items()}
    V = {(x, z): y for (x, y), z in T.items()}
    assert len(T) == len(U) == len(V)
    return U, V


def successful(tables):
    F, G, H, K, L, M = tables
    out = []
    for (a, b), A in F.items():
        for (c, d), B in G.items():
            C, D = H.get((a,c)), K.get((b,d))
            z = L.get((A,B))
            if z is not None and M.get((C,D)) == z:
                out.append((a,b,A,c,d,B,C,D,z))
    return out


def role_tables(tables, which):
    # Reorder row/column roles, with the six independently indexed tables.
    T = [dict() for _ in range(6)]
    for j in range(6):
        old = tables[j]
        for (x,y),z in old.items():
            if j < 3:
                T[(j-which)%3][x,y] = z
            else:
                r = (x,y,z)
                T[j][r[which],r[(which+1)%3]] = r[(which+2)%3]
    # The caller converts this row-then-column order to F,G,H,K,L,M.
    return T


def transfer(tables, n, restrict=False):
    F,G,H,K,L,M = tables
    (F1,F2),(G1,G2),(H1,H2),(K1,K2),(L1,L2),(M1,M2) = map(inverses,tables)
    valid = successful(tables)
    if restrict:
        valid = [V for V in valid if rng.randrange(3)]
    totals["systems"] += 1
    totals["successes"] += len(valid)
    groups = defaultdict(dict)
    source = defaultdict(dict)
    for V in valid:
        a,b,A,c,d,B,C,D,z = V
        assert (c,d) not in groups[C,D]
        groups[C,D][c,d] = V
    for (C,D), slots in groups.items():
        # Direct codegree test without using the reconstruction inverses.
        row, col = defaultdict(dict), defaultdict(dict)
        for (c,d), V in slots.items():
            row[c][V[5]] = V
            col[d][V[5]] = V
        for (c,d), V in slots.items():
            a,b,A,_,_,B,_,_,z = V
            for bnew in (row[c].keys() & col[d].keys()) - {B}:
                X,Y = col[d][bnew], row[c][bnew]
                idx = c,d,bnew
                ap,bp,Ap = X[0],Y[1],X[2]
                assert Y[2] == Ap and X[1] == b and Y[0] == a
                assert X[3] == G1[d,bnew] and Y[4] == G2[c,bnew]
                assert H1[G1[d,bnew],H[a,c]] == ap
                assert K1[G2[c,bnew],K[b,d]] == bp
                assert L1[bnew,L[A,B]] == Ap
                assert (a,A) not in source[idx]
                source[idx][a,A] = b,ap,bp,Ap
                totals["recombinations"] += 1
    assert len(source) <= n**3
    shadow = {(a,A): b for (a,b),A in F.items()}
    Q = profiles(shadow)
    m = {lam: Counter(T.values()) for lam,T in Q.items()}
    occurrences, loads = Counter(), Counter()
    for idx, S in source.items():
        f = {a:ap for (a,A),(b,ap,bp,Ap) in S.items()}
        h = {b:bp for (a,A),(b,ap,bp,Ap) in S.items()}
        g = {A:Ap for (a,A),(b,ap,bp,Ap) in S.items()}
        for fun in (f,h,g):
            assert len(set(fun.values())) == len(fun)
        loads.update(g.items())
        for (a0,A0), (_,p0,_,Z0) in S.items():
            lam = (a0,p0),(A0,Z0)
            local = Counter()
            for (a,A),(b,p,e,Z) in S.items():
                if (a0,A) not in S or (a,A0) not in S:
                    continue
                assert (p,e,Z) == (f[a],h[b],g[A])
                key = (a,p),(A,Z)
                assert Q[lam][key] == (b,e)
                occurrences[lam,key] += 1
                local[b,e] += 1
            assert len(local) <= n and not (local-m[lam])
    assert max(loads.values(), default=0) <= n*n
    assert max(occurrences.values(), default=0) <= n*n
    for j in range(1,n+1):
        loss = sum(w for (a,k),w in occurrences.items() if m[a][Q[a][k]] < j)
        assert loss <= (j-1)*n**6
    totals["reboxed"] += sum(occurrences.values())


def mixed():
    for n in range(2,7):
        V = list(range(n))
        # Six independently thinned tables, with a different reindexing at
        # each of the nine positions. Some trials also disturb a whole role.
        for trial in range(8):
            maps = [rng.sample(V,n) for _ in range(9)]
            raw = []
            for triple in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8)]:
                x,y,z = [maps[i] for i in triple]
                if trial == 7:
                    z = rng.sample(V,n)
                raw.append({(x[i],y[j]): z[(i+j)%n] for i,j in product(V,repeat=2)
                            if trial == 0 or rng.random() < 0.87})
            for raw_order in (raw,raw[3:]+raw[:3]):
                for which in range(3):
                    R = role_tables(raw_order,which)
                    T = R[0],R[1],R[3],R[4],R[5],R[2]
                    if trial == 0:
                        assert len(successful(T)) == n**4
                    transfer(T,n,trial % 2 == 1)


def subdivision(n):
    # K3,3 with paths 00 and 11 subdivided twice each. A chord connects
    # their first and last new nodes. The remaining two new nodes connect
    # to a single exterior node having a private variable.
    # Choose values r (chord), s (exterior private), t (one exterior wire).
    # All equations are sums of the three incident values equal to zero.
    mod = range(n)
    T = {(a,b): (-a-b)%n for a,b in product(mod,repeat=2)}
    full = 0
    for r,s,t in product(mod,repeat=3):
        q = T[s,t]
        perms = []
        for left,right in ((r,t),(q,r)):
            perm = {x:T[T[x,left],right] for x in mod}
            assert len(set(perm.values())) == n
            perms.append(perm)
        U = {(x,y):T[perms[0][x],y] for x,y in product(mod,repeat=2)}
        V = {(x,y):T[x,perms[1][y]] for x,y in product(mod,repeat=2)}
        reduced = successful((T,T,U,V,T,T))
        direct = []
        for a,b,c,d in product(mod,repeat=4):
            a1,d1 = T[a,r],T[d,q]
            a2,d2 = T[a1,t],T[d1,r]
            A,B,C,D = T[a,b],T[c,d],T[a2,c],T[b,d2]
            if T[A,B] == T[C,D]:
                direct.append((a,b,A,c,d,B,C,D,T[C,D]))
        assert direct == reduced
        assert len(direct) <= n**4
        totals["outside_choices"] += 1
        full += len(direct)
    totals["subdivision_assignments"] += full
    # e=11, v=17, three exterior choices. The contraction is exact.
    assert 0 < full <= n**7


def group_double(H,mul,inv):
    n = len(H)
    T = {}
    for x,y in product(H,repeat=2):
        T[x,y] = mul(y,x)+n
        T[x+n,y] = mul(inv(y),x)
        T[x,y+n] = mul(x,inv(y))
        T[x+n,y+n] = mul(x,y)+n
    U,V = inverses(T)
    assert len(T) == (2*n)**2
    for a,b in product(H,repeat=2):
        cells = []
        for t in H:
            s,r,c = mul(a,inv(t)),mul(t,b),mul(a,b)
            assert T[a+n,s] == T[r,b+n] == t
            assert T[r,s] == T[a+n,b+n] == c+n
            cells.append(((a+n,s,t),(r,b+n,t),(r,s,c+n)))
            totals["mixed_intercalates"] += 1
        for one,two in combinations(cells,2):
            F = one+two
            assert sum(len(set(part)) for part in zip(*F)) == 9
            assert all(sum(sum(x==y for x,y in zip(A,B)) for B in F) == 6 for A in F)
            totals["mixed_prisms"] += 1

    # Count every grid by its ordered intersection array.
    F,G,H1,K = T,U,T,U
    # With row-label inputs L maps (z,x) to the label at x,z, M maps (v,y) likewise.
    L = M = {(z,x):y for (x,y),z in T.items()}
    all_grids = mono = 0
    for p,s,z,b,t,x,v,y,e in successful((F,G,H1,K,L,M)):
        if len({x,y,p}) < 3 or len({b,s,e}) < 3 or len({z,t,v}) < 3:
            continue
        all_grids += 1
        if x//n == p//n == y//n:
            assert b//n == s//n == e//n and z//n == t//n == v//n
            mono += 1
    commute = sum(mul(a,b)==mul(b,a) for a,b in product(H,repeat=2))
    assert mono == 4*n*n*(commute-n-2*(n-1))
    totals["ordered_grids"] += all_grids
    totals["ordered_monochrome_grids"] += mono

    # Exact counts of all monochromatic six-sets. Split each colour into
    # its two blocks, combine only the shared-row masks across blocks.
    counts = []
    for side in range(2):
        def hist(block):
            edges = [(1<<(x%n), 1<<(y%n), 1<<(z%n)) for (x,y),z in T.items()
                     if x//n == side and y//n == block]
            pop = [bin(i).count("1") for i in range(1<<n)]
            A = [Counter() for _ in range(7)]
            for k in range(7):
                for P in combinations(edges,k):
                    r = c = w = 0
                    for i,j,l in P:
                        r |= i
                        c |= j
                        w |= l
                    if pop[r]+pop[c]+pop[w] <= 9:
                        A[k][r,pop[c]+pop[w]] += 1
            return A
        A,B = hist(0),hist(1)
        total = sum(v*w for k in range(7) for (a,x),v in A[k].items()
                    for (b,y),w in B[6-k].items() if bin(a|b).count("1")+x+y <= 9)
        counts.append(total)
    assert counts[0] == counts[1]
    totals["six_subsets"] += 2*comb(2*n*n,6)
    print("order, cp numerator, grids, monochrome grids, N6 per colour:",
          2*n,commute,all_grids//6,mono//6,counts)


if __name__ == "__main__":
    mixed()
    for n in range(2,6):
        subdivision(n)
    for n in (2,3,4):
        group_double(range(n),lambda i,j:(i+j)%n,lambda i:(-i)%n)
    group = list(permutations(range(3)))
    group_double(range(6),lambda i,j:group.index(tuple(group[i][a] for a in group[j])),
                 lambda i:group.index(tuple(group[i].index(a) for a in range(3))))
    print(dict(totals))
