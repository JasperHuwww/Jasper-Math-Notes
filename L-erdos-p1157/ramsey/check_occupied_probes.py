"""Finite accounting in occupied-probes.md. No asymptotic replacements."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def gram_mix(rng, stats):
    total = [R(0)]*5
    k = rng.randint(1,6)
    for _ in range(k):
        n = rng.randint(1,9)
        dim = rng.randint(1,10)
        v = [[rng.randint(-2,2) for _ in range(dim)] for _ in range(n)]
        C = [[sum(x*y for x,y in zip(u,w)) for w in v] for u in v]
        b = list(map(sum,C))
        s = [1 if x>=0 else -1 for x in b]
        den = n*n*dim*4*k
        total[0] += R(sum(b),den)
        total[1] += R(sum(x*x for row in C for x in row),den*dim*4)
        total[2] += R(sum(abs(x) for row in C for x in row),den)
        total[3] += R(sum(abs(x) for x in b),den)
        total[4] += R(sum(s[i]*s[j]*C[i][j] for i,j in product(range(n),repeat=2)),den)
        stats["grams"]+=1
    mu,j,d,v,s = total
    assert 0<=mu<=v and 0<=s<=d and v*v<=mu*s<=mu*d and d*d<=j
    stats["negative mixtures"]+=int(v>mu)
    stats["mixtures"]+=1


def board(n,rng,stats):
    ix = range(n)
    E = {(a,d,(a+d)%n) for a,d in product(ix,repeat=2) if rng.random()<.54}
    T = {(b,z):p for p,b,z in E}
    P = {(a,b):z for a,b,z in E}
    M = {(a,z):b for a,b,z in E}
    f = lambda i,b:2*int((i,b) in P)-1
    g = lambda i,z:2*int((i,z) in M)-1
    h = lambda b,z:2*int((b,z) in T)-1
    U = {(a,d):[f(x,d)*g(x,z) for x in ix] for a,d,z in E}
    V = {(z,d):[h(d,t)*g(a,t) for t in ix] for a,d,z in E}
    def test(X,first,second,link,ev):
        for i,d,z in ev:
            cols = [b for b in ix if (i,b) in X]
            m = [sum(X[i,b][x] for b in cols) for x in ix]
            gram = sum(X[i,d][x]*X[i,b][x] for x in ix for b in cols)
            assert gram==sum(X[i,d][x]*m[x] for x in ix)
            raw = -2*sum(first(i,link[x,z])*m[x] for x in ix if (x,z) in link)
            linear = sum(first(x,d)*m[x] for x in ix)
            correction = -2*sum((first(i,link[x,z])+first(x,d))*m[x]
                                for x in ix if (x,z) in link)
            assert raw==correction+linear+gram
            assert gram==sum(first(x,d)*second(x,z)*m[x] for x in ix)
            stats["probe conversions"]+=1
            stats["nonzero linear"]+=int(linear!=0)
            stats["nonzero flip"]+=int(correction!=0)
            stats["negative Gram row"]+=int(gram<0)
    test(U,f,g,M,E)
    test(V,lambda t,d:h(d,t),lambda t,x:g(x,t),
         {(z,a):d for a,d,z in E},[(z,d,a) for a,d,z in E])
    for a,s,t in sorted(E):
        for b in ix:
            if (b,t) not in T or f(a,b)>0:
                continue
            r = T[b,t]
            if (r,s) not in P:
                continue
            c = P[r,s]
            if g(a,c)>0 or h(b,c)>0:
                continue
            loss = rng.randint(0,4)
            count = plus = term = activation = y = q = shift = 0
            for z in ix:
                if (b,z) not in T:
                    continue
                l = g(a,z)
                v = 2*g(T[b,z],c)
                activation+=1
                shift+=l
                y+=v
                q+=l*v
                term+=(1+l)*v
                count+=(1+l)*loss*max(0,v)
                if (a,z) in M:
                    plus+=2*max(v,0)*loss
            assert term==q+y
            assert plus==count==loss*(activation+shift+R(q+y,2))
            stats["suppression tests"]+=1
    stats["boards"]+=1


if __name__=="__main__":
    rng = Random(1157423)
    stats = Counter()
    for _ in range(500):
        gram_mix(rng,stats)
    for n in range(4,17):
        for _ in range(10):
            board(n,rng,stats)
    assert (1+8*R(5178,100000))**2>2
    assert (1+8*R(5177,100000))**2<2
    assert ((R(3,4)**3)-(R(3,4)**4))/2==R(27,512)
    print(stats)

