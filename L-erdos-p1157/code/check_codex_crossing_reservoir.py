"""Finite tests for exact coverage and the common three-cycle product.

These small examples use a compressed bank and elementary switches to make
a valid triangle partition. They do not sample the uniform law of large graphs.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random

rng = Random(108254)
stats = Counter()


def valid(M):
    return not any(s == t and (x,v) in M and (u,y) in M
                   for ((x,y),s),((u,v),t) in combinations(M.items(),2))


def genuine(M):
    edges = [(*e,s) for e,s in M.items()]
    hits = set()
    for S in combinations(edges,4):
        if sum(len(set(z)) for z in zip(*S)) <= 7:
            hits.add(frozenset(S))
    return hits


def groups(M, col):
    R = {(x,s):y for (x,y),s in M.items()}
    C = {(y,s):x for (x,y),s in M.items()}
    assert len(R)==len(M)==len(C)
    Z = set(M.values())
    out = defaultdict(list)
    for (x,y),t in M.items():
        for s in Z:
            if s==t or (x,s) not in R or (y,s) not in C:
                continue
            p = (x,R[x,s],s)
            r = (C[y,s],y,s)
            q = (x,y,t)
            pair = frozenset([r if col else p,q])
            out[pair].append((p,r,q))
    return tuple(out.values())


def schedule(M, col):
    jobs = groups(M,col)
    ids = []
    for job in jobs:
        assert len(job) in (1,2)
        sites = set()
        for p,r,q in job:
            target = (r[0],p[1])
            assert target not in M
            sites.update([p,r,q,target])
        for bag,done in ids:
            if not sites.intersection(done):
                done.update(sites)
                bag.extend(job)
                break
        else:
            ids.append((list(job),set(sites)))
    return [bag for bag,done in ids]


def find_returns(M, good):
    rows = {(x,s):(x,y) for (x,y),s in M.items()}
    cols = {(y,s):(x,y) for (x,y),s in M.items()}
    U,V = {},{}
    for (x,y),s in good.items():
        U[rows[x,s]] = (x,y)
        V[x,y] = cols[y,s]
    out = []
    for i,W in enumerate((U,V)):
        hits = []
        for p,q in W.items():
            if p<q and W.get(q)==p:
                t,u = M[p],M[q]
                a,b = (cols[p[1],u],cols[q[1],t]) if i==0 else (rows[p[0],u],rows[q[0],t])
                hits.append(frozenset((*e,M[e]) for e in [p,q,a,b]))
        out.append(hits)
    return out


def lift(M,n,bag,repeat=18):
    # Every permutation of the symbol names here is a cyclic translation.
    m = repeat*n
    blocks = {(n*i+x,n*i+y):(s+i)%n for i in range(m) for (x,y),s in M.items()}
    by_s = defaultdict(list)
    for a,s in blocks.items():
        by_s[s].append(a)
    A,B = {},{}
    for s,arms in by_s.items():
        d = len(arms)
        assert d == repeat*len(M)
        def allowed(a,b):
            return a[0]//n != b[0]//n and all(z not in A and z not in B
                    for z in ((a[0],b[1]),(b[0],a[1])))
        cycles = []
        pins = [(p[:2],r[:2]) for p,r,q in bag if p[2]==s]
        used = set(z for pair in pins for z in pair)
        assert len(used)==2*len(pins)
        for a,b in pins:
            choices = [c for c in arms if c not in used and allowed(a,c) and allowed(b,c)]
            c = rng.choice(choices)
            used.add(c)
            cycles.append((a,b,c))
        rest = [a for a in arms if a not in used]
        rng.shuffle(rest)
        def partners(i):
            return [j for j in range(3*(i//3),3*(i//3)+3) if j!=i]
        for i in range(len(rest)):
            if not all(allowed(rest[i],rest[j]) for j in partners(i)):
                for j in range(len(rest)):
                    if i//3!=j//3 and all(allowed(rest[i],rest[t]) for t in partners(j)) and all(
                            allowed(rest[j],rest[t]) for t in partners(i)):
                        rest[i],rest[j]=rest[j],rest[i]
                        stats["switches"] += 1
                        break
                else:
                    raise AssertionError("small bank failed")
        cycles.extend(tuple(rest[k:k+3]) for k in range(0,len(rest),3))
        TA,TB = {},{}
        for cyc in cycles:
            for i,(x,y) in enumerate(cyc):
                for out,T,j in [(A,TA,1),(B,TB,-1)]:
                    z = cyc[(i+j)%3][1]
                    assert (x,z) not in A and (x,z) not in B
                    out[x,z] = s
                    T[x] = z
        IA,IB = {y:x for x,y in TA.items()},{y:x for x,y in TB.items()}
        assert len(IA)==len(IB)==d
        for x,y in arms:
            assert TA[IB[TA[x]]] == y == TB[IA[TB[x]]]
            stats["product entries"] += 1
    assert not set(B).intersection(blocks)
    intr = [{z:s for z,s in X.items() if z[0]//n==z[1]//n} for X in [A,B]]
    assert intr[0] == {q[:2]:p[2] for p,r,q in bag}
    assert intr[1] == {(r[0],p[1]):p[2] for p,r,q in bag}
    stats["full lifted systems"] += 1
    return blocks,A,B


def check(M,n,lifting=False):
    assert valid(M)
    want = genuine(M)
    got = []
    sets = []
    for col in (False,True):
        T = []
        for bag in schedule(M,col):
            if lifting:
                lift(M,n,bag)
            good = {q[:2]:p[2] for p,r,q in bag}
            assert len(good)==len(bag)
            T.extend((x,y,s) for (x,y),s in good.items())
            hits = find_returns(M,good)
            assert not hits[1-col]
            got.extend(hits[col])
            stats["query systems"] += 1
        assert len(T)==len(set(T))
        sets.append(set(T))
    assert sets[0]==sets[1]
    assert set(got)==want and len(got)==len(want)
    stats["original boards"] += 1
    stats["false triangles"] += len(sets[0])
    stats["unordered witnesses"] += len(want)


def negative():
    # The two requests may be separated by a partition that ignores pairing.
    M = {(0,0):0,(0,1):1,(1,1):0,(2,0):1}
    check(M,3,True)
    check({(y,x):s for (x,y),s in M.items()},3,True)
    T = [r for job in groups(M,False) for r in job]
    assert len(genuine(M))==1 and len(T)==2
    for p,r,q in T:
        assert find_returns(M,{q[:2]:p[2]}) == [[],[]]
        stats["split controls"] += 1


def five():
    # At full incidence test column and row insertion as separate operations.
    n=8
    for col in (0,1):
        for s,t,x in product(range(n),repeat=3):
            if s==t:
                continue
            def slots(r,par):
                a = x if not col else (r-x)%n
                b = (r-(par-x))%n if not col else (par-x)%n
                I = (b,a) if col else (a,b)
                for rem in permutations(sorted(set(range(n))-set(I)),3):
                    u = I+rem
                    yield {(d,u[i],(r-u[(i+d)%5])%n) for i in range(5) for d in range(5)}
            first,second = next((R,S) for R in slots(s,t) for S in slots(t,s) if S.isdisjoint(R))
            assert len(first | second) == 50
            stats["paired five-cycle insertions"] += 1


if __name__=="__main__":
    negative()
    five()
    d = (0,1,3)
    check({((s+d[(i+1)%3])%7,(s+d[i]+d[(i+1)%3])%7):s
           for s in range(7) for i in range(3)},7,True)
    for n in range(3,8):
        for trial in range(25):
            M = {}
            rows,cols = set(),set()
            L = list(product(range(n), repeat=3))
            rng.shuffle(L)
            for x,y,s in L:
                if (x,y) in M or (x,s) in rows or (y,s) in cols:
                    continue
                if any(t==s and (u,y) in M and (x,v) in M for (u,v),t in M.items()):
                    continue
                M[x,y]=s
                if not valid(M):
                    del M[x,y]
                    continue
                rows.add((x,s))
                cols.add((y,s))
            check(M,n,trial==0)
    print(dict(stats))
