"""Tests of middle-private section 9 and the tagged comparison in masked transversals."""
from itertools import product, permutations, combinations
from collections import Counter
from check_heavy_transversals import line, D, pair_type


def check_law(p):
    V = range(3)
    triples = list(product(V,repeat=3))
    total = sum(p.values())
    for i,j in combinations(V,2):
        law = Counter()
        for v in triples:
            law[v[i],v[j]] += p.get(v,0)
        assert set(law.values()) == {total//9} and total%9==0
    best = max(p.get((u,y,u),0) for u,y in product(V,repeat=2))
    for sign in (-1,1):
        m = Counter()
        joint = Counter()
        for v in triples:
            x,y,z = v
            t = (sign*(x+z)+y)%3
            w = p.get(v,0)
            m[t] += w
            joint[t,(x-z)%3] += w
        assert all(m[s]==3*joint[s,t] for s,t in product(V,repeat=2))
        assert 9*best >= max(m.values())
    assert m[0]==3*sum(p.get((u,u,u),0) for u in V)
    for v in triples:
        t = sum(v)%3
        if t:
            assert abs(9*p.get(v,0)-m[t]) <= 18*m[0]


def planes():
    # The 8 products of zero-sum basis vectors span the homogeneous
    # pair-margin kernel, not just the cyclic private completions.
    V = range(3)
    triples = list(product(V,repeat=3))
    n = 0
    for basis in product((0,1), repeat=3):
        for sign in (-1,1):
            p = {}
            for v in triples:
                a = sign
                for i,j in zip(basis,v):
                    a *= int(j==i)-int(j==2)
                p[v]=1+a
            check_law(p)
            n += 1
    for alpha in product(range(7),repeat=3):
        if not any(alpha):
            continue
        p = {v: alpha[sum(v)%3] for v in triples}
        check_law(p)
        n += 1
    print("ternary laws",n)


def tagged():
    for m in range(4,21):
        odd = lambda v:v&1
        B = line(1,(1<<m)-2)
        assert list(map(odd,B)) == [1,0,1]
        for j in range(2,2*m+1):
            if j==m:
                continue
            h = (1<<j)-1 if j<m else 1+(1<<(j-1))
            assert odd(h) and odd(h^B[1])
            for i,p in enumerate(B):
                L = line(p,h)
                assert list(map(odd,L)) == [1,0,1] and L[i]==p
    count = 0
    for p in (1,4,5):
        h,k = 3,7
        B = D[1]
        for t in (h,k):
            fixed = next(q for q in B if q!=p)
            L = line(p,t)
            assert L.index(p) == (1 if p==4 else 0)
            v = L[0] if p==4 else L[1]
            copies = [v+(1<<j) for j in range(3,18)]
            for a,b in combinations(copies,2):
                assert pair_type(p,a,b)==((2,0,5) if p==4 else (1,0,2))
                assert pair_type(p,a,fixed)==pair_type(p,t,fixed)
                assert [z&1 for z in line(p,a)]==[1,0,1]
                count += 1
    print("odd-centre replica pairs",count)


if __name__=="__main__":
    planes()
    tagged()
