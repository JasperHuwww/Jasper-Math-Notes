"""Independent short supports and checks on small tight systems."""
from collections import Counter
from itertools import combinations as choose
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_components import components,span
from check_closures import closure

root=Path(__file__).resolve().parent
cache=root/'tmp'/'cores_v1'


def layer(n):
    for line in (cache/f'{n}.txt').read_text().splitlines():
        yield [frozenset(ord(c)-97 for c in w) for w in line.split()]


def generating(n):
    counts=Counter()
    for H in layer(n):
        live=0
        for B,K,L in components(H):
            if len(closure(H,min(K))[0])==n:
                live+=1
        counts[live]+=1
    print('generating components',n,dict(counts))
    return counts


def petals(H,K):
    """Mark the outside angle of every five-block support with a central triangle."""
    third={frozenset(b):i for i,e in enumerate(H) for b in choose(e,2)}
    requests=set()
    for i,j,k in choose(range(len(H)),3):
        if not {(i,j),(i,k),(j,k)}<=K or H[i]&H[j]&H[k]:
            continue
        leaves=(H[i]^H[j]^H[k])
        assert len(leaves)==3
        arms=[third[frozenset(b)] for b in choose(leaves,2) if frozenset(b) in third]
        for a,b in choose(sorted(arms),2):
            assert (a,b) not in K and span(H,(i,j,k,a,b))==8
            requests.add((a,b))
    return requests


def envelope(p,m):
    totals=Counter()
    worst=None
    for inner in layer(p):
        fixed={z for e in inner for z in choose(sorted(e),2)}
        available=[a for a in choose(range(p+3),2) if a not in fixed]
        for selected in choose(available,m-p):
            H=inner+[frozenset((i,j,p+3+l)) for l,(i,j) in enumerate(selected)]
            if min(sum(x in b for b in H) for x in range(p+3))<2:continue
            totals['tested']+=1
            cs=list(components(H))
            E=[3*L-2*len(K) for B,K,L in cs]
            candidate=[i for i,e in enumerate(E) if e>=0]
            if not candidate:continue
            totals['has_recipient']+=1
            owner={a:i for i,(_,K,_) in enumerate(cs) for a in K}
            targets={}
            for i in candidate:
                B,K,L=cs[i]
                sub=sorted(B)
                lookup={a:j for j,a in enumerate(sub)}
                local={(lookup[x],lookup[y]) for x,y in K}
                req=petals([H[x] for x in sub],local)
                targets[i]={owner[sub[x],sub[y]] for x,y in req}
            for h in range(1,len(candidate)+1):
                for T in choose(candidate,h):
                    R=set(T).union(*(targets[i] for i in T))
                    if (R-set(T)) & set(candidate):continue
                    score=sum(E[j] for j in R)
                    totals['checked']+=1
                    if worst is None or score>worst:
                        worst=score
                        sample=(H,T,R,E)
    print('envelope',p,m,dict(totals),'maximum',worst,flush=True)
    if worst is not None and worst>=0:
        print(sample)
    return worst


def samples(m,step):
    stats=Counter()
    folder=root/'tmp'/'stars_v1'
    for f in sorted(folder.glob(f'{m}-*/*.txt')):
        with f.open() as records:
            for t,row in enumerate(records):
                if t%step:continue
                size,p,e,a,x,b,*words=row.split()
                size,p,e,a,x,b=map(int,(size,p,e,a,x,b))
                H=[frozenset(s) for s in words]
                B,K,L=max(components(H),key=lambda obj:len(obj[1]))
                assert size==m==len(B) and a==len(K) and e==3*L-2*a
                requests=petals(H,K)
                assert requests
                r=len(set().union(*requests))
                assert e==0 or (r>=5 and p+r>=9) or p>=8
                stats['tested']+=1
                stats['requests']+=len(requests)
    print('samples',m,dict(stats),flush=True)


if __name__=='__main__':
    for n in range(2,6):assert list(generating(n))==[1]
    assert envelope(5,16)<0
    if len(sys.argv)>1:samples(int(sys.argv[1]),int(sys.argv[2]))
