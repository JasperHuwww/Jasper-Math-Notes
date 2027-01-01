"""Independent finite tests for the actual-table audit. Use Python with assertions."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from random import Random

rng = Random(711572)


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def check_forms():
    axes = [(1, 0), (0, 1), (1, -1), (1, 1), (1, -2), (-2, 1)]
    for m in (3, 5, 7, 9, 15, 25, 35, 45, 49, 55, 75):
        failures = [(a, b) for a, b in combinations(axes, 2) if gcd(det(a, b), m) != 1]
        assert len(failures) == (3 if m % 3 == 0 else 0)
        assert all(a in axes[3:] and b in axes[3:] for a, b in failures)
    # Use the full list of vertex and edge forms of a complete graph.
    # Work with integer forms. Units on the distinguished form are +/-1, +/-2.
    count = 0
    for n in range(2, 9):
        def vector(i, val=1, rest=0, w=0):
            return (w,) + tuple(val if a == i else rest for a in range(n))
        def evaluate(form, direction):
            return sum(a*b for a, b in zip(form, direction))
        W = vector(-1, w=1)
        forms = {}
        for i in range(n):
            unit = vector(i)
            for sign in (-1, 1):
                forms[vector(i, sign, w=1)] = [W, unit, vector(i, sign, w=1)]
            forms[vector(i, 2)] = [unit, vector(i, 1, -1, 1), vector(i, 1, -1, -1)]
        for i, j in combinations(range(n), 2):
            form = tuple(a+b for a, b in zip(vector(i), vector(j)))
            forms[form] = [vector(i), vector(j), vector(i)]
        for target, dirs in forms.items():
            assert all(abs(evaluate(target, d)) in (1, 2) for d in dirs)
            assert all(any(evaluate(f, d) == 0 for d in dirs) for f in forms if f != target)
            count += 1
        for i in range(n):
            dirs = [W, vector(i, 1, -1, 1), vector(i, 1, -1, -1)]
            assert all(any(evaluate(f, d) == 0 for d in dirs) for f in forms)
            dirs = [W, vector(-1, rest=1, w=1), vector(-1, rest=-1, w=1)]
            assert all(any(evaluate(f, d) == 0 for d in dirs) for f in forms)
    print("ordinary graph forms checked", count)


def square_laws():
    total = invalid = 0
    for n in (3, 5, 9, 15, 25, 35, 45):
        # The projected exponent n^2 can exceed the central exponent n.
        def mul(g, h):
            (x, y), z = g
            (s, t), w = h
            return (((x+s) % (n*n), (y+t) % (n*n)), (z+w+x*t-y*s) % n)
        def inv(g):
            (x, y), z = g
            return ((-x % (n*n), -y % (n*n)), -z % n)
        def symbol(x, y):
            return mul(x, inv(y))
        origin, col = (n+1, 2*n+2), (n+3, 2*n+1)
        a, b = (n+2, 1), (1, n+1)
        e = 2
        f = e+det(a, b)
        seen = set()
        for w, u, v in product(range(n), repeat=3):
            x0 = mul((origin, w), (a, u))
            x1 = mul((origin, w), (b, v))
            y0 = mul((col, w), inv((a, u-2*e)))
            y1 = mul((col, w), inv((b, v-2*f)))
            step = mul(inv(x0), x1)
            assert mul(y1, step) == y0
            assert symbol(x0, y1) == symbol(x1, y0)
            seen.add((x0[1], y1[1], step[1]))
            total += 1
            if n in (15, 45):
                ternary = n//5
                other = mul((col, w), inv((b, v-2*(f+ternary))))
                mismatch = (symbol(x0, other)[1]-symbol(x1, y0)[1]) % n
                assert mismatch % ternary == 0 and mismatch % 5 != 0
                invalid += 1
        assert len(seen) == n**3
    print("true edge inputs", total, "deliberately invalid copies", invalid)


def p_adic_faces():
    trials = wrong = 0
    for p in (3, 5):
        for power in (2, 3, 4):
            n, L = p**power, p**(power-1)
            # One possible second-slice coefficient is u(a)=a+p*private(a).
            for _ in range(120):
                a, b, h, k, t = [rng.randrange(L) for _ in range(5)]
                private = [rng.randrange(L) for _ in range(L)]
                m = {}
                def terms(i, j, s):
                    x, y = (a+i*h+s*t) % L, (b+j*k+s*t) % L
                    if (x, y) not in m:
                        m[x, y] = (rng.randrange(L), rng.randrange(L))
                    return (*m[x, y], x+p*private[x], y+p*private[y])
                cube = [(i, j, s, (-1)**(i+j+s), *terms(i, j, s))
                        for i, j, s in product(range(2), repeat=3)]
                for da, db, dh, dk, dt in [(1,0,-1,0,0), (0,1,0,-1,0), (1,1,0,0,-1)]:
                    def evaluate(mult):
                        return sum(sign*((mult*alpha-v)*(da+i*dh+s*dt)
                                         +(mult*beta+u)*(db+j*dk+s*dt))
                                   for i,j,s,sign,alpha,beta,u,v in cube) % n
                    # Evaluate the character directly on the full group.
                    args = [rng.randrange(n) for _ in range(5)]
                    def phase(A, B, H, K, T):
                        val = 0
                        for i,j,s,sign,alpha,beta,u,v in cube:
                            x, y = A+i*H+s*T, B+j*K+s*T
                            val += sign*(p*(alpha*(x % L)+beta*(y % L))+u*y-x*v)
                        return val % n
                    moved = [x+y for x, y in zip(args, (da, db, dh, dk, dt))]
                    delta = (phase(*moved)-phase(*args)) % n
                    assert delta == evaluate(p) and delta % p == 0
                    wrong += int(delta != evaluate(L))
                    trials += 1
    assert wrong > 0
    print("second-slice faces", trials, "failures using L instead of p", wrong)


def conditional_test():
    # Three vertices of a path. Costs are charged to the copy labelling the edge.
    n, sigma = 3, Q(2, 3)
    records = range(5)
    no_support = 0
    for j in (2, 3):
        for _ in range(600):
            def law():
                while True:
                    weights = [rng.randrange(4) for s in records]
                    if sum(weights):
                        return [Q(t, sum(weights)) for t in weights]
            pi = [law() for h in range(j)]
            scores = [[Q(rng.randrange(5), 4) for i in range(n)] for s in records]
            response = [[[Q(rng.randrange(5), 4) for i in range(n)]
                         for s in records] for h in range(j)]
            flag = [rng.randrange(2) for s in records]
            lhs = h_loss = error = edge = 0
            for s in records:
                low = min(row[s] for row in pi)
                no_support += int(low == 0)
                if not flag[s]:
                    continue
                advantage = sum(w**j for w in scores[s])-n*sigma
                lhs += pi[0][s]*advantage
                h_loss += (pi[0][s]-low)*max(0, advantage)
                for h in range(j):
                    if advantage > 0:
                        error += low*sum(max(0, y-x) for x,y in zip(response[h][s], scores[s]))
                for h, i, k in [(0, 0, 1), (j-1, 1, 2)]:
                    # Minimum possible within-copy overlap at fixed marginals.
                    if advantage > 0:
                        edge += low*max(0, response[h][s][i]+response[h][s][k]-1)
            assert lhs <= h_loss+error+edge
    print("conditional flag tests", 1200, "records missing in some copy", no_support)


if __name__ == "__main__":
    check_forms()
    square_laws()
    p_adic_faces()
    conditional_test()
