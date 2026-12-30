"""Exact weight and energy arithmetic for weighted-boundary.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def corner(stats):
    for x, y, z in product(range(13),repeat=3):
        if not x >= y >= z:
            continue
        top = max(Q(2*x+y+z,4),Q(2*x+2*y+z,5))
        for a,b,c in product(range(4,9),repeat=3):
            assert (a*x+b*y+c*z) <= top*(a+b+c)
            stats['weight tests'] += 1


def energies(stats,rng):
    for w in product((1,2),repeat=3):
        if sum(w) not in (4,5):
            continue
        h = w.index(1 if sum(w)==5 else 2)
        for k in range(600):
            e, R, D = {},{},{}
            for i in range(3):
                j,l = (i+1)%3,(i+2)%3
                a = rng.randrange(0,51)
                b = rng.randrange(0,min((100-a)//2,100-2*a)+1)
                if k%2 == 0:
                    t = 10**(k%15+3)
                    e[i,j],e[i,l] = (Q(1,3)-Q(rng.randrange(10),t) for _ in range(2))
                else:
                    e[i,j],e[i,l] = Q(a,100),Q(b,100)
                R[i] = Q(w[j]+w[l],3)-w[l]*e[i,j]-w[j]*e[i,l]
                assert R[i]>=0
            check = Q(2*sum(w),3)
            G = sum(R.values())
            for i,j,l in [(0,1,2),(0,2,1),(1,2,0)]:
                # Any coupling with these marginals and a small cross term.
                factor = 1-Q(1,t) if k%2 == 0 else Q(rng.randrange(-10,11),10)
                cross = min(e[i,j],e[j,i])*factor
                D[i,j] = e[i,j]+e[j,i]-2*cross
                assert (e[i,j]-e[j,i])**2 <= 4*D[i,j]
                G += w[l]*D[i,j]
                check -= 2*w[l]*cross
            assert G == check
            for i in range(3):
                if i == h:
                    continue
                j=3-i-h
                assert abs(e[h,i]-Q(1,3)) <= 2*G
                assert abs(e[i,j]-Q(1,3)) <= G+2*abs(e[i,h]-Q(1,3))
                if G<=1:
                    assert (Q(2,3)-e[i,j]-e[i,h])**2 <= 169*G
                    stats['small deficit tests'] += 1
            stats['identities'] += 1


def bounds(stats):
    assert Q(80,100)+Q(45,100)<4*(Q(1,3)-Q(1,100))
    assert Q(16,10)<5*(Q(1,3)-Q(1,100))
    assert 13**2*50*80**6 < 2**60
    for j in range(7,164):
        delta = Q(1,2**j)
        k = 10*j+61
        r = delta/(2**15*k**3)
        base = r**3/2**26
        for b in (r**6/2**60,r**3/2**27):
            assert 50*b <= 26*base <= (r/80)**3
            assert (32/delta)*Q(1,2**(k-1)) < r*r/192
            assert b*b < Q(1,10**20)
            stats['thresholds'] += 1


if __name__ == '__main__':
    stats = Counter()
    corner(stats)
    energies(stats,Random(650))
    bounds(stats)
    print(dict(stats))

