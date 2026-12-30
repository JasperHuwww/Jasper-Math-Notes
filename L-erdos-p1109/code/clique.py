import sys, itertools
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
def solve(N):
    V=[a for a in range(1,N+1) if sqfree(2*a)]
    adj={a:set(b for b in V if b!=a and sqfree(a+b)) for a in V}
    best=[]
    # Bron–Kerbosch with pivot
    def bk(R,P,X):
        nonlocal best
        if not P and not X:
            if len(R)>len(best): best=R[:]
            return
        if len(R)+len(P)<=len(best): return
        u=max(P|X,key=lambda v:len(adj[v]&P))
        for v in list(P-adj[u]):
            bk(R+[v],P&adj[v],X&adj[v]); P=P-{v}; X=X|{v}
    bk([],set(V),set())
    return sorted(best)
for N in [int(x) for x in sys.argv[1:]]:
    A=solve(N); S=set(a+b for a in A for b in A)
    print(N,len(A),A,"|A+A|=",len(S),"ratio",round(len(S)/len(A),2),"max Sidon-size sums",len(A)*(len(A)+1)//2)
