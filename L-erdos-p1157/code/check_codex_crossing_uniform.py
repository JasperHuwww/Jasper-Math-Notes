"""Small independent checks on the shift, layer, profile and return formulas."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import factorial
from random import Random

rng = Random(730901)
count = Counter()


def group():
    # Coordinates a,b,c for the upper right c in UT3(F3).
    G = tuple(product(range(3), repeat=3))
    def mul(g, h):
        a,b,c = g
        x,y,z = h
        return (a+x)%3, (b+y)%3, (c+z+a*y)%3
    def inv(g):
        a,b,c = g
        return (-a)%3, (-b)%3, (a*b-c)%3
    P = [g for g in G if g < inv(g)]
    arcs = Counter(frozenset((i,mul(g,i))) for g in P for i in G)
    assert len(arcs) == 351 and set(arcs.values()) == {1}
    images = list(range(len(G)))
    rng.shuffle(images)
    M = dict(zip(G, images))
    T = {g:{i:M[mul(g,i)] for i in G} for g in G}
    S = {g:{v:i for i,v in t.items()} for g,t in T.items()}
    for a,b,c in product(G, repeat=3):
        j = mul(mul(a,inv(b)),c)
        for i in G:
            assert T[a][S[b][T[c][i]]] == T[j][i]
            count["noncommuting products"] += 1
    for a,b,i in product(G, repeat=3):
        assert S[b][T[a][i]] == mul(mul(inv(b),a),i)
        assert T[b][S[a][M[i]]] == M[mul(mul(b,inv(a)),i)]
        if T[b][S[a][M[i]]] != M[mul(mul(inv(a),b),i)]:
            count["wrong order failures"] += 1
        count["mixed moves"] += 1
    assert count["wrong order failures"] > 0


def pinning():
    # Full pinned counts have falling factorials before diagonal errors.
    for n,k in [(5,3),(6,3),(6,5),(7,5)]:
        for s in range(n):
            M = {i:(i+s)%n for i in range(n)}
            loads = Counter()
            pair = Counter()
            for X in permutations(M,k):
                for i,x in enumerate(X):
                    loads[x] += 1
                    for a in range(1,k):
                        pair[a,x,M[X[(i+a)%k]]] += 1
                count["full copies"] += 1
            assert set(loads.values()) == {k*factorial(n-1)//factorial(n-k)}
            assert set(pair.values()) == {k*factorial(n-2)//factorial(n-k)}
            assert len(pair) == (k-1)*n*(n-1)
            count["pinned entries"] += len(pair)
    # On a partial table first count all extensions allowing collisions
    # outside the pins only across copies. Compare the reversal slot laws.
    for n in range(4,10):
        for trial in range(9):
            F = {(x,y) for x,y in product(range(n),repeat=2) if rng.random()<.77}
            for s in range(n):
                M = {x:(s-x)%n for x in range(n) if (x,(s-x)%n) in F}
                old = Counter()
                new = Counter()
                for x,u,v in permutations(M,3):
                    if all(z in F for z in [(x,M[u]),(u,M[v]),(v,M[x])]):
                        old[x,M[u]] += 1
                        new[u,M[x]] += 1
                sq = 0
                for x,u in permutations(M,2):
                    tmp = [v for v in M if v not in (x,u) and (u,M[v]) in F and (v,M[x]) in F]
                    sq += sum(1 for _ in product(tmp,tmp)) * ((x,M[u]) in F)
                    assert old[x,M[u]] == new[u,M[x]] == len(tmp)*((x,M[u]) in F)
                    count["partial pins"] += 1
                assert sq == sum(a*a for a in old.values())


def layers():
    for H in range(3,6):
        for a,b in product(range(2),repeat=2):
            # Two copies share a site with offsets a and b, respectively.
            both = 0
            first = Counter()
            for z,x,y,u,v in product(range(H),repeat=5):
                m = x <= H-2 and z == x+a and y == x+1
                n = u <= H-2 and z == u+b and v == u+1
                both += m*n
                first[z] += m
                count["shared layer assignments"] += 1
            assert all(first[z] == H**2 * (a<=z<H-1+a) for z in range(H))
            assert Q(H**4*both,H**5) == Q(H-1-abs(a-b),H)
            assert Q(H**2*sum(first.values()),H**5) == 1-Q(1,H)
    # Survival of a set under independent removal, then the joint bound.
    edges = [({0,1},Q(1,4)),({1,2,3},Q(1,5)),({2,3},Q(1,2)),({0,3},Q(1,3))]
    alpha = Q(1,10)
    q = 1-alpha
    V = range(4)
    for mask in range(16):
        S = {i for i in V if mask>>i & 1}
        exact = Q(1)
        rhs = q**len(S)
        pair_weight = Q(0)
        for e,w in edges:
            k = len(e&S)
            if k:
                exact *= 1-alpha*w
                rhs *= (1-alpha*w)**(1-k)
            pair_weight += k*(k-1)//2*w
        for v in S:
            exact *= q
            for e,w in edges:
                if v in e:
                    exact /= 1-alpha*w
        assert exact == rhs
        # exp(u) <= 1/(1-u) for this small u.
        assert rhs <= q**len(S)/(1-2*alpha*pair_weight)
        count["mixed-size survival"] += 1


def cycles(P):
    seen = set()
    for x in P:
        if x not in seen:
            L = []
            y = x
            while y not in seen:
                seen.add(y)
                L.append(y)
                y = P[y]
            assert x == y
            yield L


def completions():
    # A shift is a single three-cycle at each of two labels.
    for n in [3,4,5]:
        for _ in range(800):
            M,A = {},{}
            for s in [0,1]:
                x = rng.sample(range(n),3)
                y = rng.sample(range(n),3)
                for i in range(3):
                    M[x[i],y[i]] = s
                    A[x[i],y[(i+1)%3]] = s
            if len(M)!=6 or len(A)!=6:
                continue
            r = len(A.keys()-M.keys())
            bx = {(y,s):(x,y) for (x,y),s in M.items()}
            by = {(x,s):(x,y) for (x,y),s in M.items()}
            if len(bx)!=6 or len(by)!=6:
                continue
            for perm in permutations(sorted(M.keys()-A.keys())):
                Z = {z:z for z in A.keys()&M.keys()}
                Z.update(zip(sorted(A.keys()-M.keys()),perm))
                X,Y = {},{}
                for z,t in A.items():
                    X[by[z[0],t]] = Z[z]
                    Y[Z[z]] = bx[z[1],t]
                U,V = list(cycles(X)),list(cycles(Y))
                T = {x:Y[X[x]] for x in X}
                assert all(len(L)==3 for L in cycles(T))
                L = sum(max(0,len(l)-3) for l in U+V)
                chi = len(U)+len(V)+2-6
                hits = []
                for i,D in enumerate([U,V]):
                    for pair in D:
                        if len(pair)!=2 or not all(z in A for z in pair):
                            continue
                        x,y = pair
                        u,v = (bx[(x[1],M[y])],bx[(y[1],M[x])]) if i==0 else (by[(x[0],M[y])],by[(y[0],M[x])])
                        w = frozenset([x,y,u,v])
                        assert len(w)==4
                        assert sum(len({z[j] for z in w}) for j in [0,1])+len({M[z] for z in w})<=7
                        hits.append(w)
                assert len(set(hits)) == len(hits)
                assert len(hits) >= 3*chi + L - 2*r
                count["completions"] += 1
                count["injective hits"] += len(hits)
    assert count["injective hits"]


def profile():
    for n in [3,4,5,7,9]:
        for it in range(70):
            F = {(x,y) for x,y in product(range(n),repeat=2) if rng.random()<.56}
            X,Y = Counter(x for x,y in F),Counter(y for x,y in F)
            m = len(F)
            w = sum(X[x]*Y[y] for x,y in F)
            assert w*n*n >= m**3
            # All original triples have label (x+y) mod n, other density 1/2.
            assert 2*sum(Q(1,2) for x,y in F for u,v in product(range(n),repeat=2)
                         if (x,v) in F and (u,y) in F) == w
            count["three-original profiles"] += 1
            T = [(x,y,x+y) for x,y in F if x+y<n]
            U = [(x,y,(x+y)%n) for x,y in F]
            def energy(V):
                return sum((x+y-z)**2 for x,y,z in V)
            def shadows(V):
                return [{(t[j],t[(j+1)%3]) for t in V} for j in range(3)]
            diff = sum(len(A^B) for A,B in zip(shadows(T),shadows(U)))
            assert energy(T)==0 and energy(U) <= 3*n*n*diff
            count["shadow energies"] += 1


def rank():
    # 2 x 2 self-adjoint examples with overlap, repeated maps and loops.
    for L in product([(0,0,1),(1,0,0),(1,0,1),(0,1,0)],repeat=4):
        pairs = [(sum(t*x for t,(x,y,z) in zip(s,L)),
                  sum(t*y for t,(x,y,z) in zip(s,L)),
                  sum(t*z for t,(x,y,z) in zip(s,L))) for s in product([-1,1],repeat=4)]
        d = [Q(sum(a*a+b*b for a,b,c in pairs),16),
             Q(sum(b*b+c*c for a,b,c in pairs),16)]
        m = [Q(sum((a*a+b*b)**2+(a+c)**2*b*b for a,b,c in pairs),16),
             Q(sum((b*b+c*c)**2+(a+c)**2*b*b for a,b,c in pairs),16)]
        for t in [0,1,2,3]:
            # Inertia of B^2 - t^2 I via determinant and trace.
            total = 0
            for a,b,c in pairs:
                x,y,z = a*a+b*b-t*t, (a+c)*b, b*b+c*c-t*t
                det,tr = x*z-y*y,x+z
                total += 1 if det<0 else (0 if tr<=0 else 1+(det>0))
            lower = sum((x-t*t)**2/(y-2*t*t*x+t**4) for x,y in zip(d,m) if x>t*t)
            assert Q(total,16) >= lower
            count["rank thresholds"] += 1


if __name__ == "__main__":
    for fun in [group,pinning,layers,completions,profile,rank]:
        fun()
    print(dict(count))
