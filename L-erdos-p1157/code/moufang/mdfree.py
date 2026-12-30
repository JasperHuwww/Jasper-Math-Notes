# free nilpotent Malcev algebra on r generators, built per multidegree (universal central extensions); tests left-normed spanning
import sys, itertools, time
p=int(sys.argv[1]); r=int(sys.argv[2]); DMAX=int(sys.argv[3])
lab=[]; B={}
for a in range(r): v=[0]*r; v[a]=1; lab.append(tuple(v))
deg=lambda t: sum(t)
def addt(s,t): return tuple(x+y for x,y in zip(s,t))
bylab={}
for i,l in enumerate(lab): bylab.setdefault(l,[]).append(i)
def brv(u,v):
    res={}
    for i,a in u.items():
        for j,b in v.items():
            for k,c in B.get((i,j),{}).items(): res[k]=(res.get(k,0)+a*b*c)%p
    return {k:c for k,c in res.items() if c}
def add(*vs):
    res={}
    for c,v in vs:
        for k,x in v.items(): res[k]=(res.get(k,0)+c*x)%p
    return {k:c for k,c in res.items() if c}
def ech(rows):
    piv={}
    for rr in rows:
        rr=dict(rr)
        while rr:
            k=max(rr)
            if k in piv:
                c=rr[k]
                for kk,x in piv[k].items():
                    rr[kk]=(rr.get(kk,0)-c*x)%p
                    if rr[kk]==0: del rr[kk]
            else:
                inv=pow(rr[k],-1,p); rr={kk:x*inv%p for kk,x in rr.items()}; piv[k]=rr; break
    return piv
def comps(n,k):  # compositions of n into k positive parts
    if k==1: yield (n,); return
    for a in range(1,n-k+2):
        for rest in comps(n-a,k-1): yield (a,)+rest
def mdecomp(target,k):  # ordered k-tuples of nonzero labels (existing) summing to target
    labs=[l for l in bylab]
    def rec(rem,k):
        if k==1:
            if rem in bylab: yield (rem,)
            return
        for l in labs:
            if all(x<=y for x,y in zip(l,rem)) and deg(l)<=deg(rem)-(k-1):
                rest=tuple(y-x for x,y in zip(l,rem))
                for t in rec(rest,k-1): yield (l,)+t
    yield from rec(target,k)
for D in range(2,DMAX+1):
    t0=time.time(); totF=0; totT=0
    targets=[t for t in itertools.product(range(D+1),repeat=r) if sum(t)==D]
    newlabs=[]
    for S in targets:
        pairs=[]
        for l1 in list(bylab):
            l2=tuple(y-x for x,y in zip(l1,S))
            if min(l2)<0 or deg(l2)==0 or l2 not in bylab: continue
            for i in bylab[l1]:
                for j in bylab[l2]:
                    if i<j: pairs.append((i,j))
        if not pairs: continue
        pid={pq:t for t,pq in enumerate(pairs)}
        def th(u,v):
            res={}
            for i,a in u.items():
                for j,b in v.items():
                    if addt(lab[i],lab[j])!=S or i==j: continue
                    if i<j: t=pid[(i,j)]; c=a*b
                    else: t=pid[(j,i)]; c=-a*b
                    res[t]=(res.get(t,0)+c)%p
            return {k:c for k,c in res.items() if c}
        Jt=lambda x,y,z: add((1,th(brv(x,y),z)),(1,th(brv(y,z),x)),(1,th(brv(z,x),y)))
        Jl=lambda x,y,z: add((1,brv(brv(x,y),z)),(1,brv(brv(y,z),x)),(1,brv(brv(z,x),y)))
        rows=[]
        if D>=4:
            for quad in mdecomp(S,4):
                for x1 in bylab[quad[0]]:
                  for x2 in bylab[quad[1]]:
                    if x1>x2 and quad[0]==quad[1]: continue
                    for y in bylab[quad[2]]:
                      for z in bylab[quad[3]]:
                        X1,X2,Y,Z={x1:1},{x2:1},{y:1},{z:1}
                        v=add((1,Jt(X1,Y,brv(X2,Z))),(1,Jt(X2,Y,brv(X1,Z))),(-1,th(Jl(X1,Y,Z),X2)),(-1,th(Jl(X2,Y,Z),X1)))
                        if v: rows.append(v)
        piv=ech(rows)
        free=[t for t in range(len(pairs)) if t not in piv]
        base=len(lab); newid={t:base+i for i,t in enumerate(free)}
        memo={}
        def expr(t):
            if t in memo: return memo[t]
            if t in newid: res={newid[t]:1}
            else:
                res={}
                for kk,x in piv[t].items():
                    if kk==t: continue
                    for k2,y in expr(kk).items(): res[k2]=(res.get(k2,0)-x*y)%p
                res={k:c for k,c in res.items() if c}
            memo[t]=res; return res
        for _ in free: lab.append(S)
        newlabs.append((S,len(free)))
        for t,(i,j) in enumerate(pairs):
            e=expr(t)
            if e: B[(i,j)]=e; B[(j,i)]={k:(-c)%p for k,c in e.items()}
        ln=ech([expr(t) for t,(i,j) in enumerate(pairs) if deg(lab[i])==1 or deg(lab[j])==1])
        totF+=len(free); totT+=len(ln)
    for S,nf in newlabs:
        if nf: bylab.setdefault(S,[])
    for i in range(len(lab)):
        if deg(lab[i])==D: bylab.setdefault(lab[i],[]).append(i)
    print(f"deg {D}: dim F_D = {totF}, left-normed span = {totT}, spanning: {totF==totT}  ({time.time()-t0:.1f}s)",flush=True)
