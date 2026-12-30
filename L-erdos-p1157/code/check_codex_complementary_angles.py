"""Integer audit of complementary-angles. The signed tables need not obey flips."""
from collections import Counter
from itertools import product, permutations
from random import Random

counts = Counter()
rng = Random(12229)


def check(n, mask):
    # XOR in the first bit with independent cyclic isotopes in the four blocks.
    m = n//2
    table = {}
    for j,k in product(range(2), repeat=2):
        a,b,c = (rng.sample(range(m),m) for _ in range(3))
        for x,s in product(range(m),repeat=2):
            table[x+j*m,s+k*m] = c[(a[x]+b[s])%m]+(j^k)*m
    X = {(s,t):a for (a,s),t in table.items()}
    Y = {(a,t):s for (a,s),t in table.items()}
    assert len(X)==len(Y)==n*n
    f = lambda x,s: 2*int((x,s) in mask)-1
    g = lambda x,t: f(x,Y[x,t])
    h = lambda s,t: f(X[s,t],s)
    capacities = [Counter() for _ in range(3)]
    for a in range(n):
        U = [s for s in range(m) if f(a,s)<0]
        V = [s for s in range(m,n) if f(a,s)<0]
        D = [x for x in range(n) if x//m != a//m]
        Ux = lambda s,x: f(x,s)*g(x,table[a,s])
        bad = set()
        for s,b in product(U,V):
            t,c = table[a,s],table[a,b]
            occ = h(s,c)==1 and h(b,t)==1
            if occ:
                bad.add((s,b))
            weights = Counter()
            intersection = 0
            for x in D:
                bits = (f(x,s),g(x,t),f(x,b),g(x,c))
                for i in range(16):
                    val = 1
                    for j in range(4):
                        if (i>>j)&1:
                            val *= bits[j]
                    weights[i] += val
                if min(bits)<0:
                    continue
                intersection += 1
                S,T = Y[x,t],table[x,s]
                B,C = Y[x,c],table[x,b]
                assert S//m != B//m
                failure = (table[a,S]!=T or table[a,B]!=C or
                           f(a,S)<0 or f(a,B)<0 or h(S,C)==h(B,T)
                           or S==b or B==s or h(S,C)==h(b,t) or h(B,T)==h(s,c))
                if not failure:
                    assert h(s,c)*h(b,t)==-1
                counts['coactivations']+=1
            assert 16*intersection == sum(weights.values())
            assert weights[15]==sum(Ux(s,x)*Ux(b,x) for x in D)
            counts['fourfold expansions']+=1
        for s,l in permutations(U,2):
            common = [b for b in V if (s,b) in bad and (l,b) in bad]
            for j,b in permutations(common,2):
                t,c = table[a,s],table[a,b]
                p = X[s,c]
                assert p in D
                assert table[p,s]==c
                for pos,(first,second) in enumerate(((s,j),(l,j),(l,b))):
                    capacities[pos][a,first,second,p]+=1
                failed = (g(p,t)==1 or f(p,b)==1)
                if not failed:
                    assert Ux(s,p)==Ux(b,p)==-1
                    assert any(Ux(v,p)==Ux(w,p) for v,w in ((s,j),(l,j),(l,b)))
                counts['diagonal cycles']+=1
    for cnt in capacities:
        assert max(cnt.values(),default=0)<=n
    counts['systems']+=1


def cycles(length):
    for bits in product((0,1), repeat=length):
        groups = [sum(bits[(i+j)%length] for j in range(4)) for i in range(length)]
        if any(s%2==0 for s in groups):
            continue
        assert all(bits[i]==bits[(i+4)%length] for i in range(length))
        assert len(set(groups))==1 and groups[0] in (1,3)
        if groups[0]==3:
            assert any(bits[i] and bits[(i+1)%length] for i in range(length))
        counts['periodic masks']+=1


if __name__=="__main__":
    for n in (4,6,8,10,12,16):
        for j in range(30):
            check(n,{(x,s) for x,s in product(range(n),repeat=2) if rng.randrange(2)})
    for n in range(4,17,2):
        cycles(n)
    print(dict(counts))
