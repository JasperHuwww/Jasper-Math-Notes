"""Exact contractions for projected-resampling §3 and a separate ledger audit."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def had(i,j):
    return (-1)**bin(i & j).count("1")


def trial(n,rng,stats):
    # The rows are Walsh characters. Project onto selected character groups.
    I=range(n)
    chars=[rng.randrange(n//2) for _ in I]
    order=sorted(set(chars),key=lambda j:-chars.count(j))
    chosen=order[:rng.randint(1,len(order))]
    k=len(chosen)
    V=[[had(i,j) for j in chosen] for i in I]
    for i,j in product(range(k),repeat=2):
        assert sum(v[i]*v[j] for v in V)==n*(i==j)
    for _ in range(3):
        W=[[0]*k for _ in range(k)]
        marginal1=Counter()
        marginal2=Counter()
        direct=[0]*n
        # Integer weights at one fixed b. The bound n Pr(b) is retained
        # in these weights. The matrix cap is 4n times the largest load.
        for _ in range(2*n):
            c,d=rng.randrange(n),rng.randrange(n)
            h=rng.randint(1,9)
            marginal1[c]+=h
            marginal2[d]+=h
            z=[a-b for a,b in zip(V[c],V[d])]
            for i,j in product(range(k),repeat=2):
                W[i][j]+=h*z[i]*z[j]
            for p,x in enumerate(chars):
                if x in chosen:
                    direct[p]+=h*(had(x,c)-had(x,d))**2
        cap=4*n*max(max(marginal1.values()),max(marginal2.values()))
        # For this example Lambda U_p is a basis vector on retained rows.
        for p,x in enumerate(chars):
            assert direct[p]==(W[chosen.index(x)][chosen.index(x)] if x in chosen else 0)
            assert 0<=direct[p]<=cap
        assert sum(chars.count(x)*sum(W[i][j]**2 for i in range(k))
                   for j,x in enumerate(chosen))<=n*cap**2
        for _ in range(8):
            w=[rng.randint(-5,5) for _ in chosen]
            val=sum(w[i]*w[j]*W[i][j] for i,j in product(range(k),repeat=2))
            assert 0<=val<=cap*sum(x*x for x in w)
            stats["quadratic forms"]+=1
        stats["weighted columns"]+=1
        stats["projected entries"]+=n


def ledger():
    # Check the two tangent bounds in the parallel triangle ledger.
    for a,b,c,x,expected in [(Q(7,40),-Q(7,10),1,Q(1,5),Q(901,10000)),
                             (Q(1,5),-Q(11,10),1,Q(3,10),Q(136,10000))]:
        y=a+b*x+c*x*x+2*x**3
        dy=b+2*c*x+6*x*x
        assert y-dy*dy/4==expected
    E=10
    loss=8*(1+E)
    B=4*2*loss
    C=2*B
    L=Q(3*C+2*B,4)+loss
    t=Q(1,15)
    T=loss+(L/8+2*E+1)/(Q(1,8)-t)
    assert L==1496 and T==Q(25576,7)
    assert max(8*(T+E/t)+C,2*(L+T))<32000
    rho=Q(499,1000)
    assert Q(51,6800)<rho*(Q(1,2)-Q(1,8192)/rho)**6
    zeta=Q(1,2**80)
    eps=32000*zeta
    beta=5600000*eps
    assert (8*(850*800+8192)+2)*eps<beta
    assert 4*(850*8*129*beta+8192*eps)+68*beta+7*eps<3550000*beta
    lhs=96*3550000*beta
    assert lhs<(Q(1,128)-zeta)**2
    return float(lhs)


if __name__=="__main__":
    rng=Random(12243)
    stats=Counter()
    for n in (4,8,16,32):
        for _ in range(20):
            trial(n,rng,stats)
    print(dict(stats), "ledger:", ledger())
