"""Finite checks for the nonsplit mixed inverse and paired graph transfer."""
from itertools import product, combinations
from random import Random

SEED = 11571171


def cubic():
    # A mixed cubic on Z/9. Values below are numerators modulo 3.
    def Q(x):
        return ((x % 3)**2*((x % 9)//3)) % 3

    def P(x, y):
        assert (x-y) % 3 == 0
        return (x*x*((x-y)//3)) % 3

    for x, h, h1, h2 in product(range(9), range(0,9,3), range(0,9,3), range(0,9,3)):
        y = (x+h) % 9
        assert P(x,y) == (Q(x)-Q(y)) % 3
        assert (P(x+h1,y+h2)-P(x+h1,y)-P(x,y+h2)+P(x,y)) % 3 == 0
        assert (Q(x+h1)-Q(x)) % 3 == P(x+h1,x)

    def difference(g, h):
        return [(g[(i+h) % len(g)]-a) % 3 for i,a in enumerate(g)]

    failures = 0
    q = [Q(x) for x in range(9)]
    for d in product(range(9),repeat=4):
        g = q
        for step in d:
            g = difference(g, step)
        if any(g):
            assert all(t % 3 for t in d)
            failures += 1
    assert failures
    # Q itself can be split as x^3/27 minus a function of x mod 3.
    for x in range(9):
        assert (9*Q(x)-(x**3-(x%3)**3)) % 27 == 0
    # In two variables, third differences with one restricted direction disprove
    # every representation as a circle cubic plus a residue function.
    def third(a,b,c):
        total = 0
        for e in product((0,1), repeat=3):
            x,y = [sum(t*h for t,h in zip(e,row)) % 9 for row in zip(a,b,c)]
            total += (-1)**(3-sum(e))*x*x*(y//3)
        return total % 3
    assert third((1,0),(1,0),(0,3)) == 2
    assert third((3,0),(1,0),(0,1)) == 0
    print("Z/9 fourth derivatives, failures without a restricted step", 9**4, failures)


def test_killing():
    checks = 0
    for m in (3,5,9,15,27):
        for n in range(2,9):
            def forms(a):
                w, z = a[0], a[1:]
                return ([w+t for t in z]+[w-t for t in z]+[2*t for t in z]+
                        [z[i]+z[j] for i,j in combinations(range(n), 2)])

            def move(w, values):
                return [w]+values

            def at(i):
                return [int(j==i) for j in range(n)]

            def direction_list():
                for sign in (1,-1):
                    for i in range(n):
                        yield [move(1,[0]*n),move(0,at(i)),move(1,[sign*t for t in at(i)])]
                for i in range(n):
                    yield [move(0,at(i))]+[move(w,[2*t-1 for t in at(i)]) for w in (1,-1)]
                for i,j in combinations(range(n),2):
                    yield [move(0,at(i)),move(0,at(j)),move(0,at(i))]

            for target, ds in enumerate(direction_list()):
                assert any(d[0]==0 for d in ds)
                for j, changes in enumerate(zip(*(forms(d) for d in ds))):
                    if j == target:
                        assert all(pow(x,-1,m) for x in changes)
                    else:
                        assert any(x % m == 0 for x in changes)
                checks += 1
            ds = [move(1,[t]*n) for t in (0,1,-1)]
            assert all(any(v % m == 0 for v in group) for group in zip(*(forms(d) for d in ds)))
    print("ordinary targets killed with one fixed-w direction", checks)


def edge_checks(rng):
    tests = failed = nonzero = 0
    for m in (3,5,9,15,27,45,81):
        # The central ambient group is larger than the correction subgroup K.
        # B is the determinant modulo m, embedded into Z/(3m) as a multiple of 3.
        n = 3*m

        def vec():
            return (rng.randrange(n), rng.randrange(n))

        def add(a,b,t=1):
            return ((a[0]+t*b[0]) % n, (a[1]+t*b[1]) % n)

        def B(a,b):
            return 3*(a[0]*b[1]-a[1]*b[0]) % n

        def sym(x,y):
            return add(x[0],y[0],-1), (x[1]-y[1]-B(x[0],y[0])) % n

        for _ in range(300):
            a,b,d0,d1 = vec(),vec(),vec(),vec()
            w,u,v = (rng.randrange(n) for _ in range(3))
            e0 = 3*rng.randrange(m)
            e1 = (e0+B(d0,d1)) % n
            xs = [(add(a,d), (w+z+B(a,d)) % n) for d,z in ((d0,u),(d1,v))]
            yy = []
            for h in range(2):
                lifts = [(e+9*h*rng.randrange(m)) % n for e in (e0,e1)]
                ys = [(add(b,d,-1), (w-z+2*e-B(b,d)) % n)
                      for (d,z),e in zip(((d0,u),(d1,v)),lifts)]
                yy.append(ys)
                first, second = sym(xs[0],ys[1]),sym(xs[1],ys[0])
                assert first[0] == second[0]
                assert (first[1]-second[1]) % n == 2*(lifts[0]-lifts[1]+B(d0,d1)) % n
                if h == 0:
                    assert first == second
                else:
                    failed += first != second
            for i in range(2):
                delta = (yy[1][i][1]-yy[0][i][1]) % n
                assert delta % (9 if m % 3 == 0 else 3) == 0
                nonzero += delta != 0
                if m % 3 == 0:
                    assert (xs[i][1]+yy[0][i][1]) % 9 == (xs[i][1]+yy[1][i][1]) % 9
            tests += 1
    assert failed and nonzero
    print("valid edges, invalid alternate copies, nonzero diagonal changes", tests,failed,nonzero)
    # K intersect 3Z can be strictly larger than 3K.
    assert 3 in {3*t % 9 for t in range(9)} and 3 not in {3*t % 9 for t in (0,3,6)}


def triangular(rng):
    # For matrices over cyclic rings of nonprime order, rank over a field cannot be used.
    def size(matrix,m):
        n = len(matrix)
        return len({tuple(sum(x*y for x,y in zip(row,t)) % m for row in matrix)
                    for t in product(range(m), repeat=n)})

    tests = 0
    for m in (3,5,9,15):
        for n in (1,2,3):
            for _ in range(30):
                a = [[rng.randrange(m) for i in range(n)] for j in range(n)]
                initial = size([row[1:] for row in a[1:]],m)
                x = size(a,m)
                a[0][0] = (a[0][0]+rng.randrange(1,m)) % m
                y = size(a,m)
                assert min(x,y) >= initial and max(x,y) >= 2*initial
                tests += 1
    print("two choices at the new diagonal entry", tests)


if __name__ == "__main__":
    rng = Random(SEED)
    cubic()
    test_killing()
    edge_checks(rng)
    triangular(rng)
