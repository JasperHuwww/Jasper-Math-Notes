import sys
sys.setrecursionlimit(10000)
def sqfree(n):
    p=2
    while p*p<=n:
        if n%(p*p)==0: return False
        p+=1
    return True
N=int(sys.argv[1]); cls=int(sys.argv[2])
V=[a for a in range(1,N+1) if sqfree(2*a) and a%4==cls]
adj={a:set(b for b in V if b!=a and sqfree(a+b)) for a in V}
best=[]
def bk(R,P,X):
    global best
    if not P and not X:
        if len(R)>len(best): best=R[:]; print(len(best),sorted(best),flush=True)
        return
    if len(R)+len(P)<=len(best): return
    u=max(P|X,key=lambda v:len(adj[v]&P))
    for v in list(P-adj[u]):
        bk(R+[v],P&adj[v],X&adj[v]); P=P-{v}; X=X|{v}
bk([],set(V),set())
print("FINAL",len(best),sorted(best))
