"""Independent finite counts and threshold algebra for steiner-random-palette."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction
from math import comb
from random import Random
from check_steiner_perturbation import binary,bose,affine,indices

stats=Counter()
rng=Random(31147)


def triangle(T):
    A,B,C=T
    return bool(A&B and B&C and C&A and not A&B&C)


def test(T,full,law=False):
    T=sorted(T,key=sorted)
    pair,star=indices(T)
    m=len(star)
    s=len(T[0])
    if full:
        assert len(pair)==m*(m-1)
    joins=Counter()
    for X in combinations(T,3):
        if triangle(X):
            joins.update(combinations(X,2))
    if full:
        assert len(joins)==m*comb((m-1)//(s-1),2)
        assert all(j==(s-1)**2 for j in joins.values())
    A=sum(comb(j,2) for j in joins.values())
    S=P=0
    families={4:[],5:[]}
    for k in (4,5):
        for F in combinations(T,k):
            if len(set().union(*F))>k*(s-2)+3:
                continue
            L=[X for X in combinations(F,3) if triangle(X)]
            C=set().union(*L)
            if k==4:
                assert len(C)==4
                assert len(L) in (2,3,4)
                S+=len(L)==3
                P+=len(L)==4
                assert (max(Counter(x for E in F for x in E).values())==3)==(len(L)==3)
            elif len(C)<5:
                stats['uncovered']+=1
                continue
            assert not set.intersection(*map(set,F))
            for X in L:
                U=set().union(*X)
                other=[E for E in F if E not in X]
                assert max(len(U&E) for E in other)>=2
                for E in other:
                    assert len(E&set().union(*(G for G in F if G!=E)))>=2
                stats['orders']+=1
            families[k].append(frozenset(F))
        stats['covered_'+str(k)]+=len(families[k])
    assert len(families[4])==A-2*S-5*P
    if full:
        assert S==len(T)*(m-s)*comb(s,3)
        if s==3:
            assert 12*len(families[4])==5*m*(m-1)*(m-3)-60*P
    if law:
        # State zero means unretained, labels one and two each have probability 1/3.
        # Check both moments by enumerating the entire assignment space.
        for k,F in families.items():
            overlap=Counter(len(G&H) for G in F for H in F)
            m1=m2=0
            idx=[[T.index(E) for E in G] for G in F]
            for a in product(range(3),repeat=len(T)):
                val=sum(bool(a[I[0]]) and all(a[i]==a[I[0]] for i in I) for I in idx)
                m1+=val
                m2+=val*val
                stats['states']+=1
            assert m1==len(F)*2*3**(len(T)-k)
            assert m2==sum(count*(2 if i else 4)*3**(len(T)-2*k+i)
                            for i,count in overlap.items())
    stats['hosts']+=1
    if full:
        print((m,s),{'angles':len(joins),'sails':S,'complete':P,
                      'N4':len(families[4]),'covered5':len(families[5])})


def links():
    T={frozenset((i,j,k,i^j^k)) for i,j,k in combinations(range(8),3)}
    counts=Counter()
    for l in (4,5):
        sets=set()
        for u in range(8):
            for F in combinations([E for E in T if u in E],l):
                if len(set().union(*F))<=l+4:
                    assert frozenset(F) not in sets
                    assert set.intersection(*map(set,F))=={u}
                    sets.add(frozenset(F))
        for F in combinations(T,l):
            if len(set().union(*F))<=l+4:
                assert (frozenset(F) in sets)==bool(set.intersection(*map(set,F)))
                counts[l,bool(set.intersection(*map(set,F)))]+=1
    print(dict(counts))


def support_counts(T):
    T=sorted(T,key=sorted)
    pair,star=indices(T)
    m=len(star)
    s=len(T[0])
    cores={frozenset(F):set().union(*F) for F in combinations(T,4)
           if len(set().union(*F))==4*s-6}
    counts=Counter()
    marked=Counter()
    for F in combinations(T,5):
        if len(set().union(*F))>5*s-7:
            continue
        tris=[G for G in combinations(F,3) if triangle(G)]
        assert tris
        C=set().union(*tris)
        support={E:E&set().union(*(G for G in F if G!=E)) for E in F}
        weak=[E for E in F if len(support[E])<2]
        if weak:
            assert len(weak)==1
            E=weak[0]
            Q=frozenset(F)-{E}
            assert len(support[E])==1 and Q in cores
            counts[Q]+=1
            stats['pendant']+=1
        else:
            marked[frozenset(F)]+=1
            stats['supported5']+=1
            for E in F:
                if E not in C:
                    other=[G for G in F if E!=G and E&G]
                    H,J=other[:2]
                    assert not H&J
                    assert all(G&H and G&J for G in F if G not in (H,J,E))
                    stats['supported_uncovered']+=1
    for Q,U in cores.items():
        d=sum(len(E&U)==1 for E in T)
        assert counts[Q]==d
        stats['core_checks']+=1
    if len(T)>21:
        return
    sets=[]
    for F in combinations(T,6):
        if len(set().union(*F))>6*s-9:
            continue
        tris=[G for G in combinations(F,3) if triangle(G)]
        if len(set().union(*tris))!=6:
            continue
        sets.append(frozenset(F))
        for X in combinations(F,3):
            mixed=[G for G in tris if 0<len(set(X)&set(G))<3]
            if mixed:
                for G in mixed:
                    old=set(X)|set(G)
                    rest=set(F)-old
                    if len(rest)==1:
                        H=next(iter(rest))
                        assert len(H&set().union(*old))>=2
                    else:
                        assert len(rest)==2
                        assert any(H&old and H&rest for H in map(set,tris))
                stats['mixed']+=1
            else:
                Y=set(F)-set(X)
                assert triangle(X) and triangle(Y)
                W=set().union(*X)&set().union(*Y)
                assert len(W)>=3
                if all(len(E&W)==1 for E in Y):
                    stats['three_pins']+=1
                stats['separate']+=1
        stats['covered6']+=1
    if len(T)==7:
        # Count successes by cores, explicitly merging all matching attachments.
        for states in product((1,2),repeat=len(T)):
            col=dict(zip(T,states))
            mono=lambda F:len(set(col[x] for x in F))==1
            all5=sum(mono(F) for F in combinations(T,5)
                     if len(set().union(*F))<=5*s-7)
            ncore=sum(mono(Q) and any(len(E&U)==1 and mono(Q|{E}) for E in T)
                      for Q,U in cores.items())
            nz=sum(mono(F) for F in marked)+ncore
            assert bool(nz)==bool(all5) and nz<=all5
            stats['merged_masks']+=1
    print('covered six',m,s,len(sets))


if __name__=='__main__':
    for T in (binary(7),affine(3,2),bose(3),binary(15),affine(4,2),affine(5,2)):
        test(T,True,len(T)==7)
        support_counts(T)
        test({E for E in T if rng.random()>.19},False)
    links()
    for k in range(4,90):
        for t in range(2,12):
            assert (k-1)//2*(t+1)<k*t
            if k<=5:
                assert (k-2)*(t+1)<k*t
            for a in range(1,k+1):
                assert (1-2*k+a)*k<=(1-k)*(2*k-a)
                stats['exponents']+=1
    print(dict(stats))

