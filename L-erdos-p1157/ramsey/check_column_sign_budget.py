"""Exact checks for column-sign-budget.md. No host construction."""
from fractions import Fraction as F
from random import Random

M = F('.4932')
t, d, l = F('2.6'), F('.19625'), F('.36')
assert M*M > F('.2432')
assert F('.04218')/F('.87') < F('.0485')
A = F(1,3)+t*(F('.0485')+d*d)/2+l*l/(2*t)
B = 1/(2*t)-t*d
E = 1+2*t/(3*F('.87'))
m = M/(1+l/t)
c0, c1 = (1+m*A)/(6-m*B), (6+F(64,13)+m*E)/(6-m*B)
assert 6-m*B > 0 and c0 < F('.196198') and c1 < F('1.990865')
print(c0, c1)
count = 0
for i in range(251):
    r = F(i, 125)
    q = r*r
    for j in range(51):
        y = F(j, 50)
        eps = max(0, (q-r*y)/6, (q-M*M)*13/128)
        assert q <= M*y + (6+F(64,13))*eps
        count += 1
rng = Random(1157671)
for _ in range(500):
    n = 2*rng.randint(1, 5)
    T = [1]*(n//2)+[-1]*(n//2)
    a = [F(rng.randrange(11),10) for _ in range(n//2)]
    a += [-x for x in a]
    v = [F(rng.randrange(-10,11),10) for _ in range(n//2)]
    v += [-x for x in v]
    rng.shuffle(v)
    mean = lambda data: sum(data, F(0))/n
    b = mean(x*y for x,y in zip(T,v))
    D = mean(map(abs,a))
    left = mean(abs(x)*y for x,y in zip(a,v))
    right = mean((abs(x)-D)*(y-b*s) for x,y,s in zip(a,v,T))
    assert left == right and left**2 <= (mean(x*x for x in a)-D**2)*(mean(y*y for y in v)-b**2)
print(count, "linear prices and 500 centered products")
