"""Generate and check a bounded integer potential on 7, 11, 13."""
from math import gcd
from pathlib import Path
import re


def allowed(x, steps):
    u = x+1
    for _ in range(steps+1):
        if gcd(u, 1001) > 1:
            return False
        u = 2*u-1
    return True


def edges():
    for x in range(1001):
        v = x+1
        for length in range(14):
            if gcd(v, 1001) > 1:
                break
            if length >= 4:
                for d in range(16, 166, 15):
                    if d == 31:
                        continue
                    y = (2*d*v-2)%1001
                    if allowed(y, 4):
                        yield x, y, length, d
            v = 2*v-1


def main():
    arcs = list(edges())
    active = {x for x in range(1001) if allowed(x, 4)}
    assert all(x%143 == 0 for x in active if allowed(x, 11))
    counts = [len(active)]
    while active:
        active = {y for x,y,_,d in arcs if x in active and d == 16}
        counts.append(len(active))
        assert len(counts) <= 5
    print(len(arcs), "edges, states under repeated d=16", counts)
    w = [64]*1001
    for i in range(1001):
        old = w.copy()
        for x,y,_,d in arcs:
            w[y] = max(w[y], (27*old[x]+d-1)//d)
        if old == w:
            break
    assert all(27*w[x] <= d*w[y] for x,y,_,d in arcs)
    assert min(w)==64 and max(w)==392 and 27*392 <= 166*64
    packed = sum((v-64)*512**x for x,v in enumerate(w))
    print("relaxations, weights, maximum", i, len(set(w)), max(w))
    source = Path(__file__).with_name("OrbitLongSeven.lean").read_text()
    assert re.search(r"def packed : ℕ := (\d+)", source).group(1) == str(packed)


if __name__ == "__main__":
    main()
