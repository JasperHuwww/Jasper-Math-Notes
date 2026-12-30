"""Checks for the grouped-transversal argument. The limiting argument is by hand."""
from itertools import combinations, product
from collections import Counter
from check_heavy_transversals import line, marked, pair_type, D, reduced_coordinates


def direction(p,h):
    L = line(p,h)
    return 10*(L.index(p)+1)+L.index(h)+1


def lists():
    tests = sublists = 0
    types = {13:(1,0,2), 12:(1,0,2), 21:(2,0,5),
             23:(6,2,6), 31:(3,0,6), 32:(3,0,6)}
    for m in range(4,11):
        P = (1 << m)-2
        B = line(1,P)
        assert B == (1,P,P+1)
        rows = [([1+(1 << j) for j in range(m,2*m)], (13,21,31)),
                ([(1 << j)-1 for j in range(2,m)], (13,23,31)),
                ([P+(1 << j) for j in range(m,2*m)], (12,13,32))]
        for r,(centres,roles) in enumerate(rows):
            for h in centres:
                assert h not in B
                assert tuple(direction(p,h) for p in B) == roles
                tests += 1
            for i,(p,d) in enumerate(zip(B,roles)):
                partners = list(centres)
                if (r,i) != (2,1):
                    partners.append(B[d%10-1])
                    assert direction(p,partners[-1]) == d
                for l in range(1,len(partners)+1):
                    flags = Counter(marked(p,t) for t in combinations(partners,l))
                    assert len(flags)==1
                    sublists += sum(flags.values())
                if (r,i) not in [(0,0),(1,2),(2,1)]:
                    assert pair_type(p,*partners[:2]) == types[d]
                elif (r,i) == (2,1):
                    assert pair_type(p,*partners[:2]) == (1,0,1)
    print("centres",tests,"sublists",sublists)


def copy_test():
    types = {13:(1,0,2), 12:(1,0,2), 21:(2,0,5),
             23:(6,2,6), 31:(3,0,6), 32:(3,0,6)}
    count = marked_count = 0
    for p in range(1,8):
        for fixed, sign in product(D,repeat=2):
            if fixed == sign or p not in fixed or p not in sign:
                continue
            q = next(q for q in fixed if q!=p)
            v = sign[1] if p==sign[0] else sign[0]
            for w in set(sign)-{p}:
                d = direction(p,w)
                a = 16
                hp = p + ((((1 << a)-1) << 3) if d==23 else 0)
                vs = [v+(1 << (i+3)) for i in range(a)]
                for z in vs:
                    assert reduced_coordinates([hp,q,z]) == [p,q,v]
                    assert direction(hp,z if w==v else z^hp) == d
                    marked_count += 1
                for z,y in combinations(vs,2):
                    assert pair_type(hp,z,y)==types[d]
                    count += 1
    print("fixed comparisons",marked_count,"pairs of replicas",count)


def equality():
    for side,B,h,h2,s,t in [(1,D[1],3,7,1,5),(3,D[4],1,5,7,3)]:
        assert set(B)=={s,t,h^h2} and h^h2==4
        assert line(4,h)==line(4,h2)
        assert B.index(s)+1==side
        assert direction(s,t)==10*side+4-side
        assert direction(t,s)==10*(4-side)+side
        assert all(direction(p,k)==direction(s,t) for p in (s,t) for k in (h,h2))
    n = 0
    for q in range(1,6):
        words = list(product((-1,1), repeat=q))
        for x,y in product(words, repeat=2):
            assert (sum(a*b for a,b in zip(x,y))==q)==(x==y)
            n += 1
    print("maximum inner products",n)
    # Condition on any particular X. Y(u), G are fair, with Y(u) forced
    # to f(X) on G=+1. Enumerate conditional 2x2 counts with these margins.
    n = 0
    for m in range(1,65):
        for k in range(m+1):
            table = {(1,1):k,(-1,-1):k,(1,-1):m-k,(-1,1):m-k}
            for f in (-1,1):
                if not table[1,-f]:
                    assert all(y==g*f for (g,y),a in table.items() if a)
                n += 1
    print("conditional sign tables",n)
    patterns = [v for v in product((-1,1),repeat=4) if not sum(v)]
    def pm(a):
        return {a,tuple(-v for v in a)}
    n = 0
    for a,b in product(patterns,repeat=2):
        if b in pm(a):
            continue
        assert sum(x*y for x,y in zip(a,b))==0
        for g,y,z in product(pm(a),repeat=3):
            f = tuple(i*j for i,j in zip(g,y))
            assert len(set(f))==1
            assert tuple(i*j for i,j in zip(z,f))!=b
            n += 1
    print("opposite-side pattern conflicts",n)


if __name__=="__main__":
    lists()
    copy_test()
    equality()
