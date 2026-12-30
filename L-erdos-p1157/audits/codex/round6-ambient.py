"""Exact checks for the one-strip and two-strip bounds."""
from fractions import Fraction as F


def check(a, b, p, c, r, multiplicity, answer):
    a,b,p,c,r = [F(x,100) for x in (a,b,p,c,r)]
    s = F(1,2)-b
    assert 0 < a < b < F(1,2) and 0 < r <= s and min(p,c)>0
    def g(j):
        return r**(j+1)/(j+1)+(s-r)*r**j
    H = 1+(b-a)/(2*p)
    K = a*a/4+((b-a)*(p*p+F(1,16))+((b-F(1,4))**3-(a-F(1,4))**3)/3)/(2*p)
    L = (s+multiplicity*g(1)/(2*c))/H
    R = multiplicity*((F(1,4)-c/2)*g(1)-g(2)/4-g(3)/(12*c))-(multiplicity-1)*g(2)/2
    assert H*L==s+multiplicity*g(1)/(2*c)
    value = F(1,8)+(2*K+s*L-R/L)/H
    assert value == answer
    print(multiplicity,H,K,L,R,value)


if __name__=="__main__":
    check(24,32,12,16,12,1,F(479107,2400000))
    check(22,34,12,16,8,2,F(97987,495000))
