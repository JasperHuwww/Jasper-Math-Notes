# Random greedy on [1,N] with kill rule q^2 | x+a, q in P. Measure alignment of cell sub-patterns with global pattern.
import sys, numpy as np
N=int(sys.argv[1]); qlo=int(sys.argv[2]); qhi=int(sys.argv[3]); seed=int(sys.argv[4]); q1=int(sys.argv[5]); q2=int(sys.argv[6])
rng=np.random.default_rng(seed)
def primes(a,b): return [p for p in range(max(a,2),b+1) if all(p%d for d in range(2,int(p**.5)+1))]
P=primes(qlo,qhi); Q2=[q*q for q in P]
alive=np.ones(N+1,bool); alive[0]=False
order=rng.permutation(np.arange(1,N+1))
m1,m2=q1*q1,q2*q2
X=np.arange(N+1)
checkpoints=[np.exp(-t) for t in (0.5,1.0,1.5,2.0,2.5,3.0)]; ci=0; picks=0
A2=set()
def measure(tag):
    idx=np.nonzero(alive)[0]; nR=len(idx)
    cnt=np.zeros((m1,m2)); np.add.at(cnt,(idx%m1,idx%m2),1)
    n1=cnt.sum(1); n2=cnt.sum(0); rho2=n2/nR
    good=n1>0
    # expected under product: n1*rho2 ; e_C(c2)=cnt/(n1*rho2)-1 where rho2>0
    live2=rho2>0
    eps=m2*rho2-1
    mu=(rho2*eps)[live2].sum()/rho2[live2].sum(); eps=np.where(live2,eps-mu,0.0)  # centered on live classes
    E=np.where(live2[None,:]&good[:,None], cnt/np.maximum(n1[:,None]*rho2[None,:],1e-12)-1,0.0)
    w=rho2  # weights
    T=(E*(w*eps)[None,:]).sum(1)[good]          # tested statistic per cell (weighted by rho2)
    diag=((E**2)*((w*eps)**2)[None,:]).sum(1)[good]
    # shuffled control: permute live classes of eps
    lv=np.nonzero(live2)[0]; rs=[]
    for _ in range(20):
        perm=np.arange(m2); perm[lv]=rng.permutation(lv)
        rs.append(np.mean(((E*(w*eps)[perm][None,:]).sum(1)[good])**2))
    Ts=np.sqrt(np.mean(rs))
    # immune-fraction deviation per cell: classes c2 in A2 (picked residues); beta_C - beta_R
    imm=np.zeros(m2,bool); imm[list(A2)]=True
    betaC=(cnt[:, imm].sum(1)/np.maximum(n1,1))[good]; betaR=n2[imm].sum()/nR
    # binomial/random prediction for var of betaC: sum over imm of rho_C(c2) fluctuation ~ betaR(1-betaR)/n1 (Poisson)
    predvar=np.mean(betaR*(1-betaR)/n1[good])
    print(f"{tag} |R|/N={nR/N:.3f} picks={picks} nu2={len(A2)}/{m2} mean_cell={nR/m1:.0f} "
          f"align ratio E[T^2]/E[diag]={np.mean(T**2)/np.mean(diag):.2f} shuffled={Ts**2/np.mean(diag):.2f} Ueps={np.mean(eps[live2]**2):.3f} "
          f"var(betaC)/poisson={np.var(betaC)/predvar:.2f} mean(betaC)-betaR={np.mean(betaC)-betaR:+.4f}",flush=True)
for x in order:
    if not alive[x]: continue
    picks+=1; alive[x]=False; A2.add(x%m2)
    for m in Q2:
        r=(-x)%m
        alive[r::m]=False
    if ci<len(checkpoints) and alive.sum()<checkpoints[ci]*N:
        measure(f"t={-np.log(checkpoints[ci]):.1f}"); ci+=1
        if ci==len(checkpoints): break
