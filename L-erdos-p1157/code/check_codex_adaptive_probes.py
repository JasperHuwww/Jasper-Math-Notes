"""Chain-rule and cutoff checks for the adaptive row-probe argument."""
from collections import Counter
from fractions import Fraction as Q
from math import log, factorial, sqrt
from random import Random

rng = Random(1157276)
count = Counter()
def entropy(weights):
    n = sum(weights)
    return sum((x/n)*log(n/x) for x in weights if x)

def information(P):
    return (entropy(list(map(sum,P))) + entropy(list(map(sum,zip(*P))))
            -entropy([x for r in P for x in r]))

def check_tree(n):
    v = range(n)
    # P indexed by a,c at fixed b. There is no Latin hypothesis in (4)-(6).
    P = [[rng.randrange(6) if rng.random()<.25 else 0 for c in v] for a in v]
    if not sum(map(sum,P)):
        return
    if rng.random()<.15:
        P = [[1 for c in v] for a in v]
    if rng.random()<.15:
        P = [[int(c==a) for c in v] for a in v]
    row = list(map(sum,P))
    root = [a for a in v if row[a]]
    total = sum(row)
    threshold = rng.choice([.1,.2,.3,.5])
    gamma = rng.choice([1/1800,.05,.1,.25,.5])
    tests = [rng.sample([-1,1]*n,n) for z in v]
    outputs = [rng.sample([-1,1]*n,n) for z in v]
    leaves = []
    internal = []
    def visit(A):
        m = sum(row[a] for a in A)
        if m/total <= threshold:
            leaves.append((A,False))
            return
        for z,G in enumerate(tests):
            lo = [a for a in A if G[a]<0]
            hi = [a for a in A if G[a]>0]
            if not lo or not hi:
                continue
            U = [[sum(P[a][c] for a in part) for c in v] for part in (lo,hi)]
            M = list(map(sum,U))
            I = information(U)
            H = entropy(M)
            if I >= gamma*H:
                internal.append((m/total,H,I))
                visit(lo)
                visit(hi)
                return
            nu = Q(M[1]-M[0],m)
            q = Q(min(M),m)
            ans = [Q(sum(x*y for x,y in zip(r,outputs[z])),t) for r,t in zip(U,M)]
            mu = sum(y*t for y,t in zip(ans,M))/m
            B = [(-1-nu)/(2*q),(1-nu)/(2*q)]
            assert B[0] <= -1 and B[1] >= 1
            assert sum(b*t for b,t in zip(B,M)) == 0
            assert sum(b*b*t for b,t in zip(B,M))/m == (1-q)/q
            gap = sum(t*(b-mu)**2 for t,b in zip(M,ans))/m
            gain = sum(x*y*t for x,y,t in zip(B,ans,M))/m
            assert float(gap) <= 2*I+1e-12
            assert gain**2 <= gap*(1-q)/q
            assert abs(float(gain)) <= sqrt(2*gamma*(1-log(q)))+1e-12
            count["low_ratio"] += 1
        leaves.append((A,True))
    visit(root)
    assert sorted(a for A,f in leaves for a in A) == root
    leafmatrix = [[sum(P[a][c] for a in A) for c in v] for A,f in leaves]
    H = entropy(list(map(sum,leafmatrix)))
    I = information(leafmatrix)
    assert abs(sum(p*h for p,h,i in internal)-H) < 1e-10
    assert abs(sum(p*i for p,h,i in internal)-I) < 1e-10
    assert I <= information(P)+1e-10
    good = sum(row[a] for A,f in leaves if not f for a in A)
    assert I+1e-10 >= gamma*H >= gamma*good/total*log(1/threshold)-1e-10
    assert information(P) <= log(n*n*max(map(max,P))/total)+1e-10
    count["splits"] += len(internal)
    count["leaves"] += len(leaves)
    count["trees"] += 1

for _ in range(500):
    check_tree(rng.randrange(3,14))
for i in range(101):
    s = Q(i,200)
    dmax = min(7*s,Q(1))
    upper = 7*s*s/2 if s <= Q(1,7) else s-Q(1,14)
    assert s*dmax-dmax*dmax/14 == upper
    for j in range(101):
        d = Q(j,100)
        assert s*d-d*d/14 <= upper
        assert (d/2)**2/(6+d) >= d*d/28
        count["tail"] += 1
e = Q(1339,10000)
assert (1-e)**2 > Q(3,4)
assert sum(Q(2**j,factorial(j)) for j in range(8)) > 7
assert e**2/32 > Q(1,1800)
assert 2*Q(118,10**10)**2 > Q(275,10**18)
print(dict(count))
