import sys, numpy as np, time
X=int(sys.argv[1]); exps=[float(e) for e in sys.argv[2].split(',')]; K=int(sys.argv[3]) if len(sys.argv)>3 else 400
P=np.array([p for p in range(2,X+1) if all(p%q for q in range(2,int(p**.5)+1))],dtype=np.int64)
Ys=[X**e for e in exps]; wmax=max(Ys)/X**4
cnt=np.zeros(len(Ys),dtype=np.int64); total=0; t0=time.time()
carry=None
for k in range(K):
    lo,hi=k/K,(k+1)/K
    nums=[];dens=[]
    for p in P:
        q=int(p*p); a0=max(1,int(np.ceil(lo*q))); a1=min(q-1,int(np.ceil(hi*q))-1)
        if a1>=a0: nums.append(np.arange(a0,a1+1,dtype=np.int64)); dens.append(np.full(a1-a0+1,p,dtype=np.int64))
    n=np.concatenate(nums); d=np.concatenate(dens); v=n/(d*d).astype(float)
    o=np.argsort(v); v=v[o]; d=d[o]
    if carry is not None:  # prepend last 3 of previous segment
        v=np.concatenate([carry[0],v]); d=np.concatenate([carry[1],d])
    total+=len(o)
    g=v[3:]-v[:-3]
    dist=(d[3:]!=d[2:-1])&(d[3:]!=d[1:-2])&(d[3:]!=d[:-3])&(d[2:-1]!=d[1:-2])&(d[2:-1]!=d[:-3])&(d[1:-2]!=d[:-3])
    for i,Y in enumerate(Ys): cnt[i]+=int(((g<=Y/X**4)&dist).sum())
    carry=(v[-3:],d[-3:])
print(f"X={X} fractions={total} ({time.time()-t0:.0f}s)")
F=total
for e,Y,c in zip(exps,Ys,cnt):
    print(f"  Y=X^{e:.3f}={Y:8.1f}: 4-clusters={c:6d}  heuristic F(F Y/X^4)^3={F*(F*Y/X**4)**3:8.2f}  ratio={c/max(F*(F*Y/X**4)**3,1e-9):.2f}")
