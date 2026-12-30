"""Arithmetic research prototype. Python 3, no imports from the workspace.
Inherits H values at weights below 16 from OrbitFlankRules.lean.
This computes exact prefix lengths. The Lean table reuses some longer prefixes.
"""
from collections import deque
from math import gcd,isqrt

def labels(q,a,b,start,cap):
    # All labels are capped. Non-units are forbidden; unit 1 is terminal.
    lab=[cap if gcd(x,q)==1 else 0 for x in range(q)]
    active=deque([(1,start)]+[(x,cap) for x in range(2,q) if lab[x]])
    ct=0
    while active:
        u,c=active.popleft()
        if u!=1 and lab[u]!=c:continue
        d=1+(u==1)
        if c<=0:return None
        while c*d**a<b*cap:
            v=(2*d*u-1)%q
            w=(c*d**a)//b
            ct+=1
            if w<lab[v]:
                if w==0:return None
                lab[v]=w
                if v!=1:active.append((v,w))
            d+=1
    return lab,ct

def verify(q,a,b,start,lab):
    cap=max(lab)
    count=0
    for u,x in enumerate(lab):
        assert (gcd(u,q)==1)==(x>0)
        if not x:continue
        y=x if u!=1 else start
        d=1+(u==1)
        while d**a*y<b*cap:
            assert b*lab[(2*d*u-1)%q]<=d**a*y
            count+=1
            d+=1
    return count

def bound(w,a,b,start,target):
    # Largest length m satisfying beta^m * target <= start*(2^(w+1)-1)^alpha.
    C=start*((2**(w+1)-1)**a)
    m=-1
    while target<=C:
        m+=1
        target*=b
    return max(0,m)

from bisect import bisect_left
def good(n):
    fac=list(range(n+1))
    for p in range(2,isqrt(n)+1):
        if fac[p]==p:
            for a in range(p*p,n+1,p):
                fac[a]=p
    yield 2
    for p in range(3,n+1,2):
        if fac[p]!=p:continue
        d=p-1
        while d>1:
            t=fac[d]
            if pow(2,(p-1)//t,p)==1:break
            while d%t==0:d//=t
        else:yield p
ps=list(good(121547))
bits=[]
pr=1
for p in ps:
    pr*=p
    bits.append(pr.bit_length()-1)
fixed=[0,0,1,2,7,9,9,9,10,16,16,16,26,26,26,26]

# Split at a largest interior run, testing the largest pivot in each applicable band.
def calc(tabs):
    G=[0];H=[0];idx=[0]
    for w in range(1,1111):
        best=(1,0,0)
        for a in range(1,w//2+1):
            b=w-a
            hi=H[a]
            if a>=max([len(t) for t in tabs.values()],default=0):
                best=max(best,(G[a]+G[b]+hi,a,hi))
            else:
                for h,t in sorted(tabs.items(),reverse=True):
                    if a>=len(t):continue
                    if hi>=h:
                        x=min(G[a],t[a]);y=min(G[b],t[b]) if b<len(t) else G[b]
                        if x and y:best=max(best,(x+y+hi,a,hi))
                        hi=h-1
                best=max(best,(G[a]+G[b]+hi,a,hi))
        val=best[0]
        if w<16:tmp=fixed[w]
        else:
            t=bisect_left(bits,val+w+1)
            if t==len(bits): break
            tmp=ps[t]-2
        H.append(tmp)
        G.append(val)
        idx.append(best[1:])
    return G,H,idx

def make():
    records=[(15,3,6,27,2744,8,3,16),(165,2,2,16,4608,11,9,48),
             (2145,2,2,32768,42467328,18,11,540)]
    tabs={}
    for q,a,b,s,c,N,h,R in records:
        lab,_=labels(q,a,b,s,c)
        count=verify(q,a,b,s,lab)
        assert 2**N<=R**2
        caps=[0 if 2**(w+1)<=R else bound(w,a,b,s,lab[1]) for w in range(N)]
        tabs[h]=caps
        print("q, scale, label(1), transitions, M caps",q,s,lab[1],count,caps)
    assert tabs[11][12]==16
    from parity import search
    even,J=search(1,1<<23)
    assert even[0][1]==1<<23 and (1<<16)*even[0][1]>8191**3
    tabs[11][12]=15
    return tabs

def report(tabs):
    G,H,idx=calc(tabs)
    print("first unavailable weight",len(G),G[-1],H[-1],G[-1]+H[-1])
    print("bottleneck",G[-1]+len(G),bits[-1])
    T=[x+y for x,y in zip(G,H)]
    sup=[0]
    for w in range(1,len(G)):
        sup.append(max([T[w]]+[sup[a]+sup[w-a] for a in range(1,w//2+1)]))
    print("superadditive closure",sup[-1],"differences",sum(t!=s for t,s in zip(T,sup)))
    print("monotone",all(G[i]<=G[i+1] and H[i]<=H[i+1] for i in range(len(G)-1)))
    m=(len(G)-1)//2
    print(m,G[m],H[m],G[m]+H[m],sum(1 for p in ps if p<=H[m]+2))
    return G,H,idx

def audit(tabs,G,H):
    # Independent DP by exact path length; nontrivial return to state 1
    # terminates the path. Relies only on residues and actual prices.
    for q,h,n,R in [(15,3,8,16),(165,9,11,48),(2145,11,18,540)]:
        cap=1<<n
        costs={1:1}
        ret=[]
        while costs:
            follow={}
            for x,r in costs.items():
                lo=1+(x==1)
                # The smallest representative of each d mod q suffices.
                for d in range(lo,min(lo+q,(cap-1)//r+1)):
                    y=(2*d*x-1)%q
                    if gcd(q,y)==1:
                        follow[y]=min(follow.get(y,cap),d*r)
            ret.append(follow.pop(1,cap))
            costs=follow
        assert min(ret)==R
        longest=[max([i+1 for i,c in enumerate(ret) if c<(1<<(w+1))],default=0) for w in range(n)]
        assert all(m<=lim for m,lim in zip(longest,tabs[h]))
        print('independent return DP',q,longest)
    def side(w,h):
        return min([G[w]]+[cs[w] for t,cs in tabs.items() if h>=t and w<len(cs)])
    T=[0]
    for w in range(1,len(G)):
        assert G[w-1]<=G[w] and H[w-1]<=H[w]
        if w>=16:
            i=bisect_left(ps,H[w]+2)
            assert ps[i]==H[w]+2 and bits[i]>=G[w]+w+1
        for a in range(1,w):
            b=w-a
            # For each band the upper endpoint is the only one needed.
            for h in {2,8,10,min(H[a],H[b])}:
                if h<=min(H[a],H[b]):
                    x,y=side(a,h),side(b,h)
                    assert x==0 or y==0 or x+y+h<=G[w]
        T.append(max([G[w]+H[w]]+[T[a]+T[w-a] for a in range(1,w)]))
    print("superadditive closure changes",[(i,T[i],G[i]+H[i]) for i in range(len(G)) if T[i]!=G[i]+H[i]])
    assert len(G)==768 and T[-1]==185043
    assert len(ps)==4288 and bits[-1]==65474
    assert all(all(side(w,h)<=side(w+1,h) for w in range(len(G)-1)) for h in (0,3,9,11))
    print('PASS')

if __name__=="__main__":
    tabs=make()
    G,H,idx=report(tabs)
    audit(tabs,G,H)
