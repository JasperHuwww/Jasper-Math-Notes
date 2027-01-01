"""Local arithmetic of the cap-free component reduction."""
from fractions import Fraction as Q
from itertools import product


def lower(v):
    return (Q(4)/v-Q(15,4))/3


def test():
    assert lower(Q(16,51)) == 3
    assert 4*Q(16,51)>1
    assert 1-2*Q(16,51) == Q(19,51)
    assert 1-Q(1,3)-Q(16,51) == Q(6,17)
    assert lower(Q(6,17)) == Q(91,36)>Q(5,2)
    assert Q(51,19)>Q(5,2)
    current = Q(3)
    for floor, new in [(Q(3,4),Q(12,5)),(Q(29,28),Q(11,5))]:
        assert lower(1-1/current) == floor
        current = (15-4*min(floor,Q(1)))/5
        assert current == new
    assert lower(1-1/current) == Q(43,36)
    assert lower(1-Q(127,207)) == current
    assert lower(1-Q(3,5)) == Q(25,12)
    total = 0
    for i in range(401):
        p = Q(207,127)+(Q(11,5)-Q(207,127))*i/400
        for states in product((p, lower(1-1/p)), repeat=3):
            if states.count(p)==2:
                assert sum(states)>5
            if p<=Q(5,3) and states.count(p)<3:
                assert sum(states)>5
            total += 1
    print({"triangle bounds": total, "transport iterations": 2})


if __name__ == "__main__":
    assert __debug__
    test()
