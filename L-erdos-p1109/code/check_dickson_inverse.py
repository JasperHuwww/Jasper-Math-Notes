"""Small exact tests for rational congruence covers and the affine root action."""
from math import gcd, isqrt
from itertools import product
from random import Random


def powers(a,d):
    u,t = a
    z = (1,0)
    out = set()
    while z not in out:
        out.add(z)
        z = (z[0]*u % d, (z[0]*t+z[1])%d)
    assert z == (1,0)
    return out


def affine(d):
    # For every cyclic multiplier group a generator gives a common index.
    # A noncyclic subgroup projecting onto units modulo sign must be full.
    # At full projection the lifts of -1 and 5 determine the subgroup.
    assert d >= 8 and d & (d-1) == 0
    count = 0
    twist = 0
    for a,b in product(range(0,d,2), range(0,d,4)):
        s,t = (d-1,a),(5,b)
        if ((s[0]-1)*b-(t[0]-1)*a)%d:
            continue
        H = {(x*u%d,(x*v+y)%d) for x,y in powers(s,d) for u,v in powers(t,d)}
        if not all(v%gcd(u-1,d)==0 for u,v in H):
            continue
        assert len(H) == d//2
        count += 1
        origins = [i for i in range(d) if (a-2*i)%d == 0]
        assert len(origins)==2
        for i in origins:
            law = {u:((u-1)*i+v)%d for u,v in H}
            if not any(law.values()):
                continue
            assert all(law[u] == (0 if u%8 in (1,7) else d//2) for u in law)
            if i==origins[0]:
                twist += 1
    assert count == d and twist == d//2
    return count,twist


def quartic_factor(x):
    return 32*(x*x-2)*(x*x+1)*(4*x**4-4*x*x+9)


def f(x):
    return 128*x**8 - 256*x**6 + 160*x**4 - 32*x*x + 1


def explicit():
    assert all(577%i for i in range(2, isqrt(577)+1))
    for x in range(-50,51):
        assert f(x)-577==quartic_factor(x)
    count = 0
    for p in range(2,501):
        if any(p%q==0 for q in range(2,isqrt(p)+1)):
            continue
        if p==2:
            x=0
        else:
            c,r = next((a,b) for a in (2,-1,-2) for b in range(1,p) if (b*b-a)%p==0)
            h=r-p*(((r*r-c)//p)*pow(2*r,-1,p)%p)
            assert (h*h-c)%(p*p)==0
            x=h if c!=-2 else 1+h*pow(2,-1,p*p)
        assert (f(x)-577)%(p*p)==0
        count+=1
    return count


def cover():
    rng=Random(1109295)
    counts=[0,0,0,0]
    for d in range(1,7):
        for p in [2,3,5,7,11,13]:
            e=1
            while p**e <= 3500:
                mod=p**e
                k=(e+d-1)//d
                q=p**k
                for it in range(30):
                    if it%2:
                        roots=[rng.randrange(mod) for _ in range(d)]
                        vals=[1]*mod
                        for r in roots:
                            vals=[v*(j-r)%mod for j,v in enumerate(vals)]
                    else:
                        vals=[1]*mod
                        for _ in range(d):
                            c=rng.randrange(mod)
                            vals=[(v*j+c)%mod for j,v in enumerate(vals)]
                    sol=[i for i,v in enumerate(vals) if v==0]
                    occupied={x%q for x in sol}
                    assert len(occupied)<=d
                    counts[0]+=1
                    counts[1]+=bool(sol)
                    if e%d or len(occupied)<2:
                        continue
                    counts[2]+=1
                    for a in occupied:
                        lifts={x%(p*q) for x in sol if x%q==a}
                        assert len(lifts)<d
                        counts[3]+=len(lifts)
                e+=1
    return counts

print("affine groups and twists", [(d,affine(d)) for d in (8,16,32,64,128)])
print("prime-square roots of the 577 example", explicit())
print("covers, nonempty, refined, subcells",cover())
