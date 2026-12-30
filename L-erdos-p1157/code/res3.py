# Geometric fibre size dbar for closed row chains of length 6 (m=3), p=3, via resultant in u1 and interpolation in u0 over F_{3^J}.
import sys, random
sys.path.insert(0,'../lemN'); from gfq import build
p=3; J=int(sys.argv[1]); seed=int(sys.argv[2]); random.seed(seed)
Q,add,neg,mul,inv=build(p,J)
def sub(a,b): return add(a,neg(b))
def pw(a,e):
    r=1
    while e:
        if e&1: r=mul(r,a)
        a=mul(a,a); e>>=1
    return r
def trim(f):
    while f and f[-1]==0: f.pop()
    return f
def padd(f,g):
    n=max(len(f),len(g)); return trim([add(f[i] if i<len(f) else 0, g[i] if i<len(g) else 0) for i in range(n)])
def psub(f,g): return padd(f,[neg(x) for x in g])
def pmul(f,g):
    if not f or not g: return []
    r=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        if a:
            for j,b in enumerate(g):
                if b: r[i+j]=add(r[i+j],mul(a,b))
    return trim(r)
def pscale(f,c): return trim([mul(c,x) for x in f])
def pmod(f,g):
    f=f[:]; ig=inv(g[-1]); dg=len(g)-1
    while f and len(f)-1>=dg:
        c=mul(f[-1],ig); s=len(f)-1-dg
        for i,b in enumerate(g):
            if b: f[s+i]=sub(f[s+i],mul(c,b))
        trim(f)
    return f
def pdiv(f,g):
    f=f[:]; ig=inv(g[-1]); dg=len(g)-1; qt=[0]*max(1,len(f)-dg)
    while f and len(f)-1>=dg:
        c=mul(f[-1],ig); s=len(f)-1-dg; qt[s]=c
        for i,b in enumerate(g):
            if b: f[s+i]=sub(f[s+i],mul(c,b))
        trim(f)
    return trim(qt)
def pgcd(f,g):
    while g: f,g=g,pmod(f,g)
    return pscale(f,inv(f[-1])) if f else f
def peval(f,x):
    r=0
    for c in reversed(f): r=add(mul(r,x),c)
    return r
def res(f,g,df,dg):
    # formal degrees df,dg must equal actual (caller ensures lc nonzero)
    assert len(f)-1==df and len(g)-1==dg
    if dg==0: return pw(g[0],df)
    r=pmod(f,g)
    if not r: return 0
    dr=len(r)-1
    s=neg(1) if (df*dg)%2 else 1
    return mul(s,mul(pw(g[-1],df-dr),res(g,r,dg,dr)))
def mono(c,e): return [0]*e+[c]
# letters s_i,t_i for rows i=0,1,2
S=[random.randrange(1,Q) for _ in range(3)]; T=[random.randrange(1,Q) for _ in range(3)]
def Npoly(i):   # (u-u^9)^2 (t - s u)
    a=psub([0,1],mono(1,9)); return pmul(pmul(a,a),[T[i],neg(S[i])])
def Dpoly(i):   # (t - s u^9)^3
    b=psub([T[i]],mono(S[i],9)); return pmul(pmul(b,b),b)
N=[Npoly(i) for i in range(3)]; D=[Dpoly(i) for i in range(3)]
def rev(f,d): # w^d f(1/w)
    g=[0]*(d+1)
    for i,c in enumerate(f): g[d-i]=c
    return trim(g)
Nt2=rev(N[2],27); Dt2=rev(D[2],27)
def subst_scale(f,e):  # f(e*u)
    return trim([mul(c,pw(e,i)) for i,c in enumerate(f)])
u6=mono(1,6)
def P1(e):   # N1(u1) D0(e) - N0(e) e^6 D1(u1)
    return psub(pscale(N[1],peval(D[0],e)), pscale(D[1],mul(peval(N[0],e),pw(e,6))))
def P2(e):   # Nt2(e u1) D1(u1) - N1(u1) u1^6 Dt2(e u1)
    return psub(pmul(subst_scale(Nt2,e),D[1]), pmul(pmul(N[1],u6),subst_scale(Dt2,e)))
pts=[];vals=[]
deg_bound=52*27+27*27
e=2
F9=[x for x in range(Q) if pw(x,9)==x]
ustar=None
for x in range(Q):
    if pw(x,9)==mul(T[0],inv(S[0])): ustar=x
S0=set(F9+[mul(T[0],inv(S[0])),ustar])
cands=[x for x in range(1,Q) if x not in S0]; random.shuffle(cands)
for e in cands:
    f=P1(e); g=P2(e)
    if len(f)-1!=27 or len(g)-1!=52: continue
    pts.append(e); vals.append(res(f,g,27,52))
    if len(pts)>deg_bound+5: break
# Newton interpolation
n=len(pts); coef=vals[:]
for j in range(1,n):
    for i in range(n-1,j-1,-1):
        coef[i]=mul(sub(coef[i],coef[i-1]),inv(sub(pts[i],pts[i-j])))
R=[0]
for i in range(n-1,-1,-1):
    R=padd(pmul(R,[neg(pts[i]),1]),[coef[i]])
print('deg R',len(R)-1,'(bound',deg_bound,')')
# check interpolation consistency on extra points
# radical: distinct roots count via gcd with derivative, handling p-th powers
def deriv(f): return trim([mul(i%p,f[i]) if i%p else 0 for i in range(1,len(f))])
def proot(f):  # f(u)=g(u^p) with coefficients; return g^(1/p) applied
    g=[f[i] for i in range(0,len(f),p)]
    return [pw(c, Q//p) for c in g]   # c^(1/p) = c^(Q/p) in F_Q
def rad(f):
    f=pscale(f,inv(f[-1])); out=[1]
    while len(f)>1:
        d=deriv(f)
        if not d: f=proot(f); continue
        g=pgcd(f,d); h=pdiv(f,g)   # h: product of distinct roots with multiplicity not divisible by p
        out=pmul(out,h)
        # remove roots of h from g fully
        while True:
            c=pgcd(g,h)
            if len(c)<=1: break
            g=pdiv(g,c)
        f=g
    return pgcd(out,out) if False else out
r=rad(R)
dr=len(r)-1
spur=[x for x in S0 if peval(r,x)==0]
print('distinct roots',dr,' spurious in S0',len(spur),' -> dbar =',dr-len(spur))
