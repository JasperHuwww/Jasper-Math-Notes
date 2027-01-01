"""Finite gluing checks for one-endpoint-witness, using only physical coordinates."""
from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(11571196)


def shapes():
    cases = Counter()
    for mod in [(2,), (3,), (4,), (5,), (6,), (2,2), (3,3), (2,4), (2,3,2)]:
        G = list(product(*(range(k) for k in mod)))
        zero = G[0]
        def plus(a,b):
            return tuple((x+y)%k for x,y,k in zip(a,b,mod))
        def neg(a):
            return tuple(-x%k for x,k in zip(a,mod))
        def square(j,s,d):
            t,l = plus(s,d),plus(j,d)
            return [((x,z),(x,frozenset([s,t])),(z,frozenset([j,l])))
                    for x,z in [(j,s),(l,t)]]
        freqs = [Counter() for _ in range(6)]
        for j,s,d in product(G,repeat=3):
            y,t = plus(j,d),plus(s,d)
            z = plus(y,d)
            desc = [(j,s,d),(y,s,d),(y,s,neg(d)),(z,s,neg(d)),(j,t,d),(y,t,d)]
            for f,w in zip(freqs,desc):
                f[w] += 1
            if d==zero:
                continue
            A,B,D,F,E,H = [square(*w) for w in desc]
            assert A[1][1]==B[0][1]
            if j==z:
                pairs = [(A[0],B[0]),(A[1],B[1])]
                cases[2] += 1
            else:
                assert D[0][1]==F[1][1] and E[1][1]==H[0][1]
                pairs = [(A[0],D[0]),(B[0],F[0]),(A[1],E[0]),(B[1],H[0])]
                cases[3 if plus(z,d)==j else 4] += 1
            components = {}
            for q,r in pairs:
                assert q[2]==r[2] and q[0]!=r[0]
                a,b = q[0],r[0]
                for x in (a,b):
                    components.setdefault(x,{x})
                assert components[a].isdisjoint(components[b])
                merged = components[a]|components[b]
                for x in merged:
                    components[x] = merged
            assert len(components)==len(pairs)+2
        for f in freqs:
            assert len(f)==len(G)**3 and set(f.values())=={1}
    return cases


def products():
    checked = 0
    for m,h in [(2,3),(3,2),(4,3),(5,4)]:
        G,H = range(m),range(h)
        L = {}
        for j,s in product(G,repeat=2):
            rows,cols,out = (rng.sample(list(H),h) for _ in range(3))
            for p,u in product(H,repeat=2):
                L[j,s,p,u] = out[(rows[p]+cols[u])%h]
        for trial in range(7):
            b,c = [{k:rng.choice([-1,1]) for k in product(G,G,H)} for _ in range(2)]
            def f(j,s,u,v):
                return b[j,s,u]*c[j,s,v]
            for j,s,d,p in product(G,G,G,H):
                l,t = (j+d)%m,(s+d)%m
                first,second = [],[]
                for u in H:
                    v,w = L[j,s,p,u],L[l,t,p,u]
                    first.append(b[j,s,u]*b[j,t,u]*c[j,s,v]*c[l,s,v])
                    second.append(b[l,s,u]*b[l,t,u]*c[j,t,w]*c[l,t,w])
                a = 1 if sum(first)>=0 else -1
                hits = 0
                for u,y in product(H,repeat=2):
                    v,w = L[j,s,p,u],L[l,t,p,y]
                    q = f(j,s,u,v)*f(l,t,y,w)*f(j,t,u,w)*f(l,s,y,v)
                    assert q == first[u]*second[y]
                    hits += q==1
                    checked += 1
                assert h*first.count(-a)<=hits
                assert h*second.count(a)<=2*hits
    return checked


def repeated_box():
    # The middle box may use DIFFERENT readings on its two edges.
    H = range(4)
    shuffles = list(permutations(H))
    good = 0
    tests = 0
    def move(p,bit):
        return tuple((p[x]>>bit)&1 for x in H)
    def same(p,q):
        return len({a^b for a,b in zip(p,q)})==1
    for p,q,r in product(shuffles,repeat=3):
        tests += 1
        good += same(move(p,0),move(q,0)) and same(move(q,1),move(r,0))
    assert 9*good==tests
    return good,tests


if __name__=="__main__":
    print("step orders 2,3,>=4",shapes())
    print("products",products())
    print("passing paths / all paths",repeated_box())
