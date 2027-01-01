"""Direct tests for the maximal independent family partition and mixed forest."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from check_old_nonmerger import comps
from check_depth_arrows import DSU,closure

rng=Random(1503)
stats=Counter()


def subfamilies(B):
    for j in range(2,len(B)+1):
        for I in combinations(sorted(B),j):
            yield frozenset(I)


def inspect(H,t,planted=False):
    ell=len(H[0])-t
    def support(B):
        return set().union(*(H[i] for i in B))
    def tight(B):
        s=len(support(B))-ell*len(B)-t-1
        assert s>=0
        return s==0
    assert all(len(B)==t+ell for B in H)
    assert all(len(B&C)<t for B,C in combinations(H,2))
    if planted:
        assert all(tight(I) in (True,False) for I in subfamilies(range(len(H))))
    parts=comps(H,t,range(len(H)))
    label={a:j for j,(A,K,F) in enumerate(parts) for a in A}
    active={x:j for j,(A,K,F) in enumerate(parts) for x in F}
    assert len(active)==sum(len(F) for A,K,F in parts)
    roots=[closure(H,t,next(iter(A))) for A,K,F in parts]
    assert len(set(roots))==len(parts)
    g=DSU()
    num=Counter()
    for j,(A,K,F) in enumerate(parts):
        assert all(closure(H,t,a)==roots[j] for a in A)
        assert tight(K)
        assert len(F)==2*ell*len(A)+len(K)
        flags={(i,z) for i in K for z in support(K)-H[i]}
        blocked=set()
        members=[]
        indep=[]
        for S in subfamilies(K):
            if not tight(S):
                continue
            if any(set(a)<=S for a in A):
                members.append(S)
            else:
                indep.append(S)
        maximal=[I for I in indep if not any(I<B for B in indep)]
        for I in maximal:
            W=support(I)
            assert all(len(W&H[i])<t for i in K-I)
            lost={(i,z) for i in I for z in W-H[i]}
            assert not (lost & (F|blocked))
            blocked.update(lost)
            seeds=[a for a in label if set(a)<=I and I<=closure(H,t,a)]
            target,={label[a] for a in seeds}
            assert roots[target]&K==I and roots[target]<roots[j]
            assert g.join(j,target)
            stats['internal']+=1
            stats['internal size > 2']+=int(len(I)>2)
            num[j]+=1
        available=flags-blocked-F
        assert len(available)+sum(len(I)*(ell*(len(I)-1)+1) for I in maximal)==ell*(len(K)*(len(K)-1)-2*len(A))
        full={(i,z) for i in K for h in K if len(H[i]&H[h])==t-1 for z in H[h]-H[i]}
        bans={(i,z) for I in indep for i in I for z in support(I)-H[i]}
        assert flags-full-bans==available
        for S in members:
            # Local independence suffices on any short certificate.
            local={(i,z) for I in indep if I<=S for i in I for z in support(I)-H[i]}
            opts={(i,z) for i in S for z in support(S)-H[i]}-full
            assert opts-local==opts&available
            stats['short supports']+=1
        for key in available:
            if key in active:
                target=active[key]
                assert roots[target]<roots[j]
                assert roots[target]&K=={key[0]}
                stats['supplied']+=1
                num[j]+=1
            else:
                target=key
                if target in g.p:
                    stats['duplicate unused']+=1
                    num[j]+=1
                stats['unused']+=1
            assert g.join(j,target)
        stats['components']+=1
    stats['hosts']+=1
    stats['branching hosts']+=int(max(num.values(),default=0)>=2)


def extension(H,t,l):
    return [set(e)|set(range(100,98+t))|set(range(150+i*l,150+i*l+l-1)) for i,e in enumerate(H)]


def plant():
    for t in range(2,7):
        for l in range(1,4):
            H=[(0,1,2)]
            for i in range(3):
                x,y,w=range(3+3*i,6+3*i)
                H.extend([(0,x,y),(1,x,w),(y,w,20)])
            before=stats['duplicate unused']
            inspect(extension(H,t,l),t,True)
            assert stats['duplicate unused']>=before+2
            before=stats['supplied']
            inspect(extension(H+[(2,20,21)],t,l),t,True)
            assert stats['supplied']>=before+3
            # One triangle with three arms. Its arms form an independent tight triple.
            H=[(0,1,2),(0,3,4),(1,3,5),(2,4,6),(4,5,7),(2,5,8)]
            before=stats['internal size > 2']
            inspect(extension(H,t,l),t,True)
            assert stats['internal size > 2']>before


def random_cases():
    for t in range(2,7):
        for l in range(1,4):
            for rep in range(18):
                H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
                while len(H)<11:
                    V=sorted(set().union(*H))
                    used={frozenset(P) for B in H for P in combinations(B,t)}
                    options=[]
                    for trial in range(40):
                        B=rng.choice(H)
                        if trial%4:
                            T=set(rng.sample(sorted(B),t-1))|{rng.choice(V)}
                        else:
                            T=set(rng.sample(V,t))
                        if len(T)!=t or T in used:
                            continue
                        effort=sum(len(T&C)==t-1 for C in H)
                        options.append((effort,T))
                    if not options:
                        break
                    T=(max(options,key=lambda x:x[0]) if rep%2 else rng.choice(options))[1]
                    H.append(T|set(range(len(V),len(V)+l)))
                inspect(H,t)


if __name__=='__main__':
    plant()
    random_cases()
    print(dict(stats))
