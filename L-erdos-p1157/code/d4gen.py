# Generic L=4 A-side system (x_0=1, c=1) as a 2x2 Lang system P d = Q d^(q)   (attack-log 12.100(d)).
# w_t = x_t^{p-1}, c_t = w_t w_{t+1}; basis e1=(c2-c1,c0-c2,c1-c0,0), e2=(c3-c1,c0-c3,0,c1-c0).
# usage: d4gen.py p k mode ...
#   check trials seed          : compare #F_Q solutions of P d = Q d^q with direct linear algebra on y
#   trop a1 a2 a3 k2 seed      : along w=(1,u1 s^a1,u2 s^a2,u3 s^a3): valuations of the additive polynomial
#                                X^{q^2}+aX^q+bX (roots = delta_1 coords); Newton test for a Singer-type inertia
import sys, random, flint
p,k=int(sys.argv[1]),int(sys.argv[2]); mode=sys.argv[3]; q=p*p
F=flint.fq_default_ctx(p,k); g=F.gen(); one=F(1); zero=F(0)
def PQ(W, pw):   # W=[w0..w3] ring elements; pw(z,e)=z**e ; returns P,Q (2x2) as lists
    c=[W[t]*W[(t+1)%4] for t in range(4)]
    E={1:[c[2]-c[1],c[3]-c[1]],2:[c[0]-c[1],c[0]-c[1]],3:[zero*c[0],c[0]-c[1]]}
    d1=[c[0]*(c[2]-c[1]),c[1]*(c[0]-c[2]),c[2]*(c[1]-c[0]),zero*c[0]]
    d2=[c[0]*(c[3]-c[1]),c[1]*(c[0]-c[3]),zero*c[0],c[3]*(c[1]-c[0])]
    D={1:[d1[0],d2[0]],2:[d1[0]+d1[1],d2[0]+d2[1]],3:[-d1[3],-d2[3]]}
    P=[[None,None],[None,None]]; Q=[[None,None],[None,None]]
    for i,t in enumerate((2,3)):
        for j in range(2):
            P[i][j]=E[t][j]*(1-pw(W[1],p))-E[1][j]*(1-pw(W[t],p))
            Q[i][j]=pw(W[t],p)*pw(D[t][j],q)*(1-pw(W[1],p))-pw(W[1],p)*pw(D[1][j],q)*(1-pw(W[t],p))
    return P,Q
if mode=='check':
    trials,seed=map(int,sys.argv[4:6]); random.seed(seed)
    basis=[g**i for i in range(k)]
    def coords(a):
        l=[int(v) for v in a.to_list()]; return l+[0]*(k-len(l))
    def nsol(fun,nvar):
        cols=[]
        for s in range(nvar):
            for b in basis:
                v=[zero]*nvar; v[s]=b; cols.append(sum((coords(z) for z in fun(v)),[]))
        m=len(cols[0]); M=flint.nmod_mat(m,len(cols),[cols[j][i] for i in range(m) for j in range(len(cols))],p)
        return len(cols)-M.rank()
    def rnd():
        while True:
            a=F([random.randrange(p) for _ in range(k)])
            if not a.is_zero(): return a
    bad=0
    for _ in range(trials):
        xs=[one]+[rnd() for _ in range(3)]
        rho=lambda x,u: x*u-x**p*u**q
        dy=nsol(lambda y:[rho(xs[(t+1)%4],y[t])-rho(xs[t],y[(t+1)%4]) for t in range(4)],4)
        P,Q=PQ([x**(p-1) for x in xs],lambda z,e:z**e)
        dd=nsol(lambda d:[P[i][0]*d[0]+P[i][1]*d[1]-Q[i][0]*d[0]**q-Q[i][1]*d[1]**q for i in range(2)],2)
        if dy!=dd: bad+=1; print('MISMATCH',dy,dd)
    print('p',p,'k',k,'check trials',trials,'mismatches',bad)
else:
    a1,a2,a3,seed=map(int,sys.argv[4:8]); random.seed(seed)
    R=flint.fq_default_poly_ctx(F)
    def rnd():
        while True:
            a=F([random.randrange(p) for _ in range(k)])
            if not a.is_zero(): return a
    al=[0,a1,a2,a3]; sh=-min(al)  # use t-variable: w_t = u_t s^{al_t+sh}, overall factor s^{-sh} on each w handled by homogeneity? no: keep exact
    # Laurent: represent as (poly, offset) meaning poly(s)*s^{-off}
    class Lp:
        def __init__(s_,P,off): s_.P=P; s_.off=off
        def _al(a,b):
            if a.off==b.off: return a.P,b.P,a.off
            if a.off<b.off: return a.P*R([0]*(b.off-a.off)+[1]),b.P,b.off
            return a.P,b.P*R([0]*(a.off-b.off)+[1]),a.off
        def __add__(a,b):
            if not isinstance(b,Lp): b=Lp(R([b]),0)
            x,y,o=a._al(b); return Lp(x+y,o)
        __radd__=__add__
        def __neg__(a): return Lp(-a.P,a.off)
        def __sub__(a,b): return a+(-b if isinstance(b,Lp) else Lp(R([-b]),0))
        def __rsub__(a,b): return (-a)+b
        def __mul__(a,b):
            if not isinstance(b,Lp): return Lp(a.P*b,a.off)
            return Lp(a.P*b.P,a.off+b.off)
        __rmul__=__mul__
        def val(a):
            cs=a.P.coeffs()
            for i,cc in enumerate(cs):
                if not cc.is_zero(): return i-a.off
            return None
    def mono(u,e): return Lp(R([0]*max(e,0)+[u]),max(-e,0))
    def pw(z,e):
        # z^e with e a power of p times small: use frobenius on coefficients when e is p-power
        r=Lp(R([one]),0); base=z; ee=e
        while ee:
            if ee&1: r=r*base
            base=base*base; ee>>=1
        return r
    u=[one]+[rnd() for _ in range(3)]
    W=[mono(u[t],al[t]) for t in range(4)]
    P,Q=PQ(W,pw)
    D=P[0][0]*P[1][1]-P[0][1]*P[1][0]
    adj=[[P[1][1],-P[0][1]],[-P[1][0],P[0][0]]]
    N=[[adj[i][0]*Q[0][j]+adj[i][1]*Q[1][j] for j in range(2)] for i in range(2)]
    detQ=Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0]
    vD,vQ=D.val(),detQ.val(); vdetM=vQ-vD
    vm=[[N[i][j].val()-vD for j in range(2)] for i in range(2)]
    S=pw(N[1][1],q)+N[0][0]*pw(N[0][1],q-1)
    vS=S.val()
    va=vS-q*vD-q*vdetM; vb=(q-1)*vm[0][1]-q*vdetM
    newton = va*(q+1) >= q*vb
    print('p',p,'alpha',al,'v(m)',vm,'v(detM)',vdetM,'v(a)',va,'v(b)',vb,
          'single-segment' if newton else 'two-segment','v(b) mod q+1 =',vb%(q+1))
