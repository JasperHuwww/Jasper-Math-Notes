# Malcev level: for coordinate abelian ideals a of the 93 found 5-dim Malcev algebras:
# Ann(a) subalgebra?  Q'={m in Ann(a): [m,L] in Ann(a)} codim vs dim a
import numpy as np, itertools, pickle
p=5; d=5
found=pickle.load(open('found.pkl','rb'))
def rank(M):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=[i for i in range(r,rows) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]; M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return r
def nullspace(M):  # vectors v with M v = 0
    M=M.copy()%p; rows,cols=M.shape; r=0; pivs=[]
    for c in range(cols):
        piv=[i for i in range(r,rows) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]; M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        pivs.append(c); r+=1
    free=[c for c in range(cols) if c not in pivs]; B=[]
    for f in free:
        v=np.zeros(cols,dtype=np.int64); v[f]=1
        for i,c in enumerate(pivs): v[c]=(-M[i,f])%p
        B.append(v)
    return np.array(B).reshape(-1,cols)
stats={}
for S in found:
    C=np.zeros((d,d,d),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    br=lambda x,y: np.einsum('i,j,ijk->k',x,y,C)%p
    E=np.eye(d,dtype=np.int64)
    for r in range(1,5):
        for nz in itertools.combinations(range(d),r):
            a=E[list(nz)]
            if any(br(x,y).any() for x in a for y in a): continue
            # ideal?
            span=set(nz)
            if any(set(np.flatnonzero(br(x,e)))-span for x in a for e in E): continue
            # Ann(a): m with [m,a_i]=0: linear system rows over (i, output k)
            M=np.array([[C[j,i,k] for j in range(d)] for i in nz for k in range(d)])  # [e_j, a_i]_k
            Ann=nullspace(M)
            # subalgebra?
            def inAnn(v): return not any(br(v,x).any() for x in a)
            sub=all(inAnn(br(u,v)) for u in Ann for v in Ann)
            # Q' = {m in Ann : [m, e_j] in Ann for all j}: linear condition on coefficients of m in Ann basis
            rows=[]
            for j in range(d):
                for x in a:
                    # m -> [[m,e_j],x] linear in m; m=sum c_t Ann_t
                    cols=[br(br(Ann[t],E[j]),x) for t in range(len(Ann))]
                    rows+= list(np.array(cols).T)
            Qp=len(Ann)-rank(np.array(rows)) if rows else len(Ann)
            key=(r,d-len(Ann),sub,d-Qp)
            stats[key]=stats.get(key,0)+1
for k,v in sorted(stats.items()): print("dim a=%d codimAnn=%d Ann-subalg=%s codimQ'=%d : %d"%(k+(v,)))
