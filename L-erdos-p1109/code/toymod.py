import sys, random, math
def primes(n): return [p for p in range(2,n+1) if all(p%q for q in range(2,int(p**.5)+1))]
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def moduli(N,model,seed):
    rnd=random.Random(seed); M=[]
    for p in primes(int(math.isqrt(2*N))):
        if model=="sq" or p<=3: m=p*p
        elif model=='rand': m=rnd.randrange(p*p,2*p*p)
        elif model=='prime':
            while True:
                m=rnd.randrange(p*p,2*p*p)
                if isprime(m): break
        if m<=2*N: M.append(m)
    return M
def alpha(N,M):
    V=[a for a in range(1,N+1) if all((2*a)%m for m in M)]
    adj={a:set(b for b in V if b!=a and all((a+b)%m for m in M)) for a in V}
    best=[0]
    def bk(R,P,X):
        if not P and not X:
            if R>best[0]: best[0]=R
            return
        if R+len(P)<=best[0]: return
        u=max(P|X,key=lambda v:len(adj[v]&P))
        for v in list(P-adj[u]):
            bk(R+1,P&adj[v],X&adj[v]); P=P-{v}; X=X|{v}
    bk(0,set(V),set()); return best[0],len(V)
model=sys.argv[1]
for N in [int(x) for x in sys.argv[2].split(',')]:
    res=[alpha(N,moduli(N,model,s)) for s in range(int(sys.argv[3]))]
    print(model,N,[r[0] for r in res],"|V|",[r[1] for r in res],flush=True)
