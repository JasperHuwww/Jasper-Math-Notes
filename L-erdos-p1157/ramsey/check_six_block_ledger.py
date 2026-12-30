"""Exhaustive per-host checks of the two main terms of six-block-ledger."""
from collections import Counter,defaultdict
from itertools import combinations,product
from random import Random
from check_steiner_perturbation import indices,binary,affine,bose
from check_steiner_palette import triangle

rng=Random(3115609)
mask_rng=Random(81309)
stats=Counter()


def verify(H):
    indices(H)
    T=sorted(H,key=sorted)
    s=len(T[0])
    tris=set()
    by=defaultdict(list)
    pins=defaultdict(list)
    for X in combinations(T,3):
        if not triangle(X):
            continue
        X=frozenset(X)
        tris.add(X)
        for E in X:
            by[E].append(X)
        for W in product(*(E-set().union(*(X-{E})) for E in X)):
            pins[frozenset(W)].append(X)
    fours=set()
    cores=set()
    for X in combinations(T,4):
        v=len(set().union(*X))
        if v<=4*s-5:
            fours.add(frozenset(X))
            if v==4*s-6:
                cores.add(frozenset(X))
    pp=Counter()
    badp=Counter()
    for W,Xs in pins.items():
        for X,Y in combinations(Xs,2):
            if (set().union(*X)&set().union(*Y))==W:
                assert not X&Y
                pp[X|Y]+=1
            else:
                E=next(E for E in Y-X if len(E&set().union(*X))>=2)
                assert X|{E} in fours
                badp[X|{E}]+=1
    qq=Counter()
    badq=Counter()
    attachments=defaultdict(list)
    graphs=defaultdict(set)
    sources={}
    for Q in cores:
        U=set().union(*Q)
        for E in Q:
            for X in by[E]:
                if all(len(G&U)==1 for G in X-{E}):
                    qq[Q|X]+=1
                    Y=X-{E}
                    graphs[Q].add(Y)
                    sources[Q,Y]=E
                    assert Q&X=={E}
                else:
                    badq[Q]+=1
        for E in T:
            if len(E&U)==1:
                attachments[Q].append(E)
    assert sum(qq.values())+sum(badq.values())==sum(len(by[E]) for Q in cores for E in Q)
    assert all(v==1 for v in pp.values()) and all(v==1 for v in qq.values())
    assert pp.keys().isdisjoint(qq)
    exceptional=Counter()
    found=Counter()
    for X in combinations(T,6):
        if len(set().union(*X))>6*s-9:
            continue
        C=set()
        for Y in combinations(X,3):
            if frozenset(Y) in tris:
                C.update(Y)
        if len(C)<6:
            continue
        X=frozenset(X)
        F=next((frozenset(Y) for Y in combinations(X,4) if frozenset(Y) in fours),None)
        if F is None:
            assert pp[X]==1 and len(set().union(*X))==6*s-9
            found['pin']+=1
        elif X in qq:
            found['core']+=1
        else:
            assert max(len(set().union(*F)&E) for E in X-F)>=2
            exceptional[F]+=1
            found['error']+=1
    assert found['pin']==len(pp) and found['core']==len(qq)
    if not fours:
        assert not badp and not badq and not exceptional
        stats['zero_N']+=1
    for Q,H in graphs.items():
        deg=Counter(B for Y in H for B in Y)
        assert max(deg.values(),default=0)<=4*(s-1)**2
        for F,K in graphs.items():
            if F&Q:
                continue
            for Y in H&K:
                E=sources[Q,Y]
                G=sources[F,Y]
                assert E!=G
                assert any(len(B&(E|G))==2 for B in Y)
                stats['shared_edges']+=1
    for _ in range(50):
        col={E:rng.randrange(2) for E in T}
        sets=[(Q,E) for Q,L in attachments.items() if len({col[B] for B in Q})==1
              for E in L if col[E]==col[next(iter(Q))]]
        n=len({Q for Q,E in sets})
        assert n<=len(sets) and bool(n)==bool(sets)
        stats['real_merges']+=n<len(sets)
        keep={E for E in T if mask_rng.random()<.78}
        whole=merged=truncated=0
        for Q,H in graphs.items():
            if not Q<=keep or len({col[B] for B in Q})!=1:
                continue
            z=sum(Y<=keep and all(col[B]==col[next(iter(Q))] for B in Y) for Y in H)
            whole+=z
            merged+=int(z>0)
            truncated+=z if len(H)<18 else int(z>0)
        assert merged<=truncated<=whole and bool(merged)==bool(whole)
        stats['six_masks']+=1
        stats['six_merges']+=merged<whole
    stats.update(found)
    stats['hosts']+=1
    stats['damaged_pairs']+=sum(badp.values())
    stats['damaged_core']+=sum(badq.values())
    print((s,len(T)),len(fours),len(cores),dict(found))


def prism(s,h):
    T=set()
    nxt=4
    for i in range(h):
        internal=[nxt,nxt+1,nxt+2]
        nxt+=3
        for j in range(3):
            T.add(frozenset((j+1,internal[j],internal[(j+1)%3],*range(nxt,nxt+s-3))))
            nxt+=s-3
    return T


if __name__=='__main__':
    for s in (3,4,5):
        verify(prism(s,5))
    for T in (binary(7),affine(3,2),bose(5),affine(4,2),binary(15)):
        verify(T)
        verify({E for E in T if rng.random()<.58})
    for key in ('pin','core','error','real_merges','damaged_pairs','damaged_core','zero_N'):
        assert stats[key]>0
    print(dict(stats))

