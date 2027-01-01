"""Literal tables for the local 17/19 model and sign moments on open paths."""
from collections import Counter, defaultdict
from itertools import product,combinations
from random import Random

stats = Counter()
rng = Random(260103)


def example(m,F):
    nxt = [m,m,0]
    def fresh(axis):
        v = nxt[axis]
        nxt[axis] += 1
        return v
    T = []
    expected = {}
    for x,y in sorted(F):
        z = fresh(2)
        T.append((x,y,z))
        P,U = {},{}
        for s in range(m):
            if (s,y) not in F:
                P[s]=fresh(1)
                T.append((s,P[s],z))
        for t in range(m):
            if (x,t) not in F:
                U[t]=fresh(0)
                T.append((U[t],t,z))
        for s,t in product(P,U):
            if (s,t) in F:
                expected[s,t,z] = 17
            else:
                T.append((U[t],P[s],fresh(2)))
                expected[U[t],P[s],z] = 19
    links = {}
    for axis in (0,1):
        for a,b in combinations(range(m),2):
            cube = [[None]*3 for _ in range(8)]
            for j in range(3):
                for i in range(8):
                    k = i^(1<<j)
                    if i>=k:
                        continue
                    if j==axis and i==0:
                        cube[i][j],cube[k][j] = a,b
                    else:
                        cube[i][j] = cube[k][j] = fresh(j)
            links[axis,a,b] = [tuple(row) for row in cube]
            T.extend(links[axis,a,b])
    proj = [{(e[(i+1)%3],e[(i+2)%3]):e[i] for e in T} for i in range(3)]
    assert all(len(p)==len(T) for p in proj)
    triple_set = set(T)
    seen = set()
    for e in T:
        x,y,z = e
        for s,t,u in T:
            if z!=u or x==s:
                continue
            if (x,t) in proj[2]:
                v = proj[2][x,t]
                assert (s,y) not in proj[2]
                assert (y,v) not in proj[0] and (v,s) not in proj[1]
                seen.add((x,t,z))
    assert seen == set(expected)
    # Verify a signed representation with the asserted length using all
    # actual coefficients, without using the ordering of the base slots.
    for q,cost in expected.items():
        s,t,z = q
        x,y = next((i,j) for i,j,k in T if k==z and i<m and j<m)
        sign = 1 if cost==17 else -1
        coeff = Counter({(x,y,z):sign})
        if cost==19:
            w = proj[1][z,s]
            v = proj[0][t,z]
            coeff[s,w,z] = coeff[v,t,z] = 1
            s,t = v,w
        for axis,(old,new) in enumerate(((x,s),(y,t))):
            a,b = sorted((old,new))
            for k,e in enumerate(links[axis,a,b]):
                coeff[e] = sign*(-1 if a==old else 1)*(-1)**bin(k).count("1")
        assert sum(abs(v) for v in coeff.values())==cost
        assert set(coeff)<=triple_set
        for i in range(3):
            values = Counter()
            for e,v in coeff.items():
                values[e[i]] += v
            assert {k:v for k,v in values.items() if v}=={q[i]:1}
        stats["literal cost "+str(cost)] += 1
    stats["boards"] += 1


def open_test(n,T):
    proj = [{(e[(i+1)%3],e[(i+2)%3]):e[i] for e in T} for i in range(3)]
    by_axis = []
    for i in range(3):
        L = proj[i]
        counts = Counter()
        full = Counter()
        for y,v,l,z in product(range(n),repeat=4):
            if (y,v) in L and (l,v) in L and (l,z) in L:
                D = L[y,v],L[l,v],L[l,z]
                counts[D,y,z] += 1
                if (y,z) in L:
                    full[D,L[y,z]] += 1
        keys = defaultdict(list)
        for (D,s),a in full.items():
            keys[D].append((s,a))
        triple_law = Counter()
        bits = Counter()
        occ = 0
        for (D,y,z),k in counts.items():
            assert k==1
            for s,a in keys[D]:
                q = (s,y,z)
                q = q[-i:]+q[:-i]
                triple_law[q]+=a
                signs=tuple(1 if (q[(j+1)%3],q[(j+2)%3]) in proj[j] else -1 for j in range(3))
                bits[signs]+=a
                occ+=a*(signs[i]==1)
                assert (signs[(i+1)%3]+signs[i]*signs[(i+2)%3])**2 == 2+2*signs[0]*signs[1]*signs[2]
                stats["open comparisons"]+=1
        assert occ == sum(sum(v for _,v in l)**2 for l in keys.values())
        for test in product((-1,1),repeat=3):
            assert 8*bits[test] == sum(w*(1+a*test[0])*(1+b*test[1])*(1+c*test[2])
                                       for (a,b,c),w in bits.items())
        by_axis.append(triple_law)
    assert by_axis[0]==by_axis[1]==by_axis[2]
    stats["punctured assignments"]+=sum(by_axis[0].values())


for mask in range(512):
    example(3,{divmod(k,3) for k in range(9) if (mask>>k)&1})
for j in range(1,4):
    example(2**j,{(x,y) for x,y in product(range(2**j),repeat=2) if bin(x&y).count("1")%2==0})
for n in range(2,8):
    for k in range(10):
        T = {(x,y,(x+y)%n) for x,y in product(range(n),repeat=2) if rng.randrange(10)<=k}
        open_test(n,T)
print(stats)
