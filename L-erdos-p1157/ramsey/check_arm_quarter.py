"""Exact interval proof for the two-axis bounds in arm-quarter.md."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

c = Q(25511, 100000)
k = Q(41088, 100000)
h = Q(3, 20)
half, fourth = Q(1,2), Q(1,4)
base = Q(1,12)
counts = Counter()
prices = [Q(85,100), Q(91,100), Q(8,10)]
margin = Q(6,100000)
max_depth = 22


@lru_cache(None)
def envelope(x, A):
    # Maximize u [c*x - h*u*(1/2+u)]_+^2 / (4 h (2 A-1)).
    # The derivative on the positive branch changes sign at
    # c*x - 3*h*u/2 - 5*h*u^2 = 0.
    lo, hi = Q(0), half
    assert c*x <= h*hi*(3*half+5*hi)
    for _ in range(24):
        u = (lo+hi)/2
        if c*x >= h*u*(3*half+5*u):
            lo = u
        else:
            hi = u
    return hi*max(0, c*x-h*lo*(half+lo))**2 / (4*h*(2*A-1))


def prove(x, y, step, depth):
    if y > x+step:
        return
    X, Y = x+step, y+step
    b = min(fourth, Q(1,8)+X*Y/2)
    s = (x+y)/2
    T = max(base, s-b, (max(base,x-fourth)+max(base,y-fourth))/2)
    bound = c*b + h*min(half-s/2, Q(3,2)*(T-base)) - k*T
    if bound <= -margin:
        counts['coarse'] += 1
        counts['depth'] = max(depth, counts['depth'])
        return
    for A in prices:
        assert half < A < 1 and 3*h*A < k
        fine = c/8 + envelope(X,A)+envelope(Y,A) + 3*h*A*(T-base) - k*T
        if fine <= -margin:
            counts['price '+str(A)] += 1
            counts['depth'] = max(depth, counts['depth'])
            return
    if depth >= max_depth:
        raise AssertionError([float(v) for v in (x,y,step,b,T,bound,fine)])
    for i in range(2):
        for j in range(2):
            prove(x+i*step/2,y+j*step/2,step/2,depth+1)


if __name__ == '__main__':
    z = Q(19,50)
    a = 16/(4+z)**2 - half
    cc = Q(9,40)+4*z**2/(4+z)**2
    assert c >= cc and k <= 1-a-cc
    assert k > 3*h/2
    assert margin**2 > Q(1369,500)**2*Q(4,10**10)
    prove(Q(0),Q(0),Q(1),0)
    print(dict(counts))
    print('margin',margin,'envelope cache',envelope.cache_info())


    # Robust extension (13). Scale U,V,w by m and the prices by 100.
    assert c+a+h+k+h*(Q(1,4)+2*max(prices)) <= Q(147,100)
    assert Q(147,100)*Q(2,100000)+Q(1369,50000000) < margin
    m = 60
    num = 0
    for U in range(m+1):
        for V in range(U+1):
            t = U+V-m
            for w in range(V+1):
                for price in (50,80,85,91,100):
                    assert 100*(m*t*w+(U-V)*w*w) <= m*m*(
                        price*max(0,t+w)-(2*price-100)*max(0,t))
                    num += 1
    print('signed corrections',num)


    for root_rate,score,gain in [(1,16,1662),(2,2,324)]:
        assert margin - Q(1369,500)*Q(root_rate,100000) - Q(score,10**6) == Q(gain,10**8)
    assert Q(1662,10**8)-Q(8,10**6) == Q(862,10**8)
    for i in range(1001):
        mass = Q(i,1000)
        multiplier = min(1,fourth/mass) if mass else 1
        assert mass*multiplier <= fourth
        assert (1-multiplier)*mass == max(0,mass-fourth)
    print('score and excess comparisons passed')

