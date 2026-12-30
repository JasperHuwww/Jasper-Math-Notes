# Check of the explicit L=4 D_0-slice torsor formula (attack-log 12.100(c)).
# x = (1,1,r,s), c = 1, k = y_1 - y_0 = 1.  With R=r^{p-1}, S=s^{p-1}, Psi = R(1-R)^{p-1} - S(1-S)^{p-1}:
#   alpha d + alpha' d^q = b,  alpha = (1-R)(1-S)Psi,  alpha' = R^q S^q (1-R)^p (1-S)^p Psi^p,
#   b = -(1-R)[(1-S)^{p-1}/R - R^p S^q (1-R)^{q-1} (1-S)^{p-q}].
# Compare #F_Q-solutions d (homogeneous and inhomogeneous) with direct linear algebra on y.
import sys, random, flint
p,k,trials,seed=map(int,sys.argv[1:5]); random.seed(seed)
F=flint.fq_default_ctx(p,k); g=F.gen(); q=p*p; one=F(1)
basis=[g**i for i in range(k)]
def coords(a):
    l=[int(v) for v in a.to_list()]; return l+[0]*(k-len(l))
def rho(x,u): return x*u - x**p*u**q
def rank(cols):
    m=len(cols[0]); return flint.nmod_mat(m,len(cols),[cols[j][i] for i in range(m) for j in range(len(cols))],p).rank()
def count_affine(lin, const, nvar):
    # #solutions over F_p-coordinates of lin(v)=const, lin F_p-linear on F_Q^nvar
    cols=[]
    for s in range(nvar):
        for b in basis:
            v=[F(0)]*nvar; v[s]=b; cols.append(sum((coords(z) for z in lin(v)),[]))
    rhs=sum((coords(z) for z in const),[])
    r=rank(cols); r2=rank(cols+[rhs])
    return 0 if r2>r else p**(len(cols)-r)
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(k)])
        if not a.is_zero() and not (a**(p-1)).is_one(): return a
bad=0
for _ in range(trials):
    r,s=rnd(),rnd(); xs=[one,one,r,s]
    # direct: y with Phi(y)=0 and y1-y0 = kappa
    def lin(y): return [rho(xs[(t+1)%4],y[t])-rho(xs[t],y[(t+1)%4]) for t in range(4)]+[y[1]-y[0]]
    hom=count_affine(lin,[F(0)]*5,4); inh=count_affine(lin,[F(0)]*4+[one],4)
    R=r**(p-1); S=s**(p-1); Psi=R*(one-R)**(p-1)-S*(one-S)**(p-1)
    al=(one-R)*(one-S)*Psi; alp=R**q*S**q*(one-R)**p*(one-S)**p*Psi**p
    b=-(one-R)*((one-S)**(p-1)/R - R**p*S**q*(one-R)**(q-1)*(one-S)**p/(one-S)**q)
    fh=count_affine(lambda d:[al*d[0]+alp*d[0]**q],[F(0)],1)
    fi=count_affine(lambda d:[al*d[0]+alp*d[0]**q],[b],1)
    if (hom,inh)!=(fh,fi): bad+=1; print('MISMATCH',hom,inh,fh,fi)
print('p',p,'k',k,'trials',trials,'mismatches',bad)
