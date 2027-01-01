"""Rational comparisons for ownership-centres.md."""
from fractions import Fraction as Q

g=Q(5,48)
h=Q(37,1000)
a=Q(3,4)+h
w=Q(1,8)
delta=Q(465,10000)
def common(delta,A,B,J):
    assert delta/9<Q(1,8)**2
    assert min(B,J,3*A-delta*J)>0
    slack=Q(3,128)-delta*A-(delta*B)**2/(4*(3*A-delta*J))-2*g*h*h
    assert slack>0 and A>Q(3,8)
    print("delta",delta,"slack",slack)

A=Q(5,8)-2*g*a*a
B=Q(3,4)-4*g*a*a
J=4*g*a
common(delta,A,B,J)
assert delta/3<=w*w
assert (1-A)**2<4*g*a*a and 4*g*w*w<B*B
assert 1-4*g*a>B>0 and 1-4*g*a*a-B/2==A
assert Q(27,64)+9*w/16+5*w*w/24-2*g*h<A
A=Q(31,72)-5*h/18
common(Q(543,10000),A,Q(13,18),Q(5,18))
assert Q(3,4)/A<Q(9,5)

h=Q(1,20)
delta=Q(51,1000)
assert 4*Q(1,10)*Q(15,2)==3
assert 4*delta/3<(1-delta/3)**2
assert 2*delta*Q(3,5)<=Q(1,16)-h*h/2
assert 2*(3*Q(3,5)-delta*Q(15,2))>=1
psi=Q(17,5000)
assert 3*psi-6*psi*psi>Q(1,100)
lower=Q(7965,10000)
assert Q(8043,10000)-Q(9,5)*psi>lower
assert Q(801,1000)-Q(5,6)*psi>lower
assert (3+lower)/108==Q(2531,72000)
assert 0<Q(985,27648)-Q(2531,72000)<Q(474,10**6)

target=Q(411,10000)
def z(x):return Q(17,432)+(x-Q(1,4))**2-Q(5,12)*Q(1,25)**2
p=Q(1,3)
assert z(Q(1,4))>0
assert Q(7,6)*Q(1,6)/(Q(5,4)-Q(1,25))<Q(1,2)
assert (1+p-Q(1,25))/6>z(p)
assert Q(7,6)*z(p)/(1+p-Q(1,25))==Q(539,13095)>target
inc=target-Q(35,864)
p0=Q(1661,248832)-4*(Q(7,8)+Q(2,45))*inc
p1=-Q(5209,259200)-7*inc
p2=-Q(8051,259200)
p3=Q(7733,4320)
e=Q(3,20)
assert p0+p1*e+p2*e**2>0 and p1*e+p2*e*e+p3*e**3>0
assert (Q(1,2)+target)/54==Q(5411,540000)
print("other law",Q(5411,540000),"uniform Latin width",Q(985,27648)-Q(2531,72000))
