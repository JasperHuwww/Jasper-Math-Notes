"""Independent completion test after fixing the first matching on a sign board."""
from itertools import product, permutations, combinations
from collections import Counter

reps12 = [
    (0,1,2,4,8,9,7,11,5,10,3,6),
    (0,1,2,4,10,9,7,8,5,6,11,3),
    (0,1,2,4,11,8,7,6,5,9,3,10),
    (0,1,2,6,4,9,3,11,7,10,5,8),
    (0,1,2,6,4,9,7,11,5,10,3,8),
    (0,1,2,10,4,8,3,6,11,5,9,7),
    (0,1,2,10,4,8,7,6,11,5,3,9),
    (0,1,2,10,8,9,7,11,5,6,3,4),
    (0,1,4,5,10,9,11,2,6,3,7,8)]
masks = (0,126,910,3222,3370,1874,2786,3660,2868,1508,1720,2520)
H12 = [[1-2*(m>>j&1) for j in range(12)] for m in masks]
H8 = [[(-1)**bin(i&j).count("1") for j in range(8)] for i in range(8)]
stats = Counter()


def defects(H,p):
    n = len(H)
    return [(i,j,H[i][p[j]]*H[j][p[j]]) for i,j in combinations(range(n),2)
            if H[i][p[j]]*H[j][p[j]] == H[j][p[i]]*H[i][p[i]]]


def eight():
    # Normalized row set with two balanced rows first.
    I = range(8)
    rows = [H8[i] for i in (0,1,2)]
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    L = [v for v in product((1,-1), repeat=8)
         if v[0]==1 and all(not dot(v,r) for r in rows)]
    found = {frozenset(c) for c in combinations(L,5)
             if all(not dot(u,v) for u,v in combinations(c,2))}
    assert found == {frozenset(tuple(r[p[i]] for i in I) for r in H8[3:])
                     for p in permutations(I) if p[0]==0 and
                     all(r[p[i]]==r[i] for r in rows for i in I)}
    # Find stabilizing permutations directly.
    sym = []
    for c in permutations(I):
        if c[0]: break
        L = [[r[i] for i in c] for r in H8]
        if all(r in H8 for r in L):
            sym.append(([L.index(r) for r in H8],c))
    cand = set()
    for p in permutations(I):
        if p[0]: break
        E = defects(H8,p)
        d = Counter(i for x,y,_ in E for i in (x,y))
        if not d or d[0] or set(d.values())!={2}: continue
        if not any(all(a[x]!=a[y] for x,y,_ in E)
                   for a in product((1,-1),repeat=8)): continue
        cand.add(p)
    reps = []
    while cand:
        p = min(cand)
        reps.append(p)
        for r,c in sym:
            q = [None]*8
            for i in I:
                q[r[i]] = c[p[i]]
            assert all(H8[i][j]==H8[r[i]][c[j]] for i in I for j in I)
            cand.discard(tuple(q))
    print("order 8",len(found),"normalized families",len(sym),"symmetries",reps)
    return reps


def switches(H,p):
    # The first matching becomes diagonal. Its first sign is positive.
    n = len(H)
    I = range(n)
    E = defects(H,p)
    def possibilities(u):
        s = [0]*n
        for i,j,w in E:
            s[i] += w*u[j]
            s[j] += w*u[i]
        return not any(s)
    masks = [(1,)+u for u in product((1,-1),repeat=n-1)]
    R = [u for u in masks if possibilities(u)]
    for a in masks:
        if any(a[i]==a[j] for i,j,w in E):continue
        for u in R:
            yield [[u[i]*u[j]*a[j]*H[i][p[j]]*H[j][p[j]] for j in I] for i in I]


def test(F):
    n = len(F)
    I = range(n)
    d = [F[i][i] for i in I]
    row = list(map(sum,F))
    col = list(map(sum,zip(*F)))
    stages = []
    # At (i,j) and (t,u) use the ordinary matching comparison, and
    # compare the new symbol with the diagonal in each other orientation.
    def local(i,j,t,u):
        a,b = F[i][j],F[t][u]
        if a==b and F[i][u]==F[t][j]:return False
        if u==i:
            if a==d[i] and b==d[j]:return False
            if b==d[i] and a==d[t]:return False
        if j==t:
            if b==d[t] and a==d[u]:return False
            if a==d[t] and b==d[i]:return False
        return True

    def answers(r):
        P = [-1]*n
        def rec(pool):
            if not pool:
                a = [F[i][P[i]] for i in I]
                if sum(x*y for x,y in zip(a,d)):return
                if sum(a[i]*d[P[i]] for i in I):return
                for i in I:
                    if sum(F[i][P[j]]*a[j] for j in I)+a[i]*col[P[i]]!=2:return
                    if sum(F[j][P[i]]*a[j] for j in I)+a[i]*row[i]!=2:return
                yield tuple(P)
                return
            i = min(pool,key=lambda i:len(pool[i]))
            for j in pool[i]:
                new = {}
                for t,L in pool.items():
                    if t==i: continue
                    V = [u for u in L if u!=j and local(i,j,t,u)]
                    if not V: break
                    new[t] = V
                else:
                    P[i] = j
                    yield from rec(new)
        return list(rec({i:([r] if not i else [j for j in I if j!=i]) for i in I}))

    def pair(P,Q):
        if any(i==j for i,j in zip(P,Q)): return False
        a = [F[i][P[i]] for i in I]
        b = [F[i][Q[i]] for i in I]
        for j in I:
            i,t = P.index(j),Q.index(j)
            if a[i]==b[i] and b[t]==a[P.index(Q[i])]:return False
            if a[i]==b[t] and b[i]==a[t]:return False
        return True

    for r in range(1,n):
        L = answers(r)
        if not L: return
        stages.append(L)
    stats["all columns"] += 1
    def cover(rest,chosen):
        if not rest:
            yield chosen
            return
        L,*R = rest
        for p in L:
            if all(pair(p,q) for q in chosen):
                yield from cover(R,chosen+[p])
    for C in cover(sorted(stages,key=len),[tuple(I)]):
        stats["covers"] += 1
        if stats["covers"] == 1:print("example",F,C)
        T = {(i,p[i],z):F[i][p[i]] for z,p in enumerate(C) for i in I}
        for a,b,c in permutations(range(3)):
            V = {(p[b],p[c]):v for p,v in T.items()}
            assert len(V)==n*n
            for s in I:
                for p,q in combinations([p for p in T if p[a]==s],2):
                    assert T[p]!=T[q] or V[p[b],q[c]]!=V[q[b],p[c]]
        profile=[]
        for i in I[:3]:
            j,k=(i+1)%3,(i+2)%3
            L = {(p[j],p[k]):v for p,v in T.items()}
            H = [[L[x,y] for y in I] for x in I]
            ds = [abs(sum(v for p,v in T.items() if p[i]==s)) for s in I]
            P = [{p[j]:p[k] for p in T if p[i]==s} for s in I]
            e = [len(defects(H,P[s])) for s in I]
            profile.append(tuple(sorted(zip(ds,e))))
        stats[tuple(sorted(profile))]+=1
        assert n==8


if __name__=="__main__":
    for H,reps in ((H8,eight()),(H12,reps12)):
        stats.clear()
        for p in reps:
            for F in switches(H,p):
                stats["trials"] += 1
                test(F)
        print(len(H),dict(stats))
