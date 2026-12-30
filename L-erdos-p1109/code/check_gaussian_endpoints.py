"""Arithmetic and normalization tests for the Gaussian inverse drafts."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product
from math import gcd, exp, sqrt, pi, prod
from random import Random


def centre(x,q):
    return (x+q//2)%q-q//2


def check_steps():
    tests=0
    # All possible ratios and all translations of the containing arc.
    for p in (5,7,11,13):
        q=p*p
        for n in range(5,min(q//5+1,19)):
            for d in range(1,q):
                if gcd(d,p)!=1:
                    continue
                pts={i*d%q for i in range(n)}
                for s in (n, n+n//3):
                    if 3*s>=q:
                        continue
                    occupancy=sum(i in pts for i in range(s))
                    best=occupancy
                    for j in range(q-1):
                        occupancy+=int((j+s)%q in pts)-int(j in pts)
                        best=max(best,occupancy)
                    length=n-2*(n-best)-1
                    if length>0:
                        assert abs(centre(d,q))*length<=s-1
                        if 2*length>s-1:
                            assert d in (1,q-1)
                    tests+=1
    return tests


def check_progressions():
    count=0
    for diameter in range(2,15):
        for m in range(1,diameter):
            for inside in combinations(range(1,diameter),m):
                if gcd(diameter,*inside)!=1:
                    continue
                B=(0,)+inside+(diameter,)
                sums={x+y for x in B for y in B}
                C={x%diameter for x in B}
                CC={x%diameter for x in sums}
                k=len(sums)-(2*len(B)-1)
                assert len(CC)<=len(C)+k
                if 2*k<len(C):
                    H={(x-y)%diameter for x in C for y in C}
                    assert len(H)==diameter
                    assert diameter*(len(C)-k)<=len(C)**2
                count+=1
    return count


def check_shifts():
    rng=Random(1109306)
    count=0
    for _ in range(50):
        A=rng.sample(range(1,44),9)
        f={x:rng.randint(1,7) for x in A}
        pairs=Counter()
        for x,y in product(A,repeat=2):
            pairs[x-y]+=f[x]*f[y]
        E=sum(t*t for t in pairs.values())
        mass=F()
        marg=[Counter() for _ in range(4)]
        for x,y,z in product(A,repeat=3):
            w=x+y-z
            if w not in f:
                continue
            h=x-z
            assert h==w-y
            vertices=x,y,z,w
            prob=F(pairs[h]**2,E)*F(f[x]*f[z],pairs[h])*F(f[y]*f[w],pairs[h])
            assert prob==F(prod(f[t] for t in vertices),E)
            mass+=prob
            count+=1
            for P,u in zip(marg,vertices):
                P[u]+=prob
        assert mass==1 and all(v==marg[0] for v in marg)
    return count


def check_frame():
    e=(1,1,-1,-1)
    K=[[F(4*int(i==j)-e[i]*e[j],3) for j in range(4)] for i in range(4)]
    assert all(K[i][i]==1 and sum(K[i][j]*e[j] for j in range(4))==0 for i in range(4))
    shift=K[0][0]+K[2][2]-2*K[0][2]
    assert shift==F(4,3) and shift*F(1,2)==F(2,3)
    assert K[0][0]+K[1][1]-2*K[0][1]==F(8,3)
    for i,j in product(range(4),repeat=2):
        assert sum(K[i][l]*K[l][j] for l in range(4))==F(4,3)*K[i][j]
    return K[0]


def check_digits():
    count=0
    for p in (31,43,59):
        q=p*p
        a,b=p+2,q//4
        s=q/32
        # A truncated law with true local avoidance and a nontrivial unit multiplier.
        def gamma(u):
            return exp(-(u/s)**2)/sqrt(pi)/s
        law={x:gamma(centre(a*x-b,q)) for x in range(q) if abs(centre(a*x-b,q))<=6*s}
        assert all((-x)%q not in law for x in law)
        assert abs(sum(law.values())-1)<1e-12
        for j in range(p):
            z=p*j
            predicted=exp(-0.5*(centre(a*z-2*b,q)/s)**2)/sqrt(2*pi)
            actual=s*sum(wx*law.get((z-x)%q,0) for x,wx in law.items())
            assert abs(predicted-actual)<1e-12
            if abs(centre(a*z-2*b,q))<=s:
                assert j!=0 and actual>0.2
            count+=1
    return count


if __name__=="__main__":
    print("step comparisons",check_steps())
    print("integer progressions",check_progressions())
    print("weighted quadruples",check_shifts())
    print("normalized endpoint covariance, first row",check_frame())
    print("fine lift digits",check_digits())
