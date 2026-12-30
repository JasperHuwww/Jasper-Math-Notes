"""Exact finite tests for offset amplification, including nonsplit coefficients."""
from itertools import product,combinations
from random import Random
from math import comb

SEED = 11571176


def sample(m,p,rng):
    # A single fresh column. A final bad mean requires two distinct residues.
    tests = events = 0
    for _ in range(90):
        g = [rng.randrange(16) for i in range(m)]
        theta = rng.randrange(2)
        q = sum(abs(m*x-sum(g))>theta*m for x in g)
        hits = 0
        for s,t in product(range(m), repeat=2):
            h = [g[(t+j*s)%m] for j in range(m)]
            if abs(sum(h)-sum(g))*p > m*(p*theta+15):
                bad = {i%p for i,x in enumerate(h) if abs(m*x-sum(g))>theta*m}
                assert len(bad)>1
                hits += 1
        assert hits <= m*m*q*q
        events += hits
        tests += 1
    # Conditional pair count for a small bad set, with the offset averaged.
    wrong = 0
    for a,b in combinations(range(m),2):
        pairs = {((t+a*s)%m,(t+b*s)%m) for t,s in product(range(m),repeat=2)}
        assert (len(pairs)==m*m) == ((b-a)%p != 0)
        wrong += len(pairs) != m*m
    return tests,events,wrong


def polynomial(rng,m,p):
    # A degree-five polynomial with a binomial coordinate (nonclassical at 3).
    def val(x):
        return (comb(x[0]%m,3)*x[1]**2 + x[0]*x[1])%p
    assert all(val((a,b))==val((a+m,b)) for a,b in product(range(m),repeat=2))
    assert m%p==0 and comb(m,3)%p==0
    total = nonempty = differences = 0
    exps = [(i,j) for i in range(5) for j in range(5-i)]
    for _ in range(6):
        T = [[rng.randrange(m) for i in range(2)] for j in range(2)]
        k = (rng.randrange(m),rng.randrange(m))
        def translate(t,a,b):
            return tuple((t[i]+a*T[0][i]+b*T[1][i])%m for i in range(2))
        def delta(t):
            return (val(tuple((x+y)%m for x,y in zip(t,k)))-val(t))%p
        for t in product(range(m), repeat=2):
            table = {(a,b):delta(translate(t,a,b)) for a,b in product(range(m),repeat=2)}
            coeff = [sum((-1)**(i+j-a-b)*comb(i,a)*comb(j,b)*table[a,b]
                     for a in range(i+1) for b in range(j+1))%p for i,j in exps]
            assert any(coeff) == any(table.values())
            for (a,b),d in table.items():
                assert (sum(c*comb(a,i)*comb(b,j) for c,(i,j) in zip(coeff,exps))-d)%p==0
                differences += 1
            nonempty += not any(coeff)
            total += 1
    return total,nonempty,differences


if __name__ == "__main__":
    rng = Random(SEED)
    print("trials, double hits, nonprimitive failures",tuple(map(sum,zip(*[
        sample(m,p,rng) for m,p in [(4,2),(8,2),(9,3),(25,5),(27,3)]]))))
    print("offsets, feasible, reconstructions",tuple(map(sum,zip(*[
        polynomial(rng,m,p) for m,p in [(8,2),(9,3)]]))))

