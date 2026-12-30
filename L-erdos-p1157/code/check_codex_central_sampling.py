"""Finite incidence and sampling tests for central-sampling.md. Python 3.9."""

from itertools import product, permutations
from random import Random

rng = Random(11570755)


def dot(a, b, p):
    return sum(x*y for x, y in zip(a, b)) % p


def vec(p, *args):
    return tuple(sum(v) % p for v in zip(*args))


def mul(x, a, p):
    return tuple(x*t % p for t in a)


def wedge(x, y, p):
    return tuple((x[i]*y[j]-x[j]*y[i]) % p
                 for i in range(len(x)) for j in range(i+1, len(x)))


def draw(p, d):
    return tuple(rng.randrange(p) for _ in range(d))


def check_directions():
    forms = [(1,0,0), (0,1,0), (1,0,1), (0,1,1),
             (1,-1,0), (1,-1,1), (1,-1,-1)]
    dirs = {0: [(1,1,0), (1,0,0), (1,0,-1)],
            4: [(0,1,-1), (1,0,-1), (1,0,0)],
            5: [(0,0,1), (1,1,-1), (1,0,1)]}
    def ok(p, r, ds):
        return all(dot(forms[r], d, p) for d in ds) and all(
            i == r or any(not dot(f, d, p) for d in ds)
            for i, f in enumerate(forms))
    for p in (3, 5, 7, 11):
        good = set()
        for r, ds in dirs.items():
            assert ok(p, r, ds)
            for flip, swap in product(range(2), repeat=2):
                new = [(x+flip*t, y+flip*t, (-1)**flip*t) for x,y,t in ds]
                if swap:
                    new = [(y,x,t) for x,y,t in new]
                hits = [i for i in range(7) if ok(p, i, new)]
                assert len(hits) == 1
                good.update(hits)
        assert len(good) == 7
    assert not ok(2, 5, dirs[5])
    return 28


def check_square(p):
    # The first three central coordinates are the active wedge.
    # An extra two coordinates permit nonconstant polynomials on W.
    cases = changes = 0
    for _ in range(360):
        i0, j0, h, k, outside = [draw(p, 3) for _ in range(5)]
        def step():
            return vec(p, mul(rng.randrange(p), h, p), mul(rng.randrange(p), k, p))
        i, j, s = vec(p,i0,step()), vec(p,j0,step()), step()
        def B(x,y):
            return wedge(x,y,p)+(0,0)
        A, D = B(i,s), B(j,s)
        u,v,t = [draw(p,5) for _ in range(3)]
        row = vec(p,u,t,A)
        col = vec(p,v,t,D)
        a,b = vec(p,i,s),vec(p,j,s)
        forms = []
        weights = draw(p,5)
        def polynomial(r):
            x,y = r[3:]
            return dot(weights, (1,x,y,x*y,x*x),p)
        for r,c in product(range(2),repeat=2):
            x,y = [i,a][r], [j,b][c]
            U,V = [u,row][r],[v,col][c]
            u1,v1 = vec(p,u,mul(r,t,p)),vec(p,v,mul(c,t,p))
            z = vec(p,U,mul(-1,V,p),mul(-1,B(x,y),p))
            ideal = vec(p,u1,mul(-1,v1,p),mul(-1,B(i0,j0),p))
            assert (polynomial(U),polynomial(V),polynomial(z)) == (
                polynomial(u1),polynomial(v1),polynomial(ideal))
            forms.append(z)
            changes += z != ideal
            cases += 1
        assert forms[0] == forms[3]
    assert changes > 0
    return cases, changes


def check_mixed(p):
    # Delta of a degree-four function has vanishing fourth difference.
    good = 0
    for _ in range(256):
        a,b,c,d,h,*rs = [draw(p,4) for _ in range(9)]
        def psi(z):
            return ((dot(z,a,p)*dot(z,b,p)+dot(z,c,p))*
                    (dot(z,c,p)*dot(z,d,p)+dot(z,a,p))) % p
        reconstruction = 0
        for mask in product(range(2),repeat=4):
            if sum(mask):
                x = vec(p,*(mul(bit,r,p) for bit,r in zip(mask,rs)))
                reconstruction += (-1)**(1+sum(mask))*(psi(vec(p,x,h))-psi(x))
        assert reconstruction % p == psi(h)
        good += 1
    return good


def check_law(p):
    # V=F_p, k=2, all formal affine coefficients including dependent maps.
    values = list(product(range(p),repeat=2))
    n = 0
    for r,s,t in product(values,repeat=3):
        if t == (0,0):
            continue
        mass = {}
        for i,j,h in product(range(p),range(p),values):
            out = ((i+dot(h,r,p))%p, (j+dot(h,s,p))%p, dot(h,t,p))
            mass[out] = mass.get(out,0)+1
        assert len(mass) == p**3 and set(mass.values()) == {p}
        n += 1
    return n


if __name__ == "__main__":
    print("directions", check_directions())
    print("square slots, changed arguments", [check_square(p) for p in (3,5,7)])
    print("subset identities", sum(check_mixed(p) for p in (3,5,7)))
    print("projection laws", check_law(3))
