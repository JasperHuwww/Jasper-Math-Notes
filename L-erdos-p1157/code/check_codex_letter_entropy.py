"""Finite verifications of the directed pin calculation and the sharp family."""
from collections import Counter
from itertools import product
from math import log, log2, sqrt
from check_codex_transported import tables, pages

tests = Counter()


def ent(weights):
    return sum(-w*log2(w) for w in weights if w)


def h(p):
    return ent((p,1-p))


def local(A,B,C,D):
    # Rows are Y,Z and columns are 1,0.
    m=A+B+C+D
    if not m:
        return (0.,0.,0.,0.)
    r=(A+B)/m
    t=(A+C)/m
    u=(A*D-B*C)/m**2
    assert min(A,D)*m <= (A+C)*(B+D)+A*D-B*C
    I=h(r)+h(t)-ent(i/m for i in [A,B,C,D])
    assert I+1e-12 >= 8*u*u/log(2)
    assert h(t)+1e-12 >= 4*t*(1-t)
    return I,h(t),u,h(t)-4*t*(1-t)


def directed(n,T,p):
    active=[(i,y,z) for i,y,z in T if p[i]]
    if not active:
        return
    F={(i,y) for i,y,z in T}
    G={(i,z) for i,y,z in T}
    S=sum(p.values())
    A=sum(p[i] for i,y,z in active)
    d=A/(n*S)
    Y=Counter()
    Z=Counter()
    for i,y,z in active:
        Y[y]+=p[i]
        Z[z]+=p[i]
    beta=sum(abs(n*W[j]-A) for W in (Y,Z) for j in range(n))/(4*n*A)
    I=ent(t/A for t in Y.values())+ent(t/A for t in Z.values())-ent(p[i]/A for i,y,z in active)
    bits = {i:tuple([int((i,y) in F) for y in range(n)]+
                     [int((i,z) not in G) for z in range(n)]) for i in p}
    agree=[(p[i],sum(p[s] for s in p if bits[s][y]==bits[s][n+z])) for i,y,z in active]
    err=sum(k*(S-l) for k,l in agree)/(A*S)
    # Libraries are kept as partitions of the pooled endpoint alphabet,
    # including repetitions and constant bits.
    start=tuple(range(2*n))
    law=Counter({(start,):1})
    count=0
    hi=ht=hg=rho=0.
    for j in range(3):
        nex=Counter()
        pin=0
        for partition,weight in law.items():
            for i,b in bits.items():
                term=weight*p[i]
                sub=[]
                for cell in partition:
                    a=tuple(jj for jj in cell if b[jj])
                    a0=tuple(jj for jj in cell if not b[jj])
                    sub.extend(c for c in (a,a0) if c)
                    u=sum(t<n for t in a)
                    v=sum(t<n for t in a0)
                    ip,hp,c,gap=local(u,v,len(a)-u,len(a0)-v)
                    prob=term/S**(j+1)*len(cell)/(2*n)
                    hi+=prob*ip
                    ht+=prob*hp
                    hg+=prob*gap
                    m=sum(k==i and y in a and n+z in a0 for k,y,z in active)
                    assert m<=min(u,len(a0)-v)
                    pin+=term*m
                    count+=1
                nex[tuple(sorted(sub))]+=term
        law=nex
        assert pin==sum(k*l**j for k,l in agree)
        rho+=pin/(S**(j+1)*n)
        assert hi<=1+1e-10
        assert 2*rho+hg<=ht+sqrt(2*(j+1)*log(2)*max(0,hi+1e-13))+1e-10
        assert ht<=1+I+(j+1)*(h(err)+beta)+h(beta)+1e-10
        tests["chains"]+=1
    tests["directed cells"]+=count


def check_cube(k):
    n=2**k
    def a(i,y):
        return y>>i&1
    for y,i in product(range(n),range(k)):
        z=y^(1<<i)
        e=s=0
        for j,t in product(range(k),range(2)):
            f=a(j,y)==t
            g=a(j,z)!=t
            e+=f==g
            s+=f and g
        assert e==2 and s==1
        tests["two-direction edges"]+=1
    for m in (1,2,k,8*k):
        r=sum((1-1/k)**j for j in range(m))
        assert abs(r-k*(1-(1-1/k)**m))<1e-10
        assert r <= 1+k-log2(k)+m*h(1/k)+1e-10
        tests["cube chains"]+=1


for a in product(range(21),repeat=4):
    if any(a):
        local(*a)
        tests["local laws"]+=1
for n,T in tables():
    directed(n,T,{i:i+1 for i in range(n)})
    for p in list(pages(n,T)[0].values())[:3]:
        directed(n,T,p)
for k in range(1,11):
    check_cube(k)
print(dict(tests))
