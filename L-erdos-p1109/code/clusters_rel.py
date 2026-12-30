import sys, numpy as np, time, math
from collections import Counter
# usage: clusters_rel.py X expY segs B
# Dump 4-clusters of fractions a/p^2 (p<=X prime) within Y/X^4, and find the shortest c in Z^4 with c.q=0, c.a=0 (|c_1|,|c_2|<=B).
X=int(sys.argv[1]); eY=float(sys.argv[2]); K=int(sys.argv[3]); B=int(sys.argv[4])
P=np.array([p for p in range(3,X+1) if all(p%q for q in range(2,int(p**.5)+1))],dtype=np.int64)
Y=X**eY; w=Y/X**4
cl=[]; carry=None; F=0
for k in range(K):
    lo,hi=k/K,(k+1)/K
    nums=[];dens=[]
    for p in P:
        q=int(p*p); a0=max(1,int(np.ceil(lo*q))); a1=min(q-1,int(np.ceil(hi*q))-1)
        if a1>=a0: nums.append(np.arange(a0,a1+1,dtype=np.int64)); dens.append(np.full(a1-a0+1,p,dtype=np.int64))
    n=np.concatenate(nums); d=np.concatenate(dens); v=n/(d*d).astype(float)
    o=np.argsort(v); v=v[o]; d=d[o]; n=n[o]; F+=len(o)
    if carry is not None:
        v=np.concatenate([carry[0],v]); d=np.concatenate([carry[1],d]); n=np.concatenate([carry[2],n])
    g=v[3:]-v[:-3]
    dist=(d[3:]!=d[2:-1])&(d[3:]!=d[1:-2])&(d[3:]!=d[:-3])&(d[2:-1]!=d[1:-2])&(d[2:-1]!=d[:-3])&(d[1:-2]!=d[:-3])
    for i in np.nonzero((g<=w)&dist)[0]:
        cl.append([(int(n[i+j]),int(d[i+j])) for j in range(4)])
    carry=(v[-3:],d[-3:],n[-3:])
heur=F*(F*w)**3
print(f"X={X} Y={Y:.1f} F={F} clusters={len(cl)} heuristic={heur:.1f} ratio={len(cl)/heur:.2f}")
rng=np.arange(-B,B+1)
C1,C2=np.meshgrid(rng,rng); C1=C1.ravel(); C2=C2.ravel()
res=[]; pat=Counter()
for c in cl:
    a=[x[0] for x in c]; q=[x[1]**2 for x in c]
    # exact Plucker check
    D=[a[l]*q[i]-a[i]*q[l] for i in range(4) for l in range(i+1,4)]
    g=0
    for x in D: g=math.gcd(g,abs(x))
    Dn=max(abs(x) for x in D)
    det=q[2]*a[3]-q[3]*a[2]
    # c3*q3+c4*q4 = -(c1 q1 + c2 q2) ; c3*a3+c4*a4 = -(c1 a1 + c2 a2)
    r1=-(C1*q[0]+C2*q[1]); r2=-(C1*a[0]+C2*a[1])
    n3=r1*a[3]-q[3]*r2; n4=q[2]*r2-r1*a[2]
    ok=(n3%det==0)&(n4%det==0)&((C1!=0)|(C2!=0))
    best=None
    for i in np.nonzero(ok)[0]:
        cc=(int(C1[i]),int(C2[i]),int(n3[i]//det),int(n4[i]//det))
        m=max(abs(x) for x in cc)
        if best is None or m<best[0]: best=(m,cc)
    if best is None: res.append((None,Dn,g)); continue
    m,cc=best
    s=[1 if x>0 else -1 if x<0 else 0 for x in cc]
    if cc[[i for i in range(4) if cc[i]!=0][0]]<0: cc=tuple(-x for x in cc)
    res.append((m,Dn,g)); pat[tuple(sorted(abs(x) for x in cc))]+=1
ms=[r[0] for r in res if r[0] is not None]
print("no relation within B:",sum(1 for r in res if r[0] is None))
print("shortest |c|_inf quantiles:",np.percentile(ms,[10,25,50,75,90]) if ms else None)
rat=[r[0]/math.sqrt(r[1]/r[2]) for r in res if r[0] is not None]
print("ratio |c|/sqrt(Dmax/gcd) quantiles:",np.percentile(rat,[10,25,50,75,90]) if rat else None)
print("most common |c| multisets:",pat.most_common(12))
hist=Counter(min(r[0],99) for r in res if r[0] is not None)
print("hist |c| (capped 99):",sorted(hist.items())[:30])
