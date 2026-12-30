"""Finite checks for sharp-slicing.md. Only the Gaussian limit uses floats."""

from collections import Counter
from itertools import product, combinations_with_replacement
from math import exp, sqrt, pi, log
from random import Random


def residue_sets(p):
    for mask in range(1,1 << (p*p)):
        yield tuple(i for i in range(p*p) if mask >> i & 1)


def fibre(B,p):
    return max(Counter(b%p for b in B).values())


def conv(A,B,p):
    counts=[0]*(p*p)
    for x in A:
        for y in B:
            counts[(x+y)%(p*p)] += 1
    return counts


def trap4(a,b,k):
    # Four times the area up to rank k in (5).
    t2=max(0,min(2*a,2*b,a+b-k))
    return 4*a*b+2*t2*(k-a-b)+t2*t2


def check_pair(A,B,p):
    a,b=len(A),len(B)
    h=min(fibre(B,p),fibre(A,p))
    u=conv(A,B,p)
    for t in range(1,min(a,b)+1):
        assert sum(min(t,x) for x in u)>=t*min(p*p,a+b-t-h)
    if a+b<=p*p:
        pref=0
        for k,r in enumerate(sorted(u,reverse=True),1):
            pref+=r
            assert 4*pref<=trap4(a,b,k)+4*min(a,b)*h+1


def trap2(a,b,k):
    return max(0,min(2*a,2*b,a+b-k))


def real24(a,b,c,d):
    total=0
    for k in range(min(a+b,c+d)):
        x,y=trap2(a,b,k),trap2(a,b,k+1)
        u,v=trap2(c,d,k),trap2(c,d,k+1)
        total+=2*x*u+x*v+y*u+2*y*v
    return total


def check_quad(sets,p):
    (a,h),(b,g),(c,_),(d,_)=sorted((len(S),fibre(S,p)) for S in sets)
    real=real24(a,b,c,d)
    assert real==real24(a,c,b,d)==real24(a,d,b,c)
    A,B,C,D=sets
    discrete=sum(u*v for u,v in zip(conv(A,B,p),conv(C,D,p)))
    assert 24*discrete<=real+48*a*b*(h+g)
    return 24*discrete>real


def gauss(width,alpha=0.75):
    data=[exp(-(x/width)**2) for x in range(-6*width,6*width+1)]
    f=[(x/sum(data))**alpha for x in data]
    result=[0.0]*(len(f)*2-1)
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            result[i+j]+=x*y
    return sum(x*x for x in result)


def tilted_examples():
    # Integral of the exponential in three variables uses determinant four.
    # Check the s^beta factor at several powers and widths.
    count=0
    for width in (4,9,16,24,30):
        for beta in (0,0.01,0.04,0.1,0.25,0.5):
            alpha=(3-beta)/4
            expected=width**beta*pi**(1.5-2*alpha)/(2*alpha**1.5)
            assert abs(gauss(width,alpha)-expected)<1e-8
            count+=1
    return count


def expansion():
    c=log(3*sqrt(3)/4)
    checks=0
    for ell in (10,100,1000,10000,100000):
        v=log(log(ell))
        beta=c/(2*ell-v/2)
        assert abs(beta-c/(2*ell)-c*v/(8*ell**2)) < c*v**2/ell**3
        upper=8/11-4*c/(121*ell)-c*v/(121*ell**2)
        assert abs(8/(11+beta)-upper)<1/ell**2
        checks+=1
    return checks


def main():
    # Exhaust every ordered pair in the smallest nontrivial odd prime square.
    small=list(residue_sets(3))
    for A,B in product(small,repeat=2):
        check_pair(A,B,3)
    print("exhaustive ordered pairs",len(small)**2)
    rng=Random(1109303)
    trials=2400
    excess=0
    for _ in range(trials):
        p=rng.choice((3,5,7,11,13))
        q=p*p
        S=[rng.sample(range(q),rng.randint(1,q//2)) for _ in range(4)]
        check_pair(S[0],S[1],p)
        excess+=check_quad(S,p)
        # Entire cosets are a sanity check on the need for the fibre error.
        coset=tuple(range(0,q,p))
        assert check_quad([coset]*4,p)
    print("random four-sets, above the uncorrected real bound, coset tests",trials,excess,trials)
    sizes=list(combinations_with_replacement(range(1,16),4))
    for a,b,c,d in sizes:
        assert real24(a,b,c,d)==real24(a,c,b,d)==real24(a,d,b,c)
    print("interval permutations",len(sizes))
    ratio=gauss(32)
    print("Gaussian test",ratio,"vs",4/(3*sqrt(3)))
    assert abs(ratio-4/(3*sqrt(3)))<1e-10
    print("tilted Gaussians and exponent expansions",tilted_examples(),expansion())


if __name__=="__main__":
    main()
