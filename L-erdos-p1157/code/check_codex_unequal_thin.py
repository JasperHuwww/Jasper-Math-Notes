"""Port rounding and literal replicated tables for unequal-thin.md."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from math import factorial

out = Counter()


def deg(n,M):
    t,k = divmod(M,n)
    return [t]*(n-k)+[t+1]*k


def profiles(a,b,c,M):
    L = sorted(s for s in deg(b,M) for _ in range(s))
    R = sorted((t for t in deg(c,M) for _ in range(t)),reverse=True)
    links = Counter(zip(L,R))
    def side(n,tab):
        Q = 0
        prof = []
        for s,f in Counter(deg(n,M)).items():
            if not s:
                prof.extend([()]*f)
                continue
            d = sorted(t for u,t in tab if u==s)
            high = tab[s,d[-1]] if len(d)>1 else 0
            for k in deg(f,high):
                types = (d[0],)*(s-k)+(d[-1],)*k
                prof.append(types)
                Q += max(0,2*sum(max(0,s+t-a-1) for t in types)-s*(s-1))
        assert Counter((len(P),t) for P in prof for t in P)==tab
        return prof,Q
    Y,A = side(b,links)
    Z,B = side(c,Counter({(t,s):v for (s,t),v in links.items()}))
    assert A == max(0,sum(L)+2*sum(R)-(2*a+1)*M)
    assert B == max(0,2*sum(L)+sum(R)-(2*a+1)*M)
    out["profiles"] += 1
    return Y,Z,A,B


def ports(a,P):
    s = len(P)
    D = [max(0,s+t-a-1) for t in P]
    complement = 2*sum(D) > s*(s-1)
    K = [s-1-u if complement else u for u in D]
    # Cyclic orientation with ties directed from the first half.
    avail = [[j for j in range(s) if (0<2*((j-i)%s)<s or 2*(j-i)==s)] for i in range(s)]
    order = sorted(range(s),key=lambda j:-K[j])
    U = {}
    for i,j in enumerate(order):
        assert len(avail[i]) >= K[j]
        S = set(avail[i][:K[j]])
        if complement:
            S = set(range(s))-{i}-S
        U[i] = {i}|S|set(range(s,s+P[j]-1-D[j]))
        assert len(U[i])==P[j] and max(U[i])<a
    q = sum(i!=j and j in U[i] and i in U[j] for i,j in product(range(s),repeat=2))
    assert q==max(0,2*sum(D)-s*(s-1))
    out["orientations"] += 1
    return U


def realize(a,b,c,M):
    Y,Z,A,B = profiles(a,b,c,M)
    def states(profs,reverse):
        data=defaultdict(list)
        count=0
        for P in profs:
            D=ports(a,P)
            for p in permutations(range(a)):
                S=tuple(sorted(p[:len(D)]))
                for i,U in D.items():
                    T=tuple(sorted(p[k] for k in U))
                    data[(T,p[i],S) if reverse else (S,p[i],T)].append(count)
                count+=1
        return data
    L,R = states(Y,False),states(Z,True)
    assert L.keys()==R.keys()
    E = []
    for key in L:
        assert len(L[key])==len(R[key])
        E.extend((key[1],y,z) for y,z in zip(L[key],R[key]))
    assert len(E)==M*factorial(a)
    shifts = [i+2*a*i*i for i in range(a)]
    # Use the smaller of two safe moduli here to permit explicit expansion.
    h = 2*max(shifts)+1
    pairs = [dict(),dict(),dict()]
    for i,j,k in E:
        for t in range(h):
            y,z=j*h+t,k*h+(t+shifts[i])%h
            for T,key,v in zip(pairs,[(y,z),(z,i),(i,y)],[i,y,z]):
                assert key not in T
                T[key]=v
    n=M*factorial(a)*h
    assert len(pairs[0])==n
    def q(T):
        G=defaultdict(list)
        for (u,v),w in T.items():
            G[w].append((u,v))
        return 2*sum((x,v) in T and (u,y) in T for S in G.values()
                     for (x,y),(u,v) in combinations(S,2))
    assert q(pairs[1])==A*h*factorial(a)
    assert q(pairs[2])==B*h*factorial(a)
    # Verify absence of any YZ rectangle by common columns.
    rows=defaultdict(list)
    for y,z in pairs[0]:
        rows[y].append(z)
    seen=set()
    for vals in rows.values():
        for key in combinations(sorted(vals),2):
            assert key not in seen
            seen.add(key)
    out["actual_entries"]+=n
    out["tables"]+=1


for a in range(1,14):
    for b,c in product(range(1,13),repeat=2):
        for M in range(1,a*min(b,c)+1):
            profiles(a,b,c,M)
    for s in range(1,a+1):
        for t in range(1,a+1):
            for j in range(s+1 if t<a else 1):
                ports(a,(t,)*(s-j)+(t+1,)*j)
for params in [(1,3,2,2),(2,3,5,5),(3,3,4,7),(3,7,5,12),(3,5,6,14),
               (3,4,9,5),(3,4,4,9),(3,7,4,11),(4,3,4,10),(4,4,5,15),
               (4,3,5,12),(4,6,5,16),(4,3,3,9),(4,3,2,7)]:
    realize(*params)
print(sorted(out.items()))
