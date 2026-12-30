"""Integrate the reference binary channel exactly, then check information numerically."""
from fractions import Fraction as F
from math import comb, log, log2
from itertools import product


def rate(a):
    if not a:
        return 0.5/log(2)
    return (0.5-float(a)-float(a*(1-a))*log(float((1-a)/a)))/log(2)


def beta_lower(k, w, a):
    return sum((-1)**j*comb(w-k,j)*a**(k+1+j)/(k+1+j) for j in range(w-k+1))


def check_law(a,w):
    # Probability of a PARTICULAR pair of words, indexed by weights and distance.
    P = {}
    px = [F() for _ in range(w+1)]
    py = [F() for _ in range(w+1)]
    D = F()
    for k,j in product(range(w+1),repeat=2):
        for h in range(max(k+j-w,0),min(k,j)+1):
            d = k+j-2*h
            p = (1-2*a)/((w+1)*comb(w,j))*a**d*(1-a)**(w-d)
            if j == 0:
                p += beta_lower(k,w,a)
            if j == w:
                p += beta_lower(w-k,w,a)
            N = comb(w,k)*comb(k,h)*comb(w-k,j-h)
            assert p >= 0
            P[k,j,d] = N,p
            px[k] += p*N/comb(w,k)
            py[j] += p*N/comb(w,j)
            D += p*N*d/w
    assert D == a*(1-a)
    assert all(p*(w+1)*comb(w,j)==1 for j,p in enumerate(px))
    assert sum(comb(w,j)*p for j,p in enumerate(py))==1
    I = sum(float(p*N)*log2(float(p/(px[k]*py[j]))) for (k,j,d),(N,p) in P.items() if p)
    assert w*rate(a)-1e-10 <= I <= w*rate(a)+log2(w+1)+1e-10
    return len(P)


def main():
    count = n = 0
    for i in range(11):
        a = F(i,20)
        for w in range(1,14):
            count += check_law(a,w)
            n += 1
    print("rational reference laws and joint types",n,count)
    for i in range(10001):
        a = F(i,20000)
        d = float(a*(1-a))
        assert rate(a)+1e-12 >= 8/(3*log(2))*(0.25-d)**1.5
    print("rate envelope comparisons",10001)


if __name__ == "__main__":
    main()
