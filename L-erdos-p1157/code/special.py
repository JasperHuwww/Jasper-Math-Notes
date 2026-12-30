# check dbar(m) against degrees of 2-transitive groups other than Alt/Sym
import sys; sys.path.insert(0,'.')
from dbar import dbar
from sympy import factorint, integer_nthroot
def is_pp(n):
    f=factorint(n); return len(f)==1
def special(d):
    out=[]
    if is_pp(d): out.append('prime power (affine)')
    # (q^n-1)/(q-1), n>=2
    for n in range(2,64):
        # solve for q roughly
        lo,hi=2,int(d**(1/(n-1)))+2
        for q in range(max(2,hi-3),hi+1):
            if (q**n-1)//(q-1)==d and is_pp(q): out.append(f'PG({n-1},{q})')
    for e,name in ((1,'q+1'),(2,'q^2+1'),(3,'q^3+1')):
        r,ex=integer_nthroot(d-1,e)
        if ex and is_pp(r): out.append(f'{name}, q={r}')
    for n in range(2,40):
        for s in (1,-1):
            if 2**(2*n-1)+s*2**(n-1)==d: out.append('Sp(2n,2)')
    if d in (11,12,15,22,23,24,28,176,276): out.append('sporadic list')
    return out
for p in (3,5,7):
    for m in range(3,9):
        d=int(dbar(p,m)[0]); print(p,m,d,factorint(d),special(d) or 'none')
