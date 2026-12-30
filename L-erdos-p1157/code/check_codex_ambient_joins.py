"""Two-edge decompositions versus a direct binary cycle code, Python 3.9."""
from itertools import combinations, product
from collections import Counter, defaultdict
from random import Random


def matchings(V):
    if not V:
        yield ()
        return
    a=V[0]
    for j in range(1,len(V)):
        for t in matchings(V[1:j]+V[j+1:]):
            yield ((a,V[j]),)+t


def rank(rows):
    piv={}
    for x in rows:
        while x:
            h=x.bit_length()
            if h in piv:
                x ^= piv[h]
            else:
                piv[h]=x
                break
    return len(piv)


def components(n,E,ignore=-1):
    a=list(range(n))
    count=n
    for j,(u,v,c,t) in enumerate(E):
        if j==ignore:
            continue
        x,y=a[u],a[v]
        if x!=y:
            count-=1
            a=[x if s==y else s for s in a]
    return count


def split(V,E,stats):
    for k in range(2,len(V)//2+1,2):
        for U in combinations(V,k):
            A=set(U)
            cut=[e for e in E if (e[0] in A)!=(e[1] in A)]
            if len(cut)!=2:
                continue
            assert cut[0][2:]==cut[1][2:]
            p,q=[],[]
            for u,v,_,_ in cut:
                if u not in A:
                    u,v=v,u
                p.append(u)
                q.append(v)
            H=[e for e in E if e[0] in A and e[1] in A]+[tuple(p)+cut[0][2:]]
            K=[e for e in E if e[0] not in A and e[1] not in A]+[tuple(q)+cut[0][2:]]
            stats['cuts']+=1
            return [(U,H)]+split(tuple(x for x in V if x not in A),K,stats)
    return [(V,E)]


def check(n,F,stats,full):
    terms=[0]*n
    for k,(i,j,c) in enumerate(F):
        terms[i]|=1<<k
        terms[j]|=1<<k
    # Compute the coordinate functionals on a basis of the flow space.
    piv={}
    for row in terms:
        a=row
        while a:
            h=a.bit_length()-1
            if h in piv:
                a ^= piv[h]
            else:
                piv[h]=a
                break
    if len(piv)<n-1:
        return
    stats['connected']+=1
    free=[j for j in range(len(F)) if j not in piv]
    forms=[]
    for j in range(len(F)):
        if j not in piv:
            forms.append(1<<free.index(j))
        else:
            y=0
            for k,f in enumerate(forms):
                if (piv[j]>>k)&1:
                    y^=f
            forms.append(y)
    assert all(forms)
    E=[(*e,t) for e,t in zip(F,forms)]
    P=split(tuple(range(n)),E,stats)
    simple=[(V,H) for V,H in P if len(V)>2]
    dip=[(V,H) for V,H in P if len(V)==2]
    if dip:
        stats['with dipoles']+=1
    if len(P)>1 and len({(i,j) for i,j,c in F})==len(F):
        stats['simple split']+=1
    for V,H in P:
        assert len({t for u,v,c,t in H})==len(H)
        for t in V:
            assert len({c for u,v,c,_ in H if t in (u,v)})==3
    if full:
        for i,j in combinations(range(len(E)),2):
            assert (forms[i]==forms[j])==(components(n,E[:i]+E[i+1:],j-1)>1)
            stats['pair checks']+=1
    grouped=defaultdict(list)
    for i in range(n):
        grouped[tuple(t for x,y,c,t in E if i in (x,y))].append(i)
    assert sorted(tuple(v) for v in grouped.values() if len(v)>1)==sorted(V for V,_ in dip)
    # Optional status constraints on any subcollection of the pairs.
    keys=sorted(set(forms))
    for mask in range(1,8):
        def vec(i):
            return sum(1<<keys.index(t) for u,v,c,t in E if i in (u,v) and mask>>c&1)
        rows=[vec(i) for V,H in simple for i in V]
        rs=0
        for V,H in simple:
            L=[e for e in H if mask>>e[2]&1]
            rs+=n-components(n,L)
            if mask not in (1,2,4):
                assert all(components(n,L)==components(n,L,j) for j in range(len(L)))
        for take in product((False,True),repeat=len(dip)):
            more=[vec(V[0]) for (V,_),b in zip(dip,take) if b]
            r=rank(rows+more)
            expected=len(set(rows+more)) if mask in (1,2,4) else rs+sum(take)
            assert r==expected
            stats['rank checks']+=1
            if full and len(keys)<=9 and (not more or all(take)):
                # For small boards enumerate all test bits independently.
                z=0
                for a in range(1<<len(keys)):
                    z+=all(bin(a&w).count('1')%2==0 for w in rows+more)
                assert z==1<<(len(keys)-r)
                stats['zero systems']+=1
            if not any(take) and r!=n-components(n,[e for e in E if mask>>e[2]&1]):
                stats['naive rank wrong']+=1


if __name__=='__main__':
    rng=Random(749)
    stats=Counter()
    for n in (2,4,6,8,10,12,16,20):
        if n<=8:
            M=list(matchings(tuple(range(n))))
            pairs=product(M,M)
        else:
            def sample():
                a=list(range(n))
                rng.shuffle(a)
                return tuple(zip(a[::2],a[1::2]))
            pairs=((sample(),sample()) for _ in range(120 if n<16 else 8))
        for idx,(p,q) in enumerate(pairs):
            E=[(i,j,c) for c,U in enumerate((zip(range(0,n,2),range(1,n,2)),p,q)) for i,j in U]
            check(n,E,stats,n<=6 or (n<=12 and idx%79==0))
    print(dict(stats))
