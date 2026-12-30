"""Exact parameters for excess-covariance.md and finite sanity checks."""
from fractions import Fraction as F
from collections import Counter
from random import Random
from itertools import product

B=F(".210852")
z=F(".17")
y=F(".585")
sigma=32/(4+y)**2-1
a=sigma*(1-z)**2/2
beta=sigma-a
b=F('.60')-a
W=b+F('.20')
r=F('.73')
J=8*y*y/(4+y)**2
L=sigma*z+J
A=F(1,3)-B*b-a/2
stats=Counter()

def test():
    assert (36*(6*B-1)-1)**2>73 and 36*(6*B-1)>1
    assert 73>(27*F('.31'))**2
    assert 0<a<=F('.18') and beta>a and beta/a==1+2*z*(2-z)/(1-z)**2
    assert (beta-a)/(2-z)==sigma*z
    assert W<r and b/6<F('.31')*(r-b)
    slope=(W/6-F('.31')*(r-W))/(W-b)
    assert slope>0 and slope*slope<F('.41')*F(8,3)*(r-W)
    assert F('.41')<2*B
    assert A>F('.1548127') and L<F('.2190074')
    assert 4*A-L-F(1,3)>F('.06691')
    print("A, L, advantage and price",float(A),float(L),float(4*A-L-F(1,3)),
          float(slope*slope/(F(8,3)*(r-W))))
    for root,delta,adv,sd in [
            (100000,250,'.06682','.03858'),
            (1000,250,'.05830','.03366'),
            (400,270,'.00165',None),
            (200,250,'.02390','.01380'),
            (130,250,'.00074','.00043')]:
        price=F('2.867')/root
        e=F(delta,1000)
        margin=A-e*(L+F(1,3))-(1-e)*price
        assert margin>e*F(adv)
        if sd is not None:
            assert margin*margin>e*(1-e)*F(sd)**2
        print(root,delta,"gain",float(margin/e),"covariance",float(margin))
        stats['margins']+=1
    for j in range(501):
        x=F(j,500)
        w=W*x
        assert max(0,w/6-F('.31')*(r-w))**2<=F('.41')*F(8,3)*(r-w)*max(0,w-b)**2
        v=max(0,x-a)
        assert max(0,v-b)**2<=(x-F('.60'))**2-2*max(0,a-x)
        stats['prices']+=1

def caps():
    rng=Random(1157657)
    for _ in range(100):
        N=rng.randrange(1,20)
        counts=[rng.randrange(1,31) for _ in range(N)]
        scores=[F(rng.randrange(-10,11),10) for _ in range(N)]
        m=sum(counts)
        T=rng.randrange(1,20)
        mu=sum(x*q for x,q in zip(counts,scores))/m
        cov=sum(max(0,x-T)*(q-mu) for x,q in zip(counts,scores))/m
        e=F(sum(max(0,x-T) for x in counts),m)
        var=sum(sum(x*(q-mu) for x,q in zip(counts,scores) if x==v)**2/
                  sum(x for x in counts if x==v) for v in set(counts))/m
        assert cov**2<=var*e*(1-e)
        for k in range(T+1,36):
            tail=sum(x for x in counts if x>=k)
            assert tail*(1-F(T,k))<=m*e
            stats['tails']+=1

def cycle():
    for x,y,z in product((F(i,12) for i in range(13)),repeat=3):
        pairs=x*y+y*z+z*x
        assert pairs-x*y*z <= y+z
        assert pairs-x*y*z <= 2
        assert x*y*z<=pairs/3
        assert (1-x)*(1-y)*(1-z)==1-x-y-z+pairs-x*y*z
        stats['cycle comparisons']+=1

if __name__=="__main__":
    test()
    caps()
    cycle()
    print(stats)

