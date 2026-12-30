"""Exact one-variable checks for arm-price.md. No asymptotic inference."""
from fractions import Fraction as Q

z=Q(41,100)
rho=Q(3,20)
a=-Q(1,2)+16/(4+z)**2
c=Q(9,40)+4*z*z/(4+z)**2
k=1-c-a
K=k-Q(9,40)
L=Q(23,20)
A=Q(43,50)
P=2*A+1-2*L
M=(L-1)**2/(4*L)
N=Q(1205,100000)
b=Q(2,5)
g=Q(15,1000000)
assert K>0 and k>3*rho*A and P==Q(21,50)
assert K>(c+K)*b
assert N*N>=4*(L-1)**3/(81*L)
assert L-1+L/8<A and L-1+L/3+1/(4*L)<A and (A-P)/3>=1-A
assert c+a+rho+rho*(Q(1,4)+2*A)+K<Q(5,4)


def penalty(u):
    v=u+Q(1,2)
    return v/(2*L)-2*v*v*max(0,1-L*v)


def num(v,u):
    return c*v*u-rho*penalty(u)/2


def derivative(v,u):
    w=u+Q(1,2)
    return c*v-rho*(1/(2*L)-4*w+6*L*w*w)/2


for v,i in [(Q(1,3),164120),(b,190981)]:
    lo,hi=Q(i,10**6),Q(i+1,10**6)
    assert 0<lo<hi<1/L-Q(1,2)
    assert 2*lo*derivative(v,lo)-num(v,lo)>0
    assert 2*hi*derivative(v,hi)-num(v,hi)<0
    assert derivative(v,hi)>0
    # The numerator is increasing throughout this tiny bracket.
    cost=max(max(0,num(v,hi))**2/(4*rho*P*lo),
             max(0,num(v,Q(1,2)))**2/(2*rho*P))
    price=g+rho*v*(1-1/L)/4+(k-3*rho*A)*max(0,v-Q(1,3))/2
    assert cost<price
    print("G",v,float(cost),float(price-cost))


def check(e,root,gap,extra,score,gamma,h):
    B=Q(1,3)-e
    assert b<=root and root**2<=e and 0<B/(1-b)<b
    def equal(t):
        m=(e+t*t)/2
        return c*m-K*(t-m)-Q(9,40)*B
    # For the right endpoint use the decreasing cap with t at a lower bound.
    high=[equal(b), c*e-K*(root-e)-Q(9,40)*B,
          c*(e+b*B/(1-b))/2-K*(b-e+B)/2-Q(9,40)*B]
    low=c*e/2-k*B+rho*extra+2*g
    assert max(high+[low])<=-gap
    room=(gap-Q(5,4)*h)/(1-e)
    assert room>score and room**2>Q(2738,1000)**2*gamma
    print("price",float(e),float(max(high)),float(low),float(room),float(gamma))


check(Q(1,4),Q(1,2),Q(157,100000),M,Q(1,480),Q(1,1750000),0)
check(Q(252,1000),Q(50199,100000),Q(5,10000),M,Q(1,1500),Q(1,17000000),0)
check(Q(2528,10000),Q(50279,100000),Q(65,10**6),M,Q(1,12000),Q(1,1100000000),0)
check(Q(1,4),Q(1,2),Q(52,100000),N,Q(1,3700),Q(1,10**8),Q(1,4000))


def small_price(U,V,w,tilt):
    t=U+V
    f=lambda x:max(0,1-L*x)
    lhs=(1-f(U)-f(V))*w+tilt*abs(f(U)-f(V))*w*w
    return lhs-A*max(0,t+w-1)+P*max(0,t-1)


# Grid diagnostics also cover the signed correction in the large case.
count=0
for i in range(41):
    for j in range(i+1):
        for r in range(j+1):
            U,V,w=Q(i,40),Q(j,40),Q(r,40)
            assert small_price(U,V,w,0)<=M
            assert small_price(U,V,w,1)<=N
            assert (U+V-1)*w+(U-V)*w*w<=max(0,U+V+w-1)/2
            assert max(0,U+V-1)<=2*V*max(0,U-Q(1,2))+2*U*max(0,V-Q(1,2))
            count+=1
print("grid",count)

# Section 6, after using the completed law without a signed correction.
assert c+a+2*rho+K==Q(1075,1000)
assert c+a+rho+2*rho*A+k-3*rho*A==Q(1021,1000)
assert Q(1075,800000)+Q(3,4)*max(Q(1,3500),Q(2738,10**7))<Q(157,100000)
