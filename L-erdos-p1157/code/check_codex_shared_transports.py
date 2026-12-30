"""Finite accounting for shared-transports and local-cube-loads."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157325)
stats = Counter()


def load(R):
    return max((max(Counter(e[:s]+e[s+1:] for e in R).values(), default=0)
                for s in range(3)), default=0)


def words(E, U, V, a, b):
    # The first row and first column give the seed. Return all actual roots.
    Q = defaultdict(list)
    for X in product(U, repeat=a):
        for Z in product(V, repeat=b):
            w = tuple(E.get((x,z)) for x in X for z in Z)
            if None not in w:
                Q[w].append((X,Z))
    return Q


def cubes(E, U, V):
    q = words(E, U, V, 2, 2)
    C = Counter()
    for w,rects in q.items():
        for X,Z in rects:
            C[X[0],Z[0]] += len(rects)
    return C


def maps(E, n):
    # List of positive moves indexed by a pair of anchor cells.
    I = range(n)
    X = {(s,z):x for (x,z),s in E.items()}
    Z = {(s,x):z for (x,z),s in E.items()}
    assert len(X)==len(E)==len(Z)
    L = []
    hits = Counter()
    for (u,v),(up,vp) in product(E, repeat=2):
        if E[u,v]!=E[up,vp]:
            continue
        r = {x:X[E[x,v],vp] for x in I if (E.get((x,v)),vp) in X}
        t = {z:Z[E[u,z],up] for z in I if (E.get((u,z)),up) in Z}
        hits.update(('x',x,xp) for x,xp in r.items())
        hits.update(('z',z,zp) for z,zp in t.items())
        L.append({(x,z):(r[x],t[z]) for x,z in E if x in r and z in t
                  and E.get((r[x],t[z]))==E[x,z]})
    assert len(L)<=n**3 and max(hits.values(),default=0)<=n*n
    stats["anchor indices"]+=len(L)
    return L


def switches(E, n, L, C):
    # Test the amplification step (6) even with arbitrary wrong signs.
    u = list(range(n))
    v = list(range(n))
    c = {e:rng.choice([-1,1]) for e in E}
    for t in (1,-1):
        for _ in range(3):
            rng.shuffle(u)
            rng.shuffle(v)
            M = {e:(u[x],v[z]) if t==1 else (u[z],v[x])
                 for e in E for x,z in [e]}
            A = {e:w for e,w in M.items() if E[e]==E.get(w) and c[w]!=t*c[e]}
            arc = Counter()
            lhs = rhs = 0
            for P in L:
                for e in A.keys() & P.keys():
                    f = P[e]
                    arc[A[e],f]+=1
                    lhs += 1
                    rhs += int(c[e]!=c[f])+int(t*c[A[e]]!=c[f])
            assert lhs==rhs==sum(C[e] for e in A)
            assert max(arc.values(),default=0)<=n*n
            stats["charged violations"]+=lhs


def local(E, n, L, C, a, b, qE):
    I = range(n)
    U,V,S = [rng.sample(list(I),rng.randrange(1,n+1)) for _ in range(3)]
    A = {(x,z):s for (x,z),s in E.items()
         if x in U and z in V and s in S and rng.random()<.92}
    if not A:
        return
    qA = words(A, U, V, a, b)
    v,ell = a+b,a*b
    P = sum(C[e] for e in A)
    e_sum = 0
    M = 0
    for w,Rs in qA.items():
        for X,Z in Rs:
            H = sum(all((x,z) in W for x in X for z in Z) for W in L)
            assert H<=n*n*len(qE[w])
            if len(set(w))<ell:
                stats["repeated words"]+=1
            e_sum+=H
        M += len(Rs)*len(qE[w])
    assert P**ell<=e_sum*(n**3)**(ell-1)*len(U)**(ell-a)*len(V)**(ell-b)
    assert e_sum<=M*n*n
    assert sum(len(R) for w,R in qE.items() if set(w)<=set(S))<=n*len(S)**(v-1)
    m = max(map(len,[U,V,S]))
    # d=P/(n^3 m^2), retain at thresholds d^ell/4 in each scale.
    den = (n**3*m*m)**ell
    good = sum(len(Rs)*len(qE[w]) for w,Rs in qA.items()
               if len(Rs)*4*den>=P**ell*m and len(qE[w])*4*den>=P**ell*n)
    assert 2*den*good>=P**ell*m**v*n
    if a==b==2:
        N = sum(len(R)**2 for R in qA.values())
        assert N*n**24*len(U)**4*len(V)**4*len(S)**3>=P**8
        stats["unequal side tests"]+=1
        stats["strict local orders"]+=int(m<n)
    stats["joint thresholds"]+=1


def shared(E, n, qE, a, b):
    # A finite transport family with actual maps at active points.
    I = range(n)
    H = {(x,s):z for (x,z),s in E.items()}
    J = {(z,s):x for (x,z),s in E.items()}
    for h,x in product(I,repeat=2):
        H.setdefault((x,h),rng.randrange(n))
        J.setdefault((x,h),rng.randrange(n))
    # Arbitrary incidence deletion. No assumption on the actual swap errors.
    D = {(x,z,h) for x,z in E for h in I if h!=E[x,z] and rng.random()<.83}
    T = {(J[z,h],E[x,z],H[x,h]) for x,z,h in D}
    K = max(1,load({(x,h,H[x,h]) for x,z,h in D}),
            load({(J[z,h],h,z) for x,z,h in D}),load(T))
    # Check arc membership for positive and negative lifts through T.
    src = defaultdict(list)
    for x,z,h in D:
        src[J[z,h],E[x,z],H[x,h]].append((x,z,h))
    for sign in (-1,1):
        p,q = list(I),list(I)
        if sign==-1:
            rng.shuffle(p)
            rng.shuffle(q)
        A = Counter()
        for (y,s,t),P in src.items():
            dest = (p[y],s,q[t]) if sign==1 else (p[t],s,q[y])
            for (x,z,h),(xp,zp,hp) in product(P,src.get(dest,())):
                A[x,z,xp,zp]+=1
        assert max(A.values(),default=0)<=K*n
        stats["lifted arcs"]+=sum(A.values())
    bins = defaultdict(lambda:defaultdict(list))
    for w,Rs in qE.items():
        u = w[:b]+tuple(w[j*b] for j in range(1,a))
        for X,Z in Rs:
            for h in I:
                if all((x,z,h) in D for x in X for z in Z):
                    key = (w, tuple(H[x,h] for x in X),tuple(J[z,h] for z in Z))
                    bins[u][key].append((X,Z,h))
    for u,B in bins.items():
        assert len(B)<=n*K**(a*b)
        roots = defaultdict(Counter)
        for (w,_,__),P in B.items():
            assert max(Counter(h for X,Z,h in P).values())<=K
            for j in range(a+b):
                assert max(Counter((X+Z)[j] for X,Z,h in P).values())<=K
            roots[w].update(X[0] for X,Z,h in P)
            stats["common images"]+=1
            stats["multi-source images"]+=int(len(P)>1)
        for r in range(1,n+1):
            assert sum(len(p) for p in B.values() if len(p)<=r)<=r*n*K**(a*b)
            assert r*sum(max(C.values())>=r for C in roots.values())<=n*K**(a*b+1)
            stats["root list tests"]+=1


def board(n, kind, density):
    I = range(n)
    if kind=='S3':
        group = list(permutations(range(3)))
        def op(x,z):
            return group.index(tuple(group[x][i] for i in group[z]))
    elif kind=='xor':
        def op(x,z):
            return x^z
    else:
        def op(x,z):
            return (x+z)%n
    T = [(x,z,op(x,z)) for x,z in product(I,repeat=2) if rng.random()<density]
    E = {(x,z):s for x,z,s in T}
    L = maps(E,n)
    C = cubes(E,I,I)
    assert C==Counter(e for P in L for e in P)
    for i,j,k in permutations(range(3)):
        F = {(p[i],p[j]):p[k] for p in T}
        A = cubes(F,I,I)
        assert all(A[p[i],p[j]]==C[p[0],p[1]] for p in T)
        stats["axis comparisons"]+=len(T)
    switches(E,n,L,C)
    for a,b in [(2,2),(2,3)]:
        Q = words(E,I,I,a,b)
        shared(E,n,Q,a,b)
        for _ in range(22):
            local(E,n,L,C,a,b,Q)
    stats["boards"]+=1


if __name__=="__main__":
    for n,kind in [(3,'cyc'),(4,'xor'),(5,'cyc'),(6,'S3')]:
        for density in [1,.93,.82,.63]:
            for _ in range(2):
                board(n,kind,density)
    print(dict(stats))
