"""Local arithmetic tests for private-tilts.md and paired-hinges.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, log
from random import Random

stats = Counter()


def log_upper(x):
    assert x >= 1
    z = (x - 1) / (x + 1)
    return 2 * (sum(z ** (2*i+1)/(2*i+1) for i in range(24))
                + z**49/(49*(1-z*z)))


def root_lower(x):
    return F(isqrt(int(x*10**32)), 10**16)


def thresholds():
    L = F('11.08')
    assert L**2 > 64*(1 + log_upper(F(5, 2)))
    for d,t,a,g,b in [
        ('0','.5','.045','0','.37346'),
        ('0','.5','.045','.0001','.37457'),
        ('.153','.577','.03','.00001','1/3'),
        ('.2','.6','.03','.001','1/3')]:
        t,a,g,b = map(F,(t,a,g,b))
        r = (1-F(d))/2
        B = 1-t-(1+t)*log_upper(2/(1+t))
        J = 8*(1-root_lower(1-a/2))**2
        Q = t*r+(1-t)**2/2-a*B+(1+t)*J+L*g
        assert Q < b
        print("d >=",d,"gamma",g*g,"upper",float(Q),"slack",float(b-Q))
    for j in range(101):
        r = F(j,100)
        t,a = 1-r,r*r/8
        assert (1+t)*a*a/(2-a) <= r**4/64
        assert r*(4-r)/(4+r)-(r-r*r/2) == r**3/(2*(4+r))
        assert r*r/4 <= 1-t-(1+t)*log_upper(2/(1+t))
        stats['quartic inequalities'] += 1


def identities():
    grid = [F(i,6) for i in range(-6,7)]
    for u,v,t in product(grid,grid,grid[6:]):
        h = max(0,u-t)
        k = max(0,v-t)
        assert h*v+k*u <= h*u+k*v
        stats['matched inequalities'] += 1
    for u,v,t,c,s in product(grid,grid[::3],grid[6::2],grid[6::2],grid[6::2]):
        h,l = max(0,u-t),max(0,t-u)
        I = int(c<=s)
        assert h*v+I*c*l-(1-I)*l*v <= h*v+min(c,s)*l+(1+t)*max(0,-v-s)
        stats['clipped comparisons'] += 1
        for lam in (F(1,111),F(1,4)):
            th = I*l/(1+u+2*lam)
            d = u+th*(1+u)
            assert -1 <= d <= 1
            assert (1+u+2*lam)*(1+th) <= 2+2*lam
            assert I*l-th*(1+u) == th*2*lam
            for x,y in product((-1,1), repeat=2):
                assert x*y == (1+th)*(x-u)*y+d*(y-v)+d*v-th*(1+x)*y
                stats['tilt identities'] += 1


def kl(P,Q):
    return sum(a*log(a/b) for a,b in zip(P,Q) if a)


def channels():
    rng = Random(1157651)
    # A finite channel W given each input. A coordinate observation
    # changes the input law and the terminal law simultaneously.
    for n in range(2,9):
        for trial in range(4):
            k = 5
            m = 4
            J = [[rng.randrange(10) for _ in range(k)] for _ in range(n)]
            J[0] = [1+x for x in J[0]]
            for row in J:
                row[0] += 1
                row[:] = [x/sum(row) for x in row]
            signs = [[rng.choice([-1,1]) for _ in range(m)] for _ in range(n)]
            mu = [rng.randrange(1,11) for _ in range(n)]
            mu = [x/sum(mu) for x in mu]
            lam,eps = .04,.007
            def probes(p):
                return [sum(p[i]*signs[i][j] for i in range(n)) for j in range(m)]
            def terminal(p):
                return [sum(p[i]*J[i][j] for i in range(n)) for j in range(k)]
            def norm2(v):
                return sum(z*z for z in v)/m
            def entropy(p):
                return -sum(x*log(x) for x in p if x)
            used = gain = final = variance = 0.
            tree = [(mu,1.)]
            for step in range(3):
                nxt = []
                for p,mass in tree:
                    u = probes(p)
                    W = terminal(p)
                    for j in range(m):
                        q = (1+u[j])/2
                        w = [(lam+(signs[i][j]+1)/2)/(lam+q) for i in range(n)]
                        rare = [p[i]*w[i] for i in range(n)]
                        common = [p[i]*(1-eps*w[i])/(1-eps) for i in range(n)]
                        assert abs(sum(rare)-1)+abs(sum(common)-1)<1e-10
                        assert min(common)>=0
                        for z,mean in enumerate(probes(rare)):
                            cov = sum(p[i]*(signs[i][z]-u[z])*(signs[i][j]-u[j])
                                      for i in range(n))
                            assert abs(mean-u[z]-cov/(2*(lam+q))) < 1e-11
                        info = eps*kl(rare,p)+(1-eps)*kl(common,p)
                        assert info <= eps*(log((1+lam)/(lam+q))+eps*(1+lam)/(lam*(1-eps)))+1e-11
                        A,B = terminal(rare),terminal(common)
                        out = eps*kl(A,W)+(1-eps)*kl(B,W)
                        assert eps*kl(A,W)-1e-11 <= out <= info+1e-11
                        active = [i for i in range(k) if (j+i)%2 == 0]
                        a,b = sum(A[i] for i in active),sum(W[i] for i in active)
                        assert sum(abs(A[i]-W[i]) for i in active) <= (
                            abs(a-b)+(2*a*max(0,kl(A,W)))**.5+1e-8)
                        gain += mass*out/m
                        used += mass*info/m
                        for l,r in [(rare,eps),(common,1-eps)]:
                            nxt.append((l,mass*r/m))
                            variance += mass*r/m*norm2([a-b for a,b in zip(probes(l),u)])
                        stats['channel updates'] += 1
                tree = nxt
            assert abs(sum(mass for _,mass in tree)-1)<1e-10
            assert abs(used-entropy(mu)+sum(mass*entropy(p) for p,mass in tree))<1e-10
            assert abs(gain-entropy(terminal(mu))+sum(mass*entropy(terminal(p))
                        for p,mass in tree))<1e-10
            assert abs(variance+norm2(probes(mu))-sum(mass*norm2(probes(p))
                        for p,mass in tree))<1e-10
            stats['observation trees'] += 1


if __name__ == '__main__':
    thresholds()
    identities()
    channels()
    print(stats)

