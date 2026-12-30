"""Small exact dimension searches and arithmetic for the binary function space."""
from itertools import combinations
from math import comb
from fractions import Fraction


def monomials(d,F):
    return [sum((A & v == A)<<i for i,A in enumerate(F)) for v in range(1<<d)]


def obstruction(w,s):
    # Column reduction with graph witnesses. Coordinates at the pivot are removed.
    n = len(w)
    r = max(w).bit_length()
    if not r:
        return 1
    vs = [t^w[s] for t in w]
    basis = {}
    for h,(i,j) in enumerate(combinations(range(n),2)):
        val = vs[s^i^j]
        vector = (val<<(r*i)) ^ (val<<(r*j))
        graph = 1<<h
        while vector:
            top = vector.bit_length()-1
            if top not in basis:
                basis[top] = vector,graph
                break
            v,g = basis[top]
            vector ^= v
            graph ^= g
        if not vector and bin(graph).count("1")%2:
            check = [0]*n
            for k,(a,b) in enumerate(combinations(range(n),2)):
                if graph>>k & 1:
                    check[a] ^= vs[s^a^b]
                    check[b] ^= vs[s^a^b]
            assert not any(check)
            return graph
    return 0


def search(d,max_degree):
    n = 1<<d
    linear = tuple(1<<j for j in range(d))
    E = [a for a in range(1,n) if 2<=bin(a).count("1")<=max_degree]
    checked = 0
    for k in range(len(E)+1):
        passing = []
        for F in combinations(E,k):
            w = monomials(d,linear+F)
            checked += 1
            if not any(obstruction(w,s) for s in range(n)):
                passing.append(F)
        if passing:
            return d+1+k,len(passing),checked,passing[0]
    return None


def scalar():
    tests = 0
    for d in range(2,161):
        for l in range(d):
            for q in range(max(l,d-12),d+1):
                k = q-l
                for j in {(k+1)//2,k//2}:
                    assert comb(k,j)*comb(q,l)==comb(q,j)*comb(q-j,k-j)
                    assert comb(q,j)*(4**l)*(d+1)**2>=comb(q,l)*3**l
                    tests += 1
        for j in range(1,d//2+1):
            values = [Fraction(comb(d,k),comb(j,k-j)) for k in range(j,2*j+1)]
            for k in range(j,2*j):
                assert (values[k-j+1]>=values[k-j])==((d-j)*k+d-j*d-2*j>=0)
    return tests


if __name__=="__main__":
    for d in range(2,6):
        degree = d if d<5 else 2
        print("dimension, degree, search",d,degree,search(d,degree),flush=True)
    print("scalar identities",scalar())
