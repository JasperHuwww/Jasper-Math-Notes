"""Finite exact checks for remote pencils, annuli and plane classes."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random


def exponents():
    margins = []
    for v,a in product([Q(1,3),Q(4,11)],[Q(0),Q(1,125)]):
        h = Q(2,3)-5*v/6
        r = Q(1,3)-2*v/3+2*a/3
        s = 1-2*v+2*a
        u = Q(3,20)
        assert 2*a+Q(3,2)-3*r/2 == 1+v+a
        assert max(s-2*u,2*s-9*u/2) <= Q(37,750)
        margins.append(1+2*v+2*a-(2*r+2*Q(37,750)+2*a+2-2*v))
        margins.append(2-(2*r+2*a+h+1+v))
        margins.append(2-(3*r+2*u+1+v-a))
        for g in [h,a+(1-v)/2,8*a/9+4*(1-v)/9+h/3]:
            margins.append(2-(1+v+2*r+g))
    assert min(margins) == Q(1,1350)
    return min(margins)


def check_pencils():
    # An inversion has turned the test pencil into lines through v.
    # Group chords of a rational unit circle by their line at v and
    # check disjoint endpoints and the rank-distance cutoff.
    ts = [Q(t,3) for t in range(-12,13)]
    pts = [((1-t*t)/(1+t*t), 2*t/(1+t*t)) for t in ts]+[(Q(-1),Q(0))]
    n = len(pts)
    lines = []
    for i,j in combinations(range(n),2):
        x,y = pts[i]
        u,v = pts[j]
        lines.append((y-v,u-x,x*v-u*y,i,j))
    checks = 0
    worst = 0
    for s in range(1,6):
        short = [l for l in lines if min(l[4]-l[3],n+l[3]-l[4]) <= s]
        intersections = {}
        for (a,b,c,i,j),(d,e,f,k,l) in combinations(short,2):
            if len({i,j,k,l}) < 4:
                continue
            det = a*e-b*d
            if det == 0:
                continue
            pole = ((b*f-c*e)/det,(c*d-a*f)/det)
            hits = intersections.setdefault(pole,set())
            hits.update([(i,j),(k,l)])
        for pole,hits in intersections.items():
            assert len({i for chord in hits for i in chord}) == 2*len(hits)
            assert len(hits) <= 2*s
            worst = max(worst,Q(len(hits),s))
            checks += 1
    assert worst == 2
    return checks


def check_arms():
    count = 0
    for t in range(2,31):
        for delta in [0,1]:
            arms = [(i,j) for i in range(1,2*t+1) for j in range(1,2*t+1)
                    if t <= i+j-delta < 2*t]
            for tag in [True,False]:
                pairs = [(i,j) for i,j in arms if (i>=j)==tag]
                left = set(i for i,j in pairs)
                right = set(j for i,j in pairs)
                for x,y in product(left,right):
                    assert t <= 2*(x+y-delta) and x+y-delta <= 4*t
                    count += 1
    return count


PERMS = [(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2)))
         for p in permutations(range(4))]


def det4(rows):
    return sum(sign*rows[0][i]*rows[1][j]*rows[2][k]*rows[3][l]
               for (i,j,k,l),sign in PERMS)


def connector(p,b,k):
    # In inverted coordinates (X-1,Y-2), the connector has power
    # k at (1,2). Multiply the coefficients by p*b to stay integral.
    u,v = -b*(p*p+k),-p*(b*b+k)
    return ((k+5)*p*b-u-2*v, u-2*p*b, v-4*p*b, p*b)


def lift(x,y):
    # Inversion about zero, homogeneous lift scaled by x^2+y^2.
    return (1,x,y,x*x+y*y)


def check_mixing():
    C,F = (-2,0,1,0),(-1,1,0,0)
    rng = Random(1085)
    valid = cyclic = equal = 0
    for _ in range(10000):
        p,b,a,q = [sgn*rng.randrange(9,28) for sgn in (1,1,-1,-1)]
        k,l = rng.choices([0,2,5,-11,91,-35,153,-100,73],k=2)
        D,E = connector(p,b,k),connector(a,q,l)
        if not D[0] or not E[0]:
            continue
        verts = (lift(1+a,2),lift(1+p,2),lift(1,2+b),lift(1,2+q))
        rows = (C,D,F,E)
        m = [[sum(x*y for x,y in zip(pt,c)) for c in rows] for pt in verts]
        assert all(m[i][i] == m[i][i-1] == 0 for i in range(4))
        assert (det4(verts)==0) == (p*a == b*q)
        assert (det4(rows)==0) == (k == l)
        if sum(x==0 for row in m for x in row) != 8:
            continue
        assert (det4(m)==0) == (p*a == b*q or k == l)
        cyclic += p*a == b*q
        equal += k == l
        valid += 1
    assert cyclic and equal
    return valid,cyclic,equal


def check_sampling():
    # Pair candidates can share any intervening marks. Exhaust
    # correlated samples, conditional on both endpoints.
    rng = Random(1085)
    checks = 0
    for t in range(1,6):
        p = Q(1,4*t)
        for _ in range(20):
            marks = list(range(7))
            family = [set(rng.sample(marks,rng.randrange(min(2*t,8))))
                      for j in range(20)]
            expectation = Q()
            for bits in product([0,1],repeat=7):
                subset = {i for i in marks if bits[i]}
                survivors = sum(not bool(subset & a) for a in family)
                if survivors >= len(family)/4:
                    expectation += p**len(subset)*(1-p)**(7-len(subset))*survivors
            assert 4*expectation >= len(family)
            checks += 1
    return checks


if __name__ == "__main__":
    print("minimum exponent margin",exponents())
    print("correlated endpoint samples", check_sampling())
    print("remote pencil tests",check_pencils())
    print("recombined arm pairs",check_arms())
    print("eight zeros, cyclic, matching plane",check_mixing())
