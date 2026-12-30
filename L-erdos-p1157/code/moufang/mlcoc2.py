# Independent check: multilinear free nilpotent Malcev algebra on n letters via universal central extensions (cocycle method)
import sys, itertools
p=int(sys.argv[1]); n=int(sys.argv[2])
# basis elements: list of (label frozenset); structure: br[(i,j)] = dict k->coef  (only for disjoint labels)
lab=[]; B={}
for a in range(n): lab.append(frozenset([a]))
def brv(u,v):
    r={}
    for i,a in u.items():
        for j,b in v.items():
            if lab[i]&lab[j]: continue
            for k,c in B.get((i,j),{}).items(): r[k]=(r.get(k,0)+a*b*c)%p
    return {k:c for k,c in r.items() if c}
def add(*vs):
    r={}
    for c,v in vs:
        for k,x in v.items(): r[k]=(r.get(k,0)+c*x)%p
    return {k:c for k,c in r.items() if c}
def labof(v): return frozenset().union(*[lab[k] for k in v]) if v else None
def nullspace_mod(rows,ncols):
    piv={}; 
    for r in rows:
        r=dict(r)
        while r:
            k=max(r)
            if k in piv:
                c=r[k]
                for kk,x in piv[k].items():
                    r[kk]=(r.get(kk,0)-c*x)%p
                    if r[kk]==0: del r[kk]
            else:
                inv=pow(r[k],-1,p); r={kk:x*inv%p for kk,x in r.items()}; piv[k]=r; break
    return piv
for deg in range(2,n+1):
    for S in itertools.combinations(range(n),deg):
        S=frozenset(S)
        # unknown pairs (i<j) with disjoint labels, union S
        pairs=[(i,j) for i in range(len(lab)) for j in range(i+1,len(lab)) if not(lab[i]&lab[j]) and lab[i]|lab[j]==S]
        pid={pq:t for t,pq in enumerate(pairs)}
        def th(u,v):  # theta coefficients of [u,v] landing in new degree
            r={}
            for i,a in u.items():
                for j,b in v.items():
                    if lab[i]&lab[j] or (lab[i]|lab[j])!=S: continue
                    if i<j: t=pid[(i,j)]; c=a*b
                    else: t=pid[(j,i)]; c=-a*b
                    r[t]=(r.get(t,0)+c)%p
            return {k:c for k,c in r.items() if c}
        # J with outer bracket theta: J(x,y,z) = th([x,y],z)+th([y,z],x)+th([z,x],y)
        def Jt(x,y,z): return add((1,th(brv(x,y),z)),(1,th(brv(y,z),x)),(1,th(brv(z,x),y)))
        def Jl(x,y,z): return add((1,brv(brv(x,y),z)),(1,brv(brv(y,z),x)),(1,brv(brv(z,x),y)))
        rows=[]
        if deg>=4:
            bylab={}
            for i in range(len(lab)): bylab.setdefault(lab[i],[]).append(i)
            def sp(Sl,k):
                Sl=list(Sl)
                if k==1: yield [Sl]; return
                if len(Sl)<k: return
                f=Sl[0]
                for rest in sp(Sl[1:],k-1): yield [[f]]+rest
                for rest in sp(Sl[1:],k):
                    for t in range(len(rest)): yield rest[:t]+[[f]+rest[t]]+rest[t+1:]
            quads=[]
            for P in sp(sorted(S),4):
                for perm in itertools.permutations(range(4)):
                    if perm[0]>perm[1]: continue
                    bl=[frozenset(P[t]) for t in perm]
                    for q in itertools.product(*[bylab[b] for b in bl]): quads.append(q)
            for quad in quads:
                x1,x2,y,z=quad
                X1,X2,Y,Z={x1:1},{x2:1},{y:1},{z:1}
                # J(x1,y,[x2,z]) + J(x2,y,[x1,z]) - [J(x1,y,z),x2] - [J(x2,y,z),x1]
                v=add((1,Jt(X1,Y,brv(X2,Z))),(1,Jt(X2,Y,brv(X1,Z))),(-1,th(Jl(X1,Y,Z),X2)),(-1,th(Jl(X2,Y,Z),X1)))
                if v: rows.append(v)
        piv=nullspace_mod(rows,len(pairs))
        free=[t for t in range(len(pairs)) if t not in piv]
        # new basis = free columns; pair t maps to: if free, the new element; else -sum piv entries...
        # relation rows r: sum r_t theta_t = 0 for cocycles; universal ext: F_S = span(pairs)/span(rows)
        # express each pair in quotient basis (free cols): pair t (pivot) = -sum_{kk!=t} piv[t][kk] * kk, recursively
        base=len(lab); newid={t:base+i for i,t in enumerate(free)}
        for t in free: lab.append(S)
        memo={}
        def expr(t):
            if t in memo: return memo[t]
            if t in newid: r={newid[t]:1}
            else:
                r={}
                for kk,x in piv[t].items():
                    if kk==t: continue
                    for k2,y in expr(kk).items(): r[k2]=(r.get(k2,0)-x*y)%p
                r={k:c for k,c in r.items() if c}
            memo[t]=r; return r
        for t,(i,j) in enumerate(pairs):
            e=expr(t)
            if e: B[(i,j)]=e; B[(j,i)]={k:(-c)%p for k,c in e.items()}
        if len(S)==n or deg==n:
            # left-normed span: pairs with one side a single letter
            ln=set()
            span_piv={}
            rowsln=[expr(t) for t,(i,j) in enumerate(pairs) if len(lab[i])==1 or len(lab[j])==1]
            spiv=nullspace_mod(rowsln,0)
            print(f"S={sorted(S)}: dim F_S = {len(free)}, dim T_S (left-normed) = {len(spiv)}")
            X=[{a:1} for a in range(n)]
            def inT(w):
                r=dict(w)
                while r:
                    k=max(r)
                    if k not in spiv: return False
                    c=r[k]
                    for kk,x in spiv[k].items():
                        r[kk]=(r.get(kk,0)-c*x)%p
                        if r[kk]==0: del r[kk]
                return True
            # test [T_k, F_2] in T_n and [T_k, F_{n-k}] for all splits, on basis elements (T_k = F_k for k<n)
            from itertools import combinations
            res={}
            for i in range(len(lab)):
                for j in range(len(lab)):
                    if lab[i]&lab[j] or (lab[i]|lab[j])!=S or len(lab[i])<len(lab[j]) : continue
                    key=(len(lab[i]),len(lab[j]))
                    ok=inT(brv({i:1},{j:1}))
                    res.setdefault(key,[0,0]); res[key][0]+=ok; res[key][1]+=1
            print("  [F_a,F_b] in T_n  (ok/total):",{k:tuple(v) for k,v in sorted(res.items())},flush=True)
