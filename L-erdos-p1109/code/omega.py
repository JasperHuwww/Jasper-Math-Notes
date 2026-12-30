import sys
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
def maxclique(V,adj):
    best=[]
    def bk(R,P,X):
        nonlocal best
        if not P and not X:
            if len(R)>len(best): best=R[:]
            return
        if len(R)+len(P)<=len(best): return
        u=max(P|X,key=lambda v:len(adj[v]&P))
        for v in list(P-adj[u]):
            bk(R+[v],P&adj[v],X&adj[v]); P=P-{v}; X=X|{v}
    bk([],set(V),set()); return sorted(best)
for N in [int(a) for a in sys.argv[1:]]:
    V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==1]
    adj={a:set(b for b in V if b!=a and not sqfree(a+b)) for a in V}
    C=maxclique(V,adj)
    print(N,len(C),C,[ (a+b) for a in C[:3] for b in C[:3] if a<b])
