"""Scalar face pulls and mixed-direction controls in mixed-differences.md."""
from itertools import product
from math import factorial
from random import Random


def test_faces(rng):
    tests=lost=nonzero=0
    for a,b in [(3,1),(3,2),(2,2),(1,3)]:
        n=a+b
        bits=list(product((0,1),repeat=n))
        for p in (5,7):
            for d in range(b,n):
                # Full directions come first. Pin b restricted and d-b full bits.
                pins=list(range(d-b))+list(range(a,n))
                wrong=pins[:-1]+[a-1]
                for level in (1,2,3):
                    m=p**level
                    for _ in range(15):
                        start=rng.randrange(9)
                        inc=[rng.randrange(9) for _ in range(a)]
                        coeff=[rng.randrange(m) for _ in range(9)]
                        low=[rng.randrange(p**3) for _ in range(9)]
                        base=[rng.randrange(p**3) for _ in range(1+n)]
                        data=[]
                        for w in bits:
                            t=(start+sum(x*y for x,y in zip(w,inc)))%9
                            x=base[0]+sum(z*y for z,y in zip(w,base[1:]))
                            s=(-1)**sum(w)
                            data.append((w,x,s*coeff[t],s*low[t]))

                        def derivative(pinned):
                            total=0
                            for eta in product((0,1),repeat=d):
                                h=[v*(m//p if j==0 else 1) for j,v in enumerate(eta)]
                                sign=(-1)**(d-sum(eta))
                                for w,x,c,l in data:
                                    z=x+sum((1-w[i])*v for i,v in zip(pinned,h))
                                    total+=sign*(p**(3-level)*c*z**d+l*z**(d-1))
                            assert total%(p*p)==0
                            return total//(p*p)%p

                        expect=factorial(d)*sum(c for w,x,c,l in data if not any(w[i] for i in pins))%p
                        assert derivative(pins)==expect
                        assert derivative(wrong)==0
                        lost+=expect!=0
                        tests+=1
                        if d==b:
                            nonzero+=expect!=0
    assert lost and nonzero
    print("mixed pulls, nonzero pulls lost by missing a restricted bit",tests,lost)


def test_directions():
    ordinary=[(1,0),(0,1),(1,-1)]
    extra=[(1,1),(1,-2),(-2,1)]
    count=0
    for x,y in extra:
        for u,v in ordinary+extra:
            if (x,y)==(u,v):
                continue
            det=x*v-y*u
            if (u,v) in ordinary:
                assert abs(det) in (1,2)
            else:
                assert abs(det)==3
            count+=1
    print("kernel determinants",count)


if __name__=="__main__":
    test_faces(Random(11571162))
    test_directions()

