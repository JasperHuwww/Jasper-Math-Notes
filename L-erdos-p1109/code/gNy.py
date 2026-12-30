# lower bounds for g(N,y) = max over antipodal-free halves H_p (odd p<=y) of #{n<=N: n=1 mod 4, n mod p^2 in H_p, 2n sqfree at p<=y}
import sys, random
N=int(sys.argv[1]); ys=[int(a) for a in sys.argv[2:]]
def primes(n): return [i for i in range(3,n+1) if all(i%q for q in range(2,int(i**.5)+1))]
base=[n for n in range(1,N+1,4)]
for y in ys:
    P=primes(y); best=0
    for restart in range(3):
        random.seed(restart)
        H={p:{} for p in P}
        for p in P:
            q=p*p
            for r in range(1,q):
                if r<q-r: s=random.random()<0.5; H[p][r]=s; H[p][q-r]=not s
            H[p][0]=False
        def alive(n,skip=None):
            return all(H[p][n%(p*p)] for p in P if p!=skip)
        for it in range(8):
            changed=False
            for p in P:
                q=p*p; cnt=[0]*q
                for n in base:
                    if alive(n,p): cnt[n%q]+=1
                for r in range(1,q):
                    if r<q-r:
                        s = cnt[r]>=cnt[q-r]
                        if H[p][r]!=s: changed=True
                        H[p][r]=s; H[p][q-r]=not s
            if not changed: break
        c=sum(1 for n in base if alive(n)); best=max(best,c)
    prodp2=1
    for p in P: prodp2*=p*p
    print(f"N={N} y={y}: g_lower={best}   (N/4)*2^-pi = {N/4/2**len(P):.1f}   prod p^2 / N = {prodp2/N:.3g}",flush=True)
