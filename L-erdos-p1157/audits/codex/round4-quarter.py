"""Independent exact face-stationarity check for matching-quarter (9).

Input: the seven columns in the price table. No project modules are loaded.
Coordinates are (homogeneous scale, U, |g|, |m|). All evaluations and tests
of feasibility are over integers after the coefficient denominators clear.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
from collections import Counter
import hashlib

DATA = Path(__file__).resolve().parents[2] / "ramsey" / "matching_quarter_prices.txt"
stats = Counter()
beta, lam, tau, rho, tangent = map(Q, (".121", ".616", ".117", "-.032", ".487"))
K = (1 - beta - lam) / 3
a = -Q(1, 2) + 16 / (4 + tangent)**2
c = Q(".15") + a + 4*tangent**2 / (4 + tangent)**2
cuts = {Q(0), Q(1)}
for sign in (-1, 1):
    slope = 8800 - 1323*sign
    cuts.update((Q(94, slope), Q(1094, slope + 1000*sign)))
cuts = sorted(cuts)


def product4(x, y):
    return x[0]*y[0] + x[1]*y[1] + x[2]*y[2] + x[3]*y[3]


def det3(x, y, z):
    return (x[0]*(y[1]*z[2]-y[2]*z[1]) + x[1]*(y[2]*z[0]-y[0]*z[2])
            + x[2]*(y[0]*z[1]-y[1]*z[0]))


def normalise(x):
    d = gcd(*x)
    return tuple(i // d for i in x)


def vertices(rows):
    points = set()
    for r, s, t in combinations(rows, 3):
        d = det3(r[1:], s[1:], t[1:])
        if not d:
            continue
        def drop(k):
            return det3(*(v[:k]+v[k+1:] for v in (r,s,t)))
        x = (d, -drop(1), drop(2), -drop(3))
        if d < 0:
            x = tuple(-v for v in x)
        if all(product4(row,x) >= 0 for row in rows):
            points.add(normalise(x))
    return sorted(points)


def face_bases(points, rows):
    # Every positive-dimensional proper face in R^3 arises by intersecting
    # at most two of the supporting planes, including flat polytopes.
    faces = {tuple(points)}
    for row in rows:
        facet = tuple(x for x in points if not product4(row,x))
        if len(facet) > 1:
            faces.add(facet)
            for other in rows:
                edge = tuple(x for x in facet if not product4(other,x))
                if len(edge) > 1:
                    faces.add(edge)
    for face in faces:
        if len(face) <= 1:
            continue
        x = face[0]
        dirs = []
        for y in face[1:]:
            v = normalise(tuple(y[i]*x[0]-x[i]*y[0] for i in range(4)))
            if len(dirs) == 1 and all(v[i]*dirs[0][j]==v[j]*dirs[0][i]
                                       for i,j in combinations(range(1,4),2)):
                continue
            if len(dirs) == 2 and not det3(v[1:],dirs[0][1:],dirs[1][1:]):
                continue
            dirs.append(v)
            if len(dirs) == 3:
                break
        yield face, x, dirs


def det(m):
    if len(m) == 1:
        return m[0][0]
    if len(m) == 2:
        return m[0][0]*m[1][1]-m[1][0]*m[0][1]
    return det3(*m)


def verify(q, pts, rows, faces):
    # Polarisation on the vertices is a sufficient shortcut. If it fails,
    # check the affine stationary equations on every relevant face.
    stats["pieces"] += 1
    vals = {x:q(x) for x in pts}
    if max(vals.values()) > 0:
        raise ArithmeticError(("positive vertex", vals))
    bad = [(x,y) for x,y in combinations(pts,2)
           if q(tuple(i+j for i,j in zip(x,y))) > vals[x]+vals[y]]
    if not bad:
        return
    stats["stationary pieces"] += 1
    if not faces:
        faces.extend(face_bases(pts,rows))

    def bil(x,y):
        return q(tuple(i+j for i,j in zip(x,y))) - q(x) - q(y)

    for face,x,dirs in faces:
        if not any(u in face and v in face for u,v in bad):
            continue
        H = [[bil(u,v) for v in dirs] for u in dirs]
        denom = det(H)
        stats["faces"] += 1
        if not denom:
            # At any stationary point an affine line along a null vector
            # has constant value. A maximum also occurs on the boundary.
            stats["singular"] += 1
            continue
        rhs = [-bil(u,x) for u in dirs]
        nums = [det([row[:j]+[rhs[i]]+row[j+1:] for i,row in enumerate(H)])
                for j in range(len(dirs))]
        z = tuple(denom*x[i]+sum(b*u[i] for b,u in zip(nums,dirs)) for i in range(4))
        if z[0] < 0:
            z = tuple(-b for b in z)
        if all(product4(r,z) >= 0 for r in rows):
            stats["feasible"] += 1
            if q(z) > 0:
                raise ArithmeticError(("positive stationary point", normalise(z)))


def bound(x, axis, sign):
    v = [0]*4
    v[0], v[axis] = -sign*x.numerator, sign*x.denominator
    return tuple(v)


def prices(lo,hi,co):
    pA,pg,pm,pJ,r,p = co
    assert 0 <= lo < hi <= 1 and 0 <= p <= beta
    cp = p/4 if 3*p <= beta else (beta+3*p)**2/(48*beta)
    constant = cp + tau/4 - (1-lam)/12 + Q(".001")
    coeffs = [c-lam, r, rho, lam, lam-a, tau+p, K/1000, pA,
              pg, pm, pJ, constant, Q(".15")]
    scale = lcm(*(x.denominator for x in coeffs))
    C,R,D,L,B,T,J,PA,PG,PM,PJ,F,I = [int(x*scale) for x in coeffs]
    for left,right in zip(cuts,cuts[1:]):
        if left > hi:
            continue
        mid = (left+right)/2
        for sign_m,sign_g,active in product((-1,1), repeat=3):
            # For m>=0 the lower endpoint is m+2z everywhere.
            for use_w in ((True,False) if sign_m==-1 else (False,)):
                rows = [bound(lo,1,1),bound(hi,1,-1),bound(left,3,1),bound(right,3,-1),
                        (0,0,1,0),(1,-1,-1,0),
                        (-active,active,-sign_g*active,2*active)]
                if sign_m == -1:
                    rows.append((0,0,-1,1) if use_w else (0,0,1,-1))
                rows.append((0,1,-1,-1) if use_w else (0,1,-3,-sign_m))
                pts = vertices(rows)
                if not pts:
                    continue
                faces = []
                def regime(s):
                    line = (8800-1323*s)*mid-94
                    if line <= 0:
                        return 0,0
                    if line >= 1000*(1-s*mid):
                        return 1000,-1000*s
                    return -94,8800-1323*s
                h0,h1 = regime(sign_m)
                k0,k1 = regime(-sign_m)
                for high,omit,sgn in product((False,True),(0,1),(-1,1)):
                    def q(point):
                        t,U,z,w = point
                        g,m = sign_g*z,sign_m*w
                        A = U-z if high else (w if use_w else m+2*z)
                        f = U+2*w-t-g
                        h,k = h0*t+h1*w,k0*t+k1*w
                        arc = (h*(f+omit*(t-U+g)) + k*(U+g-w)
                               + (1000*(t-m)-h)*(2*w if omit else (f if active==1 else 0)))
                        return (F*t*t+C*U*t+sgn*(I*(g-m)-R*t)*t+D*m*w
                                +(t-m)*(L*g+omit*(B*U-L*g-T*t))-J*arc
                                -PA*(A*t-U*U)-PG*g*t-PM*m*t-PJ*(m*A+z*z))
                    verify(q,pts,rows,faces)


def check_parameters():
    for e,k,den in [(".15",".06",2100),(".20",".0325",7200),(".225",".017",25000),
                    (".24",".0078",125000),(".25","1/760",4300000),(".251","1/1510",17000000),
                    (".25195","1/36000",10**10),(".25199","1/250000",5*10**11),
                    (".250019","1/760",4300000),(".250015","1/760",4700000)]:
        cap = (Q(".001")-Q(".501")*(Q(e)-Q(".25")))/(1-Q(e))
        multiplier = Q("2.867" if den==4700000 else "2.738")
        assert cap>Q(k) and cap**2*den>multiplier**2
    assert 3*Q(".0893")-2*Q(".0893")**2 < Q(".25199")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_parameters()
    source = DATA.read_bytes()
    print("price SHA256", hashlib.sha256(source).hexdigest(), flush=True)
    lo = Q(0)
    for line in source.decode("ascii").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        end,*fixed = line.split()
        hi = Q(end)
        prices(lo,hi,[Q(int(i),10**6) for i in fixed])
        stats["intervals"] += 1
        lo = hi
    assert lo==1 and stats["intervals"]==116 and stats["pieces"]>0
    print("PASS", dict(stats))
