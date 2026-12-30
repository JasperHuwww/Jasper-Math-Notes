# Lower/upper bound for dbar(3) (closed row chains, m=3) for general p via resultant in u1, interpolation in u0, python-flint.
import sys, random, time
import flint
p=int(sys.argv[1]); J=int(sys.argv[2]); seed=int(sys.argv[3]); random.seed(seed)
F=flint.fq_default_ctx(p,J); PR=flint.fq_default_poly_ctx(F); X=PR.gen()
P2_,P3_=p*p,p**3; ee=P2_-p
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(J)])
        if a!=0: return a
MODE=sys.argv[4] if len(sys.argv)>4 else 'fold'
PR0=PR
def make_fold():
    # rows x_i see y_{i-1} (letter S_i, eps=+1) and y_i (letter T_i, eps=-1); kappa=1
    while True:
        x=[rnd() for _ in range(3)]; y=[rnd(),rnd(),None]
        a=[xi**(p-1) for xi in x]
        if a[0]==a[2]: continue
        A=-( -a[0]*y[0]**(P2_-1) + a[1]*(y[0]**(P2_-1)-y[1]**(P2_-1)) + a[2]*y[1]**(P2_-1) )/(a[0]-a[2])
        if A==0: continue
        rts=(X**(P2_-1)-A).roots()
        if not rts: continue
        y[2]=rts[0][0]
        Y=lambda i: y[i%3]
        w=[]; 
        for i in range(3):
            w.append((+1, a[i]*Y(i-1)**(P2_-1))); w.append((-1, a[i]*Y(i)**(P2_-1)))
        assert sum(e*v for e,v in w)==0
        fold2=sum(e*v*v for e,v in w)
        op=lambda xx,yy: xx*yy-xx**p*yy**P2_
        S=[op(x[i],Y(i-1)) for i in range(3)]; T=[op(x[i],Y(i)) for i in range(3)]
        u0=y[0]/y[2]
        return S,T,fold2,u0
if MODE in ('fold','foldrot'):
    S,T,fold2,U0=make_fold(); print('fold point: sum eps w^2 =',fold2,' u0 =',U0,flush=True)
    if MODE=='foldrot':
        S,T=[T[0],T[1],T[2]],[S[1],S[2],S[0]]; U0=None; print('ROTATED word (column fibre)',flush=True)
else:
    S=[rnd() for _ in range(3)]; T=[rnd() for _ in range(3)]; U0=None
def Np(i): return (X-X**P2_)**(p-1)*(T[i]-S[i]*X)
def Dp(i): return (T[i]-S[i]*X**P2_)**p
N=[Np(i) for i in range(3)]; D=[Dp(i) for i in range(3)]
def rev(f,d):
    c=f.coeffs(); c=c+[F.zero()]*(d+1-len(c)); return PR(c[::-1])
Nt2=rev(N[2],P3_); Dt2=rev(D[2],P3_)
ntc=Nt2.coeffs(); dtc=Dt2.coeffs()
d1=P3_; d2=max(Nt2.degree()+D[1].degree(), N[1].degree()+ee+Dt2.degree())
du0_1=max(D[0].degree(), N[0].degree()+ee); du0_2=max(Nt2.degree(),Dt2.degree())
deg_bound=d2*du0_1+d1*du0_2
print('p',p,'Q',p**J,'deg u1: P1',d1,'P2',d2,' u0-degrees',du0_1,du0_2,' deg_bound',deg_bound,flush=True)
uee=X**ee; N1u=N[1]*uee
def scal(c,e):
    out=[]; pw=F.one()
    for a in c: out.append(a*pw); pw=pw*e
    return PR(out)
def resultant(f,g):
    r=F.one()
    while True:
        df=f.degree(); dg=g.degree()
        if dg==0: return r*g.leading_coefficient()**df if df>0 else r
        q,rem=divmod(f,g)
        if rem.is_zero(): return F.zero()
        dr=rem.degree()
        if (df*dg)%2: r=-r
        r=r*g.leading_coefficient()**(df-dr)
        f,g=g,rem
# spurious set polynomial: roots in F_{p^2}, t0/s0, ustar (ustar^{p^2}=t0/s0)
c0=T[0]/S[0]
spur=(X**P2_-X)*(X-c0)*(X**P2_-c0)
pts=[];vals=[]; g=F.gen(); e=F.one(); seen=0; t0=time.time()
while len(pts)<deg_bound+20:
    e=e*g; seen+=1
    if spur(e)==0: continue
    f1=N[1]*D[0](e)-D[1]*(N[0](e)*e**ee)
    f2=scal(ntc,e)*D[1]-N1u*scal(dtc,e)
    if f1.degree()!=d1 or f2.degree()!=d2: continue
    pts.append(e); vals.append(resultant(f2,f1))
    if len(pts)%5000==0: print(' evals',len(pts),'time',round(time.time()-t0),flush=True)
assert len(set(str(x) for x in pts[:2000]))==min(2000,len(pts))
# subproduct tree interpolation
lv=[[X-x for x in pts]]
while len(lv[-1])>1:
    a=lv[-1]; lv.append([a[i]*a[i+1] if i+1<len(a) else a[i] for i in range(0,len(a),2)])
M=lv[-1][0]; dM=M.derivative()
rem=[dM%M]
for L in range(len(lv)-2,-1,-1):
    nr=[]
    for i,node in enumerate(lv[L]): nr.append(rem[i//2]%node)
    rem=nr
w=[vals[i]/rem[i].constant_coefficient() for i in range(len(pts))]
cur=[PR([wi]) for wi in w]
for L in range(0,len(lv)-1):
    nxt=[]; a=lv[L]
    for i in range(0,len(a),2):
        if i+1<len(a): nxt.append(cur[i]*a[i+1]+cur[i+1]*a[i])
        else: nxt.append(cur[i])
    cur=nxt
Rp=cur[0]
print('deg R',Rp.degree(),' (bound',deg_bound,')  interp time',round(time.time()-t0),flush=True)
# sanity: R vanishes nowhere on extra check points? check a few interpolation identities at new points
ok=0
for k in range(5):
    e=e*g
    if spur(e)==0: continue
    f1=N[1]*D[0](e)-D[1]*(N[0](e)*e**ee); f2=scal(ntc,e)*D[1]-N1u*scal(dtc,e)
    if f1.degree()!=d1 or f2.degree()!=d2: continue
    ok+= (resultant(f2,f1)==Rp(e))
print('extra-point checks ok',ok)
rad=Rp.radical() if Rp.degree()>0 else Rp
gs=rad.gcd(spur)
print('distinct roots',rad.degree(),' spurious (common with S0-poly)',gs.degree(),' => dbar(3) >=',rad.degree()-gs.degree())

# multiplicity structure of the genuine part
Rg=Rp
while True:
    g2=Rg.gcd(spur)
    if g2.degree()==0: break
    Rg=Rg//g2
sq=Rg.gcd(Rg.derivative())
print('genuine part deg',Rg.degree(),' distinct',Rg.radical().degree(),' repeated-root poly deg',sq.degree())
if U0 is not None: print('R(u0)=0?',Rp(U0)==0,' R\'(u0)=0?',Rp.derivative()(U0)==0)
