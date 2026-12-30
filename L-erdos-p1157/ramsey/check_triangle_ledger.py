"""Exact local checks of triangle-ledger.md. No assertion about limiting errors."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement

# D in 4m^3 units. The spread inequality is equivalent to 10D >= c-a.
m = 192
g = [(m-a)*(2*a-m)*abs(2*a-m) for a in range(m+1)]
num = 0
least = 1
at = None
for a, b, c in combinations_with_replacement(range(m+1), 3):
    D = 3*m**3-4*m*((a+b)*(m-c)+c*(m-b))-g[a]-g[b]-g[c]
    assert 10*D >= 4*m*m*(c-a)
    w = (2*a-b-c, 2*b-a-c, 2*c-a-b)
    assert sum(w) == 0 and sum(max(0, v) for v in w) <= 2*(c-a)
    if a < c and D/(4*m*m*(c-a)) < least:
        least = D/(4*m*m*(c-a))
        at = (a, b, c)
    num += 1
print('triples', num, 'least spread ratio on grid', least, 'at', at, 'of', m)
assert Q(1,6)-Q(25,864)>Q(1,10)
assert Q(91,1000)-Q(6,100)**2/4==Q(901,10000)>Q(9,100)
assert Q(14,1000)-Q(4,100)**2/4==Q(136,10000)>0

zeta = Q(1, 2**80)
root = Q(1, 2**40)
assert root*root == zeta and 64*96 < 80**2
excess = 10
loss = 8*(excess+1)
absolute = 2*excess+1
B = 4*2*loss
C = 2*B
L = Q(3*C+2*B, 4)+loss
assert (loss, absolute, B, C, L) == (88, 21, 704, 1408, 1496)
mean = 2*(80*root+2*B*zeta)
assert max(mean, mean**2+4*C*zeta) < Q(2, 1000)
t = Q(1, 15)
assert Q(501, 4000) < Q(13, 100) < 2*t
T = loss+(L/8+absolute)/(Q(1, 8)-t)
assert T == Q(25576, 7)
eps = 32000*zeta
uncovered = 8*(T+excess/t)+C
mixed = 2*(L+T)
assert max(uncovered, mixed)*zeta < eps
rho, tau = Q(499,1000), Q(1,8192)
assert (Q(6,16)+Q(12,8)+Q(18,4))/850 < rho*(Q(1,2)-tau/rho)**6
beta = 5600000*eps
assert (8*(850*800+1/tau)+2)*eps<beta
assert 2*(68*eps+64*beta) < 129*beta
assert 4*(850*8*129*beta+eps/tau)+4*beta+7*eps+64*beta < 3550000*beta
upper = 96*3550000*beta
lower = (Q(1,128)-zeta)**2
assert upper < lower
print('uncovered', uncovered, 'mixed', mixed, 'squared bounds', float(upper), float(lower))

# Recompute the final two comparison budgets in the parallel precursor notes.
B0 = 128*4632
C0 = 2*B0
L0 = 8*B0+4632
for exponent, threshold in ((120, Q(1,10)), (92, Q(1,14))):
    z = Q(1, 2**exponent)
    if exponent == 120:
        T0 = 1544+L0+40*(385+L0)
        E0 = 2**32
        assert Q(49, 200)**6>Q(36,2**18)
        assert 8*2**18*800+2 < 2**31
        assert 4*2**29+4+7+64 < 2**32
        bound = 96*2**32*2**31*E0*z
    else:
        T0 = 1544+Q(7,3)*L0+Q(56,3)*385
        E0 = 90000000
        assert 6*tau+Q(51,8*960) < Q(49,6400)
        assert 8*(960*800+8192)+2 < 6300000
        assert 4*(960*8*129+Q(8192,6300000))+4+Q(7,6300000)+64 < 4000000
        bound = 96*4000000*6300000*E0*z
    assert max(8*(T0+192/threshold)+C0, 2*(L0+T0)) < E0
    assert bound < (Q(1,128)-z)**2
    print('precursor', exponent, 'squared upper', float(bound))
