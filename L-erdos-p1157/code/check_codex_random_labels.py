"""All comparisons use integers with common denominators. No limiting inference."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(12232)
counts = Counter()


def check(n, shape):
    P,R = [list(range(m)) for m in shape]
    Y = range(n)
    a = [rng.randrange(1,5) for _ in P]
    b = [rng.randrange(1,5) for _ in R]
    h = sum(a)*sum(b)
    D = {x for x in Y if rng.randrange(3)}
    stars = {(x+s)%n for s in Y for x in D}
    E = {(x,s) for x,s in product(Y,repeat=2) if rng.randrange(4)}
    f = lambda x,s: 2*((x,s) in E)-1
    T = {(s,(x+s)%n):x for x,s in E if x in D}
    coin = lambda: rng.choice((-1,1))
    u = {(p,x):coin() for p,x in product(P,D)}
    v = {(r,x):coin() for r,x in product(R,D)}
    k = 6
    q = Counter()
    for p,r in product(P,R):
        for j in range(k):
            if rng.randrange(4):
                q[p,r,rng.randrange(n)] += 1
    sigma = {key:coin() for key in q}
    C = max([1]+
            [(n*sum(b[r]*q[p,r,s] for r in R)+k*sum(b)-1)//(k*sum(b))
             for p,s in product(P,Y)]+
            [(n*sum(a[p]*q[p,r,s] for p in P)+k*sum(a)-1)//(k*sum(a))
             for r,s in product(R,Y)])
    # An unglued rectangle has probability denominator Z.
    Z = h*h*k**4
    first = Counter()
    paired = Counter()
    triple = Counter()
    for p,l in product(P,repeat=2):
        for r,w in product(R,repeat=2):
            weight = a[p]*a[l]*b[r]*b[w]
            cells = ((p,r),(p,w),(l,r),(l,w))
            probs = [sum(q[i,j,s] for s in Y) for i,j in cells]
            for s in Y:
                val = weight*q[p,r,s]*probs[1]*probs[2]*probs[3]
                first[s] += val
                for pos in range(1,4):
                    for y in Y:
                        tmp = weight*q[p,r,s]*q[cells[pos][0],cells[pos][1],y]
                        for step in (1,2,3):
                            if step!=pos:
                                tmp *= probs[step]
                        paired[s,pos,y]+=tmp
                for z in stars:
                    if (s,z) not in T:
                        continue
                    val = weight*q[p,r,s]
                    for i,j in cells[1:]:
                        val *= sum(q[i,j,y] for y in Y if (y,z) in T)
                    triple[z,s] += val
    assert all(n*val <= Z*C for val in first.values())
    assert all(n*n*val <= Z*C*C for val in paired.values())
    joint = n*sum(val**2 for val in first.values())
    assert joint<=C*Z**2
    for i,j in product(range(1,4),repeat=2):
        for s,t in product(Y,repeat=2):
            mass = n*sum(paired[y,i,s]*paired[y,j,t] for y in Y)
            assert mass*n*n<=Z**2*C**4
            counts['noninitial marginals']+=1
    hits = errors = 0
    for (p,r,s),m in q.items():
        wt = a[p]*b[r]*m
        hits += wt*sum((s,z) in T for z in Y)
        errors += wt*sum(f(x,s)!=sigma[p,r,s]*u[p,x]*v[r,x] for x in D)
    bad = sum(f(T[s,z],t)==f(T[t,z],s)
              for z,s,t in product(Y,repeat=3) if (s,z) in T and (t,z) in T)
    num = sum(val**2 for val in triple.values())
    # Activation has denominator Z^2 since the root factor cancels the 1/n pivot.
    assert hits**8 * Z**2 <= num*(k*h*n)**8
    assert num*n**3*k*h <= Z**2*(15*C**4*bad*k*h+32*C*errors*n*n)
    counts['laws']+=1


if __name__=="__main__":
    for n in range(2,7):
        for m in ((2,2),(2,3),(3,2),(3,4)):
            for _ in range(6):
                check(n,m)
    print(dict(counts))
