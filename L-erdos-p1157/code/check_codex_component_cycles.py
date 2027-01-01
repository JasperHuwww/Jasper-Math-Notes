"""Necessary component data for a common signing. Exact integer arithmetic."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, isqrt

from check_codex_composition_directions import graph, star
from check_codex_odd_lists import cycle_typ


def lcm(a,b):
    return a*b//gcd(a,b)


def choices(m):
    # Apply the small-orbit argument to both parts of each split.
    def ok(s):
        if s==1 or s>=15:
            return True
        return s>=5 and m % (2**max(3,(s-1)//2))==0
    return [s for s in range(1,1+m//2) if ok(s) and ok(m-s)]


bits = list(product(range(2),repeat=3))


def candidate(m,t):
    # Normalize the first slice by row and column signs, then the
    # second by its overall sign. All are switches on whole classes.
    sizes = {h:tuple(m-i if s else i for i,s in zip(t,h)) for h in bits}
    def mags(h,v):
        a,b,c = sizes[h]
        sq = v*(a*b*c)
        r = isqrt(int(sq))
        if sq==r*r and r%lcm(a,lcm(b,c))==0:
            return r
    a,b,c = t
    L = lcm(a,lcm(b,c))
    for k in range(0,isqrt(a*b*c)+1,L):
        v = Fraction(k*k,a*b*c)
        E = [mags(h,1-v if sum(h)%2 else v) for h in bits]
        if None in E:
            continue
        p,q,r,s,u,w,l,g = E
        # The normalized slices can be chosen as
        # [cos,sin;-sin,cos] and [sin,-cos;cos,sin].
        # Their mixed product with a transpose is skew.
        signed = [p,q,-r,s,u,-w,l,g]
        lines = []
        for j in range(3):
            lines.append([sum(value//sizes[h][j] for h,value in zip(bits,signed)
                              if h[j]==b) for b in (0,1)])
        assert all(sum(a*a*b for a,b in zip(row,(n,m-n)))==m*m
                   for row,n in zip(lines,t))
        if any((x-y)%4 for x,y in lines) or (sum(x for x,y in lines)-2)%4:
            continue
        yield v


def scan(m):
    # Test the r=1 case separately.
    rem = []
    if isqrt(m)**2==m and isqrt(m)%4==2:
        rem.append("connected")
    for t in combinations_with_replacement(choices(m),3):
        if t==(1,1,1) and m%3==0:
            continue
        D = [s*(m-s) for s in t]
        if not all(isqrt(D[0]*i)**2==D[0]*i for i in D):
            continue
        for v in candidate(m,t):
            rem.append((t,str(v)))
    return rem


def star_counts():
    n = 16
    P = graph(n,star(n),0)[3]
    def path(i):
        return tuple(P[i][j] for j in range(n))
    assert cycle_typ(path(1),path(9))==(2,2,6,6)
    return sum(cycle_typ(path(i),path(j))==(2,2,6,6)
               for i in range(n) for j in range(i))


if __name__=="__main__":
    print("star relative pairs with two sixes",star_counts())
    assert choices(24)==[1,5,6,7,8]
    assert scan(24)==[]
    for m in range(12,101,4):
        print(m,scan(m))
