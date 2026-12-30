import sys, numpy as np, time
X=int(sys.argv[1]); k=int(sys.argv[2]); J=int(sys.argv[3]); exps=[float(e) for e in sys.argv[4].split(',')]; K=int(sys.argv[5])
P=[p for p in range(3,X+1) if all(p%q for q in range(2,int(p**.5)+1))]
Ys=[X**e for e in exps]; cnt=np.zeros(len(Ys),dtype=np.int64); total=0; carry=None; s=J-1
for seg in range(K):
    lo,hi=seg/K,(seg+1)/K; nums=[];dens=[]
    for p in P:
        q=p**k; a0=max(1,int(np.ceil(lo*q))); a1=min(q-1,int(np.ceil(hi*q))-1)
        if a1>=a0: nums.append(np.arange(a0,a1+1,dtype=np.int64)); dens.append(np.full(a1-a0+1,p,dtype=np.int64))
    n=np.concatenate(nums); d=np.concatenate(dens); v=n/(d.astype(float)**k); o=np.argsort(v); v=v[o]; d=d[o]
    if carry is not None: v=np.concatenate([carry[0],v]); d=np.concatenate([carry[1],d])
    total+=len(o); g=v[s:]-v[:-s]; L=len(g)
    dist=np.ones(L,bool)
    for i in range(J):
        for j in range(i+1,J): dist&=d[i:i+L]!=d[j:j+L]
    for i,Y in enumerate(Ys): cnt[i]+=int(((g<=Y/X**(2*k))&dist).sum())
    carry=(v[-s:],d[-s:])
F=total; print(f"X={X} k={k} J={J} F={F}")
for e,Y,c in zip(exps,Ys,cnt):
    h=F*(F*Y/X**(2*k))**(J-1); print(f"  Y=X^{e:.3f}={Y:9.1f}: clusters={c:7d} random-model={h:10.2f} ratio={c/h:.2f}")
