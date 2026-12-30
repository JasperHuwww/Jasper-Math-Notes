"""Exact local sign and price checks for vertex-signs.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def local(stats, rng):
    for signs in product([-1, 1], repeat=3):
        M = R(sum(signs), 3)
        assert abs(M) == R(sum(a == b for a,b in zip(signs, signs[1:] + signs[:1])), 3)
        for t, u in product([-1,1], repeat=2):
            assert M*(t+u)/2 <= R(1+t*u,6)+abs(M)-R(1,3)
            stats["adjacent cases"] += 1
    for j in range(-3000,3001):
        d = R(j,3000)
        u = abs(d)
        value = (1-d)*d*d-u/3+d/9
        assert value == u*(u-R(1,3))*(R(2,3)-u if d>=0 else u+R(4,3))
        assert value <= R(7,6)*(1-d)*max(0,u-R(1,3))
        stats["tilted values"] += 1
    for _ in range(280):
        n = rng.randrange(3,14)
        T = [[0]*n for _ in range(n)]
        d = [[R(0)]*n for _ in range(n)]
        for i in range(n):
            for j in range(i):
                t = rng.randrange(-8,9)
                d[i][j], d[j][i] = R(t,8), -R(t,8)
                T[i][j] = (1 if t>0 else -1) if t else rng.choice([-1,1])
                T[j][i] = -T[i][j]
        for i in range(n):
            lhs = sum((1-d[i][j])*d[i][j]*T[i][j]+(1-d[j][i])*d[j][i]*T[j][i]
                      for j in range(n))
            assert lhs == 2*sum(map(abs,d[i]))
            stats["two loads"] += 1
        a, b = rng.randrange(1,14), rng.randrange(1,14)
        def profile(m,n):
            out = [[R(rng.randrange(101),100) for _ in range(n)] for _ in range(m)]
            for row in out:
                while sum(t*t+R(4,5)*t for t in row)>R(21,25)*n:
                    row[:] = [t*R(19,20) for t in row]
            return out
        x,z = profile(a,b), profile(b,a)
        p = [sum(row)/b for row in x]
        q = [sum(row)/a for row in z]
        v = (sum(p)/a+sum(q)/b)/2
        wx = [(p[i]+sum(row[i] for row in z)/b)/2 for i in range(a)]
        wz = [(q[j]+sum(row[j] for row in x)/a)/2 for j in range(b)]
        assert v == (sum(wx)/a+sum(wz)/b)/2
        assert max(wx+wz) <= R(4,5)
        assert sum(max(0,t-R(3,5))**2 for t in wx)/a + sum(
            max(0,t-R(3,5))**2 for t in wz)/b <= R(3,5)-v
        dx = [R(rng.randrange(101),100) for _ in range(a)]
        dz = [R(rng.randrange(101),100) for _ in range(b)]
        assert sum((dx[i]+dz[j])*(x[i][j]+z[j][i]) for i in range(a)
                   for j in range(b))/(4*a*b) == (
            sum(w*t for w,t in zip(wx,dx))/a+sum(w*t for w,t in zip(wz,dz))/b)/2
        stats["two profiles"] += 1


A = R(".206822")
assert (R(".31")*27)**2 < 73
assert (36*R(".265112")-1)**2 > 73
assert R(1,3)-(1+R(".265112"))/10 > A
assert R(15,8)*R(107,300)**2 < R(1,4)
for w in (R(3,5),R(4,5)):
    assert w/6-R(".31")*(1-w)<=R(107,300)*(w-R(3,5))


def margins(stats):
    for d,den in [("0",193),(".05",462),(".1",3040),(".12",29000),
                  (".125",136000),(".129",36000000)]:
        d=R(d)
        diff=A-R("1.60")*d
        assert diff>0 and den*diff**2 > (R("2.867")*(1-d))**2
        stats["power margins"]+=1

    def j(x):
        return 32/(4+x)**2-1

    def h(x):
        return x*((4-x)/(4+x)-j(x))

    for u,par,deltas in [(R(1),(262,825,650),(13402,13236,12555,11690)),
                          (R(7,9),(289,793,587),(15804,15608,14809,13788))]:
        x,y,z = [R(i,1000) for i in par]
        m=2*z*(2-z)/(1-z)**2
        eta=1/(2-z)
        lam=j(y)/(j(y)+(1+m)*j(x))
        mu=lam*j(x)
        assert (1+m)*mu==(1-lam)*j(y)
        for scale,delta in zip((100000,1000,200,100),deltas):
            B=R("2.867")/scale
            lhs=u+(1-lam)*h(y)+mu*m*eta-lam*h(x)-B
            rhs=lam/3+(1-lam)*A-mu/2-lam*h(x)-B
            assert lhs>0 and rhs>lhs*R(delta,100000)
            stats["excess margins"]+=1
            print("excess",u,scale**2,float(rhs/lhs))
    for k,i,jj,l,d1,d2 in [(R(1,20),515,467,89,5943,7758),
                             (R(1,10),535,426,174,4250,5644),
                             (R(4,35),540,418,200,3711,4954),
                             (R(3,20),555,389,260,2237,3029),
                             (R(9,50),568,361,310,843,1157),
                             (R(19,100),571,362,331,342,472),
                             (R(49,250),573,348,339,33,46)]:
        x,y,t = [R(v,1000) for v in (i,jj,l)]
        B=R("2.867")/1000
        c=t*(2-t)
        lam=j(y)/(j(y)+(1-c)*j(x))
        mu=lam*j(x)
        assert (1-c)*mu==(1-lam)*j(y)
        J=lam/3+(1-lam)*A-mu*(R(1,2)+t*t/8)-max(lam*h(x)+B,(1-lam)*h(y)+k-mu*c/2)
        assert J>(1-k)*R(d1,100000) and J>(R(7,9)-k)*R(d2,100000)
        stats["score margins"]+=2
        print("score",k,float(J/(1-k)),float(J/(R(7,9)-k)))


if __name__=="__main__":
    stats=Counter()
    local(stats,Random(1157484))
    margins(stats)
    print(dict(stats))
