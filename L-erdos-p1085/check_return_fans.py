"""Finite checks for recursive opposite steps and the return bounds."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def powers():
    for k in (Q(0), Q(3,11)):
        # exponents to base P
        n,w,R=3,1+k/3,Q(1,3)-2*k/9
        load=2*w+k
        fixed=w+2*load-n
        Z=fixed+w
        T=2*(R-k)
        assert T<=Q(2,3) and T<w
        assert fixed==2*w+3*k and Z==3*w+3*k
        assert w+3*R-fixed==-4*k and T+4*R-fixed==-7*k
        assert 4*R-fixed==-2*R-5*k
        assert 2*w+3*R-Z==-4*k and w+4*R-Z<=-7*k
        assert w+3*R-Z<=-8*k
        assert w+3*R-(w+load)==-w-2*k
        assert n+8*(k-R)>=11*k
        assert n+Q(7,3)*(k-R)>=11*k
    assert Q(49,44)>1 and Q(49,11)>4


def hitting_test(rng):
    # Histories with repeated triples and nonuniform product weights.
    count=0
    for _ in range(500):
        n=rng.randrange(6,18)
        triples=list(combinations(range(n),3))
        fibers=[(rng.choice(triples),Q(rng.randrange(1,11),rng.randrange(1,10)))
                for _ in range(60)]
        union=set()
        price=[Q(0)]*n
        t=0
        for tr,w in fibers:
            if not union.intersection(tr):
                t+=1
                union.update(tr)
            for x in tr:
                price[x]+=w
        assert len(union)==3*t
        assert all(union.intersection(tr) for tr,_ in fibers)
        assert sum(w for _,w in fibers)<=sum(price[x] for x in union)<=3*t*max(price)
        count+=len(fibers)
    return count


def two_status_test(rng):
    # An untested position may lose status before both tested ones.
    checked=skipped=0
    for _ in range(200):
        gaps=list(range(25))
        order=[(g,r) for g in gaps for r in range(2)]
        rng.shuffle(order)
        when={st:i for i,st in enumerate(order)}
        for _ in range(500):
            quad=rng.sample(gaps,4)
            r=rng.randrange(2)
            tested={quad[r],quad[r+2]}
            t=min(when[g,r] for g in tested)
            other=min(when[g,u] for g in quad for u in range(2)
                      if not (u==r and g in tested))
            erase=rng.randrange(51)
            live=set(gaps)
            for i,(g,u) in enumerate(order):
                if i==erase:
                    break
                if u==r:
                    live.remove(g)
                if not live.issuperset(tested):
                    break
            assert i==min(t,erase)
            skipped+=int(other<min(t,erase))
            checked+=1
    assert skipped>0
    return checked,skipped


if __name__=="__main__":
    powers()
    rng=Random(108513)
    print("verified return exponents and pole thresholds")
    print("weighted histories",hitting_test(rng))
    print("status tests and early irrelevant losses",two_status_test(rng))
