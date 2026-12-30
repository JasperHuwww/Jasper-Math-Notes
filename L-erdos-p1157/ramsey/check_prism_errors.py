"""Exact finite certificates for prism-errors.md. Standard library only."""
from fractions import Fraction as R
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial
from random import Random


def prism():
    faces = [[(i, (i+2) % 6) for i in range(k, 6, 2)] for k in (0, 1)]
    graph = faces[0]+faces[1]+[(i, i+3) for i in range(3)]
    result = []
    for m in range(1, 10, 2):
        slack = []
        for edges in combinations(graph, m):
            degree = [sum(i in edge for edge in edges) for i in range(6)]
            w = sum(d*(d-1)//2 for d in degree)
            t = sum(sum(edge in edges for edge in face) == 2 for face in faces)
            slack.append(9*(m-1)-4*w-6*t)
        assert min(slack) >= 0
        result.append((m, len(slack), min(slack)))
    return result


def evaluate(x,y,z,a,b,c):
    total=x+y+z
    pair=2*(total-x*x-y*y-z*z)
    def wedge(u,v,l):
        return (3-2*u-2*v)*u*v+(1-2*u)*(1-2*v)*l
    star=wedge(x,y,a)+wedge(x,z,b)+wedge(y,z,c)
    trans=a*((1-x-z+b)*(z-c)+(1-y-z+c)*(z-b))
    trans+=b*((1-x-y+a)*(y-c)+(1-y-z+c)*(y-a))
    trans+=c*((1-x-y+a)*(x-b)+(1-x-z+b)*(x-a))
    cycle=(x-a)*(z-b)*(y-c)+(y-a)*(x-b)*(z-c)
    return 3*pair-4*star+4*(trans+cycle)


def brute(x, y, z, a, b, c):
    """Enumerate the three independent, internally correlated error pairs."""
    def law(u, v, s):
        return [(0, 0, 1-u-v+s), (1, 0, u-s), (0, 1, v-s), (1, 1, s)]
    val = 0
    for (i,j,r), (k,l,s), (u,v,t) in product(law(x,y,a),law(x,z,b),law(y,z,c)):
        m = (i ^ k)+(j ^ u)+(l ^ v)
        val += r*s*t*(3*m-4*(m*(m-1)//2)+4*(m == 3))
    return val


def expansion_tests():
    rng = Random(1157396)
    for _ in range(300):
        x,y,z = [R(rng.randrange(51),100) for _ in range(3)]
        a,b,c = [min(u,v)*R(rng.randrange(21),20) for u,v in ((x,y),(x,z),(y,z))]
        assert brute(x,y,z,a,b,c) == evaluate(x,y,z,a,b,c)
        q = x+y+z
        f = 6*q-6*q**2+R(56,27)*q**3
        assert R(26,7)*q+R(23,98)-f == (q-R(3,14))**2*(R(46,9)-R(56,27)*q)
        assert evaluate(x,y,z,0,0,0) == 6*q-6*q**2+8*q*(x*y+y*z+z*x)-16*x*y*z <= f


def midpoint(p, q):
    return tuple((u+v)/2 for u,v in zip(p,q))


def dist(p, q):
    return sum((u-v)**2 for u,v in zip(p,q))


def certificate(i, j, k):
    """Cubic polar values on all vertices of every terminal simplex."""
    def f(x, y, z):
        return (R(26,7)*(x+y+z)+R(23,98)-evaluate(x,y,z,i*x,j*x,k*y)
                -2*(i*x+j*x+k*y))

    @lru_cache(None)
    def polar(p, q, r):
        # Six times the symmetric polar form, exact even with repeated points.
        return (27*f(*[sum(t)/3 for t in zip(p,q,r)])
                -8*sum(f(*midpoint(u,v)) for u,v in ((p,q),(p,r),(q,r)))
                +f(*p)+f(*q)+f(*r))

    def visit(t, depth):
        if all(polar(*s) >= 0 for s in combinations_with_replacement(t,3)):
            return 1,depth
        assert depth < 16
        v,w = max(combinations(range(4),2),key=lambda ab: dist(t[ab[0]],t[ab[1]]))
        mid = midpoint(t[v],t[w])
        children = [visit(t[:u]+(mid,)+t[u+1:],depth+1) for u in (v,w)]
        return sum(p[0] for p in children),max(p[1] for p in children)

    return visit(tuple(tuple(R(m>=3-r,2) for m in range(3)) for r in range(4)),0)


def information():
    def f(q):
        return q*(R(21,10)+58*(R(1,2)-q)**2)-1

    def g(q):
        return R(21,10)+58*(R(1,2)-q)**2-116*q*(R(1,2)-q)

    knots = [R(1,12),R(1,4),R(2,5),R(9,20),R(1,2)]
    coeff = []
    for a,b in zip(knots,knots[1:]):
        coeff.extend([f(a),f(a)+g(a)*(b-a)/3,f(b)-g(b)*(b-a)/3,f(b)])
    assert min(coeff)>0
    for target, bound in ((2,R(694,1000)),(21,R(305,100))):
        assert sum(bound**j/factorial(j) for j in range(18)) > target
    assert 29*R(694,1000)+R(11,10)+R(18,11)+3*R(305,100)+R(29,1000) < R(321,10)
    lam = R(1,232)
    assert 2*(1-lam)/lam == 462
    for j in range(1001):
        q = lam*j/1000
        gap = 1/lam-1+(lam-q)/lam**2-q*(1-q)/lam**2
        assert gap == (lam-q)*(2-lam-q)/lam**2 >= 462*(1-q/lam)
    e = R(1428,10000)
    assert e < R(1,7) and e*462/2>R(321,10)
    gamma = R(999,1000)*116*(e/4/R(321,10))**2
    assert gamma>R(1,7000)
    return min(coeff), gamma


if __name__ == "__main__":
    print("Odd graphs (size, count, minimum slack)", prism())
    expansion_tests()
    print("300 independent 64-state expansions passed")
    table = {u:certificate(*u) for u in product((0,1), repeat=3) if any(u)}
    print("Endpoint (leaves, depth)", table)
    print("Total leaves", sum(v[0] for v in table.values()))
    print("Minimum cubic coefficient and rate", information())
