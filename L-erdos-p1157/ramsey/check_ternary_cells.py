"""Exact finite components in ternary-cells.md and ternary-slices.md."""
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from check_heavy_transversals import line, reduced_coordinates
from check_grouped_transversals import direction

V=range(3)


def roles():
    total=0
    for n in range(3,34):
        e=[1]+[1+(1<<j) for j in range(2,n)]
        B=line(1,2)
        for h in e[1:]:
            assert tuple(direction(p,h) for p in B)==(13,21,31)
            assert line(2,h)==(h,2,h^2)
        for a,b in combinations(e,2):
            x,y,z=reduced_coordinates([a,2,b])
            assert y==2 and {x,z}=={1,5}
            assert line(x,y)==(x,y,x^y) and line(z,y)==(z,y,z^y)
            total+=1
    print("identical marked line pairs",total)


def shape():
    # Assume any single occupied middle letter is allowed. A conditional
    # law on the two outside row letters has uniform marginals, hence is
    # a convex combination of permutations avoiding the forbidden boxes.
    # Record the centre pairs that must be zero, for every such permutation.
    counts={}
    for mask in product([0,1],repeat=9):
        m=sum(mask)
        if m<3:
            continue
        left=[[y for y in V if mask[3*x+y]] for x in V]
        right=[[x for x in V if mask[3*x+y]] for y in V]
        options=[]
        for perm in permutations(V):
            pairs=set()
            for a,j in enumerate(perm):
                if not left[a] or not right[j]:
                    continue
                if max(len(left[a]),len(right[j]))>=2:
                    break
                pairs.add((left[a][0],right[j][0]))
            else:
                options.append(pairs)
        if not options:
            continue
        assert m==3
        used=sum(bool(a) for a in left)
        counts[used]=counts.get(used,0)+1
        if used==2:
            assert len(options[0])==1
            assert all(p==options[0] for p in options)
        else:
            assert used==3
            assert all(len(p)==3 for p in options)
            assert all(len({x for x,y in p})==len({y for x,y in p})==3 for p in options)
    assert counts=={2:36,3:6}
    print("surviving masks before second row or plane test",counts)


def sets():
    top=0
    for mask in range(1<<16):
        S=[x for x in range(16) if mask>>x&1]
        if all((x^y) not in [1,2,4,8,15] for x,y in combinations(S,2)):
            top=max(top,len(S))
    assert top==5
    assert 2*Q(34,100)**2<Q(30,100)
    assert Q(4,3)-Q(6,300**2)>1+Q(33,100)
    assert Q(120000,2**18)+Q(1,16)<1
    print("maximum in four-bit coset",top)


if __name__=="__main__":
    roles()
    shape()
    sets()

