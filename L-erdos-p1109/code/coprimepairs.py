import sys, itertools, random
q=int(sys.argv[1]); m=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'exact'
def trim(a):
    a=list(a)
    while a and a[-1]%q==0: a.pop()
    return a
def pmod(a,b):
    a=trim(a); b=trim(b); inv=pow(b[-1],q-2,q)
    while len(a)>=len(b):
        c=a[-1]*inv%q; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]=(a[s+i]-c*b[i])%q
        a=trim(a)
    return a
def gcd_is_unit(a,b):
    a=trim(a); b=trim(b)
    if not a and not b: return False
    while b: a,b=b,pmod(a,b)
    return len(a)==1
polys=list(itertools.product(range(q),repeat=m))
V=[(h,k) for h in polys for k in polys]
add=lambda x,y: tuple((i+j)%q for i,j in zip(x,y))
V=[s for s in V if gcd_is_unit(add(s[0],s[0]),add(s[1],s[1]))]
idx={s:i for i,s in enumerate(V)}
adj=[set() for _ in V]
for i,s in enumerate(V):
    for j in range(i+1,len(V)):
        t=V[j]
        if gcd_is_unit(add(s[0],t[0]),add(s[1],t[1])): adj[i].add(j); adj[j].add(i)
print("q",q,"m",m,"|V|",len(V),"M^(1/2)=",q**m,flush=True)
if mode=='exact':
    best=[0]
    def bk(R,P,X):
        if not P and not X:
            best[0]=max(best[0],R); return
        if R+len(P)<=best[0]: return
        u=max(P|X,key=lambda v:len(adj[v]&P))
        for v in list(P-adj[u]):
            bk(R+1,P&adj[v],X&adj[v]); P=P-{v}; X=X|{v}
    bk(0,set(range(len(V))),set()); print("G exact =",best[0])
else:
    rnd=random.Random(1); best=0
    for it in range(int(sys.argv[4])):
        order=list(range(len(V))); rnd.shuffle(order); C=[]; P=set(range(len(V)))
        for v in order:
            if v in P: C.append(v); P&=adj[v]
        best=max(best,len(C))
    print("G greedy >=",best)
