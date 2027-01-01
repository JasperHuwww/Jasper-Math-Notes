"""Exact local checks of the common-list and agreement inequalities."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

d = Q(1,15)
stats = Counter()


def configurations():
    for x, y in product(range(3), repeat=2):
        yield ("simplex", x, y), {(a, x, y) for a in range(3)}
        for a in range(3):
            yield ("single", a, x, y), {(a, x, y)}
    for a, axis, x in product(range(3), range(2), range(3)):
        yield ("star", a, axis, x), {(a, x, j) if axis else (a, j, x) for j in range(3)}


def contrast(cells, axis):
    return sum(2 if x == y == 0 else -1 if min(x,y)==0 else Q(1,2)
               for a,x,y in cells if a==axis)


def check_positions():
    # A finite dual valid on every shape before passing to the cut estimates.
    mass = Q(0)
    expected = Counter()
    single = Counter()
    simplex = Q(0)
    p = Q(13,7)
    for key, cells in configurations():
        flag = int(key[0]=="single")
        a,b,c = (int(flag and (axis,0,0) in cells) for axis in range(3))
        diff = contrast(cells,0)+contrast(cells,1)-2*contrast(cells,2)
        assert 3*(a+b-c)<=flag+diff
        assert 3*(a+b)-2*c <= Q(4,3)*flag+Q(5,6)*diff
        stats["dual shapes"] += 1
        # A local probability law meeting the position count at equality.
        if key[0]=="simplex":
            w = d - int(key[1:]==(0,0))*Q(1,35)
            if key[1:]==(0,0):
                simplex += w
        elif key[0]=="single":
            w = Q(int(key[2:]==(0,0)),35)
            single[key[1]] += w
        else:
            w = Q(int(key[1]!=2),35)
        assert w>=0
        mass += w
        for e in cells:
            expected[e]+=w
    assert mass==1 and sum(single.values())==(3-9*d*(2*p+1))/2
    for axis,x,y in product(range(3),repeat=3):
        assert expected[axis,x,y] == (1 if axis==2 else p)*d
        stats["equality cells"] += 1
    assert 3*single[0]+simplex==3*single[1]+simplex==p*d
    assert single[2]+simplex==d
    assert Q(4,3)*sum(single.values())==2*(p-1)*d


def constants():
    assert 5*Q(25,12)+Q(7,18)*Q(23,15)-11 == Q(7,540)
    assert Q(16,1)/Q(2,5)-12*Q(11,5)-9 == 3*Q(23,15)
    low, high = Q(207,127), Q(11,5)
    for i in range(1001):
        p = low + (high-low)*i/1000
        r = 1-1/p
        assert 16/(p-1)**2 > Q(165,4)/p**2
        floor = (16/r-9-Q(15,4)*(11/p-5))/12
        assert floor >= Q(61,36) > Q(5,3)
        assert 177*Q(1,5)==12*Q(11,5)+9
        if p<=Q(13,7):
            assert (16/r-Q(51,2))/Q(9,2) >= Q(55,27)>2
        if p>=Q(177,97):
            assert abs(2/p-1)<=Q(17,177)
        stats["level checks"] += 1
    assert 15*Q(17,177)<2
    for m in range(1,16):
        for both, neither, only_x in product(range(m+1),repeat=3):
            only_y=m-both-neither-only_x
            if only_y<0:
                continue
            if min(only_x+both,only_y+both)*high<m:
                continue
            if max(only_x+both,only_y+both)*Q(177,97)>m:
                continue
            stats["pattern counts"] += 1
            if both+neither<=1:
                if not neither:
                    assert only_x and only_y
                else:
                    assert m>=11 and 2*m*d>1


def swap():
    # Given an active abxy, the three relevant link edges preserve their marks.
    for values in product(range(2),repeat=8):
        abx,axb,aby,ayb,axy,ayx,member,active=values
        if not (abx and axb and active):
            continue
        if (abx,axb,ayb)!=(aby,axy,ayx):
            continue
        assert (member and aby and ayb)==(member and axy and ayx)
        stats["swap patterns"] += 1


if __name__=="__main__":
    assert __debug__
    check_positions()
    constants()
    swap()
    print(dict(stats))
