"""Exact constants and moving exponents in window-ranks.md."""
from fractions import Fraction as F


def chord_bound(a, b):
    old = F(0)
    total = F(0)
    for j in range(32):
        x = a+(1-a)*j/32
        y = x+(1-a)/32
        slope = 1-(1+a)*(1-b)/((1+x)*(1+y))
        assert slope == (((y-a)*(y+b)/(1+y))-((x-a)*(x+b)/(1+x)))/(y-x)
        assert old <= slope
        total += (slope-old)*(1-x)**2
        old = slope
    return total


def check():
    a, b = F(64,1000), F(663,1000)
    bound = a*b+chord_bound(a,b)/2+chord_bound(b,a)
    L = F(44853,100000)
    assert bound < F(448518,10**6) < L
    q, e = F(1,2), F(1,100000)
    chi = ((q-e-L)/(1-L))**2
    xi, noise, s = F(1,1000), F(1,100), F(11495,100)
    info = (1-noise**2)*chi*s
    assert info > F(10008,10000)
    assert s+3*xi<115
    gap = (q-e)**2/L-F(3,2)+1/(2*(q+e))
    assert gap > F(57,1000)
    assert 2*(q-e)/L-1/(2*(q+e)**2)>0
    # alpha, beta, d are the base-n log scales of A, M, z_0.
    # Include the inversion l<w explicitly.
    cuts = [0,0,0]
    for j in range(1,1181):
        alpha = F(j,118*1180)
        w, l = F(1,2)+alpha, 1-117*alpha
        cuts[(l>w)-(l<w)+1] += 1
        assert w+4*alpha<1 and w+2*alpha<1 and w>2*alpha
        assert 1-2*alpha >= F(58,59)
        assert 1-118*alpha < l
        for beta in (0,min(l,w),l/2,l):
            d = (1-beta)/117
            assert d>=alpha
            assert 1-beta+2*alpha<=119*d
            if beta<=w:
                assert w<=119*d
            assert (-117+s+3*xi)*d < -2*alpha
            assert (-115+s+3*xi)*d < 0
    assert all(cuts)
    print(dict(chords=64, chord_upper=float(bound), information=float(info),
               gap=float(gap), scales=4*sum(cuts), cutoff_vs_partners=cuts))


if __name__ == '__main__':
    check()
