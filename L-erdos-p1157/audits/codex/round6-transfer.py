"""Independent check of possible mixed angles in the cyclic transfer."""
from itertools import combinations
from fractions import Fraction as F


def test(groups):
    # A vertex is its pair (role, group name), with None for a shared extra list.
    triples = [tuple(enumerate(t)) for t in groups]
    pairs = {}
    for i, t in enumerate(triples):
        for pair in combinations(t,2):
            assert pair not in pairs
            pairs[pair] = i
    hits = []
    for i,j in combinations(range(len(triples)),2):
        a,b = triples[i],triples[j]
        for pivot in set(a).intersection(b):
            x,y = [k for k in range(3) if k!=pivot[0]]
            left,right = (a[x],b[y]),(b[x],a[y])
            if left in pairs and right in pairs:
                hits.append((i,j,pivot,pairs[left],pairs[right]))
    return hits


def ordinary(m):
    return [(r,r,None) for r in range(m)]+[(r,(r+1)%m,r) for r in range(m)]


def simultaneous():
    groups = [(r,r,r) for r in range(3)]
    for r in range(3):
        t = [None,r,(r+1)%3]
        groups += [tuple(t[i:]+t[:i]) for i in range(3)]
    return groups


if __name__=="__main__":
    assert not test(ordinary(3)) and not test(simultaneous())
    assert test(ordinary(2))
    for m in range(1,151):
        a,b = [sum(F(k,m)**j for k in range(m+1))*2/(m+1) for j in (2,3)]
        assert F(9,2)-6*a-b+F(4,m)==F(3,2*m)
    print("No mixed pivot in either three-copy system. Two copies fail. 150 grid checks passed.")
