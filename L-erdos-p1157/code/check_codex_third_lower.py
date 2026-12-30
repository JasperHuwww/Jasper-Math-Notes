"""Exact Fourier triangle comparisons and translations, no floating point."""
from fractions import Fraction as F
from itertools import product


def triple_sum(weights):
    n=len(weights)
    return sum(weights[s]*weights[t]*weights[(-s-t)%n]
               for s,t in product(range(n),repeat=2))


def root_test():
    trials=0
    for a,b,c in product(range(41),repeat=3):
        mass=a+b+c
        if not mass:
            continue
        r2=a*a+b*b+c*c-a*b-b*c-a*c
        # The real part of (a+b*w+c*w^2)^3 has denominator at most two.
        twice=2*(a**3+b**3+c**3+6*a*b*c)-3*sum(
            v*v*(mass-v) for v in (a,b,c))
        assert twice-3*r2*mass+mass**3==27*a*b*c
        lhs=twice+4*r2*mass
        assert lhs>=0 and lhs**2>=36*r2**3
        trials+=1
    assert F(triple_sum([0,1,1]),9)==F(2,9)
    assert 3*(F(2,3)**3+2*F(1,3)**3)-2*F(2,3)**2==F(2,9)
    return trials


def lifts():
    # Normalized readings z_C=2(u+v), z_A=(u-2v)/2 and z_B=(v-2u)/2.
    total=0
    failures=0
    for m in (9,15,27,45):
        inv=(m+1)//2
        n=m//3
        r=3 if m%9==0 else 1
        for w in range(3):
            hist={}
            for u,v in product(range(m),repeat=2):
                inputs=[(2*(u+v))%m,((u-2*v)*inv)%m,((v-2*u)*inv)%m]
                if inputs[0]%3!=w:
                    continue
                assert all(x%3==w for x in inputs)
                a,b,c=[(x-w)//3 for x in inputs]
                assert (a+b+c)%r==0
                failures+=(a+b+c)%n!=0
                hist[a,b]=hist.get((a,b),0)+1
                total+=1
            assert len(hist)==n*n and set(hist.values())=={3}
    assert failures
    return total,failures


def averaging():
    trials=0
    for mask in range(512):
        f=[(mask>>j)&1 for j in range(9)]
        g=[sum(f[j::3]) for j in range(3)]
        for w in range(3):
            # Summing each of the three translations independently costs 3^3.
            v=sum(g[s%3]*g[t%3]*g[((-3*w-s-4*t)*7%9)%3]
                  for s,t in product(range(9),repeat=2))
            assert F(v,81*27)==F(triple_sum(g),9*27)
            trials+=1
    return trials


def higher_digits():
    assert 3+43*F(390,361)<50 and 28*F(361,4000)>=F(121,48)
    assert 1-9*(1-F(19,20)**2)==F(7,20)**2
    total=0
    for i in range(1201):
        x=F(i,1200)
        assert F(121,48)*x*x-(1-x)*(x-F(1,12))==(13*x-2)**2/48
        if F(7,20)<=x<=F(19,20):
            assert 2*x*x*(1-x)>=F(361,4000)
        if x>=F(19,20):
            assert (1+x)/(2*x*x)<=F(390,361)
        e=max(0,(9*x*x-x)/60)
        assert x*x*(1-3*x)<=x*(1-x)/12+25*x*e
        total+=1
    return total


if __name__=="__main__":
    print("root mixtures, normalized slots/failed fine relation, shift averages")
    print(root_test(), lifts(), averaging())
    print("higher-digit rational trials",higher_digits())
