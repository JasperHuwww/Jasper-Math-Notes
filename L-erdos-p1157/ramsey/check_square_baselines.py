"""Exact scalar checks in square-baselines.md. Finite expansions are in check_hole_gram.py."""
from fractions import Fraction as Q
from random import Random
from collections import Counter


def log_upper(x):
    assert x>=1
    k=0
    while x>2:
        x/=2
        k+=1
    def high(y):
        t=(y-1)/(y+1)
        return 2*sum(t**(2*i+1)/(2*i+1) for i in range(13))+2*t**27/(27*(1-t*t))
    return k*high(Q(2))+high(x)


def J_upper(L):
    a=1/(2+2*L)
    b=Q(2,7)
    assert a<b
    return Q(7,2)*(a-(2+L)*a*a/2+(log_upper(b/a)-4*(b-a)+2*(b*b-a*a))/(4*L))


def psi(q,L):
    if (2+2*L)*q<=1:
        return 1-(2+L)*q
    return (1-2*q)**2/(4*L*q)


def certificates(stats):
    assert 4*Q(24,10)<Q(31,10)**2
    assert 1+log_upper(Q(7,2))<Q(24,10)
    for L,k,scale,U,cap,claimed in [
            (160,Q(1,20),4000,Q(102,10000),1,Q(15,10000)),
            (90,Q(1,250),10**6,Q(19,1000),1,Q(4,1000)),
            (65,Q(1,20),4000,Q(26,1000),Q(7,9),Q(15,10000)),
            (45,Q(1,250),10**6,Q(35,1000),Q(7,9),Q(7,1000))]:
        assert Q(31,10)**2/scale <= k*k
        bound=J_upper(Q(L))
        if L==160:
            assert bound<Q(2758,100000)
            assert (Q(4,10000)+Q(2,100))/2==U
        gap=Q(1,3)-Q(cap)/4-Q(3,4)*k-bound-L*U*U
        assert isinstance(gap,Q)
        print("L",L,"J upper",float(bound),"gap lower",float(gap))
        assert gap>claimed
        stats["rational margins"]+=1


def main():
    stats=Counter()
    certificates(stats)
    rng=Random(1157478)
    for L in [Q(1,5),Q(1),Q(10),Q(90),Q(160)]:
        for i in range(61):
            q=Q(i,120)
            for j in range(21):
                t=Q(j,20)
                assert (1-2*q)*t-L*q*t*t<=psi(q,L)
                assert t*psi(q,L*t)<=psi(q,L)
                if q>0:
                    t0=min(1,(1-2*q)/(2*L*q))
                    assert (1-2*q)*t0-L*q*t0*t0==psi(q,L)
                stats["envelope checks"]+=1
    for _ in range(900):
        q=Q(rng.randrange(1,101),200)
        s=rng.choice((-1,1))
        yp,yn=[Q(rng.randrange(-100,101),100) for _ in range(2)]
        nu=s*(1-2*q)
        ybar=(1-q)*yp+q*yn
        assert s*((1-q)*yp-q*yn)==nu*yn+s*(ybar-yn)
        p=Q(rng.randrange(1,51),50)
        t=max(Q(0),s*yn)
        L=Q(rng.randrange(1,500),2)
        assert p*nu*yn<=L*p*p*q*t*t+psi(q,L)
        stats['minority identities']+=1
    for d in range(201):
        mass=Q(d,200)
        for k in range(51):
            t=Q(k,100)
            h=min(Q(1),t*Q(7,2))
            assert t*mass-mass*mass/7<=h*t-h*h/7
            stats["hinge bounds"]+=1
    print(dict(stats))


if __name__=="__main__":
    main()
