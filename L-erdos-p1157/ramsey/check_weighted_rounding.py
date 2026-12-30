"""Rational checks for common-order rounding on ternary vertical matchings."""
from fractions import Fraction as F
from itertools import product, permutations

def scalar():
    tests = 0
    for i,j in product(range(41),range(21)):
        t,r = F(j,40),F(i,40)
        a = min(r,1-r)
        assert r*r+a*(F(1,2)-a) == r-a/2
        expr = a*(F(1,2)-a)+(r-t)**2-2*(F(1,2)-t)**2*r
        assert expr == (t*t*(1-2*r) if i<=20 else (1-2*t*t)*(r-F(1,2)))
        assert expr>=0
        tests += 1
    return tests


def graphs():
    # A cyclic six-point lift of K2 on the two fibres (matching 0->1).
    # All local matching constraints can be tested after renumbering.
    systems = permutations_checked = counter = 0
    for a,b in product(product(range(3),repeat=3),repeat=2):
        # 0 = X, 1 = T, 2 = forbidden for a first hit.
        if any((x==0 and y!=2) or (y==0 and x!=2) for x,y in zip(a,b)):
            continue
        def ratio(c):
            return F(c.count(0), max(1,3-c.count(1)))
        totals = [0]*6
        for perm in permutations(range(3)):
            counts = []
            for labels in (a,b):
                for i in range(3):
                    value = next((labels[(i+v)%3] for v in perm if labels[(i+v)%3]!=1),2)
                    counts.append(int(value==0))
            assert all(x*y==0 for x,y in zip(counts[:3],counts[3:]))
            totals = [x+y for x,y in zip(totals,counts)]
            permutations_checked += 1
        assert totals == [6*ratio(a)]*3+[6*ratio(b)]*3
        counter += ratio(a)*ratio(b)>0
        systems += 1
    assert counter>0
    return systems,permutations_checked,counter

if __name__ == "__main__":
    print("scalar identities", scalar())
    print("matchings, permutations, failures with separate orders",graphs())

