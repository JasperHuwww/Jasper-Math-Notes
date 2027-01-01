"""Exact sanity checks for relative-order.md and the order-36 calculation."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
import sys
from check_codex_odd_lists import paley, double, matches, cycle_typ
from check_codex_relative28 import configs, exclude


def primes(h):
    j = 2
    P = set()
    while j<=h:
        if h%j==0:
            P.add(j)
            while h%j==0:
                h //= j
        j += 1
    return P


def tests(t):
    m = sum(t)
    L = max(t)
    assert all(L%d==0 and (L//d)%2 for d in t)
    P = sorted(primes(L)-{2})
    for k in range(1,len(P)+1):
        for S in combinations(P,k):
            a = Fraction(1)
            for p in S:
                a *= Fraction(p-1,p)
            a /= 1-Fraction(1,S[0]**2)
            assert sum(l for l in t if all((L//l)%p for p in S))>=m*a
    for d in range(1,L+1):
        if L%d or (L//d)%2==0:
            continue
        assert sum(Fraction(gcd(d,l)**2,l) for l in t)<=Fraction(m*d,L)
        if d<L:
            assert sum(l for l in t if d%l==0)<=Fraction(m*d,L+d)


def types(m,maxlen):
    def generate(maximum,n,prefix):
        if n==0:
            yield prefix
        for j in range(2,min(maximum,n//2)+1):
            if not prefix or (j & -j)==(prefix[0] & -prefix[0]):
                yield from generate(j,n-2*j,prefix+(j,j))
    return list(generate(maxlen,m,()))


def checks():
    samples = Counter()
    for H in (paley(3),paley(7),paley(11),double(paley(7))):
        for a,b in combinations(matches(H),2):
            t = cycle_typ(a,b)
            tests(t)
            samples[len(H)] += 1
    print("actual relative pairs",samples)
    for m,h in [(24,7),(28,8),(32,8),(36,9)]:
        T = types(m,h)
        out = []
        for t in T:
            if all(max(t)%j==0 for j in t) and all(
                    sum(j for j in t if d%j==0)*(max(t)+d)<=m*d
                    for d in range(1,max(t)) if max(t)%d==0 and max(t)//d%2):
                out.append(t)
        if m==36:
            assert all(len(set(t))==1 for t in out)
            assert [t[0] for t in out]==[2,3,6,9]
        print(m,len(T),[dict(Counter(t)) for t in out])


def order36(q):
    stats = Counter()
    for H,I,M in configs((q,)*(36//q),stats):
        exclude(H,I,M,stats)
    assert (stats["heads"],stats["possible"],stats["boards"],stats["certificates"])==(
        (252,8,0,0) if q==6 else (4960,2,36,36))
    print("order 36",q,stats,flush=True)




def partial_checks():
    # Keep an arbitrary subpath of two true lists, reorienting as needed.
    # This tests each triangular entry without using the unselected closing edge.
    from check_codex_relative28 import diag
    paths = blocks = 0
    for H in (paley(3),paley(7),paley(11),double(paley(7))):
        L = matches(H)
        for P,Q in combinations(L,2):
            # One path in the cycle through row zero, with endpoints from P.
            if P[0]==Q[0]:
                continue
            order = [0]
            nxt = P.index(Q[0])
            while nxt:
                order.append(nxt)
                nxt = P.index(Q[nxt])
            left = [1]
            right = [H[0][P[0]]]
            for i,j in zip(order,order[1:]):
                right.append(left[-1]*H[i][P[j]])
                left.append(right[-1]*H[j][P[j]])
            for h in range(1,len(order)+1):
                X = [tuple(left[x]*H[i][P[j]]*right[y]
                           for y,j in enumerate(order[:h])) for x,i in enumerate(order[:h])]
                assert tuple(X)==diag(h)
                for i in range(h):
                    for j in range(h):
                        # D(I+M) = 2M, with signed closing edge.
                        phase = -1 if not j and not h%2 else 1
                        assert X[i][j]+phase*X[i][j-1]==2*phase*((i+1)%h==j)
                paths += 1
                blocks += h*h
    print("path restrictions",paths,"entries",blocks)

if __name__=="__main__":
    checks()
    partial_checks()
    if "9" in sys.argv:
        order36(9)
    if "6" in sys.argv:
        order36(6)
