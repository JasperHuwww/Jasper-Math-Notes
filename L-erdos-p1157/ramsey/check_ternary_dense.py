"""Finite component checks for ternary-dense.md."""
from itertools import product, permutations
from check_heavy_transversals import line
from check_grouped_transversals import direction
from check_ternary_states import rec,trans


def lists():
    tests=0
    for m in range(4,28):
        B=line(1,(1<<m)-2)
        assert tuple(x&1 for x in B)==(1,0,1)
        for H,roles in [([1+(1<<j) for j in range(m,2*m)],(13,21,31)),
                        ([(1<<j)-1 for j in range(2,m)],(13,23,31))]:
            assert all(h&1 and h not in B for h in H)
            for x in (B[0],B[2]):
                assert len({line(x,h) for h in H})==len(H)
            for h in H:
                assert tuple(direction(x,h) for x in B)==roles
                tests+=1
    print("affine role checks",tests)


def forced(a,b):
    # Positive probability of a nonempty middle set, whose distribution
    # is pairwise independent of each outside row.
    for x,y in [(a,b),(b,a)]:
        n,r=x
        if r and y[0]==3:
            return True
        if n>=2 and y[0]>=2 and n==r:
            return True
    return False


def outside():
    masks=[(sum(a), rec(a),rec(trans(a))) for a in product((0,1),repeat=9) if sum(a)]
    valid={(x,y) for m,x,y in masks if m>=3 and not forced(x,y)}
    assert valid=={((2,1),(2,1)),((3,0),(3,0))}
    assert all(forced(x,y) for m,x,y in masks if m>=4)
    d={x for x,y in valid}
    n=miss=0
    for m,x,y in masks:
        if m>=4:
            for a,b in product(d,repeat=2):
                assert forced(a,y) or forced(x,b)
                n+=1
                if not forced(a,y):
                    miss+=1
    print("outside checks",n,"one-list misses",miss)


def middle():
    # Conditional on the set having a given positive size, the joint
    # law of the two uniform row letters is doubly stochastic after scaling.
    # Enumerate permutation matrices to check the linear bounds.
    # Row counts are canonical up to a permutation of letters.
    first=(2,1,0)
    count=0
    for third in [(3,0,0),(2,1,0),(1,1,1)]:
        for size in (1,2,3):
            for p in permutations(range(3)):
                if any(first[i] and third[p[i]] and max(first[i],third[p[i]],size)>1
                       for i in range(3)):
                    continue
                count+=1
                if third==(3,0,0):
                    # Every such permutation must use (2,0), of mass 1/9
                    # under the unconditional independent row law.
                    assert p[2]==0
                elif third==(2,1,0):
                    assert p[0]==2 and size==1
                else:
                    raise AssertionError("full third and a repeated first")
    assert count>0
    print("surviving conditional permutations",count)


if __name__=="__main__":
    lists()
    outside()
    middle()

