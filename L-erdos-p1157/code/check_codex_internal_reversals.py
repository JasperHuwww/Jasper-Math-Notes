"""Integer audit for conditional resampling in internal-reversals.md."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd
from random import Random

from check_codex_pivots import partial_latin


def audit(n,E,rng,stats,mode):
    # All list weights have denominator dividing n^3 d.
    d = 1
    for m in range(1,n+1):
        d = d*m//gcd(d,m)
    N=range(n)
    pairs=list(product(N,repeat=2))
    P = {(x,b):z for x,b,z in E}
    T = {(b,z):x for x,b,z in E}
    G = {(x,z) for x,b,z in E}
    if mode==0:
        part = [0]*n
    elif mode==1:
        part = list(range(n))
    else:
        q0 = rng.randint(1,n)
        part = [rng.randrange(q0) for _ in N]
    sizes=Counter(part)
    q=len(sizes)
    # W is constant on each class and V is allowed to be a small perturbation.
    base = Counter((part[x],z) for x,z in G)
    W = {(x,z): base[part[x],z]*(d//sizes[part[x]]) for x,z in pairs}
    V = dict(W)
    if mode==2:
        for x,z in pairs:
            if rng.randrange(5)==0:
                V[x,z]=rng.randint(0,d)
    eta=rng.choice((2,4,8,16,32))
    xi=rng.choice((2,4,8,16,32))
    # eta and xi encode reciprocals.
    S=K=retained=sample=sample2=sampleV=0
    Y={(x,z):b for x,b,z in E}
    common=distinct=0
    atom=Counter()
    for p,t in pairs:
        C=defaultdict(list)
        for b in N:
            if (p,b) in P and (b,t) in T:
                x,z=T[b,t],P[p,b]
                C[part[x]].append((x,z))
                S+=W[x,z]
        all_items = sum(C.values(),[])
        K+=sum(V[x,w]*V[y,z] for (x,z),(y,w) in product(all_items,repeat=2))
        for (x,z),(y,w) in product(all_items,repeat=2):
            if (x,w) in G and (y,z) in G:
                k,l=Y[x,w],Y[y,z]
                common+=int(k==l)
                b,s=Y[x,t],Y[y,t]
                if b!=s and p not in (x,y) and k!=l:
                    assert len({x,y,p})==len({z,w,t})==3 and len({b,s,k,l})==4
                    distinct+=1
        for c,A in C.items():
            l=len(A)
            if sizes[c]*q*xi<n or l*eta<sizes[c]:
                continue
            weight=d//l
            s=sum(W[a] for a in A)
            retained+=s
            sample2+=weight*s*s
            for (x,z),(y,w) in product(A,repeat=2):
                atom[x,w]+=weight
                sample+=weight*W[x,w]*W[y,z]
                sampleV+=weight*V[x,w]*V[y,z]
                stats["sampled pairs"]+=1
                stats["off-diagonal pairs"]+=int(x!=y)
    assert S==sum(W[x,z] for x,b,t in E for z in N if (b,z) in T)
    assert sample==sample2
    assert (S-retained)*eta*xi<=n**3*d*(eta+xi)
    assert retained**2*d<=n**3*sample
    assert max(atom.values(),default=0)<=eta*n*d
    assert abs(sampleV-sample)<=2*eta*n*d*d*sum(abs(V[a]-W[a]) for a in pairs)
    assert sampleV*n<=K*d*q*eta*xi
    assert sum(atom.values())<=n**3*d
    err=sum(abs(V[a]-W[a]) for a in pairs)
    bracket=max(0,S*eta*xi-n**3*d*(eta+xi))**2-2*eta*err*d*n**4*(eta*xi)**2
    assert bracket<=K*q*n*n*(eta*xi)**3
    stats["positive brackets"]+=int(bracket>0)
    stats["nontrivial perturbations"]+=int(err!=0)
    Gamma=defaultdict(set)
    for t in N:
        B=[(x,b) for x,b in pairs if P.get((x,b))==t]
        for (x,b),(y,s) in product(B,repeat=2):
            Gamma[y,b].add((x,s))
    tr2=sum(map(len,Gamma.values()))
    tr3=sum(len(Gamma[u]&Gamma[v]) for u in Gamma for v in Gamma[u])
    tr4=sum(len(s&t)**2 for s in Gamma.values() for t in Gamma.values())
    assert common==tr3 and tr3**2<=tr2*tr4 and tr2<=n**3
    stats["three-step walks"]+=common
    stats["ten-point records"]+=distinct
    stats["systems"]+=1

if __name__=="__main__":
    rng=Random(1157214)
    stats=Counter()
    for n in (1,2,3):
        for j,E in enumerate(partial_latin(n)):
            audit(n,E,rng,stats,j%3)
    for n in (4,5,7,8,11,16):
        for j in range(24):
            E=[(x,i,x^i if n in (4,8,16) else (x+i)%n)
               for x,i in product(range(n),repeat=2) if j<3 or rng.random()<.8]
            audit(n,E,rng,stats,j%3)
    # The abelian hosts always reuse the extra label.
    assert stats["ten-point records"]==0
    for m in (3,4,5,6):
        n=2*m
        def mul(x,y):
            return ((x+y) % m if x<m else (x-y) % m)+m*((x//m)^(y//m))
        for j in range(6):
            E=[(x,i,mul(x,i)) for x,i in product(range(n),repeat=2)
               if j==0 or rng.random()<.78]
            audit(n,E,rng,stats,j%3)
    assert stats["ten-point records"]>0
    print(dict(stats))

