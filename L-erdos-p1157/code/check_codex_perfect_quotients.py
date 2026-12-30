"""Small exact checks for the perfect-cover and subgroup arguments."""
from itertools import product, permutations
from collections import Counter
from random import Random
from fractions import Fraction

rnd = Random(1157526)
stats = Counter()


def closure(elements, e, mul):
    generators = list(elements)
    seen, queue = {e}, [e]
    for x in queue:
        for y in generators:
            u = mul(x, y)
            if u not in seen:
                seen.add(u)
                queue.append(u)
    return seen


def sl2():
    e = 1, 0, 0, 1
    V = [x for x in product(range(5), repeat=4) if (x[0]*x[3]-x[1]*x[2]) % 5 == 1]

    def mul(x, y):
        return tuple((x[2*i]*y[j]+x[2*i+1]*y[2+j]) % 5 for i, j in product(range(2), repeat=2))

    def inv(x):
        a,b,c,d=x
        return d, (-b)%5, (-c)%5, a

    def sign(x):
        return tuple((-i)%5 for i in x)

    def red(x):
        return min(x,sign(x))

    assert len(V) == 120
    assert {x for x in V if all(mul(x,y)==mul(y,x) for y in V)} == {e,sign(e)}
    comm = {mul(mul(x,y),mul(inv(x),inv(y))) for x,y in product(V,repeat=2)}
    assert len(closure(comm,e,mul)) == 120
    S = {red(x) for x in V}
    assert len(S) == 60
    for x in S-{e}:
        conj = {red(mul(mul(a,x),inv(a))) for a in S}
        assert closure(conj,e,lambda x,y:red(mul(x,y))) == S
        stats["normal closures"] += 1
    # Derived subgroup of V x_S V is exactly the diagonal.
    for x,y in product(V,repeat=2):
        for a,b in product([x,sign(x)], [y,sign(y)]):
            assert mul(mul(a,b),mul(inv(a),inv(b))) == mul(mul(x,y),mul(inv(x),inv(y)))
            stats["central pullback commutators"] += 1


def center():
    A = [p for p in permutations(range(5)) if
         sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2 == 0]
    E = tuple(range(5))
    def mul(p,q):
        return tuple(p[i] for i in q)
    def inv(p):
        return tuple(p.index(i) for i in E)
    assert len(A)==60
    assert len(closure({mul(mul(a,b),mul(inv(a),inv(b))) for a,b in product(A,repeat=2)},E,mul))==60
    Z=range(32)
    def dot(u,v):
        return bin(u&v).count("1") % 2
    def move(p,v):
        return sum(((v>>i)&1)<<p[i] for i in E)
    D=closure({v^move(p,v) for v,p in product(Z,A)},0,int.__xor__)
    assert D=={v for v in Z if dot(31,v)==0}
    assert len(D)==16
    for k in range(1,5):
        allowed = {u for u in Z if all(dot(u,v)==dot(k,v) for v in D)}
        assert allowed=={k,31^k}
        stats["character restrictions"]+=32
    # The character selecting the first coordinate in each of m groups of
    # five has no extension supported at fewer than m coordinates.
    for m in range(1,12):
        for a in product((1,30),repeat=m):
            assert sum(bin(x).count("1") for x in a)>=m
            stats["central character lists"]+=1


def telescoping():
    # An ordered product of three subgroups in S3, allowing projections
    # which do not commute. The first and last are different.
    G=list(permutations(range(3)))
    def mul(p,q):
        return tuple(p[i] for i in q)
    E=tuple(range(3))
    X=[E,(1,0,2)]
    Y=[E,(0,2,1)]
    Z=[E,(1,2,0),(2,0,1)]
    assert {mul(x,y) for x,y in product(X,Y)} != {mul(y,x) for x,y in product(X,Y)}
    for subgroups in ((X,Y,Z),(Z,X,Y),(Y,X,Z),(X,Z,Y)):
        def project(H,f):
            return {x:Fraction(sum(f[mul(y,x)] for y in H),len(H)) for x in G}
        for _ in range(40):
            f={x:6*rnd.randrange(-3,4) for x in G}
            current=f
            terms=[]
            for H in reversed(subgroups):
                nxt=project(H,current)
                diff={x:current[x]-nxt[x] for x in G}
                assert not any(project(H,diff).values())
                terms.append(diff)
                current=nxt
            for x in G:
                assert current[x]==Fraction(sum(f.values()),6)
                assert sum(term[x] for term in terms)==f[x]-current[x]
                stats["ordered telescopes"]+=1


if __name__=="__main__":
    sl2()
    center()
    telescoping()
    print(dict(stats))
