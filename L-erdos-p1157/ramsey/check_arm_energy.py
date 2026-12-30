"""Finite checks for arm-energy.md. No asymptotic or formal verification."""
from collections import Counter
from itertools import permutations, product
from math import sqrt
from random import Random

from check_paired_arm_tables import chars, mean_product

TOL=1e-8


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def norm(A):
    return sqrt(sum(dot(r,r) for r in A))/len(A)


def basis(rng,n):
    M=[]
    while len(M)<n:
        v=[rng.uniform(-1,1) for _ in range(n)]
        for _ in range(2):
            for u in M:
                w=dot(v,u)
                v=[a-w*b for a,b in zip(v,u)]
        d=sqrt(dot(v,v))
        if d>.001:
            M.append([x/d for x in v])
    for i,j in product(range(n),repeat=2):
        assert abs(dot(M[i],M[j])-int(i==j))<TOL
    return M


def spectral(n,rng,bounded):
    N=range(n)
    U=basis(rng,n)
    V=basis(rng,n)
    sig=sorted([rng.random() for _ in N],reverse=True)
    def part(indices):
        return [[n*sum(sig[k]*U[k][i]*V[k][j] for k in indices) for j in N] for i in N]
    B=part(N)
    m=max(sqrt(dot(r,r)/n) for r in B+list(zip(*B)))
    if bounded:
        m=max(m,max(abs(x) for r in B for x in r))
    sig[:]=[x/m for x in sig]
    assert abs(norm(part(N))**2-dot(sig,sig))<TOL
    return part,sig


def rectangles(n,D):
    M=Counter()
    for (y,z),(u,v) in product(D,repeat=2):
        if (y,v) in D and (u,z) in D:
            M[D[y,z],D[y,v],D[u,z],D[u,v]]+=1
    assert max(M.values(),default=0)<=n
    return M


def abs_scores(n,D,B,W,Z):
    return {(y,z):abs(sum(a*b*c for a,b,c in zip(B[x],W[y],Z[z]))/n)
            for (y,z),x in D.items()}


def inequality(n,D,M,B,W,Z,stats):
    N=range(n)
    assert all(dot(c,c)<=n+TOL for c in zip(*B))
    vals=abs_scores(n,D,B,W,Z)
    rho=sum(vals.values())/n**2
    R=sum(w*w for w in M.values())/n**4
    vals4={a:mean_product([B[x] for x in a]) for a in product(N,repeat=4)}
    middle=sum(w*abs(vals4[a]) for a,w in M.items())/n**4
    L=sum(x*x for x in vals4.values())/n**4
    columns=list(zip(*B))
    cov=[dot(x,y)/n for x,y in product(columns,repeat=2)]
    D4=sum(u*u for u in cov)/n**2
    assert abs(L-sum(u**4 for u in cov)/n**2)<TOL
    assert rho**4<=middle+TOL and middle**2<=R*L+TOL and L<=D4+TOL
    assert rho**8<=R*D4+TOL
    stats["chain"]+=1
    stats["unbounded"]+=int(max(abs(x) for r in B for x in r)>1+TOL)
    stats["equality"]+=int(rho>.01 and abs(rho**8-R*D4)<TOL)
    return rho,D4


def band_check(n,D,part,sig,rng,stats):
    N=range(n)
    W,_=spectral(n,rng,True)
    Z,_=spectral(n,rng,True)
    slots=list(N)
    rng.shuffle(slots)
    active=[rng.random()<.78 for _ in N]
    def inject(A):
        return [[A[y][slots[p]]*active[p] for p in N] for y in N]
    for i in range(n.bit_length()):
        j=2**i
        B=part(range(j-1,min(n,2*j-1)))
        U=inject(W(N))
        V=inject(Z(N))
        scores=abs_scores(n,D,B,U,V)
        for H in range(n.bit_length()):
            bits=[k for k in N if abs((k+1).bit_length()-1-i)<=H]
            Ut=inject(W(bits))
            Vt=inject(Z(bits))
            ul=inject(W([k for k in N if (k+1).bit_length()-1<i-H]))
            uh=inject(W([k for k in N if (k+1).bit_length()-1>i+H]))
            vl=inject(Z([k for k in N if (k+1).bit_length()-1<i-H]))
            vh=inject(Z([k for k in N if (k+1).bit_length()-1>i+H]))
            terms=[(ul,V),(uh,V),(Ut,vl),(Ut,vh)]
            err=0
            for A,C in terms:
                loss=sum(abs_scores(n,D,B,A,C).values())/n**2
                assert loss<=2**(-H/2)+TOL
                err+=loss
                stats["truncation"]+=1
            near=abs_scores(n,D,B,Ut,Vt)
            assert sum(abs(scores[k]-near[k]) for k in D)/n**2<=err+TOL
        for a in [0,1,2]:
            I={j for j in N if rng.random()<.5}
            sub=sum(v for (y,z),v in scores.items() if (D[y,z],y,z)[a] in I)
            A=(B,U,V)[a]
            assert sub<=sum(abs(x) for k in I for x in A[k])+TOL
            stats["row_masks"]+=1
        L=.6
        clipped=[[max(-L,min(L,x)) for x in r] for r in B]
        err=sum(abs_scores(n,D,[[a-b for a,b in zip(x,y)] for x,y in zip(B,clipped)],U,V).values())/n**2
        assert err<=1/L+TOL
        stats["clip"]+=1


def main():
    stats=Counter()
    rng=Random(1157417)
    for n in range(3,8):
        N=range(n)
        for rep in range(5):
            perms=[rng.sample(list(N),n) for _ in range(3)]
            E=[(perms[0][i],perms[1][j],perms[2][(i+j)%n])
               for i,j in product(N,repeat=2) if rng.random()<1-.18*rep]
            counts=set()
            for order in permutations(N[:3]):
                D={(e[order[0]],e[order[1]]):e[order[2]] for e in E}
                M=rectangles(n,D)
                Rraw=sum(w*w for w in M.values())
                counts.add(Rraw)
                stats["orientations"]+=1
                stats["rectangles"]+=sum(M.values())
                d=max(1,(Rraw+n**4-1)//n**4)
                W,Z=([[rng.choice((-1,1)) for _ in N] for _ in N] for _ in range(2))
                part,sig=spectral(n,rng,True)
                B=part(N)
                rho,D4=inequality(n,D,M,B,W,Z,stats)
                assert abs(D4-sum(x**4 for x in sig))<TOL
                assert (rho/2)**8<=dot(sig[:d],sig[:d])+TOL
                for l in sorted({1,d,n//2,n}):
                    tail=part(range(l,n))
                    eta,t4=inequality(n,D,M,tail,W,Z,stats)
                    h=dot(sig[:l],sig[:l])
                    assert t4<=h/l+TOL
                    assert rho<=sqrt(h)+eta+TOL
                    assert eta**8<=Rraw/n**4*h/l+TOL
                    assert all(dot(r,r)<=n+TOL for r in tail)
                    stats["rank"]+=1
                large,_=spectral(n,rng,False)
                inequality(n,D,M,large(N),W,Z,stats)
                band_check(n,D,part,sig,rng,stats)
            assert len(counts)==1
            stats["boards"]+=1
    for n in (2,4,8):
        D={(y,z):y^z for y,z in product(range(n),repeat=2)}
        B=chars(n)
        M=rectangles(n,D)
        rho,D4=inequality(n,D,M,B,B,B,stats)
        assert rho==1 and D4==1/n and sum(w*w for w in M.values())==n**5
    print(stats)


if __name__=="__main__":
    main()
