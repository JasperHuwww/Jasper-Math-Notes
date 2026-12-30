# For non-crossing parity-swapping perfect matchings of the 2m-cycle edges (closed walk x0 y0 x1 y1 ... ),
# build the tree quotient, the H-constraint characters, and compute dim S = (2m - V*) - rank.
import itertools, sys
from fractions import Fraction
import sympy as sp
p=int(sys.argv[2]) if len(sys.argv)>2 else 7
def edges(m):
    # edge 2i = (x_i, y_i), edge 2i+1 = (x_{i+1}, y_i)
    E=[]
    for i in range(m):
        E.append((i,i)); E.append(((i+1)%m,i))
    return E
def noncrossing(n):
    # perfect matchings of 0..n-1 (cyclic) non-crossing, pairs of opposite parity
    if n==0: yield []; return
    for j in range(1,n,2):
        for L in noncrossing_seg(1,j-1):
            for R in noncrossing_seg(j+1,n-1):
                yield [(0,j)]+L+R
def noncrossing_seg(a,b):
    if a>b: yield []; return
    for j in range(a+1,b+1,2):
        for L in noncrossing_seg(a+1,j-1):
            for R in noncrossing_seg(j+1,b):
                yield [(a,j)]+L+R
for m in range(1,int(sys.argv[1])+1):
    E=edges(m); res={}
    for M in noncrossing(2*m):
        # union-find on positions: x-pos 'x',i ; y-pos 'y',i ; matched edges -> identify endpoints
        par={}
        def f(a):
            par.setdefault(a,a)
            while par[a]!=a: a=par[a]
            return a
        def un(a,b): par[f(a)]=f(b)
        for (e,e2) in M:
            (u,v),(u2,v2)=E[e],E[e2]; un(('x',u),('x',u2)); un(('y',v),('y',v2))
        pos=[('x',i) for i in range(m)]+[('y',i) for i in range(m)]
        V=len(set(f(a) for a in pos))
        idx={a:k for k,a in enumerate(pos)}
        rows=[]
        for (e,e2) in M:
            (u,v),(u2,v2)=E[e],E[e2]; r=[0]*(2*m)
            r[idx[('x',u2)]]+=p-1; r[idx[('x',u)]]-=p-1; r[idx[('y',v2)]]+=p*p-1; r[idx[('y',v)]]-=p*p-1
            rows.append(r)
        rk=sp.Matrix(rows).rank() if rows else 0
        dimS=(2*m-V)-rk
        res[(V,dimS)]=res.get((V,dimS),0)+1
    print('m',m,' {(V*, dim S): count}',res)
