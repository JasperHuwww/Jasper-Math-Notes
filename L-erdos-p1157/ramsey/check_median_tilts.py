"""Rational bounds and finite experiments for median-tilts.md."""
from collections import Counter
from fractions import Fraction as R
from functools import lru_cache
from math import ceil, log, sqrt
from random import Random

from check_row_tilts import exp_lower, f, slope, psi

L=R(4,5)
A=R(3,20)
CLO=R(165726,100000)
CHI=R(165727,100000)


@lru_cache(None)
def kernel_upper(v):
    assert 0<=v<1
    if v==0:
        q=R(141422,100000)
        assert q*q>=2
        return q
    a=(1+v)/(1-v)
    # Floating point only proposes a candidate upper bound.
    q=R(1+ceil(10**6*sqrt(log(float(a))/float(v))),10**6)
    assert exp_lower(v*q*q)>a
    return q


def residual_upper(v):
    v=abs(v)
    if v<=L:
        return A*(v-L)
    return (1+v)*(kernel_upper(v)-CLO)


def certificate(stats):
    # log 9 = 4 atanh(1/2)
    lo=4*sum(R(1,2)**i/i for i in range(1,41,2))
    assert CLO*CLO<lo/L
    assert exp_lower(L*CHI**2)>9
    assert (CLO-kernel_upper(0))/L>A
    for i in range(80):
        a,b=R(i,100),R(i+1,100)
        for z in (a,b):
            diff=CLO-kernel_upper(z) if z<L else 0
            assert (1-b*b)*diff>=2*A*(L-z)
            stats["chord_ends"]+=1
    n=2000
    assert f(2,R(605,1000))<f(4,R(395,1000))
    assert f(2,R(606,1000))>f(4,R(394,1000))
    assert slope(2,R(1))+slope(4,R(1))>0
    # For 0<x<1/n, v=f_j'(x)>=4/5 and 1-v>=x/2.
    # Jensen on this interval bounds the mean K by sqrt(5/4*(log(4n)+1)).
    tail=R(71,20)
    assert exp_lower(L*tail*tail-1)>4*n
    total=R(0)
    for j,end in [(2,1212),(4,790)]:
        assert slope(j,R(1,n))>=L
        assert 2*(2*j+R(1,n))/(j+R(1,n))**2>=R(1,2)
        vals=[residual_upper(slope(j,R(i,n))) for i in range(1,end+1)]
        total+=2*(tail-CLO)/n
        for i,(l,r) in enumerate(zip(vals,vals[1:]),start=1):
            # Cell 1210/2000 to 1212/2000 or 788/2000 to 790/2000
            # can include points beyond the unknown crossing.
            if i>=end-2:
                total+=max(l,r,R(0))/n
            else:
                total+=max(l,r)/n
            stats["mesh"]+=1
    upper=R(ceil((total+L*CHI)*10**6),10**6)
    assert upper<R(2867,2000)
    for delta,den in [(0,7400),(R(1,100),27000),(R(1,50),4500000)]:
        gap=R(1,30)-R(8,5)*delta
        assert gap>0 and gap**2*den>R(2867,1000)**2*(1-delta)**2
    return upper


def medians(stats,rng):
    for n in range(2,20):
        for _ in range(10):
            # Use ties and odd masses. Split the exact middle mass.
            raw=[rng.randint(1,7) for _ in range(n)]
            v=[R(rng.randrange(-9,10),10) for _ in raw]
            p=[R(x,sum(raw)) for x in raw]
            law=[]
            free=R(1,2)
            for x,q in sorted(zip(v,p)):
                q0=min(q,free)
                if q0:
                    med=x
                    law.append((-1,x,q0))
                    free-=q0
                if q>q0:
                    law.append((1,x,q-q0))
                stats["split"]+=int(0<q0<q)
            assert all(s*(x-med)>=0 for s,x,q in law)
            assert sum(s*q for s,x,q in law)==0
            w=sum(abs(x-med)*q for s,x,q in law)
            mean=sum(x*q for s,x,q in law)
            assert w==sum(q*x*s for s,x,q in law)
            assert w+mean==2*sum(q*x for s,x,q in law if s==1)
            assert sum(q*(1-s*med)*(1+s*x) for s,x,q in law)==1+w-med*mean
            for s,x,q in law:
                v0=abs(x)
                p0=(1-s*x)/2
                charge=float(1-s*med)*psi(float(p0))
                assert charge<=float((1-s*med)*(1+s*x)*CHI/2+residual_upper(x))+1e-10
                stats["charges"]+=1
            stats["medians"]+=1


def cuts(stats,rng):
    for n in range(2,28):
        for _ in range(16):
            vals=[rng.randrange(101) for _ in range(n)]
            m=R(sum(vals),n*100)
            h=R(sum(a*a for a in vals),n*10000)
            group=[rng.randrange(2) for _ in vals]
            t=R(sum(group),n)
            integral=R(sum(a*(sum(group) if b==0 else n-sum(group))
                           for a,b in zip(vals,group)),n*n*100)
            assert (4*integral-m)<=0 or (4*integral-m)**2<=h
            if m<=R(3,5) and h<=1-(1+m)**2/4:
                assert integral<=R(3,10)
                stats["cuts_in_range"]+=1
            stats["cuts"]+=1


def erase(stats,rng):
    for n in range(2,20):
        for _ in range(20):
            tips=[rng.randrange(n) for _ in range(3*n)]
            weights=[R(rng.randrange(11),10) for _ in tips]
            cap=R(rng.randint(1,9),3)
            counts=Counter(tips)
            w=[min(R(1),cap/counts[x]) for x in tips]
            assert sum(1-a for a in w)==sum(max(0,m-cap) for m in counts.values())
            q=[rng.choice([-1,1]) for _ in tips]
            mt=[rng.choice([-1,1]) for _ in tips]
            z=[max(x,y) for x,y in zip(q,mt)]
            assert sum(r*a for r,a in zip(weights,z))>=sum(q)-sum(1-r for r in weights)
            stats["erasures"]+=1


if __name__=="__main__":
    rng=Random(1157421)
    stats=Counter()
    print("Charge certificate",certificate(stats))
    medians(stats,rng)
    cuts(stats,rng)
    erase(stats,rng)
    print(stats)
