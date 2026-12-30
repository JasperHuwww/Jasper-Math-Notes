"""Exhaustive small local tests for the one-third mask and positive threshold."""
from itertools import product, permutations, combinations
from collections import Counter
from random import Random

rng = Random(11571101)


def direction(u,v,rev):
    return int((u+1)%3 != v)^rev if {u,v} <= {0,1,2} else int(u>v)


def local(d,rev):
    # The base line occupies positions 0,1,2, with d further address positions.
    # A point stores a dictionary of address coordinates as a bit vector.
    n = 3+d
    m = 1 << (n-1)
    def bit(x,i):
        return x>>i&1
    R = {i:[w for w in range(1<<n) if not bit(w,i)] for i in range(3)}
    # An N point stores its extra bit at its own position.
    N = list(range(1<<n))
    def label(x): return x>>3&3
    def put(i,x,r): return R[i].index(x) if r else m+x
    seen = [set() for _ in range(3)]
    types = Counter()
    def f(c,i,j): return bit(c,direction(i,j,rev))
    def add(T,r,c):
        assert len(T)==3
        k = len(r)
        types[k]+=1
        for i,j in permutations(range(3),2):
            if j in r:
                assert bit(T[i],j)==f(c,i,j)
        for i in range(3):
            j,h = (i+1)%3,(i+2)%3
            pair = (put(j,T[j],j in r),put(h,T[h],h in r))
            assert pair not in seen[i]
            seen[i].add(pair)
    for p in range(3):
        u,v=(p+1)%3,(p+2)%3
        for x,z in product(R[u],R[v]):
            c = bit(x,v)<<direction(u,v,rev) | bit(z,u)<<direction(v,u,rev)
            y = bit(x,v)<<u | bit(z,u)<<v | bit(x^z,p)<<p
            for w in range(3,n):
                b = 1^bit(x^z,w)^f(c,u,w)^f(c,v,w)^f(c,p,w)
                y |= b << w
                assert not (bit(x,w)==f(c,u,w) and bit(z,w)==f(c,v,w)
                            and bit(y,w)==f(c,p,w))
            add({p:y,u:x,v:z},{u,v},c)
    for z in range(3):
        x,y=(z+1)%3,(z+2)%3
        for a,b,t in product(range(2),range(2),range(4)):
            rows = [v for v in R[z] if bit(v,x)==a and bit(v,y)==b]
            cols = [v for v in N if bit(v,z)!=b and label(v)==t]
            sym = [v for v in N if bit(v,z)!=a and label(v)==t]
            assert len(rows)==len(cols)==len(sym)==m//4
            for i,j in product(range(m//4),repeat=2):
                v,w=cols[j],sym[i^j]
                c=bit(v,z)<<direction(x,z,rev)|bit(w,z)<<direction(y,z,rev)
                add({z:rows[i],x:v,y:w},{z},c)
    twice=(0,2,3,1)
    for a,b in permutations(range(4),2):
        c = twice[a^b]^b
        assert c!=a and c!=b
        U,V,W = ([v for v in N if label(v)==i] for i in (a,b,c))
        for i,j in product(range(m//2),repeat=2):
            add({0:U[i],1:V[j],2:W[i^j]},set(),0)
    assert types=={2:3*m*m,1:3*m*m,0:3*m*m}
    assert all(len(s)==9*m*m for s in seen)
    return sum(map(len,seen))


def filling():
    Q = list(product(range(3),repeat=2))
    def z(a,b): return tuple((-x-y)%3 for x,y in zip(a,b))
    O=(0,0)
    T = {tuple(sorted((a,b,z(a,b)))) for a,b in combinations(Q,2)}
    G = [set(t)-{O} for t in T if O in t]
    assert len(G)==4
    L = Counter()
    for a,b,c in T:
        if O in (a,b,c): continue
        for i,j in product(range(6),repeat=2):
            L.update(combinations(((a,i),(b,j),(c,(i+j)%6)),2))
    assert len(L)==6*144 and set(L.values())=={1}
    for ((a,i),(b,j)) in L:
        assert not any(a in g and b in g for g in G)
    S = Counter()
    for h in range(13):
        for B in [(0,1,4),(0,2,7)]:
            S.update(combinations(sorted((b+h)%13 for b in B),2))
    assert len(S)==78 and set(S.values())=={1}
    print("filling pairs",len(L),len(S))


def order_test():
    from check_heavy_transversals import line
    n = 0
    for k in range(3,10):
        p = 1 << (k-1)
        for x,y in permutations(range(1,p,2),2):
            i = int(bool(x&((x^y)&-(x^y))))*2
            for a,b in product([x,x^p],[y,y^p]):
                assert line(a,b)[i] == a
                n += 1
    print("oriented comparisons",n)


if __name__=="__main__":
    print("all Latin pairs",sum(local(d,r) for d in (2,3,4) for r in (0,1)))
    filling()
    order_test()
