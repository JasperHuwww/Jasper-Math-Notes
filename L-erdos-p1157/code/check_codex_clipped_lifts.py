"""Exact tests of one-sided energy and the two uses of a shared label partition."""

from fractions import Fraction as Q
from itertools import product
from random import Random


def phi(x):
    return x*x if x<=1 else 2*x-1


def energy():
    values=sorted({Q(i,j) for i in range(32) for j in range(1,11)})
    for a,b in product(values,repeat=2):
        residue=phi(b)-phi(a)-2*min(1,a)*(b-a)
        assert residue>=max(0,min(1,a)-b)**2
    return len(values)**2


def test(rng,m,b):
    # For each base symbol, use two matrices with first index the base row and
    # second index the actual label. Include missing incidences in both.
    def array():
        return [[[rng.randrange(b+1) if rng.randrange(3) else 0
                  for z in range(b)] for i in range(m)] for s in range(m)]
    def clipped(a):
        res=[]
        for block in a:
            # One partition of labels for the entire base symbol.
            bit=[rng.randrange(2) for _ in range(b)]
            res.append([])
            for row in block:
                nums=[sum(v for v,k in zip(row,bit) if k==u) for u in range(2)]
                res[-1].append([min(b//2, nums[u]//bit.count(u)) for u in bit])
        return res
    masks=[[(idx>>z)&1 for z in range(b)] for idx in range(1<<b)]
    def budget(L,A):
        # Supremum over psi(s,i) and J(s,z) for a fixed choice of physical masks.
        loss=0
        for s in range(m):
            dif=[[q-p for p,q in zip(x,y)] for x,y in zip(L[s],A[s])]
            loss+=max(sum(max(0,sum(c*v for c,v in zip(row,mask))) for row in dif)
                      for mask in masks)
        return loss
    H,J=array(),array()
    P,R=clipped(H),clipped(J)
    c=budget(H,P)
    d=budget(J,R)
    W=array()
    def apply(L,T):
        return sum(W[s][i][k]*sum(u*v for u,v in zip(L[s][i],T[s][k]))
                   for s,i,k in product(range(m),repeat=3))
    # m=b, so the third index in W can run through the base rows.
    a=apply(H,J)
    x=apply(P,J)
    y=apply(P,R)
    assert x-a<=m*b*b*c and y-x<=m*b*b*d
    assert y-a<=m*b*b*(c+d)
    return int(x>a),int(y>x),int(y>a)


if __name__=="__main__":
    rng=Random(635)
    values=[test(rng,m,m) for m in range(2,7) for _ in range(50)]
    print("energy pairs",energy(),"mixed replacements",len(values),
          "positive losses",[sum(t) for t in zip(*values)])
