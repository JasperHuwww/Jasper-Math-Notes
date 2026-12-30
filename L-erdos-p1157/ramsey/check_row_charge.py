"""Exact certificates for row-charge.md. No floating point input."""
from collections import Counter
from fractions import Fraction as F
from random import Random

B,C,cost = F('.2072'),F('.2432'),F('.08')
stats = Counter()
rng = Random(1157655)


def verify(root,z,y,g,goal):
    z,y,g,goal = F(z,10**6),F(y,10**6),F(g,10**6),F(goal,10**5)
    sigma = 32/(4+y)**2-1
    J = 8*y*y/(4+y)**2
    a = (sigma-g)*(1-z)**2/2
    b = F('.6')-a
    W = b+F('.2')
    l = 1-W
    q = F('.6525')*l
    d = q*C*C
    ell = 2*q*C
    M = sigma-2*a-g
    K = M/(2-z)
    assert 0<z<1 and 0<y<1 and 0<a<=F('.10') and 0<g<=min(a,F('.04'))
    assert M>0 and 2*g<=z*(sigma-2*a)
    assert K==z*(sigma-g) and K>=(sigma-2*a)/2
    assert M/a==2*z*(2-z)/(1-z)**2
    assert 0<l<1 and ell<=b/6 and b/6-ell<=F('.26')*(W-b) and 2*d/B<b
    hp = 25*(W/6-ell)**2/(4*q)
    hm = d/b**2
    E = B-hp/2
    assert 2*hm*b*b <= hp*(F('.36')-2*a)
    assert E>=hm*b
    cap = min(F(1), (E/(g/cost+cost*hm/2))**2)
    A = F(1,3)-B*b+q*(C*C-F('.0485'))
    b0 = F('2.867')/root
    den = 1+K+J-b0
    assert den>0
    ratio = (A-a/2-b0)/den
    assert min(cap,ratio)>goal+F(1,10**7)
    print(root,"ratio",float(ratio),"cap",float(cap),"margin",float(min(cap,ratio)-goal))
    stats['certificates']+=1
    for j in range(501):
        x = F(j,500)
        u = max(0,x-a)
        G = (x-F('.60'))**2-2*max(0,a-x)
        assert hp*max(0,u-b)**2+2*hm*max(0,b-u)**2<=hp*G
        delta = b*x
        assert E*delta-hm*delta**2/2>=g*min(cap,(delta/cost)**2)
        w=W*x
        assert max(0,w/6-ell-F('.26')*(W-w))**2/(4*q)<=hp*max(w-b,0)**2
        assert max(0,ell-w/6)**2/(4*q)<=hm*max(b-w,0)**2
        stats['pointwise']+=1
    for _ in range(80):
        n = rng.randrange(2,8)
        u=[]
        for i in range(n):
            while True:
                v=[F(rng.randrange(101),100) for j in range(n)]
                if sum((x-F('.6'))**2 for x in v)<=2*(n*F('.6')-sum(v)):
                    break
            u.append([max(0,x-a) for x in v])
        R=[sum(row)/n for row in u]
        D=[b-r for r in R]
        assert min(D)>=0
        T=[sum(col)/n for col in zip(*u)]
        assert all(t<=W+F('.2') for t in T)
        w=[(r+t)/2 for r,t in zip(R,T)]
        loss=sum(hp*max(0,x-b)**2+hm*max(0,b-x)**2 for x in w)
        assert loss<=sum((hp*x+hm*x*x)/2 for x in D)
        assert loss+sum(g*min(cap,(x/cost)**2) for x in D)<=B*sum(D)
        stats['profile matrices']+=1


if __name__=="__main__":
    for params in [
        (100000,481608,742609,35894,14143),
        (1000,482747,739397,36119,13967),
        (200,496575,748260,36325,13255),
        (100,527332,763741,35960,12354),
        (50,546138,772359,37820,10515),
    ]:
        verify(*params)
    print(stats)

