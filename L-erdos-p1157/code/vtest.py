# F_Q-rational solution spaces of the closed L-walk A-side system  rho_{x_{t+1}}(y_t) = rho_{x_t}(y_{t+1}),
# rho_x(u) = x u - c x^p u^{p^2}.  Used for the D-divisor induction tests (attack-log 12.100).
# usage: vtest.py p k L mode trials seed [c_exp]
#   mode slice : x = (1,1,r_2..r_{L-1}) random; report dims of V(F_Q) and H(F_Q)={y_1=y_0}; count r with V=H
#   mode gen   : x random; report dim V(F_Q) histogram
import sys, random, flint
from collections import Counter
p,k,L=map(int,sys.argv[1:4]); mode=sys.argv[4]; trials,seed=map(int,sys.argv[5:7])
cexp=int(sys.argv[7]) if len(sys.argv)>7 else 0
F=flint.fq_default_ctx(p,k); g=F.gen(); q=p*p
c=g**cexp if cexp else F(1)
basis=[g**i for i in range(k)]
def coords(a):
    l=[int(v) for v in a.to_list()]; return l+[0]*(k-len(l))
def rho(x,u): return x*u - c*x**p*u**q
def kernel(xs,extra=None):
    Ln=len(xs); cols=[]
    for s in range(Ln):
        for b in basis:
            y=[F(0)]*Ln; y[s]=b
            col=[]
            for t in range(Ln):
                col+=coords(rho(xs[(t+1)%Ln],y[t])-rho(xs[t],y[(t+1)%Ln]))
            if extra: col+=coords(extra(y))
            cols.append(col)
    m=len(cols[0]); M=flint.nmod_mat(m,len(cols),[cols[j][i] for i in range(m) for j in range(len(cols))],p)
    return len(cols)-M.rank()
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(k)])
        if not a.is_zero(): return a
random.seed(seed)
if mode=='slice':
    cnt=Counter(); eq=0
    for _ in range(trials):
        xs=[F(1),F(1)]+[rnd() for _ in range(L-2)]
        dv=kernel(xs); dh=kernel(xs,lambda y:y[1]-y[0])
        cnt[(dv,dh)]+=1; eq+=(dv==dh)
    print('p',p,'k',k,'L',L,'slice: (dimFp V, dimFp H) ->',dict(cnt),' #V==H:',eq,'/',trials)
else:
    cnt=Counter(kernel([rnd() for _ in range(L)]) for _ in range(trials))
    print('p',p,'k',k,'L',L,'gen dimFp V ->',dict(cnt))
