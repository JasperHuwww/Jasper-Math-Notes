# Albert twisted field over F_{p^k}: x*y = x y - c x^{p^i} y^{p^j}; multiplicative loop on nonzero elements.
# Octahedral statistic E sum_d m(d)^2 / n (group ~ n, random ~ 2), as in code/oe.py.
import sys, random, itertools
p,k,i,j=map(int,sys.argv[1:5])
# find irreducible poly of degree k over F_p (brute force), represent elements as ints base p
def polymulmod(a,b,mod):
    res=[0]*(2*k-1)
    for s in range(k):
        if a[s]:
            for t in range(k):
                res[s+t]=(res[s+t]+a[s]*b[t])%p
    for d in range(2*k-2,k-1,-1):
        c=res[d]
        if c:
            for t in range(k+1): res[d-k+t]=(res[d-k+t]-c*mod[t])%p
    return res[:k]
def irreducible():
    for coeffs in itertools.product(range(p),repeat=k):
        mod=list(coeffs)+[1]
        if mod[0]==0: continue
        # check x^(p^k) = x and no smaller: test that multiplicative order of x structure -> check field by brute: all nonzero have inverses
        # cheap test: x^(p^k)==x and gcd conditions via x^(p^d) != x for d|k, d<k
        def powx(e):
            r=[1]+[0]*(k-1); b=[0,1]+[0]*(k-2) if k>1 else [0]
            while e:
                if e&1: r=polymulmod(r,b,mod)
                b=polymulmod(b,b,mod); e>>=1
            return r
        x=[0,1]+[0]*(k-2)
        if powx(p**k)!=x: continue
        if any(powx(p**d)==x for d in range(1,k) if k%d==0): continue
        return mod
mod=irreducible()
q=p**k; n=q-1
def toi(v): return sum(c*p**t for t,c in enumerate(v))
def tov(a): return [(a//p**t)%p for t in range(k)]
# build log tables via a generator
elems=[tov(a) for a in range(q)]
M={}
def fmul(a,b): return toi(polymulmod(tov(a),tov(b),mod))
# find primitive element
for g in range(2,q):
    x=1; seen=1
    for e in range(1,n):
        x=fmul(x,g)
        if x==1: break
    else:
        break
log=[None]*q; exp=[0]*n; x=1
for e in range(n): exp[e]=x; log[x]=e; x=fmul(x,g)
def mul(a,b): return 0 if a==0 or b==0 else exp[(log[a]+log[b])%n]
def add(a,b): va,vb=tov(a),tov(b); return toi([(s+t)%p for s,t in zip(va,vb)])
def neg(a): return toi([(-s)%p for s in tov(a)])
def frob(a,e): return 0 if a==0 else exp[(log[a]*p**e)%n]
# choose c not in {x^(p^i-1) y^(p^j-1)}
S=set()
for xx in range(1,q):
    for yy in range(1,q):
        S.add(mul(frob(xx,i) if False else exp[(log[xx]*(p**i-1))%n], exp[(log[yy]*(p**j-1))%n]))
cands=[c for c in range(1,q) if c not in S]
if not cands: print("no valid c"); sys.exit()
c=cands[0]
L=[[add(mul(x,y),neg(mul(c,mul(frob(x,i),frob(y,j))))) for y in range(1,q)] for x in range(1,q)]
# relabel nonzero 1..q-1 -> 0..n-1
L=[[v-1 for v in row] for row in L]
assert all(len(set(r))==n for r in L) and all(len({L[a][b] for a in range(n)})==n for b in range(n))
def stat(L, n, rnd, T=60):
    # rowof[y][z] = row x with L[x][y]=z ; colof[x][z] = col y with L[x][y]=z
    rowof=[[0]*n for _ in range(n)]; colof=[[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            z=L[x][y]; rowof[y][z]=x; colof[x][z]=y
    tot=0
    for _ in range(T):
        a,b,c=rnd.randrange(n),rnd.randrange(n),rnd.randrange(n)
        cnt={}
        for y1 in range(n):
            x1=rowof[y1][a]; x2=rowof[y1][c]; y2=colof[x1][b]
            if x1==x2 or y1==y2: continue
            d=L[x2][y2]; cnt[d]=cnt.get(d,0)+1
        tot+=sum(v*v for v in cnt.values())
    return tot/T/n
print("twisted field p=%d k=%d (i,j)=(%d,%d) c=%d: n=%d, E sum m^2/n = %.2f"%(p,k,i,j,c,n,stat(L,n,random.Random(1),T=40)))
