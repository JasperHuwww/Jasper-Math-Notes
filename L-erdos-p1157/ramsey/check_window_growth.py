"""Direct tests of row covers, new requests and complete short-window charges."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from check_old_nonmerger import comps
from check_forest_tail import bad

stats=Counter()
rng=Random(1508)


class Family:
    def __init__(self,H,t):
        self.H=H
        self.t=t
        self.l=len(H[0])-t
        self.n=len(H)
        self.index=set(range(self.n))
        self.A,self.K,self.F=next(c for c in comps(H,t,self.index) if (0,1) in c[0])
        assert self.K==self.index
        self.nb=[{i if j==v else j for i,j in self.A if v in (i,j)} for v in range(self.n)]
        self.tight={}
        self.absent=[]
        for j in range(2,self.n+1):
            for sub in combinations(range(self.n),j):
                W=self.support(sub)
                assert len(W)>=self.l*j+t+1
                if len(W)>self.l*j+t+1:
                    continue
                X=frozenset(sub)
                if self.A.intersection(combinations(sub,2)):
                    self.tight[X]=W
                else:
                    self.absent.append(X)
        self.maximal=[I for I in self.absent if not any(I<J for J in self.absent)]
        self.W=self.support(self.index)
        self.ban={(i,z) for I in self.absent for i in I for z in self.support(I)-H[i]}
        self.R={(i,z) for i in self.index for z in self.W-H[i]}-self.F-self.ban

    def support(self,I):
        return set().union(*(self.H[i] for i in I))

    def status(self,w):
        count=0
        for I in self.maximal:
            count+=any(len(S&I)>=2 and 2*len(S-I)<=self.n-len(I)+1 for S in self.tight)
        active=set()
        for S,W in self.tight.items():
            if len(S)<=w:
                active.update((i,x) for i in S for x in W-self.H[i] if (i,x) in self.R)
        return len(active)+count

    def inspect(self):
        H=self.H
        k=self.t
        s=self.l+1
        for d in self.index:
            S=self.nb[d]
            classes={i:I for I in self.maximal if d in I for i in I if i!=d}
            W=set(classes)
            Y=self.index-W-S-{d}
            assert not W&S
            e=defaultdict(set)
            f=defaultdict(set)
            for x in W:
                block=H[x]
                private=block-H[d]
                assert any(private&H[y] for y in Y)
                other=self.nb[x]-Y
                assert len(other)<=self.l*len(self.nb[x]&Y)+1
                for v in other:
                    assert H[x]&H[v]==block&H[d]==H[v]&H[d]
                if not self.nb[x]&Y:
                    stats['leaves']+=1
                    g,=other
                    y=next(y for y in self.nb[g]&Y if (H[y]&private))
                    f[y].add(x)
                    assert H[y]&private and len(H[y]&block)<=k-2
                    if s==2:
                        assert H[g]-H[d]<=H[y]
                else:
                    for y in self.nb[x]&Y:
                        e[y].add(x)
            for y in Y:
                assert len(e[y])<=2*(s+1)
                if k==4 and s==2 and d==self.n-1:
                    u=len(H[y]&H[d])
                    assert u<=2
                    assert len(e[y])+len(f[y])<=6
                    stats['largest charge']=max(stats['largest charge'],len(e[y])+len(f[y]))
            if d==self.n-1 and self.n>2:
                fresh=H[d]-self.support(self.index-{d})
                assert len(fresh)==self.l
                assert all(((i,z) in self.R)==(i in Y) for i in self.index-{d} for z in fresh)
                if k==4 and s==2:
                    assert len(W)<=6*len(Y)
                    if len(Y)==1:
                        assert len(W)<=3
                        stats['one free']=max(stats['one free'],len(W))
            stats['rows']+=1


def trial(t,l,j,n=10):
    H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
    old=Family(H[:],t)
    while len(H)<n:
        used={frozenset(X) for B in H for X in combinations(B,t)}
        candidates=sorted({frozenset(X)|{z} for i,z in old.F for X in combinations(H[i],t-1)}-used,key=sorted)
        if not candidates:
            break
        if j%4:
            marks=[]
            for T in rng.sample(candidates,min(len(candidates),100)):
                score=sum(T<=old.support(I) for I in old.maximal)
                lose=sum(len(T-H[i])==1 and z in T for i,z in old.R)
                hits=sum(len(T-H[i])==1 and z in T for i,z in old.F)
                marks.append(((score,lose,hits) if j%4==1 else (lose,score,hits) if j%4==2 else (hits,score,lose),T))
            T=max(marks,key=lambda x:x[0])[1]
        else:
            T=rng.choice(candidates)
        H.append(set(T)|set(range(len(old.W),len(old.W)+l)))
        old=Family(H[:],t)
    return H


def test(H,t):
    n=len(H)
    allp={j:Family(H[:j],t) for j in range(2,n+1)}
    K=allp[n]
    for P in allp.values():
        P.inspect()
    z=K.status((n+2)//2)
    for w in range(3,(n+1)//2+1):
        p=allp[w]
        credit=len(p.R)+len(p.maximal)
        for j in range(w+1,n+1):
            P=allp[j]
            i=j-1
            fresh=H[i]-allp[i].W
            visible=set()
            for S in P.tight:
                if len(S)!=w or i not in S or S-{i} not in P.tight:
                    continue
                group=set().union(*(I for I in P.absent if I<=S and i in I))
                free=S-{i}-P.nb[i]-group
                visible.update(free)
                assert all((v,x) in P.R for v in free for x in fresh)
                stats['windows']+=1
            assert any(len(S)==w and i in S and S-{i} in P.tight for S in P.tight)
            credit+=len(visible)*len(fresh)
        assert z>=credit-bad(n-w,n+3-2*w)
        stats['scores']+=1
    stats['growths']+=1


if __name__=='__main__':
    for t in range(2,7):
        for l in range(1,4):
            for j in range(8):
                test(trial(t,l,j),t)
    for j in range(32):
        test(trial(4,1,j,11),4)
    print(dict(stats))
