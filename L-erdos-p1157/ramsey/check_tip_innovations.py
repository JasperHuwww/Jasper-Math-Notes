"""Exact denominator, sign-error and posterior checks on partial Latin boards."""
from collections import Counter
from itertools import product
from math import lcm, prod
from random import Random

rng = Random(1157371)
stats = Counter()


def check(n,mask,trial):
    S = range(n)
    pairs = list(product(S,repeat=2))
    symbols = rng.sample(list(S),n)
    P = {(x,j):symbols[(x+j)%n] for i,(x,j) in enumerate(pairs) if mask>>i & 1}
    T = {(j,u):x for (x,j),u in P.items()}
    G = {(x,u) for (x,j),u in P.items()}
    def g(a,z):
        return 2*((a,z) in G)-1
    J = {j for j in S if trial%3 or rng.randrange(3)}
    line = []
    for (x,b),t in P.items():
        for s in J:
            if b not in J or (s,t) not in T or (x,s) not in P:
                continue
            a,c = T[s,t],P[x,s]
            if (a,b) in P or (a,c) in G or (b,c) in T:
                continue
            if trial%4==0 and not rng.randrange(4):
                continue
            line.append((a,b,c,x,s,t))
    assert len({(a,b,s) for a,b,c,x,s,t in line}) == len(line)
    assert len({(b,c,s) for a,b,c,x,s,t in line}) == len(line)
    q = Counter((a,b,c) for a,b,c,*_ in line)
    stats["boards"] += 1
    stats["triangles"] += len(line)
    stats["repeated tip occurrences"] += sum(u for u in q.values() if u>=2)
    if not q:
        return
    m = 1+trial%5
    zs = [rng.randrange(n) for _ in range(m)]
    X = [tuple(g(a,z) for z in zs) for a in S]
    count, sums = Counter(), Counter()
    for x in X:
        for i,v in enumerate(x):
            count[x[:i]] += 1
            sums[x[:i]] += v
    d = lcm(*count.values())
    B = [[d*v-sums[x[:i]]*(d//count[x[:i]]) for i,v in enumerate(x)] for x in X]
    def Y(b,c,z):
        return g(T[b,z],c) if (b,z) in T else 0
    def likelihood(a,b,c):
        return prod(5*d+u*Y(b,c,z) for u,z in zip(B[a],zs))
    direct = sum(likelihood(a,b,c) for a,b,c,*_ in line)
    assert direct == sum(k*likelihood(*p) for p,k in q.items())
    assert 0<direct<=max(q.values())*n**3*(5*d)**m
    for b,c in pairs:
        assert sum(likelihood(a,b,c) for a in S)==n*(5*d)**m
        stats["conditional normalizations"] += 1
    swap1,swap2,flip1,flip2 = Counter(),Counter(),Counter(),Counter()
    for a,b,c,x,s,t in line:
        for z in S:
            if (b,z) not in T:
                continue
            p = T[b,z]
            F,H = int((p,s) in P),int((s,z) in T)
            W = g(a,z)*g(p,c)
            if F:
                swap1[b,s,p,t] += 1
                flip1[s,x,p] += 1
                middle = g(x,P[p,s])
                assert (W<0) <= int(g(a,z)==middle)+int(middle==g(p,c))
            if H:
                swap2[b,s,x,z] += 1
                flip2[s,a,T[s,z]] += 1
                middle = g(T[s,z],t)
                assert (W<0) <= int(g(p,c)==middle)+int(middle==g(a,z))
            stats["extra strip"] += (1-H)*F
            stats["active tests"] += H+F
            # Earlier probes fixed. Vary only the current proposed z.
            for i in range(m):
                prefix = X[a][:i]
                rows = [r for r in S if X[r][:i]==prefix]
                mu = sum(g(r,z) for r in rows)
                b0 = len(rows)*g(a,z)-mu
                A = int((mu>=0)!=(g(a,z)>0))
                assert len(rows)*A <= b0*g(a,z) <= 2*len(rows)
                assert b0*g(p,c) >= ((2*H-1)*b0*g(a,z)
                      +2*len(rows)*A*(1-H)*F-4*len(rows)*(W<0)*(F+H))
                stats["signed terms"] += 1
    assert max(swap1.values(),default=0)<=1 and max(swap2.values(),default=0)<=1
    assert max(flip1.values(),default=0)<=n and max(flip2.values(),default=0)<=n
    for threshold in range(max(q.values())+1):
        kept = [u for u in line if q[u[:3]]>threshold]
        K = Counter(u[:3] for u in kept)
        assert all(q[p]==k>threshold for p,k in K.items())
        assert max(Counter(u[4] for u in kept).values(),default=0)<=n*n
        assert len({(u[:3],u[4]) for u in kept})==len(kept)
        stats["whole tip trims"] += 1


for n in range(1,4):
    for mask in range(1<<(n*n)):
        check(n,mask,mask)
for n in range(4,11):
    for trial in range(60):
        prob = rng.randrange(3,9)
        mask = sum((rng.randrange(10)<prob)<<k for k in range(n*n))
        check(n,mask,trial)
print(dict(sorted(stats.items())))
