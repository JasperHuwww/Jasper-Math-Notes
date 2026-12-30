"""Independent exact scalar checks for pinned columns. Run with assertions enabled."""
from fractions import Fraction as F


def certificate(w, c, z, R, low, high, eps, Zcap, Hfloor, tentcap, target):
    m = w // 2
    W = w+1
    assert w == 2*m+1 and m+1-R >= 2
    assert 20*w**4*c < z
    assert 2*(1+low*w) < -z*w*W
    # Lower bound from the band. Compare with (2 + u + c)/4.
    def excess(u):
        return sum(2*(2*a-W+u*(W-a)) for a in range(m+1-R,W))/(w*W) - (2+u)/4 - 4*z
    assert c/4 < z and excess(high+low)>0 and excess(high+low+1)>excess(high+low)
    # Sum unnormalized test values on each row of the triangular array.
    def score(u):
        numerator = 0
        for a in range(1,W):
            j = int(2*a>=W)
            count = max(0, 2*a-W)
            diag = (1-u)*count*(count+1) + 2*u*W*count
            marg = a*(2*(1-4*j)*(a+u*(W-a)) + 4*W*j)
            numerator += diag + marg
        return numerator / (w*W*W)
    assert score(F(0)) == (F(3,4)-F(1,2*W))/w
    assert score(F(1)) == -F(1,w)
    assert max(score(low),score(high))+8*z < Zcap
    assert sum(2*(a+low*(W-a)) for a in range(m+1,W))/(w*W) - z > Hfloor
    # At signed difference j, b=a-j. Enforce 1<=a,b<=w and 2a>=W+j.
    T = F(0)
    D = F(0)
    num, den = eps.numerator,eps.denominator
    for j in range(1-w,w):
        weight = max(0, num*W-den*abs(j))
        first = max(1,1+j,(W+j+1)//2)
        last = min(w,w+j)
        T += weight*max(0,last-first+1)
        if (W+j)%2==0 and first <= (W+j)//2 <= last:
            D += weight
    bound = (2*(1-low)*T/(w*W) + 2*high*D/w)/(den*W) + eps*z
    assert bound < tentcap
    combined = 4*Zcap+2*c+tentcap
    assert Hfloor-combined/(2*eps) > target > (2+2*high+c)/3
    print("width",w,"c",c,"tent <=",float(bound),
          "overlap >",float(Hfloor-combined/(2*eps)),"vs <",float((2+2*high+c)/3))


if __name__=="__main__":
    certificate(20001,F(1,10**30),F("0.000000001"),200,F("-0.001"),F("0.031"),
                F("0.01"),F("0.000038"),F("0.749"),F("0.00042"),F("0.72"))
    certificate(2001,F(1,10**20),F("0.000004"),22,F("-0.005"),F("0.051"),
                F("0.04"),F("0.000412"),F("0.748"),F("0.0017"),F("0.706"))
