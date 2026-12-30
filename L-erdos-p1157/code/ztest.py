# Local curve test at length 2m for x∘y = xy - k x^p y^{p^2} over F_{p^J}.
# Sample closed walks z (rows x_0..x_{m-1}, cols y_0..y_{m-1}; row i sees y_{i-1} [s_i] and y_i [t_i]).
# mode 'Z': force sum eps w = sum eps w^2 = 0 (w = x^{p-1} y^{p^2-1}); mode 'R': only sum eps w = 0; mode 'gen': random.
# Lift the open chain x_0(1+s) -> y_0 -> x_1 -> ... -> y_{m-1} -> x_0' by Hensel in F_Q[[s]] mod s^N and record ord(x_0' - x_0(1+s)).
# A walk on a positive-dimensional fibre component gives ord = infinity (>= N).
import sys, random
import flint
p=int(sys.argv[1]); J=int(sys.argv[2]); m=int(sys.argv[3]); mode=sys.argv[4]; nsamp=int(sys.argv[5]); seed=int(sys.argv[6]); N=int(sys.argv[7]) if len(sys.argv)>7 else 40
random.seed(seed)
F=flint.fq_default_ctx(p,J); PR=flint.fq_default_poly_ctx(F); S=PR.gen(); P2=p*p
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(J)])
        if a!=0: return a
