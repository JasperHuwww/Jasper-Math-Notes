"""Exact finite stress tests for pencil blocks, ordered sites and path charges."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from random import Random


def circle(a, b, t):
    x, y = a
    X, Y = b
    u, v = -x-X+t*(Y-y), -y-Y-t*(X-x)
    return u, v, -x*x-y*y-u*x-v*y


def ev(c, p):
    u, v, r = c
    x, y = p
    return x*x+y*y+u*x+v*y+r


def sgn(d):
    return int(d > 0) - int(d < 0)


def determinant_boxes(pts, h):
    # Column i has zeros in positions i and i+1, indices modulo four.
    assert ev(circle(pts[0], pts[1], 0), pts[0]) == 0
    x, y, z = (tuple(q[j]-pts[0][j] for j in (0, 1)) for q in pts[1:])
    lifted = [(a, b, a*a+b*b) for a,b in (x,y,z)]
    assert sum(lifted[0][j]*
               (lifted[1][(j+1)%3]*lifted[2][(j+2)%3]-
                lifted[1][(j+2)%3]*lifted[2][(j+1)%3])
               for j in range(3)) != 0
    lists = []
    for i in range(4):
        a,b,c,d = pts[i:]+pts[:i]
        branches = [[], []]
        for t in range(-10, 11):
            C = circle(a,b,t)
            assert ev(C,a) == ev(C,b) == 0
            if ev(C,c)*ev(C,d):
                # Interleaved lists stress the depth-two estimate.
                branches[t % 2].append((ev(C,c), ev(C,d)))
        lists.append([tuple(L[j:j+h]) for L in branches
                      for j in range(0,len(L)-h+1,h)])

    def sign(v):
        a,b,c,d = v
        return sgn(a[0]*b[0]*c[0]*d[0] - a[1]*b[1]*c[1]*d[1])

    charged = [dict() for _ in range(4)]
    boxes = bad = choices = 0
    for blocks in product(*lists):
        boxes += 1
        corners = {v:sign([u[i] for u,i in zip(blocks,v)])
                   for v in product((0,-1),repeat=4)}
        values = set(corners.values())
        if len(values) == 1 and 0 not in values:
            for v in product(*blocks):
                assert sign(v) in values
                choices += 1
            continue
        bad += 1
        hit = False
        for i in range(4):
            if any(k[i] == 0 and y*corners[k[:i]+(-1,)+k[i+1:]] <= 0
                   for k,y in corners.items()):
                key = blocks[:i]+blocks[i+1:]
                charged[i][key] = charged[i].get(key,0)+1
                hit = True
        assert hit
    cap = max(max(T.values(), default=0) for T in charged)
    assert 0 < bad < boxes and cap <= 16
    return boxes,bad,choices,cap


def closed_box_test():
    # A circle polynomial with an interior zero invisible on all box edges.
    # Include shifted circles and point intervals.
    intervals = [(j, j+4) for j in range(-21,22,6)] + [(0,0)]
    total = missed = 0
    for a,b,c in product(range(-4,5),range(-4,5),range(15)):
        for (u,v),(s,t) in product(intervals,repeat=2):
            def pol(x,y):
                return (x-a)**2+(y-b)**2-c
            lo = pol(min(v,max(a,u)), min(t,max(b,s)))
            corners = [pol(i,j) for i in (u,v) for j in (s,t)]
            if lo <= 0 <= max(corners):
                total += 1
                if min(corners)>0:
                    missed += 1
                    assert u <= a <= v or s <= b <= t
    assert missed > 0
    return total,missed


def second_sites():
    # X^2+Y^2=2X. A line through the origin of slope s gives the
    # second site (2/(1+s^2),2s/(1+s^2)).
    count = 0
    origin = (0,0)
    for r in product(range(-4,5),repeat=2):
        if r == origin or ev((-2,0,0),r) == 0:
            continue
        for group in (-1,1):
            slopes = []
            for t in range(-18,19):
                u,v,w = circle(origin,r,t)
                if group*v > 0:
                    s = Q(-2-u,v)
                    p = (2/(1+s*s),2*s/(1+s*s))
                    assert ev((u,v,w),p)==ev((-2,0,0),p)==0
                    slopes.append(s)
                    count += 1
            assert len(slopes)==len(set(slopes))
            assert slopes == sorted(slopes) or slopes == sorted(slopes, reverse=True)
    return count


def path_check():
    rng = Random(1085)
    count = 0
    for _ in range(45):
        n = rng.randrange(4,9)
        V = range(n)
        w,s = rng.randrange(2,12),rng.randrange(1,5)
        m = [[0]*n for _ in V]
        for a,b in combinations(V,2):
            m[a][b] = m[b][a] = rng.randrange(7)
        D = [sum(row) for row in m]
        g = [Q(w,max(w,d)) for d in D]
        cost = full = 0
        for a,p,b,q in permutations(V,4):
            c = g[a]*g[p]*g[b]*g[q]
            N = m[p][b]*m[b][q]*m[q][a]
            full += c*N*s
            cost += c*sum(rng.randrange(min(m[a][p],s)+1) for _ in range(N))
            count += 1
        assert cost <= full <= s*w*w*sum(D)
    return count


if __name__ == "__main__":
    for pts in [[(0,0),(2,0),(3,2),(0,3)],
                [(-4,-1),(1,3),(4,-2),(2,0)],
                [(1,0),(4,1),(3,5),(2,-2)]]:
        print("boxes, bad, interpolated choices, maximum directional charge",
              determinant_boxes(pts,3))
    print("quadratic zero boxes, corner misses", closed_box_test())
    print("second sites", second_sites())
    print("weighted ordered paths", path_check())
