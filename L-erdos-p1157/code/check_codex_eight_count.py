"""Independent enumeration of cycle-path pairs, mixed second moments and losses."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng=Random(934028)
out=Counter()


def square(n):
    perm = list(range(n))
    rng.shuffle(perm)
    v = list(range(n))
    rng.shuffle(v)
    u = list(range(n))
    rng.shuffle(u)
    density = rng.choice([.45,.75,1.0])
    return {(x,z):perm[(v[x]+u[z])%n] for x,z in product(range(n),repeat=2)
            if rng.random()<density}


def check(n,E,F):
    deg1, deg2 = Counter(E.values()),Counter(F.values())
    wgt = sum(deg1[p]*deg2[p] for p in deg1)
    def tables(T):
        return {(x,p):z for (x,z),p in T.items()}, {(z,p):x for (x,z),p in T.items()}
    e,g = tables(E)
    f,h = tables(F)
    K=Counter()
    for a,s,p,q in product(range(n),repeat=4):
        b,t = g.get((e.get((a,p)),q)),h.get((f.get((s,p)),q))
        if b is not None and t is not None:
            K[a,b,t]+=1
    m=Counter((z,w) for z,w,p in product(range(n),repeat=3)
              if (z,p) in g and (w,p) in h)
    assert sum(m.values())==wgt
    assert sum(K.values())==sum(x*x for x in m.values())
    weighted=sum(t*t for t in K.values())
    assert weighted*n**7>=wgt**4
    L,D,R=Counter(),Counter(),Counter()
    def read(T,a,b,z,w):
        return T.get((a,z)),T.get((b,z)),T.get((b,w)),T.get((a,w))
    for a,b,z,w in product(range(n),repeat=4):
        key=read(E,a,b,z,w)
        if None not in key:
            L[key]+=1
        key=read(F,a,b,z,w)
        if None not in key:
            R[key]+=1
    for s,t,r,z,w in product(range(n),repeat=5):
        key=F.get((s,z)),F.get((r,z)),F.get((r,w)),F.get((t,w))
        if None not in key:
            D[key]+=1
    assert sum(L[key]*D[key] for key in L)==weighted
    octa=sum(x*x for x in L.values())
    mix=sum(L[key]*R[key] for key in L)
    assert mix**2<=octa*sum(x*x for x in R.values())
    inj=0
    pair=Counter()
    for a,b,z,w in product(range(n),repeat=4):
        key=read(E,a,b,z,w)
        if None in key:
            continue
        p,q,r,j=key
        for s in range(n):
            l=f.get((s,p))
            c=h.get((l,q))
            k=f.get((c,r))
            t=h.get((k,j))
            if t is None:
                continue
            pair[s,t]+=1
            if len(set(key))==4 and len({s,c,t,a,b})==5 and len({l,k,z,w})==4:
                inj+=1
    assert sum(pair.values())==weighted
    assert sum(t for (a,b),t in pair.items() if a==b)==mix
    assert max(pair.values(),default=0)**2<=n**3*octa
    assert 0<=weighted-mix-inj<=14*n**4
    out["mixed tests"]+=1
    out["raw pairs"]+=weighted
    out["injective"]+=inj
    out["return pairs"]+=mix
    out["strict loss"]+=int(weighted-mix>inj)
    if E==F:
        out["single tests"]+=1
        out["single injective"]+=inj


for n in range(2,9):
    for _ in range(8):
        A=square(n)
        check(n,A,square(n))
        check(n,A,A)
# Two disjoint colors at positive overlap in a common full square.
for n in (6,8,10):
    A={(x,z):(x+z)%n for x,z in product(range(n),repeat=2)}
    for _ in range(6):
        E={p:t for p,t in A.items() if rng.randrange(2)}
        F={p:t for p,t in A.items() if p not in E}
        check(n,E,F)
assert out["single injective"]==0  # cyclic restrictions have no moving start
for n in (6,8,10):
    for _ in range(5):
        toggles=[[rng.randrange(2) for _ in range(n//2)] for _ in range(n//2)]
        T={(x,z):(x+z+n//2*toggles[x%(n//2)][z%(n//2)])%n
           for x,z in product(range(n),repeat=2)}
        assert len({(x,p) for (x,z),p in T.items()})==n*n
        assert len({(z,p) for (x,z),p in T.items()})==n*n
        check(n,T,T)
assert out["strict loss"] and out["single injective"]
print(dict(out))
