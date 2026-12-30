"""Arithmetic checks for the one-subgroup estimate and the fourth Latin axis."""
from fractions import Fraction
from itertools import product
from random import Random
from check_codex_polynomial_latin import Field

rng = Random(789791)


def derivative(f, t, n):
    for k in t:
        f = tuple(f[z]*f[(z+k) % n].conjugate() for z in range(n))
    return f


def resampling(n, index, k, f):
    # All unnormalized Gaussian sums here fit exact small integer coordinates.
    H = range(0,n,index)
    A = {}
    M = 0
    for t in product(range(n),repeat=k):
        d = derivative(f,t,n)
        a = tuple(sum(d[x+h] for h in H) for x in range(index))
        A[t] = a
        M += sum(int((v*v.conjugate()).real) for v in a)
    M = Fraction(M, n**k*index*len(H)**2)
    T = {}
    for mask in range(2**k):
        U = list(product(*(H if mask >> i & 1 else [0] for i in range(k))))
        v = 0
        for t,a in A.items():
            for u in U:
                b = A[tuple((x+y) % n for x,y in zip(t,u))]
                c = sum(x*y.conjugate() for x,y in zip(a,b))
                v += int((c*c.conjugate()).real)
        T[mask] = Fraction(v,n**k*len(U)*index**2*len(H)**4)
    assert M*M <= T[0]
    assert M**(2**(k+1)) <= T[2**k-1]
    total = strict = 0
    for mask,v in T.items():
        for j in range(k):
            if mask >> j & 1:
                continue
            assert v*v <= T[mask | (1 << j)]
            strict += v*v < T[mask | (1 << j)]
            total += 1
    # Compute the final moment directly on Z x H.
    if n*len(H) <= 12:
        F = {(x,h):f[x]*f[(x+h) % n].conjugate() for x in range(n) for h in H}
        s = 0
        for d in product(F,repeat=k):
            g = F
            for i,j in d:
                g = {(x,h):v*g[(x+i) % n,(h+j) % n].conjugate() for (x,h),v in g.items()}
            w = sum(g.values())
            s += int((w*w.conjugate()).real)
        assert Fraction(s, len(F)**(k+2)) == T[2**k-1]
    return total,strict


def subgroups():
    runs = total = strict = 0
    for n,r,k in [(4,2,3),(6,3,3),(6,2,2),(4,1,2),(5,5,3),(9,3,3),(3,1,3)]:
        cases = [tuple([1]*n)] + [tuple(rng.choice([1,-1,1j,-1j,0]) for _ in range(n)) for _ in range(9)]
        if (n,r,k)==(4,2,3):
            cases += list(product([1,-1,1j,-1j], repeat=4))
        for f in cases:
            a,b = resampling(n,r,k,f)
            total += a
            strict += b
            runs += 1
    assert strict
    return runs,total,strict


def directions():
    targets = [(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),
               (0,2,0),(0,0,2),(0,1,1),(2,0,0),(2,1,-1),(2,-1,1)]
    cases = [(0,[(0,1,0),(1,0,2),(1,1,-1)]),
             (4,[(0,1,0),(1,1,-1),(1,-1,1)]),
             (6,[(0,0,1),(0,1,0),(0,1,1)]),
             (7,[(1,0,0),(1,1,-1),(1,-1,1)]),
             (8,[(0,0,1),(0,1,0),(1,1,-1)])]
    found = set()
    tested = 0
    for swap,sign,(target,ds) in product([True,False],[-1,1],cases):
        def change(t):
            a,b,c = t
            return (a, sign*c,sign*b) if swap else (a,sign*b,sign*c)
        for j,f in enumerate(targets):
            u = change(targets[target])
            values = [sum(a*b for a,b in zip(f,change(d))) for d in ds]
            if u==f or u==tuple(-a for a in f):
                assert all(abs(v) in (1,2,4) for v in values)
                found.add(j)
            else:
                assert 0 in values
            tested += 1
    assert found==set(range(10))
    return tested


def varying(h):
    f = Field(h)
    A, M, sub = f.add,f.mult,f.sub
    def C(x,y):
        return M[M[x][x]][y],M[M[x][x]][M[y][y]]
    def vecsub(v,w):
        return tuple(sub(a,b) for a,b in zip(v,w))
    def diff(x,y):
        return vecsub(C(y,sub(q,x)),C(x,sub(q,y)))
    def pi(w):
        return sub(w[1], M[A[q][q]][w[0]])
    total = misses = without_d = wrong_q = separable = 0
    for q in f.all:
        J = set()
        for x,y in product(f.all,repeat=2):
            dx,dy,dxy=diff(0,x),diff(0,y),diff(x,y)
            j=vecsub(dxy,vecsub(dy,dx))
            c=sub(M[M[x][x]][y],M[M[y][y]][x])
            assert j==(c,M[A[q][q]][c]) and pi(j)==0
            J.add(j)
            w=tuple(rng.choice(f.all) for _ in range(2))
            u=tuple(A[a][b] for a,b in zip(w,dxy))
            assert pi(vecsub(w,dx))==pi(vecsub(u,dy))
            misses += vecsub(w,dx)!=vecsub(u,dy)
            without_d += pi(w)!=pi(u)
            wrong_q += sub(j[1],M[q][j[0]])!=0
            total += 1
        chars = {(a,b) for a,b in product(f.all,repeat=2)
                 if all(f.trace[A[M[a][u]][M[b][v]]]==0 for u,v in J)}
        assert len(chars)==f.q
        assert all(A[a][M[A[q][q]][b]]==0 for a,b in chars)
        separable += len(chars)
    assert min(misses,without_d,wrong_q)>0
    return total,misses,without_d,wrong_q,separable


def partner():
    count = 0
    for a,b,edge,I,J in product(range(-2,3),range(-2,3),[-1,1],range(-5,6),range(-5,6)):
        l=J*edge
        da,db=I-l*a,J-l*b
        assert (da+l*a,db+l*b)==(I,J)
        assert (da+l*(a+edge),db+l*(b-edge))==(I+J,0)
        count += 1
    return count


if __name__=="__main__":
    print("functions, moment comparisons, strict",subgroups())
    print("directions, partner changes",directions(),partner())
    print("squares, raw mismatch, uncorrected, wrong slope, separated characters")
    for h in (2,3):
        print(3**h,varying(h))
