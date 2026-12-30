"""Rational certificate and finite checks for cycle-transport.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import permutations, product
from random import Random

C, A, H0 = R(12,35), R(13,10), R(87,4000)


def branches(r, s, j, w):
    # r,s and all affine factors have denominator w. Outputs scale by w**3.
    a,c,h = 13*w//10,12*w//35,87*w//4000
    f,g = 3*min(r,w//2)//2,3*min(s,w//2)//2
    m,e,d = r-s,a-c,j*(6*w//5-f)//2
    base = (f*r*r+g*s*s)//3 - (c//2)*(r+s)*w + (a//4-h)*w*w
    low = (m*d+s*e, a*w//5)
    b = (a-c//2-d)*w//5
    mid = (b, b+s*(e+f-6*w//5), 2*b)
    high = (0,s*s*(e+f+g-12*w//5))
    return tuple(base-(w-r)*l-m*y-z for l,y,z in product(low,mid,high))


def proof_on_triangle(t, den, j):
    # Vertices of t have denominator den. Interpolate each cubic on this
    # closed triangle, including shared boundaries of the four initial pieces.
    w = 3*28000*den

    def value(i,k,l):
        x,y = (sum(t[q][axis] for q in (i,k,l))*28000 for axis in (0,1))
        return branches(x,y,j,w)

    corners = [value(i,i,i) for i in range(3)]
    if min(map(min,corners)) < 0:
        return False
    pairs = list(permutations(range(3),2))
    edge = {(i,k):value(i,i,k) for i,k in pairs}
    centre = value(0,1,2)
    for h in range(12):
        # Each numerator is 18 times B(i,i,k), up to the common scaling.
        nums = [54*edge[i,k][h] - 27*edge[k,i][h]
                -15*corners[i][h]+6*corners[k][h] for i,k in pairs]
        if min(nums)<0:
            return False
        # The expression below is 36 times B(0,1,2).
        if 6*(27*centre[h]-sum(row[h] for row in corners))-sum(nums)<0:
            return False
    return True


def certify(t, den, stats):
    for j in (0,1,2):
        if proof_on_triangle(t,den,j):
            stats["leaves"] += 1
            stats["choice "+str(j)] += 1
            stats["largest denominator"] = max(stats["largest denominator"],den)
            stats["area"] += R(1,den**2)
            return
    if den >= 2048:
        raise ArithmeticError((den,t))
    a,b,c = t
    def add(x,y):
        return (x[0]+y[0],x[1]+y[1])
    ab,bc,ac = add(a,b),add(b,c),add(a,c)
    for u in ((add(a,a),ab,ac),(add(b,b),bc,ab),(add(c,c),ac,bc),(ab,bc,ac)):
        certify(u,2*den,stats)


def certificate():
    stats = Counter()
    a,b,c,d,e,f = (0,0),(1,0),(1,1),(2,0),(2,1),(2,2)
    for triangle in ((a,b,c),(b,d,e),(b,e,c),(c,e,f)):
        certify(triangle,2,stats)
    assert stats["area"]==1
    delta = (H0-3*(3*C/4-R(1,4)))/(9-3*C-A)
    assert delta>R(1,21000)
    assert (R(282,100)*3/C)**2 < 609
    print("Cubic certificate",stats,"gain",delta)



def check_table(mat,scale,stats):
    # Full matrix in [0,1] scaling, omitted entries are mat/scale.
    n = len(mat)
    ix = range(n)
    out = [R(sum(row),n*scale) for row in mat]
    indeg = [R(sum(col),n*scale) for col in zip(*mat)]
    w = sum(out)/n
    h = sum(x*y for x,y in zip(out,indeg))/n
    a,b = R(1,5),R(2,5)
    sets = [ix,[i for i in ix if out[i]>=a],[i for i in ix if out[i]>=b]]
    mass = []
    left = []
    cycles = []
    loss = []
    for u in sets:
        mass.append(R(len(u),n))
        left.append(sum((1-out[i] for i in u),R(0))/n)
        loss.append(R(sum(mat[i][j] for i,j in product(u,repeat=2)),scale*n*n))
        cycles.append(R(sum((scale-mat[i][j])*(scale-mat[j][k])*(scale-mat[k][i])
                            for i,j,k in product(u,repeat=3)),(scale*n)**3))
    assert cycles[0]>=1-3*w+2*h
    r,s = mass[1:]
    f,g = [3*min(x,R(1,2))/2 for x in (r,s)]
    J = f*(r*r/3-loss[1])+g*(s*s/3-loss[2])-C*(left[1]+left[2])/2
    assert (sum(cycles[1:])-C*sum(left[1:]))/2>=J
    target = J+6*h+A*(R(1,4)-w)
    rhs = H0+3*(1-3*w-C*(1-w))+A*(w-R(1,4))
    assert rhs==R(9,28000)+R(467,70)*(R(1,4)-w)
    assert 3*(cycles[0]-C*left[0])+(sum(cycles[1:])-C*sum(left[1:]))/2>=rhs
    cl = [int(x>=a)+int(x>=b) for x in out]
    p0 = (f*r*r+g*s*s)/3-C*(r+s)/2+A/4
    best = None
    for j in range(3):
        price = [0,j*(6*a-f)/2,A-C]
        def payment(i,k):
            return price[i]+f*(i>=1 and k>=1)+g*(i==2 and k==2)
        def charge(k,x):
            return (A-C*k/2-price[k])*x+sum(max(R(0),payment(i,k)-6*x) for i in cl)/n

        exact = p0-sum((A-C*k/2-price[k])*x for k,x in zip(cl,out))/n
        exact -= sum(mat[l][i]*(payment(cl[l],cl[i])-6*out[i])
                     for i in ix for l in ix)/(scale*n*n)
        assert exact==target
        drop = p0-sum(charge(k,x) for k,x in zip(cl,out))/n
        endpoint = [max(charge(k,l),charge(k,u))
                    for k,(l,u) in enumerate(((0,a),(a,b),(b,1)))]
        cap = p0-sum(endpoint[k] for k in cl)/n
        assert all(isinstance(z,R) for z in (target,drop,cap))
        assert target>=drop>=cap
        unit = 3*28000*n
        assert R(min(branches(len(sets[1])*84000,len(sets[2])*84000,j,unit)),
                 unit**3)==cap-H0
        best = cap if best is None else max(cap,best)
        stats["price tests"]+=1
    assert best>=H0
    stats["tables"]+=1
    stats["all classes present"]+=int(len(set(cl))==3)
    stats["threshold equalities"]+=sum(x in (a,b) for x in out)
    return (out,indeg,mass, left,cycles)


def paired(n,rng,stats):
    # Same grid of starts, row matchings in one direction, columns in the other.
    m = [[rng.randrange(5*n+1) for j in range(n)] for i in range(n)]
    def test(sequence):
        rows = []
        for number in sequence:
            row = [5]*(number//5)+[number%5]*(number%5!=0)
            row.extend([0]*(n-len(row)))
            rng.shuffle(row)
            rows.append(row)
        return check_table(rows,5,stats)
    rows = [test(seq) for seq in m]
    cols = [test(seq) for seq in zip(*m)]
    for i,j in product(range(n),repeat=2):
        assert rows[i][0][j]==cols[j][0][i]
        stats["different indegrees"]+=int(rows[i][1][j]!=cols[j][1][i])
    for h in range(3):
        for p in (2,3):
            assert sum(v[p][h] for v in rows)==sum(v[p][h] for v in cols)
    stats["pairs"]+=1


if __name__=="__main__":
    certificate()
    rng = Random(1157421)
    stats = Counter()
    for n in range(1,4):
        for flat in product(range(2),repeat=n*n):
            check_table([flat[n*i:n*i+n] for i in range(n)],1,stats)
    for n in range(3,10):
        for _ in range(6):
            paired(n,rng,stats)
    print("Finite checks",stats)

