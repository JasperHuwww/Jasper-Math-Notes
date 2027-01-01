"""Exact final comparison in common-column.md."""
from fractions import Fraction as Q

d,c,r0,w = map(Q,(".37",".475",".408","2.5"))
lam = 1-2*d
L = lam*(1-d)-d*d


def delta(r):
    return c*c*r+(1-c)**2*d-lam+L/r


def H(r):
    return lam*(d*d/(1-r)-d+lam-L/r)-c*L-lam*L/(2*w)-w*delta(r)/2


slope = 8*min(lam*d*d,(lam+w/2)*L)-w*c*c/2
assert 3*d>1 and 0<d<r0<1-d and lam>0 and L==Q(".0269")
assert delta(d)<0 and delta(r0)<0
assert H(r0)>Q(".00024") and slope>0
print("endpoint deltas",delta(d),delta(r0),"H",H(r0),"derivative bound",slope)
