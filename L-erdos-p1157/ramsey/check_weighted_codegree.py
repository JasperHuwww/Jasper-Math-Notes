"""Exact interval proof and independent Gram tests for weighted-codegree.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random

d,M,A,B,C,z,h = map(Q,(".367",".458",".3481",".2512",".0462",".992",".2"))
l = 1-2*d
L = l*(1-d)-d*d
assert l>0 and 3*d>1 and L>0
assert d*d/(1-M) > d-l+2*L/M
assert 4*(M-d)<d
H = l+C-(A+B)*d
assert A*M-h*d>0 and H>A*M-h*d and d*H>L
print("cap, slope, gap",d*d/(1-M)-(d-l+2*L/M),H-A*M+h*d,d*H-L)


def P(k,b,f):
    q = (1-k)*f
    return A*k+B*q-C-q*(k-b)-h*b*k-z*(k-d)**3


def derivative(k,b,f):
    return A-B*f-f*(1-2*k+b)-h*b-3*z*(k-d)**2


def intervals(N):
    bounds = []
    for b,f in product((Q(0),Q(1,4)),(0,1)):
        for i in range(N):
            u,v = Q(i,N),Q(i+1,N)
            bounds.extend([P(u,b,f),P(u,b,f)+derivative(u,b,f)/(3*N),
                           P(v,b,f)-derivative(v,b,f)/(3*N),P(v,b,f)])
    assert min(bounds)>0
    print("Bernstein coefficients",len(bounds),"minimum",min(bounds))


def gram(T,prob):
    # T is a list of column supports. Uniform row masses are used.
    n = len(prob)
    deg = [Q(len(S),n) for S in T]
    assert min(deg)>=d and sum(prob)==1
    lhs = rhs = Q(0)
    for i,j in product(range(n),repeat=2):
        r,s = deg[i],deg[j]
        m = Q(len(T[i]&T[j]),n)
        a = ((m-r*d)**3/r**2+(m-s*d)**3/s**2)/2
        b = (m-r*s)**3/(r*s)
        assert a>=b
        lhs += prob[i]*prob[j]*(m-r*d)**3/r**2
        rhs += prob[i]*prob[j]*b
    assert lhs>=rhs>=0


if __name__ == "__main__":
    intervals(32)
    rng = Random(14270101)
    count = 0
    for n in range(3,14):
        for _ in range(20):
            weights = [rng.randrange(1,10) for _ in range(n)]
            cols = [set(rng.sample(range(n),rng.randrange(int(-(-d*n//1)),n+1)))
                    for _ in range(n)]
            gram(cols,[Q(x,sum(weights)) for x in weights])
            count += 1
    print("Gram tests",count)
