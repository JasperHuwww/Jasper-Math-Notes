"""Exact path, projection and probe accounting. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random


def case(n, E, rng, stats, maxlen):
    R = range(n)
    P = [{x:z for x,i,z in E if i == j} for j in R]
    T = [{z:x for x,z in P[j].items()} for j in R]
    J = {(x,z):i for x,i,z in E}
    assert sum(map(len,P)) == sum(map(len,T)) == len(E) == len(J)
    D = [{j for j in R if rng.randrange(4)} for _ in R]
    U = {(x,z):rng.randrange(-3,4) for x,z in product(R,repeat=2)}
    S = {j for j in R if rng.randrange(5)}

    def left(e,x,a):
        return U[a,P[e][x]] if x in P[e] else 0

    def right(e,u,v):
        return U[T[e][v],u] if v in T[e] else 0

    # Check the square with independent starting pairs and a common letter.
    for j,e in product(S,R):
        C = [(left(e,x,a),right(e,P[j][x],P[j][a]))
             for x,a in product(P[j], repeat=2)]
        val = sum(v*w for v,w in C)
        norm = sum(v*v for v,w in C)  # includes domains where the other slot is zero
        assert val**2 == sum(v*r*w*s for v,w in C for r,s in C)
        assert norm == sum(U[a,z]**2 for a in P[j] for z in T[e] if T[e][z] in P[j])
        active = [(left(e,x,a),right(e,P[j][x],P[j][a]))
                  for x,a in product(P[j],repeat=2) if x in P[e] and P[j][a] in T[e]]
        rect = sum(U[a,z]**2 for a in P[j] if P[j][a] in T[e]
                   for z in T[e] if T[e][z] in P[j])
        assert rect == sum(v*v for v,w in active)
        assert (rect+val)**2 <= rect * sum((v+w)**2 for v,w in active)
        stats["square"] += 1
        stats["nonzero square"] += (val != 0)

    # Propagate the same two-track walk in both the raw and marked matrices.
    def step(A, letters, fwd):
        B = Counter()
        for (start, (x,r)),m in A.items():
            for j in letters:
                M = P[j] if fwd else T[j]
                if x in M and r in M:
                    B[start,(M[x],M[r])] += m
        return B

    paths = [((), ((y,r),)) for y,r in product(R,repeat=2)]
    A = Counter({(a,a):1 for _,(a,) in paths})
    B = [A.copy() for e in R]
    for l in range(1,maxlen+1):
        maps = P if l%2 else T
        paths = [(word+(j,),vs+((M[vs[-1][0]],M[vs[-1][1]]),))
                 for word,vs in paths for j,M in enumerate(maps)
                 if vs[-1][0] in M and vs[-1][1] in M]
        A = step(A,R,l%2)
        B = [step(B[e],D[e],l%2) for e in R]
        assert A == Counter((vs[0],vs[-1]) for word,vs in paths)
        stats["paths"] += len(paths)
        stats["lengths"] += 1
        atom = [set(),set()]
        keys = set()
        errors = [Counter() for _ in range(l)]
        lights = 0
        coeff = n**max(l-2,0)
        sampled = Counter()
        for word,vs in paths:
            (y,r),(x,a) = vs[0],vs[-1]
            prefix = word[:-1]
            fixed,out = (a,x) if l%2 else (x,a)
            last = J[vs[-2][1],fixed] if l%2 else J[fixed,vs[-2][0]]
            assert last == word[-1]
            key = (fixed,y,r,prefix)
            assert key not in keys
            keys.add(key)
            for i,h in enumerate((y,r)):
                key = (fixed,h,prefix,out)
                assert key not in atom[i]
                atom[i].add(key)
            # One selected sublist, using its own multiplicities.
            if rng.randrange(5):
                sampled[fixed,y,r,out] += 1
            for i in range(l+1):
                X,Z = vs[i]
                if i%2:
                    assert T[word[i-1]][Z] == vs[i-1][1]
                    assert J[vs[i-1][1],Z] == word[i-1]
                elif i:
                    assert P[word[i-1]][X] == vs[i-1][0]
                    assert J[X,vs[i-1][0]] == word[i-1]
            count = A[vs[0],vs[-1]]
            for e in R:
                if not all(j in D[e] for j in word):
                    continue
                lights += (count <= 3*coeff)
                if not all((a in T[e] if i%2 else x in P[e])
                           for i,(x,a) in enumerate(vs)):
                    continue
                values = [(right if i%2 else left)(e,*pair) for i,pair in enumerate(vs)]
                chain = 0
                for i,j in enumerate(word):
                    row = vs[i+i%2][0]
                    sym = vs[i+1-i%2][1]
                    assert values[i]+values[i+1] == U[T[j][sym],P[e][row]]+U[T[e][sym],P[j][row]]
                    chain = values[i]+values[i+1]-chain
                    errors[i][row,sym,j,e] += 1
                assert chain == values[-1]-(-1)**l*values[0]
                stats["active"] += 1
                stats["nonzero errors"] += (chain != 0)
        assert max(sampled.values(),default=0) <= n**(l-1)
        for k,m in sampled.items():
            fixed,y,r,out = k
            assert m <= A[(y,r),(out,fixed) if l%2 else (fixed,out)]
        assert all(max(c.values(),default=0)<=n**(l-1) for c in errors)
        assert lights == sum(m for b in B for k,m in b.items() if A[k] <= 3*coeff)
        for c in (1,2):
            small = sum(m for b in B for m in b.values() if m<=c*coeff)
            heavy = sum(1 for m in A.values() if m>3*coeff)
            assert small <= lights+n*c*coeff*heavy
            stats["splits"] += 1


def marked(n, rng, stats):
    R = range(n)
    xs,ys,zs = (rng.sample(list(R),n) for _ in range(3))
    M = [{x:zs[(xs[x]+ys[j])%n] for x in R if rng.randrange(7)<5} for j in R]
    T = [{z:x for x,z in m.items()} for m in M]
    G = {(x,z) for m in M for x,z in m.items()}
    J = {j for j in R if rng.randrange(6)}
    I = {e for e in R if rng.randrange(5)}
    mark = [(x,a,j) for j in J for x,a in product(M[j],repeat=2) if rng.randrange(6)]
    pairs = list(product(R,repeat=2))
    E = [((x,a),(M[j][x],M[j][a])) for x,a,j in mark]
    assert len(set(E)) == len(E)

    def g(a,z):
        return 2*int((a,z) in G)-1

    U = {(a,z):rng.randrange(-5,6) for a,z in pairs}
    B = Counter((x,a) for x,a,j in mark)
    cost = unmask = cut = act = 0
    for (x,a),(u,v) in E:
        for e in I:
            if x not in M[e]:
                continue
            z = M[e][x]
            unmask += U[a,z]*g(a,z)
            cut += (2*int(v in T[e])-1)*U[a,z]*g(a,z)
            if v in T[e]:
                cost += U[a,z]*g(T[e][v],u)
                act += U[a,z]*(g(a,z)+g(T[e][v],u))
    assert 2*(act-cost) == unmask+cut
    assert unmask == sum(m*U[a,z]*g(a,z) for (x,a),m in B.items()
                         for e in I for k,z in M[e].items() if x==k)
    stats["signed charge"] += int(bool(cut))
    # Split the path kernel at a fixed prefix, then propagate both summands.
    def extend(C,forward):
        D = Counter()
        for u,v in E:
            if not forward:
                u,v = v,u
            for z in pairs:
                if C[z,u]:
                    D[z,v] += C[z,u]
        return D
    ident = Counter((z,z) for z in pairs)
    powers = [ident]
    for i in range(7):
        powers.append(extend(powers[-1],i%2 == 0))
    for l in range(1,7):
        low = Counter({k:v for k,v in powers[l].items() if n*n*v<=2*n**l})
        high = powers[l]-low
        assert sum(v*v for v in low.values()) <= 2*n**(2*l)
        for k in range(l,7):
            old_hs = sum(v*v for v in low.values())
            old_mass = sum(high.values())
            low = extend(low,k%2 == 0)
            high = extend(high,k%2 == 0)
            assert low+high == powers[k+1]
            assert sum(v*v for v in low.values()) <= n*n*old_hs
            assert sum(high.values()) <= n*old_mass
            stats["propagations"] += 1
            stats["mixed splits"] += int(bool(low) and bool(high))

    # Integer shadows. For (17) charge each product error to a single swap.
    for h in range(1,4):
        for x in R:
            outputs = set()
            for es in product(sorted(I.intersection(j for j in R if x in M[j])),repeat=h):
                zs = tuple(M[e][x] for e in es)
                assert zs not in outputs
                outputs.add(zs)
                for a in R:
                    lhs = deg = err = 0
                    pred = (-1)**h
                    for z in zs:
                        pred *= g(a,z)
                    for j in J:
                        if x not in M[j] or a not in M[j]:
                            continue
                        u,v = M[j][x],M[j][a]
                        if not all(v in T[e] for e in es):
                            continue
                        deg += 1
                        val = 1
                        for z,e in zip(zs,es):
                            val *= g(T[e][v],u)
                            err += abs(g(a,z)+g(T[e][v],u))
                        lhs += val
                    assert abs(lhs-deg*pred)<=err
                    stats["product probes"] += 1
                    stats["defective products"] += int(lhs!=deg*pred)


if __name__ == "__main__":
    rng = Random(1157264)
    cnt = Counter()
    for n in range(3,8):
        R = list(range(n))
        for _ in range(6):
            xs,ys,zs = (rng.sample(R,n) for _ in range(3))
            E = [(x,i,zs[(xs[x]+ys[i])%n]) for x,i in product(R,repeat=2)
                 if rng.randrange(8)<5]
            case(n,E,rng,cnt,6 if n<=5 else 4)
            case(n,[(z,i,x) for x,i,z in E],rng,cnt,5 if n<=5 else 3)
    second = Random(22641157)
    for n in range(3,8):
        for _ in range(6):
            marked(n,second,cnt)
    print(dict(cnt))
