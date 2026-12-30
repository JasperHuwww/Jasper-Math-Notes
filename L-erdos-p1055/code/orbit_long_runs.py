"""Reconstruct the six-level potential and test the finite residue problem."""
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import re


def allowed(x, steps):
    u = x + 1
    for _ in range(steps+1):
        if gcd(u, 143) > 1:
            return False
        u = 2*u-1
    return True


def edges():
    for x in range(143):
        v = x + 1
        for length in range(16):
            if gcd(v, 143) > 1:
                break
            if length >= 4:
                for d in (16,46,61,76,91):
                    y = (2*d*v-2)%143
                    if allowed(y, 4):
                        yield x, y, length, d
            v = 2*v-1


def main():
    arcs = set(edges())
    states = {x for x in range(143) if allowed(x, 4)}
    # All lengths past 11 have x=0, so length 15 more than suffices.
    assert [x for x in range(143) if allowed(x, 11)] == [0]
    active = states.copy()
    counts = [len(active)]
    while active:
        active = {y for x,y,_,d in arcs if x in active and d == 16}
        counts.append(len(active))
        assert len(counts) <= 6
    print("states under repeated d=16", counts)
    assert counts == [48,24,14,7,1,0]
    w = [Fraction(1)] * 143
    for _ in range(143):
        old = w.copy()
        for x,y,_,d in arcs:
            w[y] = max(w[y], old[x]*11776/d**3)
        if old == w:
            break
    assert all(11776*w[x] <= d**3*w[y] for x,y,_,d in arcs)
    assert all(11776*w[x] <= 76**3 for x in states if allowed(x, 9))
    assert 11776*max(w) <= 106**3
    assert {(18,113,7,16), (113,80,6,16), (80,18,4,46)} <= arcs
    values = sorted(set(w))
    multiplier = lcm(*(v.denominator for v in values))
    levels = [int(multiplier*v) for v in values]
    packed = sum(6**x*values.index(v) for x,v in enumerate(w))
    source = Path(__file__).with_name("OrbitLongRuns.lean").read_text()
    assert [int(r) for r in re.findall(r"^  \| [0-4_] => (\d+)$", source, re.M)] == levels
    assert f"wt ({packed} / 6^r % 6)" in source
    print(len(arcs), "edges checked, matched Lean digits and weights", levels)
    assert max(w) == Fraction(279841,4096)
    assert 4096 * 11776**8 > 279841 * (2**34)**3


if __name__ == "__main__":
    main()
