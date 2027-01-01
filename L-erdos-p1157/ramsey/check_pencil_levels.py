"""Exact finite tests for pencil-levels.md and pencil-marks.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as cb, product
from math import comb
from random import Random

d = Q(1,15)
stats = Counter()
rng = Random(1532)


def levels():
    assert 5*d==Q(1,3)
    assert Q(60,7)**2 + 13*Q(60,7) > 180
    assert 8**2 + 27*8 > 270
    options=[]
    for m in range(1,16):
        for k in range(1,m+1):
            stats["size tests"]+=1
            if m < 2*k and 7*k < 4*m:
                options.append((m,k))
                p=Q(m,k)
                u=15/p
                assert u*u+13*u<=180 and u*u+27*u>270
                assert 4/(15-u)-3/u-Q(1,6) >= Q(5,168)
                freq=Counter()
                for subset in cb(range(m),k):
                    assert len(subset)*p+(15-m)==15
                    freq.update(subset)
                    stats["profile cells"]+=1
                assert all(freq[x]*p==comb(m,k) for x in range(m))
    assert options==[(9,5),(11,6),(13,7),(15,8)]
    for sides in product((False,True),repeat=2):
        cap = 9*d+sum(18*d if side else 1 for side in sides)
        if not all(sides):
            assert cap <= Q(14,5)
        else:
            assert cap==3
        stats["wedge cases"]+=1


def selection():
    for _ in range(500):
        p = 8*d
        xs=[(rng.randrange(2),rng.sample(range(15),8)) for _ in range(rng.randint(2,32))]
        ell=Q(sum(a for a,S in xs),len(xs))
        u=[Q(sum(a for a,S in xs if i in S),len(xs)) for i in range(15)]
        assert sum(u)==8*ell
        assert sum((x-p*ell)**2 for x in u)==sum(x*(x-p*ell) for x in u)
        for h in (Q(0),Q(1,2),Q(1)):
            assert Q(1,8)-(Q(1,5)-Q(7,80)*(1+h)) == Q(1,80)+Q(7,80)*h
        stats["palette sums"]+=1
    assert (d-Q(1,80))*80/7==Q(13,21)


def four():
    edges = list(cb(range(4),2))
    triples = list(cb(range(4),3))
    for bits in product(range(2),repeat=6):
        E={e for e,b in zip(edges,bits) if b}
        if any(set(cb(X,2))<=E for X in triples):
            continue
        j=len(E)
        a=sum(set(e).isdisjoint(f) for e,f in cb(E,2))
        b=sum(bool(set(e)&set(f)) for e,f in cb(E,2))
        stars=paths=0
        for tri in cb(E,3):
            degree=Counter(v for e in tri for v in e)
            if max(degree.values())==3:
                stars+=1
            else:
                assert sorted(degree.values())==[1,1,2,2]
                paths+=1
        cycles=int(j==4)
        assert max(j-1,0)==a+b-stars-paths+cycles
        assert (j==4)==all(sum(x in e for e in E)==2 for x in range(4))
        for y in (Q(0),Q(1,3),Q(1)):
            assert j*y<=Q(3,2)*y+Q(j*(j-1),4)
            assert j*y<=y+max(j-1,0)
        stats["triangle-free labelled four-sets"]+=1
    for v in range(1,33):
        for u in range(v+1):
            h=Q(u,v)
            # Complete bipartite graphon, including singular part sizes.
            H=2*h*(1-h)
            deg2=h*(1-h)**2+(1-h)*h**2
            star=h*(1-h)**3+(1-h)*h**3
            path=2*h*h*(1-h)**2
            cycle=path
            excess=sum(comb(4,k)*h**k*(1-h)**(4-k)*max(k*(4-k)-1,0)
                       for k in range(5))
            assert excess==12*deg2+3*H**2-4*star-12*path+3*cycle
            assert min(star,path)>=H**3
            stats["four-set moments"]+=1
    assert Q(105-36,32)/Q(21,2)==Q(23,112)
    f = lambda x: 13*x*x+3*x-Q(17,16)
    assert f(Q(192908,10**6))<0<f(Q(192909,10**6))
    assert 36+4*13*Q(17,4)==257


def rows():
    for t,l,q in [(4,2,15),(5,3,56),(5,5,182)]:
        s=l+1
        assert Q(comb(t+l,t)*comb(t,2),comb(t+l,t-1))==Q(s*(t-1),2)
        for j in range(101):
            sigma=Q(j,100)
            Z=sigma/(s*s)
            R=(sigma+3*(1-sigma)/(t+1))/(s*s)
            assert ((t+1)*R-(t-2)*Z)*s*s==3
            assert ((t+1)*R+2*(t-2)*Z)*s*s<=3*(t-1)
            assert (1-s*s*R)/(t-2)==s*s*(R-Z)/3
            stats["row normalizations"]+=1
        # The min-max test on a weighted set of pencils using random anchors.
        for _ in range(100):
            costs={K:rng.randrange(10) for K in cb(range(t+1),t-2)}
            lo=hi=middle=0
            for T in cb(range(t+1),t-1):
                keys=list(cb(T,t-2))
                for K in keys:
                    n=rng.randrange(4)
                    # A pencil has t outgoing units, total mark weight 3t/2.
                    middle+=Q(2,3)*Q(3*t,2)*n*costs[K]
                    lo+=t*n*min(costs[x] for x in keys)
                    hi+=t*n*max(costs[x] for x in keys)
            assert lo<=middle<=hi
            stats["weighted row sums"]+=1


if __name__=="__main__":
    assert __debug__
    levels()
    selection()
    four()
    rows()
    print(dict(stats))
