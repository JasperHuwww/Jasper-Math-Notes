# (1) anticommutative identity: sum_{i<j} (-1)^{i+j} J([xi,xj],xk,xl)  vs  sum_i (-1)^{i+1} [J(rest), xi]  (random anticomm. algebra)
# (2) In Malcev algebras: J(L,L,L^2) in W=[J(L,L,L),L] ?   (3) J-central => J(L,L,L^2)=0
import numpy as np, sys, pickle, itertools
exec(open('cext.py').read().split("stats={}; examples=[]")[0])
d=6; A=rng.integers(0,p,(d,d,d)); A=(A-np.swapaxes(A,0,1))%p
br=brf(A); J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
x=rng.integers(0,p,(4,d))
lhs=sum(((-1)**(i+j))*J(br(x[i],x[j]),*[x[k] for k in range(4) if k not in(i,j)]) for i in range(4) for j in range(i+1,4))%p
for sgn in (1,-1):
    rhs=sum(sgn*((-1)**i)*br(J(*[x[k] for k in range(4) if k!=i]),x[i]) for i in range(4))%p
    print("anticomm identity with sign",sgn,":",not ((lhs-rhs)%p).any())
def span(V):
    V=np.array(V,dtype=np.int64).reshape(-1,V[0].shape[-1]) if len(V) else np.zeros((0,1),dtype=np.int64)
    return rref(V)[0] if len(V) else V
def test(C):
    d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64)
    J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
    Jsp=[J(E[a],E[b],E[c]) for a,b,c in itertools.combinations(range(d),3)]
    W=[br(j,E[e]) for j in Jsp for e in range(d)]
    L2=[br(E[a],E[b]) for a,b in itertools.combinations(range(d),2)]
    T=[J(E[a],E[b],l) for a,b in itertools.combinations(range(d),2) for l in L2]
    Wr=span(W); 
    rW=len(Wr[Wr.any(1)]) if len(Wr) else 0
    Tr=span(W+T); rT=len(Tr[Tr.any(1)])
    jc=not any(br(j,E[e]).any() for j in Jsp for e in range(d))
    return rT==rW, jc, not any(t.any() for t in T)
found=pickle.load(open('found.pkl','rb')); res={}
algs=[]
for S in found:
    C=np.zeros((5,5,5),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    algs.append(C)
for t in range(40):
    k=int(rng.integers(2,4)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(7):
        if C.shape[0]>=11: break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    algs.append(C)
exec(open('cextO.py').read().split("def ")[0].split("rng=")[0]) if False else None
for C in algs:
    a,jc,z=test(C)
    key=("J(L,L,L2) in [J,L]:",a,"Jcentral:",jc,"J(L,L,L2)=0:",z); res[key]=res.get(key,0)+1
for k,v in res.items(): print(k,v)
