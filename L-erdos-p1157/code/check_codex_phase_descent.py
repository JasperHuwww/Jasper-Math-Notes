"""Exact finite checks for primary descent, ring sampling and lift identities."""

from collections import Counter
from itertools import product, permutations
from math import comb, gcd, factorial
from random import Random

rng = Random(776779)
stats = Counter()


def dotprod(xs):
    y = 1
    for x in xs:
        y *= x
    return y


def value(poly,x):
    return sum(c*dotprod(x[j] for j in word) for c,word in poly)


def derivative(poly,x,hs):
    ans = 0
    for bits in product([0,1],repeat=len(hs)):
        y = tuple(t+sum(h[i]*b for b,h in zip(bits,hs)) for i,t in enumerate(x))
        ans += (-1)**(len(hs)-sum(bits))*value(poly,y)
    return ans


def tensor(poly,hs):
    return sum(c*sum(dotprod(h[j] for h,j in zip(ps,word))
                     for ps in permutations(hs))
               for c,word in poly)


def check_phase():
    for p in (5,7,11):
        for d in (1,2,3,4):
            for s in (2,3,4):
                L = s+1
                exps = (1,s-1,s,L)
                m = p**L
                n = p**s
                for _ in range(24):
                    def vect():
                        return tuple(rng.randrange(m) for j in exps)
                    def word(k):
                        return tuple(rng.randrange(len(exps)) for j in range(k))
                    pure = [(rng.randrange(n),word(d)) for i in range(6)]
                    pure = [(c,w) for c,w in pure if any(exps[i]<s for i in w)]
                    short = lambda x: tuple(t if e<s else 0 for t,e in zip(x,exps))
                    long = lambda x: tuple(t if e>=s else 0 for t,e in zip(x,exps))
                    low = [(rng.randrange(m),word(rng.randrange(d))) for i in range(6)]
                    X,Y = vect(),vect()
                    tail = [vect() for _ in range(d-1)]
                    v = short(Y)
                    h = tuple(t*p**(s-1) for t in v)
                    assert all(t%(p**e)==0 for t,e in zip(h,exps))
                    steps = [h]+tail
                    exact = derivative(pure,X,steps)*(m//n)+derivative(low,X,steps)
                    target = tensor(pure,[v]+tail)*p**(L-1)
                    assert (exact-target)%m==0
                    stats["derivatives"] += 1
                    # Wrong use of the original L in the first step hides
                    # all nonzero top derivatives at this precision.
                    stale = tuple(t*p**(L-1) for t in v)
                    assert derivative(pure,X,[stale]+tail)%n==0
                    stats["stale precision misses"] += (target%m != 0)
                    small = short(X)
                    big = long(X)
                    result = sum(tensor(pure,[big]*a+[small]+[X]*(d-a-1))
                                 for a in range(d))
                    assert result==factorial(d)*value(pure,X)
                    stats["polarizations"] += 1
                    # Products lifted with altered coefficients keep the
                    # leading residue, and leave one common factor p.
                    if d>=2:
                        lifted = sum((c+p*rng.randrange(n))*X[w[0]]*
                                     dotprod(X[i] for i in w[1:]) for c,w in pure)
                        residual = value(pure,X)-lifted
                        assert residual%p==0
                        assert ((residual//p)%(n//p)*p+lifted)%n==value(pure,X)%n
                        stats["precision reductions"] += 1
    assert stats["stale precision misses"]>0


def check_digits():
    # Values of the digit functions and degree by interpolation modulo p.
    for p in (5,7):
        a = 2
        n = p**a
        for d in (1,2,3,4):
            for copy in range(15):
                c = [rng.randrange(n) for _ in range(d+1)]
                for x in range(n):
                    y = sum(t*x**i for i,t in enumerate(c))
                    # Evaluate on the full integer lift, not a reduced digit
                    # representative.  Binomial coefficients are exact.
                    for j in range(a):
                        assert (y//(p**j))%p==comb(y,p**j)%p
                        stats["digit identities"] += 1
        # All pair differences on the low-digit test set are primitive.
        for x,y in product(product(range(p),repeat=2),repeat=2):
            assert (gcd(n,x[0]-y[0],x[1]-y[1])==1)==(x!=y)
            stats["primitive digit pairs"] += 1
        for u,v in [(1,p),(p,0),(0,0),(1,p+1),(p,p),(0,p+1)]:
            # Heterogeneous module, image of a random pair of columns.
            C = Counter(((u*x+v*y)%p,(u*t+v*s)%n)
                        for x,y in product(range(p),repeat=2)
                        for t,s in product(range(n),repeat=2))
            assert (len(C)==p*n)==(gcd(n,u,v)==1)
            assert len(set(C.values()))==1
            stats["module images"] += 1


def check_ring():
    for p,a in [(5,2),(5,3),(7,2),(7,3),(11,2)]:
        n = p**a
        def v():
            return (rng.randrange(n),rng.randrange(n))
        def det(x,y):
            return (x[0]*y[1]-x[1]*y[0])%n
        def add(x,y,t=1):
            return tuple((i+t*j)%n for i,j in zip(x,y))
        for _ in range(1000):
            x,y,r,s = v(),v(),v(),v()
            t,u,b = (rng.randrange(n) for _ in range(3))
            bb = (b+det(r,s))%n
            def label(i,j,ti,tj,bj):
                row = add(x,i)
                col = add(y,j,-1)
                return (add(row,col,-1),
                        (ti+det(x,i)+tj-2*bj+det(y,j)-det(row,col))%n)
            assert label(r,s,t,u,bb)==label(s,r,u,t,b)
            stats["true labels"] += 1
            wrong = label(r,s,t,u,bb%p)
            correct = label(s,r,u,t,b)
            assert (wrong[1]-correct[1])%p==0
            stats["field-only errors"] += wrong != correct
            # The central crossed sum law with the two scalar lifts independent.
            h = add(s,r,-1)
            assert (2*det(r,s))%n==det(add(r,r),h)
            direction = add(x,y,-1)
            assert det(add(direction,h,-1),add(direction,h))==2*det(direction,h)%n
            stats["crossed differences"] += 1
        # exact independence of two central lifts at fixed first sum
        shift = rng.randrange(n)
        assert len({(i,(i+j+shift)%n) for i,j in product(range(n),repeat=2)})==n*n
        stats["central lift pairs"] += n*n
    assert stats["field-only errors"]>0


def check_loss():
    for L,M,N in product(range(11),repeat=3):
        assert L*L-M*N<=L*(max(0,L-M)+max(0,L-N))
        stats["deficit tests"] += 1


if __name__=="__main__":
    check_phase()
    check_digits()
    check_ring()
    check_loss()
    for k in sorted(stats):
        print(k,stats[k])
