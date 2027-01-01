"""Exact endpoint tests and the local contact budget for horizontal components."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement


def planar():
    R = Q(1,10**7)
    t0,h0,cap = map(Q,(".02099",".00024",".197"))
    t = t0+h0/cap
    l = Q(".070")+R
    assert t<Q(".02221")
    assert Q(".070")**2 > 20*h0
    assert 2*l+3*t+4*cap < 1
    s = Q(".97779")
    d = l + 2*t
    for target in (".00193",".00164"):
        r = 6*h0/(s-2*d)
        assert r<Q(target)
        d = Q(target)+2*t
    assert Q("6.8")*(s-2*d)>6
    r = Q("6.8")*h0
    d = r+2*t
    f = d+r
    assert d<Q(".04606") and f<Q(".0477")
    assert s*s/4 > 3*h0+d*r+R
    assert 9/cap>6*Q("6.8")
    assert 9*t<Q(".2")
    assert s-2*r-2*f > Q(".87")
    assert s-2*r>2*f
    assert Q(".87")-(1+3*R)/2>cap
    assert (s-(1+3*R)/2)*Q("2.1")>1
    assert Q(".022")**2>2*h0
    assert s-11*r-3*Q(".022")-2*d > Q(".8")
    print("planar slack",float(Q(".2")-9*t),float(s-11*r-3*Q(".022")-2*d-Q(".8")))


def local():
    total = 0
    for a,b in product(range(1,41),repeat=2):
        for k in range(1,b+2):
            # Put all maximal losses first, up to a exceptional directions.
            loss = sum(i if i<a else min(i,a) for i in range(k))
            assert loss<=a*b
            total += 1
    arrays = 0
    for a,b in product(range(1,5),repeat=2):
        for k in range(1,b+2):
            for seq in combinations_with_replacement(range(1,13),k):
                if sum(t>a for t in seq)>a:
                    continue
                rank = sum(max(0,t-i) for i,t in enumerate(reversed(seq)))
                assert sum(seq)<=2*max(a*b,rank)
                arrays += 1
    print("multiplicity triples and order lists",total,arrays)


def spatial():
    r=Q(1,10**7)
    a=Q(".98")
    H=(1+r*r)*(1+r+r*r)/2+r*(1+r)*(1+r*r)/2
    H+=(1+r)*Q(".00001")-a+(a+r*r)**2/2
    assert H<Q(".000211")
    assert a*r+r**3<Q(".02")
    assert r/Q(".000989")**2<Q(".103")
    assert Q(".000211")/Q(".00024")<Q(".88")
    assert 1-Q(".103")-Q(".88")-Q(".0001")-Q(".000001")>Q(".016")
    assert 1+2*r-a+Q(".000989")<Q(".02099")
    assert Q(".97779")-(1+3*r)/2>Q(".1")
    assert Q(".016")*Q(".97779")>Q(".015")
    assert Q(".015")**2/((a+r*r)*(1+r))-Q(".015")*r>Q(".00022")
    assert Q(".25")-Q("1.25")*Q(".000317")-4*r-2*(Q(".02221")+r)>Q(".20")
    assert Q(".00022")*Q(".20")>Q(".00002")*(1+r)**3
    assert Q(".00049")*(1+Q(".00001")-a)<Q(".00001")
    print("spatial weight cap",float(H))


def spectral():
    r=Q(1,10**7)
    C=1/(1-r)
    c=Q(".009998")
    assert Q(".98")*(1+r-r*r)/((1-r)*(1-r*r))+c<Q("1.01")
    assert Q(".5")+c*(1+r*r)*C+2*r**44 < Q(".51")
    assert Q(".51")+c+2*r<Q(".52")
    assert C*(Q(".5")+c*r+2*r*r+Q(".52")*r)<Q(".500001")
    assert Q(".48")+Q("1.01")*r<Q(".50")
    assert Q("1.000002")*c-Q(".01")+12*r<0
    assert (c-Q(".004998"))*Q(".49")**2-r**44/4 > Q(".0012")
    print("spectral slack",Q(".01")-Q("1.000002")*c-12*r)
    for j in (1,2,3):
        assert (1+2*c*r*j)*(1-2*c*r)**j<1


if __name__=="__main__":
    planar()
    local()
    spatial()
    spectral()
