"""Independent finite tests for two simultaneous pivot filters in partial Latin tables."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random

rng=Random(598)
checks=Counter()
bound=Q(2493,7696)
lam=Q(14,37)

def cut_loss(n,rows):
    # Excess over half of the set of missing incidences. Use twice its count.
    return Q(max(sum(max(0,sum(1 if (x,b) not in rows else -1
                    for b in range(n) if (s>>b)&1)) for x in range(n))
                    for s in range(1<<n)),2*n*n)

def one(n,cells,mark,az,ax,whole,may_flip=True):
    # Entries absent from either input are not assigned a sign.
    xy={(x,y):b for x,y,b in cells}
    xz={(x,b):y for x,y,b in cells}
    yz={(y,b):x for x,y,b in cells}
    assert len(xy)==len(xz)==len(yz)==len(cells)
    R=range(n)
    pairs=list(product(R,R))
    ms={(x,b) for x,y,b in mark}
    delta=Q(0) if whole else cut_loss(n,ms)
    zn=[sum(az[e] for e in cells if e[2]==b) for b in R]
    xn=[sum(ax[e] for e in cells if e[0]==x) for x in R]
    sz=Q(sum(i*i for i in zn),n**3)
    sx=Q(sum(i*i for i in xn),n**3)
    if sx>sz:
        assert may_flip
        def tr(e):
            x,t,b=e
            return b,t,x
        checks["transpositions"]+=1
        return one(n,set(map(tr,cells)),set(map(tr,mark)),
                   {tr(e):s for e,s in ax.items()},{tr(e):s for e,s in az.items()},whole,False)

    def opp(x,y):
        return x*y==-1 or x==y==0

    D=Counter()
    A=Counter()
    K=Counter()
    U=Counter()
    V=Counter()
    B=Counter()
    for x,y in pairs:
        for i in R:
            a=az.get((x,xz.get((x,i)),i))
            b=az.get((yz.get((y,i)),y,i))
            U[x,y]+=int(a==0)
            V[x,y]+=int(b==0)
            B[x,y]+=int(a==b==0)
            A[x,y]+=1-(a or 0)*(b or 0)
            if a is not None and b is not None:
                D[x,y]+=opp(a,b)
        assert 2*D[x,y]<=A[x,y]-U[x,y]-V[x,y]+3*B[x,y]
        if (x,y) in xy:
            s=ax[x,y,xy[x,y]]
            K[x,y]=sum(opp(s,ax[e]) for e in cells if e[0]==x)
    # D,K in units 1/n and A in units 1/(2n).
    assert sum(A.values())==n**3*(1-sz)
    assert Q(sum(i*i for i in A.values()),4*n**4)<=Q(7,20)-Q(3,10)*sz
    assert sum(max(0,2*B[e]-V[e]) for e in pairs)<=2*delta*n**3
    assert sum(max(0,2*D[e]-A[e]) for e in pairs)<=2*delta*n**3
    assert Q(sum(max(0,2*K[e]-n) for e in pairs),2*n**3)<=Q(sum(abs(j)*(n-abs(j)) for j in xn),4*n**3)+delta
    base=Counter()
    byz=Counter()
    byx=Counter()
    joint=Counter()
    outer=Counter()
    inner=Counter()
    for r,t,b in cells:
        for a in R:
            if (r,a) not in xz or (t,a) not in yz:
                continue
            x,y=yz[t,a],xz[r,a]
            tip=x,y,b
            base[tip]+=1
            g=opp(az[x,t,a],az[r,y,a])
            h=opp(ax[r,t,b],ax[r,y,a])
            byz[tip]+=g
            byx[tip]+=h
            if g and h:
                joint[tip]+=1
                inner[r,t]+=1
                outer[x,y]+=1
            checks["triangles"]+=1
    # Independently evaluate both single-axis and joint counts from the tips.
    for x,y,b in base:
        vals=[0,0,0,0]
        for a in R:
            if (x,a) not in xz or (y,a) not in yz:
                continue
            r,t=yz[y,a],xz[x,a]
            if xy.get((r,t))!=b:
                continue
            vals[0]+=1
            vals[1]+=opp(az[r,y,a],az[x,t,a])
            if opp(ax[r,y,a],ax[r,t,b]):
                vals[2]+=1
                vals[3]+=opp(az[r,y,a],az[x,t,a])
        assert vals==[p[x,y,b] for p in (base,byz,byx,joint)]
    def norm(C):
        return Q(sum(i*i for i in C.values()),n**4)
    loss=2*norm(base)-norm(byz)-norm(byx)
    assert norm(base)-norm(joint)<=loss
    assert norm(joint)<=norm(outer)
    assert sum(inner.values())==sum(outer.values())
    assert all(outer[e]<=D[e] and inner[e]<=min(D[e],K[e]) for e in pairs)
    bias=Q(sum(abs(j)*(n-abs(j)) for j in xn),4*n**3)
    assert Q(sum(outer.values()),n**3)<=Q(sum(min(n,i) for i in A.values()),2*n**3)+bias+2*delta
    assert norm(outer)<=Q(47,148)-Q(19,74)*sz+lam*bias+(2+2*lam)*delta
    assert norm(base)<=bound+loss+(2+2*lam)*delta
    checks["boards"]+=1
    if whole:
        checks["empty residual"]+=1
    if norm(base)>norm(joint):
        checks["positive restriction loss"]+=1

for n in range(1,10):
    for it in range(60):
        R=list(range(n))
        def perm():
            return rng.sample(R,n)
        a,b,c=perm(),perm(),perm()
        cells={(a[x],b[y],c[(x^y) if not n&(n-1) and it%2 else (x+y)%n])
               for x,y in product(R,R) if it%3 or rng.randrange(4)}
        whole=it%4==0
        mark=cells if whole else {e for e in cells if rng.randrange(5)<it%5}
        def signs():
            return {e:rng.choice([-1,1] if e in mark else [-1,0,0,1]) for e in cells}
        one(n,cells,mark,signs(),signs(),whole)
for j in range(3701):
    v=Q(j,3700)
    residual=25*v*v+4*v+1-37*(lam*min(v,Q(1,2))+v*max(v-lam,0))
    assert residual==((5*v-1)**2 if v<=lam else (1-2*v)*(6*v+1) if 2*v<=1 else 6*(2*v-1)*(1-v))
    assert residual>=0
    assert bound-(Q(47,4)+Q(7,2)*v-13*v*v)/37==Q(13,37)*(v-Q(7,52))**2
    checks['scalar values']+=1
print(dict(checks))