# kappa: not of the form x^{p-1} y^{p^2-1}; those form the subgroup of (p-1)-th powers (gcd(p-1,p^2-1)=p-1)
Q=p**J
while True:
    kap=rnd()
    if kap**((Q-1)//(p-1))!=1: break
def op(x,y): return x*y-kap*x**p*y**P2
def trunc(f): 
    c=f.coeffs()[:N]; return PR(c) if c else PR([F.zero()])
def frob(f,e):  # f(s)^e for e a power of p: coefficientwise frobenius and s->s^e
    c=f.coeffs(); out=[F.zero()]*N
    for i,a in enumerate(c):
        if i*e<N: out[i*e]=a**e
    return PR(out)
def inv(f):  # power series inverse mod s^N
    c0=f.coeffs()[0]; g=PR([1/c0]); prec=1
    while prec<N:
        prec*=2; g=trunc(g*(2-trunc(f*g)))
    return g
def solve_y(xs,sig,y0):  # xs*y - kap*xs^p*y^{p^2} = sig, y(0)=y0 ; derivative wrt y is xs
    y=PR([y0]); xi=inv(xs); xp=frob(xs,p)
    for _ in range(8):
        r=trunc(trunc(xs*y)-kap*trunc(xp*frob(y,P2))-sig)
        y=trunc(y-trunc(r*xi))
    return y
def solve_x(ys,sig,x0):  # x*ys - kap*x^p*ys^{p^2} = sig ; derivative wrt x is ys
    x=PR([x0]); yi=inv(ys); yp=frob(ys,P2)
    for _ in range(8):
        r=trunc(trunc(x*ys)-kap*trunc(frob(x,p)*yp)-sig)
        x=trunc(x-trunc(r*yi))
    return x
def sample():
    for _ in range(10000):
        x=[rnd() for _ in range(m)]; y=[rnd() for _ in range(m)]
        if mode=='gen': return x,y
        # w_e for edges: s_i=(x_i,y_{i-1}) eps=+1, t_i=(x_i,y_i) eps=-1 ; unknown Y_a=y_a^{P2-1}
        X=[xi**(p-1) for xi in x]
        a=m-1; b=m-2
        # sum eps w = sum_i X_i (Y_{i-1} - Y_i); coefficient of Y_j: X_{j+1} - X_j
        Yv=[yi**(P2-1) for yi in y]
        def lin_coef(j): return X[(j+1)%m]-X[j]
        if mode=='R':
            rest=sum((X[i]*(Yv[(i-1)%m]-Yv[i]) for i in range(m)),F.zero())-lin_coef(a)*Yv[a]
            if lin_coef(a)==0: continue
            Ya=-rest/lin_coef(a)
            if Ya==0: continue
            rts=(PR.gen()**(P2-1)-Ya).roots()
            if not rts: continue
            y[a]=rts[0][0]; return x,y
        # mode Z: unknowns Ya, Yb; eq1 linear: ca*Ya+cb*Yb+r1=0 ; eq2: sum eps w^2 = sum_i X_i^2 (Y_{i-1}^2 - Y_i^2)
        ca,cb=lin_coef(a),lin_coef(b)
        if ca==0: continue
        r1=sum((X[i]*(Yv[(i-1)%m]-Yv[i]) for i in range(m)),F.zero())-ca*Yv[a]-cb*Yv[b]
        def q2c(j): return X[(j+1)%m]**2-X[j]**2
        r2=sum((X[i]**2*(Yv[(i-1)%m]**2-Yv[i]**2) for i in range(m)),F.zero())-q2c(a)*Yv[a]**2-q2c(b)*Yv[b]**2
        # Ya = -(cb*Yb+r1)/ca ; q2c(a)*Ya^2+q2c(b)*Yb^2+r2=0
        T=PR.gen()
        Yaexpr=(T*cb+r1)*(-1/ca)
        poly=Yaexpr*Yaexpr*q2c(a)+T*T*q2c(b)+r2
        if poly.degree()<1: continue
        for Yb,_ in poly.roots():
            if Yb==0: continue
            Ya=Yaexpr(Yb)
            if Ya==0: continue
            ra=(T**(P2-1)-Ya).roots(); rb=(T**(P2-1)-Yb).roots()
            if ra and rb:
                y[a]=ra[0][0]; y[b]=rb[0][0]; return x,y
    raise Exception('no sample')
def test(x,y):
    sl=[op(x[i],y[(i-1)%m]) for i in range(m)]; tl=[op(x[i],y[i]) for i in range(m)]
    x0s=PR([x[0],x[0]])  # x0*(1+s)
    xs=x0s; ys=None
    for i in range(m):
        ys=solve_y(xs,tl[i],y[i])
        nxt=(i+1)%m
        xs=solve_x(ys,sl[nxt],x[nxt])
    d=trunc(xs-x0s)
    c=d.coeffs()
    for k,a in enumerate(c):
        if a!=0: return k
    return N
# sanity: a free-group-trivial walk (m>=2): rows x_0,x_1 with x_1 = x_0 forces backtracks; use x=(a,b,a,...)? we test mode 'triv'
from collections import Counter
def trivial(x,y):
    # cyclic position list x_0,y_0,x_1,y_1,...  (row i sees y_{i-1} and y_i)
    P=[]
    for i in range(m): P.append(('x',x[i])); P.append(('y',y[i]))
    def ok(a,b):
        if a[0]!=b[0]: return False
        r=b[1]/a[1]
        return r**(p-1)==1 if a[0]=='x' else (r**(p*p-1)==1 and r**(Q-1)==1)
    changed=True
    while changed and len(P)>2:
        changed=False; n=len(P)
        for k in range(n):
            if ok(P[(k-1)%n],P[(k+1)%n]):
                rm={k,(k+1)%n}; P=[P[j] for j in range(n) if j not in rm]; changed=True; break
    return len(P)<=2
cnt=Counter(); hits=[]
for it in range(nsamp):
    x,y=sample()
    k=test(x,y); cnt[k]+=1
    if k>=N:
        tv=trivial(x,y); cnt['triv' if tv else 'NONTRIV']+=1
        if not tv: hits.append((x,y))
print('p',p,'Q',Q,'m',m,'mode',mode,'N',N,'ord distribution',sorted(((str(a),b) for a,b in cnt.items())),flush=True)
for x,y in hits[:5]:
    sl=[op(x[i],y[(i-1)%m]) for i in range(m)]; tl=[op(x[i],y[i]) for i in range(m)]
    Lam=1
    for a in sl: Lam=Lam*a
    for a in tl: Lam=Lam/a
    v=lambda xx,yy: kap*xx**p*yy**P2*x[0]**(p*(p-1))
    T=PR.gen(); Qp=PR([F.one()]); Qm=PR([F.one()])
    for i in range(m):
        Qp=Qp*(T*v(x[i],y[(i-1)%m])+sl[i]); Qm=Qm*(T*v(x[i],y[i])+tl[i])
    Qd=Qp-Qm
    print(' NONTRIV HIT Lambda',Lam,' Q coeffs',[str(c) for c in Qd.coeffs()],' x',[str(a) for a in x],' y',[str(a) for a in y])
