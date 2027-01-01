"""Exact final comparisons for shifted-planes.md."""
from fractions import Fraction as F
from itertools import product

s=F(1,8)
l=F(83,320)
M=F(637,120)
b=F(37,60)
cap=F(311,1000)
z=F(3,10)
example=F(159,512)

def lower(p):
    v=p-z*z-(p-z)**2
    r=1-p-cap
    variance=v+2*s*p*r+4*s*s*r*(1-r)
    return (120*variance-F(210,4)*l*(p-F(4,7)*v)-15*b*(1-p))/(15*M)

def tests():
    assert 8*l+4*s*s*14<M
    for m in range(16):
        for r in range(16-m):
            t=15-m-r
            vectors=[(1,0,0,0)]*m+[(0,)*4]*t+[(-s,)*4]*r
            dist=sum(sum((x-y)**2 for x,y in zip(u,v)) for u,v in product(vectors,repeat=2))/2
            assert dist==m*(15-m)+2*s*m*r+4*s*s*r*(15-r)
            assert dist*64==64*m*t+84*m*r+4*t*r
    lo=F(327,1000)
    hi=F(1,2)
    assert F(1,2)-F(5,9)*cap>lo>z
    assert (1-z)*hi>cap
    assert 2*s*lo-4*s*s>0 and 1-hi-cap>0
    assert 2*lower((lo+hi)/2)>lower(lo)+lower(hi)
    assert lower(lo)==F(793482349,2548000000)
    assert lower(hi)==F(4552007,9100000)
    assert min(lower(lo),lower(hi))>cap>example
    assert F(62377,200000)>cap
    assert F(106*12,4096)==example
    assert (33+example)/13122==F(1895,746496)
    assert 6*3**7==13122
    print("diffuse endpoints",lower(lo),lower(hi))
    print("gap to .311",cap-example,"score",33+example,"normalized",(33+example)/13122)

if __name__=="__main__":
    tests()
