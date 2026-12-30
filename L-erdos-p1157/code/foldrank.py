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
p=int(sys.argv[2]); best={}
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
                        r[idx[('x',u2)]]+=p-1; r[idx[('x',u)]]-=p-1; r[idx[('y',v2)]]+=p*p-1; r[idx[('y',v)]]-=p*p-1
                        rows.append(r)
                rk=sp.Matrix(rows).rank() if rows else 0
                dimS=(2*m-Vs)-rk; wd=Es+dimS
                if wd>worst[0]: worst=(wd,(Es,Vs,dimS,sig[1]))
    print('m',m,'structures',cnt,' max word-family dim',worst[0],' at (E*,V*,dimS)',worst[1][:3],flush=True)
