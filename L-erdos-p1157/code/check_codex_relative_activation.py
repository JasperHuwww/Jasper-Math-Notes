"""Exact finite checks for relative-activation.md, including the two laws."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157271)
stats = Counter()


def constants():
    a,theta,zeta = Q(1,4),Q(2,25),Q(4249,100000)
    sigma,lam,t,gamma = Q(58,10**10),Q(1,2**35),Q(9,10**12),Q(6,10**20)
    assert a*a-theta/4>zeta
    assert (24*(1+1/theta)**2+4)*sigma<8*zeta**4
    assert 2/Q(99,100)**2+1/Q(24,100)**2<21
    assert 21*100<22*99
    # log 2 < 7/10, log 100 > 4 since e < 3
    r = Q(7,10)
    assert 1+r+r*r/2+r**3/6>2
    assert (100+21*(35*r-4))*100/99<560
    assert 2*(sigma-22*lam)>Q(103,10**10)
    assert 2*t<lam
    assert Q(7,5)*t*(Q(103,10**10)-560*t)>gamma
    assert (2**64-1)*gamma>1


def c4(A,n):
    return sum(sum(A[i,j]*A[k,j] for j in range(n))**2
               for i in range(n) for k in range(n))


def nested(n):
    V=range(n)
    C={(a,i):z for i in V for a,z in enumerate(rng.sample(V,n)) if rng.random()<.77}
    if not C:
        return
    m=rng.randrange(1,n+1)
    act=[set(rng.sample(V,m)) for _ in V]
    color={(y,q,c):rng.randrange(2) for y,q,c in product(V,repeat=3)}
    theta=Q(m,n)**2
    zeta=Q(7,10)*theta
    prior=[Counter() for q in V]
    tests=[[[Counter() for _ in range(2)] for y in V] for q in V]
    for i,j in product(V,repeat=2):
        pairs=[(C[a,i],C[a,j]) for a in V if (a,i) in C and (a,j) in C]
        for q,_ in pairs:
            prior[q][i,j]=1
        for y in V:
            active=[(q,c) for q,c in pairs if y in act[q] and y in act[c]]
            if not active:
                continue
            b=Q(len(active),len(pairs))
            h=min(Q(1),b/theta)
            assert b*h>=b-theta/4 and h/b<=1/theta
            stats["partial weights"] += int(h<1)
            for q,c in active:
                tests[q][y][color[y,q,c]][i,j]=h
    mass=sum(sum(P.values()) for P in prior)
    hit=sum(sum(A.values()) for S in tests for R in S for A in R)
    assert hit>=n*mass*(Q(m,n)**2-theta/4)
    for q,S in enumerate(tests):
        D=Counter({ij:1 for ij in prior[q] if
                   sum(A[ij] for R in S for A in R)>=n*zeta})
        total=Q(0)
        for R in S:
            for A in R:
                total+=c4(Counter({ij:A[ij] for ij in D}),n)
        assert total*(2*m)**3 >= (n*zeta)**4*c4(D,n)
        stats["root inequalities"] += 1
        stats["nonempty restrictions"] += bool(D)
    stats["tables"] += 1


def activation(n):
    # The fresh-label argument holds on arbitrary partial Latin samples with
    # its collision and double-positive errors retained.
    V=range(n)
    P={(y,x):(x+y)%n for y,x in product(V,repeat=2) if rng.random()<.8}
    G=set((x,z) for (y,x),z in P.items())
    U=set(rng.sample(V,rng.randrange(1,n+1)))
    r=[rng.randrange(1,10) for _ in V]
    b=Q(sum(r),100)
    a=Q(sum(r[x] for x in V for z in U if (x,z) in G),100*n)
    d=Q(len(U),n)
    left=bad=miss=0
    for y,x,w in product(V,repeat=3):
        z=P.get((y,x))
        t=P.get((y,w))
        if z in U and t in U:
            left+=r[x]*r[w]
            if (x,t) in G and (w,z) in G:
                bad+=r[x]*r[w]
            else:
                miss+=r[x]*r[w]
    den=100**2*n
    assert a*a/b<=Q(left,den)/b <=2*(b*d-a)+Q(bad,den)/b
    assert miss+bad==left
    stats["pushed laws"]+=1
    stats["positive errors"]+=bool(bad)
    stats["opposite failures"]+=bool(miss)


if __name__=="__main__":
    constants()
    for n in range(2,8):
        for _ in range(15):
            nested(n)
        for _ in range(100):
            activation(n)
    print(sorted(stats.items()))
