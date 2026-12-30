import sys, numpy as np, scipy.sparse.linalg as sla
N=int(sys.argv[1]); kk=float(sys.argv[2]); c=float(sys.argv[3])
M=2*N+2
sf=np.ones(M+1,bool)
for p in range(2,int(M**.5)+1): sf[p*p::p*p]=False
L=int(M**.5)+2
mu=np.ones(L,int); om=np.zeros(L,int)
for p in range(2,L):
    if all(p%q for q in range(2,int(p**.5)+1)): mu[p::p]*=-1; mu[p*p::p*p]=0; om[p::p]+=1
V=np.array([x for x in range(1,N+1) if x%4==1 and sf[x]]); n=len(V)
K=kk*N**(1/3); es=[e for e in range(1,int(K)+1,2) if mu[e]!=0]
D=np.abs(V[:,None]-V[None,:]); T=np.zeros((n,n),np.float32)
for e in es: T+=np.float32(c**om[e])*(D%(e*e)==0)
del D
F=(sf[V[:,None]+V[None,:]]*T).astype(np.float64); del T
np.fill_diagonal(F,0)
w,U=sla.eigsh(F,k=6,which='SA'); print("bottom eigs",np.round(w,2))
x=U[:,0]
alt=np.where(((V-1)//4)%2==0,1.0,-1.0)/np.sqrt(n)
print("overlap^2 with alternating:",round((x@alt)**2,3))
# 2-adic: overlap with all characters mod 2^k on (V-1)/4
for k in [1,2,3,4,5]:
    Lk=2**k; idx=((V-1)//4)%Lk
    en=sum(abs(np.sum(x*np.exp(2j*np.pi*idx*b/Lk)))**2 for b in range(Lk))/Lk
    print(f"  energy in functions of (v-1)/4 mod {Lk}: {en:.3f}")
# odd q: energy in class functions mod q^2 (fraction of ||x||^2 captured by projection onto class-constant functions)
res=[]
for q in [3,5,7,9,11,13,15,17,19,21,23,25,29,31,37,41,43,47,53]:
    Q=q*q; r=V%Q; cap=0.0
    for cc in np.unique(r):
        s=x[r==cc]; cap+=s.sum()**2/len(s)
    res.append((q,round(cap,3)))
print("class-function capture (random ~ #classes/n):",res)
# vertex localization
print("IPR*n:",round(np.sum(x**4)*n,2), " position corr:",round(np.corrcoef(np.abs(x),V)[0,1],3))
