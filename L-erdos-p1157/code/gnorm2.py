import numpy as np, sys
exec(open('gnorm.py').read().split("om=np.exp")[0])
om=np.exp(2j*np.pi/n)
dig=np.array([[ (x//p**t)%p for t in range(kk)] for x in range(q)])
def tr(x):  # absolute trace to F_p: sum of conjugates; compute via x+x^p+...  using field ops
    s=0
    y=x
    for _ in range(kk): s=add(s,y); y=pw(y,p)
    return dig[s][0]   # trace lies in F_p = digit 0
trv=np.array([tr(x) for x in range(q)])
zp=np.exp(2j*np.pi/p)
X=exp[np.arange(n)]  # field element for log s
fmul=np.vectorize(lambda a,b: mul(a,b))
XY=np.array([[mul(X[s],X[t]) for t in range(n)] for s in range(n)])
XsYt=np.array([[mul(pw(X[s],p**i),pw(X[t],p**j)) for t in range(n)] for s in range(n)])
Bt=exp[Lt]
c2={}
c2['e(Tr B)  [sym]']=zp**trv[Bt]
c2['e(Tr xy)']=zp**trv[XY]
c2['e(Tr x^s y^t)']=zp**trv[XsYt]
c2['e(Tr B*x)']=zp**trv[np.array([[mul(Bt[s,t],X[s]) for t in range(n)] for s in range(n)])]
c2['e(Tr B^2)  [sym]']=zp**trv[np.array([[mul(Bt[s,t],Bt[s,t]) for t in range(n)] for s in range(n)])]
c2['(row+col) quad']=om**(((np.arange(n)[:,None]+np.arange(n)[None,:])**2)%n)
c2['(row-col) quad']=om**(((np.arange(n)[:,None]-np.arange(n)[None,:])**2)%n)
for name,kf in c2.items():
    kf=kf.astype(complex)
    print(f"{name:20s} twisted: box4={box4(kf):.4f} G8={gnorm8(kf,Lt):.4f}",flush=True)
