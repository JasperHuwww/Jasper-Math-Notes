# All tree-walk structures: closed 2m-walk -> tree Gamma* (type-respecting vertex quotient of a non-crossing tree that is still a tree).
# word-family dim = E* + dim S, dim S = (2m - V*) - rank(H-constraints). Report max.
import sys, itertools
import sympy as sp
exec(open('ncrank.py').read().split("for m in range(1")[0])
def set_partitions(lst):
    if not lst: yield []; return
    first=lst[0]
    for sub in set_partitions(lst[1:]):
        for i in range(len(sub)):
            yield sub[:i]+[[first]+sub[i]]+sub[i+1:]
        yield [[first]]+sub
p=None; LAM=sp.Symbol('L'); best={}; bad=set()
for m in range(1,int(sys.argv[1])+1):
    E=edges(m); worst=(-1,None); seen=set(); cnt=0
    for M in noncrossing(2*m):
        # tree vertices = union-find classes of positions under M
        par={}
        def f(a):
            par.setdefault(a,a)
            while par[a]!=a: a=par[a]
            return a
        def un(a,b): par[f(a)]=f(b)
        for (e,e2) in M:
            (u,v),(u2,v2)=E[e],E[e2]; un(('x',u),('x',u2)); un(('y',v),('y',v2))
        pos=[('x',i) for i in range(m)]+[('y',i) for i in range(m)]
        tv=sorted(set(f(a) for a in pos)); xs=[t for t in tv if t[0]=='x']; ys=[t for t in tv if t[0]=='y']
        for PX in set_partitions(xs):
            for PY in set_partitions(ys):
                cls={}
                for k,B in enumerate(PX):
                    for t in B: cls[t]=('X',k)
                for k,B in enumerate(PY):
                    for t in B: cls[t]=('Y',k)
                # quotient edges
                qe={}
                for ei,(u,v) in enumerate(E):
                    key=(cls[f(('x',u))],cls[f(('y',v))]); qe.setdefault(key,[]).append(ei)
                Vs=len(PX)+len(PY); Es=len(qe)
                if Es!=Vs-1: continue   # must be a tree (connected automatically)
                sig=(m,tuple(sorted(tuple(sorted(v)) for v in qe.values())))
                if sig in seen: continue
                seen.add(sig); cnt+=1
                idx={a:k for k,a in enumerate(pos)}
                rows=[]
                for key,el in qe.items():
                    e0=el[0]; (u,v)=E[e0]
                    for e2 in el[1:]:
                        (u2,v2)=E[e2]; r=[0]*(2*m)
                        r[idx[('x',u2)]]+=1; r[idx[('x',u)]]-=1; r[idx[('y',v2)]]+=LAM; r[idx[('y',v)]]-=LAM
                        rows.append(r)
                need=m-1-(2*m-1-Vs-Es)  # rank needed so that word dim <= m :  wd = Es + (2m-Vs) - rk <= m
                need=Es+(2*m-Vs)-m
                if rows:
                    Mx=sp.Matrix(rows)
                    rk=Mx.subs(LAM,1000003).rank()
                    if rk>=need and need>0:
                        # determinantal divisor d_need: gcd of need x need minors
                        import itertools as it
                        g=sp.Integer(0)
                        R,C=Mx.shape
                        for ri in it.combinations(range(R),need):
                            for ci in it.combinations(range(C),need):
                                d=sp.expand(Mx.extract(list(ri),list(ci)).det())
                                if d!=0:
                                    g=sp.gcd(g,d)
                                    if g.is_number: break
                            if g!=0 and sp.Poly(g,LAM).degree()==0: break
                        rts=[r for r in sp.Poly(g,LAM).ground_roots().keys()] if g!=0 else ['ALL']
                        for r in rts:
                            if r=='ALL' or (r.is_integer and r>=6): bad.add((m,str(r)))
                else: rk=0
                dimS=(2*m-Vs)-rk; wd=Es+dimS
                if wd>worst[0]: worst=(wd,(Es,Vs,dimS,sig[1]))
    print('m',m,'structures',cnt,' generic max word-family dim',worst[0],' bad integer lambda>=6:',sorted(b for b in bad if b[0]==m),flush=True)
