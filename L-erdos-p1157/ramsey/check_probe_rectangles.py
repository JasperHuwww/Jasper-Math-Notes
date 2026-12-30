"""Check the finite identities and permitted mask dependencies for probe-rectangles."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from random import Random


def scopes(stats):
    # A position is allowed to see both inputs. A mask using the test
    # must omit at least one of the inputs after the freezing step.
    def insert(inputs, test, fixed, masks):
        free=set(inputs+test)
        assert len(free)==3 and fixed not in free
        for mask in masks.split():
            assert set(mask)<=free|{fixed}
            assert not free<=set(mask)
            stats["legal faces"]+=1
    insert("ib","s","a","abi abs is")
    insert("as","i","b","abs abi bis is")
    insert("iw","a","s","ai aw")
    insert("is","b","a","ai ais aib abs")
    insert("ib","s","a","abs ais ib")
    insert("ib","a","s","abs ais ibs")
    assert set("asi")<=set("absi")  # g(i,c) is not covered after freezing b.
    for h in range(1,7):
        for k in range(1,7):
            for left in range(h):
                for right in range(k):
                    for i in range(h):
                        for j in range(k):
                            if (left,right)!=(i,j):
                                assert int(left==i)+int(right==j)<=1
                                stats["other slots"]+=1


def board(n,P,rng,stats):
    stats["boards"]+=1
    H={(b,t):i for (i,b),t in P.items()}
    G={(i,t):b for (i,b),t in P.items()}
    assert len(P)==len(G)==len(H)
    I=range(n)
    g=lambda i,t:2*int((i,t) in G)-1
    T={}
    lists=defaultdict(list)
    for (r,b),t in P.items():
        for s in I:
            if (s,t) not in H or (r,s) not in P:
                continue
            a,c=H[s,t],P[r,s]
            if (a,b) in P or (b,c) in H or (a,c) in G:
                continue
            assert (a,b,s) not in T
            T[a,b,s]=(t,r,c,rng.randint(1,7))
            lists[b,s].append((a,t,r,c))
    for a in I:
        left=[[0,0,0,0] for _ in I]
        right=[[0,0,0,0] for _ in I]
        for b in I:
            for i in I:
                if (i,b) not in P:
                    continue
                z=P[i,b]
                for s in I:
                    if (a,b,s) not in T:
                        continue
                    t,r,c,R0=T[a,b,s]
                    f=2*int((i,s) in P)-1
                    h=2*int((s,z) in H)-1
                    for j,sg in enumerate([-1,1]):
                        X=f if g(i,t)==sg else h
                        left[z][j]+=R0*X
                        left[z][j+2]+=R0*(f+h)//2
                        if f!=h:
                            right[z][2*j+int(X>0)]+=R0
                        stats["baseline entries"]+=1
        for z in I:
            for j in [0,1]:
                minus,plus=right[z][2*j:2*j+2]
                assert abs(left[z][j]-left[z][j+2])==plus+minus-2*min(minus,plus)
                stats["baseline sums"]+=1
    actual=set()
    for (b,s),records in lists.items():
        for a,t,r,c in records:
            for k,u,i,w in lists.get((s,b),[]):
                assert (a,i,b,s) not in actual
                actual.add((a,i,b,s))
                assert (a,b) not in P and (s,w) not in H
                assert (b,t) in H and (b,u) in H and u==P[i,s]
                assert P[a,s]==t and w==P[i,b]
                stats["exact pairs"]+=1
                stats["sign flip errors"]+=int(g(a,u)!=-g(i,t))
    enlarged=set()
    for (a,s),t in P.items():
        for b in I:
            if (a,b) in P or (b,t) not in H:
                continue
            for i in I:
                if (i,b) not in P or (i,s) not in P:
                    continue
                u=P[i,s]
                if (b,u) not in H:
                    continue
                w=P[i,b]
                enlarged.add((a,i,b,s))
                if (a,i,b,s) in actual:
                    continue
                r,k=H[b,t],H[b,u]
                assert ((r,s) not in P or (b,P[r,s]) in H or (a,P[r,s]) in G
                        or (s,w) in H or (k,s) in P or (k,w) in G)
                stats["reconstruction errors"]+=1
    assert actual<=enlarged
    stats["enlarged"]+=len(enlarged)


def branch(rng,stats):
    g=R(".013")
    for j in range(1500):
        a=R(rng.randrange(14,51),1000)
        n=2*rng.randint(1,12)
        nu=sorted(R(rng.randint(-100,100),100) for _ in range(n))
        xi=rng.choice([nu[n//2-1],nu[n//2]])
        V=[abs(t-xi) for t in nu]
        p=[(1-(-1 if i<n//2 else 1)*t)/2 for i,t in enumerate(nu)]
        cost=[min(x,y) for x,y in zip(V,p)]
        v=sum(V)/n
        m0=sum(cost)/n
        m=min(m0,g)
        M=[z*min(1,g/m0) if m0 else R(0) for z in cost]
        N=[(x-y)*(min(v,a)-m)/(v-m) if v!=m else R(0) for x,y in zip(V,M)]
        assert sum(M)/n==m and sum(N)/n==min(v,a)-m
        for x,y,z,t in zip(V,M,N,p):
            assert y<=t and 0<=z<=x-y<=2
        assert max(0,a-v)+sum(N)/n==a-m>=a-g
        X,Y,U=[R(rng.randint(0,20),20) for _ in range(3)]
        U*=X
        delta=R(rng.randint(0,20),20)*X
        bill=m*(X-2*U)+sum(N)/n*(X-delta)+(v-m-sum(N)/n)*Y
        bound=a*X+max(0,v-a)*Y-2*m*U
        assert bound-bill==max(0,a-v)*X+sum(N)/n*delta
        assert bound-bill>=(a-g)*delta
        d=a-g
        ell=d/101
        eps=d*ell/101
        assert d-eps-14*ell-2*eps/ell>d/2
        stats["charge identities"]+=1


if __name__=="__main__":
    rng=Random(1157524)
    stats=Counter()
    scopes(stats)
    branch(rng,stats)
    for n in range(5,16):
        I=range(n)
        for _ in range(10):
            X,Y,Z=[rng.sample(list(I),n) for k in range(3)]
            P={(i,b):Z[(X[i]+Y[b])%n] for i in I for b in I if rng.randrange(2)}
            board(n,P,rng,stats)
    assert stats["exact pairs"]+stats["reconstruction errors"]==stats["enlarged"]
    print(dict(stats))
