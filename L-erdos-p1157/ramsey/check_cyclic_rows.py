"""Exact degree-six simplex certificate for cyclic-rows.md. Standard library only."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial, prod, lcm

a = Q(2,5)
deg = 6
inds = [v for v in product(range(7),repeat=4) if sum(v)==deg]
pairs = list(combinations(range(4),2))


def gap(u,j,h,beta,other):
    v,w = j+h,j-h
    B = (beta+other)/2
    Z = beta*w+other*v-v*w
    T = u*u+h*h
    q = 2*a*T-a*a*u
    J = u**3+3*u*h*h-q
    cov = u*(1-u)+h*h-j
    lhs = 2*q-3*J/2-T+(Z+v*w)/2
    rhs = (-Q('.62')+Q('1.551')*u-Q('.5285')*(j+T-u)+Q('1.944')*(B-T)
           -Q('2.336')*Z+Q('1.81')*((u-a)**2-h*h)+Q('10.232')*cov**3)
    return lhs-rhs


def coeffs(b,c):
    # Barycentric coordinates are the four column pattern probabilities 00,11,10,01.
    values = {}
    for pt in product(range(7),repeat=4):
        n = sum(pt)
        if n>deg:
            continue
        if n==0:
            values[pt] = Q(0)
            continue
        _,p,v,w = (Q(z,n) for z in pt)
        j,h = (v+w)/2,(v-w)/2
        values[pt] = n**deg*gap(p+j,j,h,b*v,c*w)
    # Mixed finite differences extract monomial coefficients times alpha!.
    # Divide by deg! for Bernstein coefficients on the original simplex.
    C = []
    for I in inds:
        s = 0
        for L in product(*(range(i+1) for i in I)):
            s += (-1)**(deg-sum(L))*prod(comb(i,l) for i,l in zip(I,L))*values[L]
        C.append(s/factorial(deg))
    den = lcm(*(x.denominator for x in C))
    return [int(x*den) for x in C], den


def matrix(i,j):
    # Replace vertex i by the midpoint of i,j, scaling all coefficients by 2^6.
    rows = []
    for I in inds:
        row = []
        for l in range(I[i]+1):
            L = list(I)
            L[i] -= l
            L[j] += l
            row.append((inds.index(tuple(L)),comb(I[i],l) << (deg-I[i])))
        rows.append(row)
    return rows


matrices = {(i,j):matrix(i,j) for i in range(4) for j in range(4) if i!=j}


def certify(b,c):
    C,den = coeffs(b,c)
    vertices = [tuple(int(i==j) for j in range(4)) for i in range(4)]
    stack = [(C,vertices,0)]
    count,depth,least = 0,0,Q(10)
    while stack:
        values,points,r = stack.pop()
        if min(values)>0:
            least = min(least,Q(min(values),den << (deg*r)))
            count += 1
            depth = max(depth,r)
            continue
        if r>=64 or count>100000:
            raise ArithmeticError((b,c,r,points,min(values)))
        i,j = max(pairs,key=lambda p: sum((x-y)**2 for x,y in zip(points[p[0]],points[p[1]])))
        for x,y in ((i,j),(j,i)):
            new = [tuple(2*t for t in v) for v in points]
            new[x] = tuple(t+s for t,s in zip(points[x],points[y]))
            child = [sum(w*values[k] for k,w in row) for row in matrices[x,y]]
            stack.append((child,new,r+1))
    print((b,c), 'leaves',count,'depth',depth,'minimum lower bound',least,float(least))


if __name__ == '__main__':
    for b,c in product(range(2),repeat=2):
        certify(b,c)
