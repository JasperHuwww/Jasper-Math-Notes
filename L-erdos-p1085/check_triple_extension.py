"""Exact finite checks for the triple extension and companion arguments."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random


def powers():
    for k in [Q(0), Q(3,11)]:
        w, r, s = 1+k/3, Q(1,3)-2*k/9, 1-2*k/3
        u = Q(8,21)-Q(34,63)*k
        assert r+2*s-w-7*u/2 == 0
        assert r+s-w-u == -Q(1,21)-Q(43,63)*k
        assert 0 < u < Q(39,100)
        t = s/3+2*k
        assert 3*k <= t
        assert 3+4*r+s+2*t == 6*w
        assert 3+4*r+2*s+6*k-t == 6*w
        H = 2-Q(5,6)*w
        assert 2*r+3+w+H == Q(35,6)-Q(7,18)*k
    assert Q(8,21)/(3+Q(34,63)) == Q(24,223)
    assert Q(8,21)/(2+Q(34,63)) == Q(3,20)
    assert 1+Q(5,6)+8+Q(4,3)-6 == Q(31,6)
    assert 1+Q(5,6)+Q(17,8)*4/3+Q(4,3) == 6
    print("triple powers and carrier thresholds checked")


def triples(rng):
    failures = 0
    tests = 0
    for _ in range(160):
        n = rng.randrange(5,15)
        density = rng.randrange(2,10)
        N = [set() for i in range(n)]
        for a,b in permutations(range(n),2):
            if a < b and rng.randrange(10) < density:
                N[a].add(b)
                N[b].add(a)
        T, M, den = rng.randrange(1,6),rng.randrange(2,6),rng.randrange(2,6)
        total = 0
        for a,b,c in permutations(range(n),3):
            t = len(N[a]&N[b]&N[c])
            if t <= M:
                total += t*(t-1)
        low, high, charge = 0,0,0
        for p,q in permutations(range(n),2):
            H = N[p]&N[q]
            for a,b in permutations(H,2):
                bad = 0
                tests += 1
                for c in H-{a,b}:
                    columns = N[a]&N[b]&N[c]
                    assert {p,q} <= columns and not ({a,b,c}&columns)
                    bad += len(columns) <= M
                charge += bad
                if len(H)<T:
                    low += 1
                elif den*bad >= len(H):
                    high += 1
        assert charge == total
        assert low <= n*n*T*T and high*T <= den*total <= den*n**3*M*M
        failures += high
    print("ordered rectangles",tests,"high failures",failures)


def edge_deletion(rng):
    # Every active edge has its own removal time. Other deletions
    # can erase witnesses without contributing to the left charge.
    tests = 0
    for _ in range(800):
        d,e = rng.randrange(2,15),rng.randrange(2,15)
        r, J, R = rng.randrange(4),rng.randrange(1,5),rng.randrange(1,4)
        pairs = [(x,y) for x in range(d) for y in range(e) if rng.randrange(4)]
        rng.shuffle(pairs)
        live = [{b for a,b in pairs if a==x} for x in range(d)]
        g = [0]*e
        for x,y in pairs:
            companions = {z//R for z in range(d) if z//R != x//R and
                          y in live[z] and len(live[x]&live[z])>r}
            if len(companions) < J and rng.randrange(5):
                g[y] += 1
                tests += 1
            live[x].remove(y)
        assert sum(t*t for t in g) <= (1+2*J*R)*sum(g)+r*d*d
    print("edge deletions charged",tests)


if __name__ == "__main__":
    rng = Random(108523)
    powers()
    triples(rng)
    edge_deletion(rng)
