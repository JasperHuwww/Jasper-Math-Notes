"""Finite audit for diamond-links.md. Reads the companion only as literal board data."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations, product
from pathlib import Path
import re

stats=Counter()


def verify_four():
    for bits in product((-1,1), repeat=6):
        S={}
        for (u,v),e in zip(choose(range(4),2),bits):
            S[u,v]=e
            S[v,u]=-e
        failed=0
        for a,b in choose(range(4),2):
            x,y=sorted(set(range(4))-{a,b})
            failed+=S[a,x]*S[a,y]*S[b,x]*S[b,y]>0
        assert failed in (0,4)
        scores=sorted(sum(S[i,j]>0 for j in range(4) if j!=i) for i in range(4))
        assert (failed==0)==(scores in [[0,2,2,2],[1,1,1,3]])
        for i,j,k,l in permutations(range(4)):
            if S[i,j]==S[k,l]==1:
                assert (failed==0)==(S[i,l]==S[j,k] and S[i,k]==-S[j,l])
            if not failed:
                assert S[j,l]==-S[i,j]*S[k,l]*S[i,k]
        stats['orientations']+=1
        stats['diamond']+=not failed


def bitsystem(d,disjoint):
    # The binary array equations. Solve by row addition over F_2.
    size=1<<d
    pivots={}
    conflict=0
    count=0
    for t,i,j in product(range(size), repeat=3):
        if not t or t&(i|j) or (disjoint and i&j):
            continue
        row=1
        for a,z in product((i,i|t),(j,j|t)):
            row ^= 2<<(a*size+z)
        count+=1
        while row>1:
            key=row.bit_length()
            if key not in pivots:
                pivots[key]=row
                break
            row ^= pivots[key]
        conflict+=row==1
    assert count==(4**d-3**d if disjoint else 5**d-4**d)
    assert bool(conflict)==(d==4 and not disjoint)
    print('array',d,'disjoint bases',disjoint,'equations',count,'rank',len(pivots),'consistent',not conflict)


def small_parities():
    for z in range(1<<9):
        def parity(a,b,c,d):
            return sum((z>>(3*i+j))&1 for i,j in product((a,b),(c,d)))%2
        ok=sum(parity(i,i+1,j,j+1) for i,j in product(range(2),repeat=2))
        assert parity(0,2,0,2)==ok%2
        stats['grids']+=1
    for d in range(1,5):
        bitsystem(d,False)
        bitsystem(d,True)


def feasible(matchings):
    basis={}
    for M in matchings:
        for (i,j),(k,l) in choose(M,2):
            for x,y,z,w in ((i,j,k,l),(i,k,j,l),(i,l,j,k)):
                rhs=1
                row=set()
                for a,b in product([x,y],[z,w]):
                    rhs^=a>b
                    row.add(tuple(sorted((a,b))))
                while row:
                    pivot=max(row)
                    if pivot not in basis:
                        basis[pivot]=row,rhs
                        break
                    vec,c=basis[pivot]
                    row^=vec
                    rhs^=c
                if not row and rhs:
                    return False
    return True


def cycles(lengths):
    i=0
    M=[[],[]]
    for l in lengths:
        for k in range(l):
            M[0].append((i+2*k,i+2*k+1))
            M[1].append((i+2*k+1,i+2*((k+1)%l)))
        i+=2*l
    return M


def verify_cycles():
    for l in range(2,13):
        for m in range(l,13):
            result=feasible(cycles([l,m]))
            if (l & -l)!=(m & -m):
                assert not result
                stats['unequal']+=1
            else:
                stats['equal']+=1
                stats['equal_feasible']+=result
    for length in (3,5,7,9):
        for repeat in (1,2,3):
            M=[[(j*length+i,j*length+(i+1)%length) for j in range(repeat)] for i in range(length)]
            ok=feasible(M)
            if repeat==3:assert not ok
            stats['odd_word_checks']+=1


def words(A,layers,S,length):
    edge={tuple(sorted(e)):b for b,M in layers.items() for e in M}
    bad=0
    for M in layers.values():
        for (i,j),(k,l) in choose(M,2):
            bad+=any(S(x,y)==S(y,x) for x,y in choose([i,j,k,l],2)) or S(i,l)!=S(j,k) or S(i,k)==S(j,l)
    groups=defaultdict(Counter)
    for v in product(A,repeat=length):
        pairs=list(zip(v,v[1:]+v[:1]))
        direction=1
        word=[]
        for i,j in pairs:
            b=edge.get(tuple(sorted((i,j))))
            if b is None:break
            direction*=S(i,j)
            word.append(b)
        else:
            groups[tuple(word)][direction]+=1
            stats['closed walks']+=1
    penalty=0
    for g in groups.values():
        f=sum(g.values())
        if length%2:
            penalty+=sum(t*(t-1) for t in g.values())-length*f
            if not bad:assert f<=2*(length+1)
        else:
            penalty+=2*g[1]*g[-1]-length*f
    assert penalty<=8*length*max(1,len(layers))**(length-2)*bad


def board(n,E,strict=False):
    G={(i,t):s for i,s,t in E}
    assert len(G)==len(E)
    P={(s,i):t for i,s,t in E}
    T={(s,t):i for i,s,t in E}
    out=Counter()
    links=defaultdict(Counter)
    for s in range(n):
        A={i:t for (b,i),t in P.items() if b==s}
        def S(i,j):
            return 1 if (i,A[j]) in G else -1
        layers=defaultdict(set)
        for i,j in permutations(A,2):
            if strict:
                assert S(i,j)==-S(j,i)
            if S(i,j)>0 and S(j,i)<0:
                layers[G[i,A[j]]].add((i,j))
        if strict:
            assert sorted(map(len,layers.values()))==([3]*7 if len(A)==7 else [1]*4+[2]*3)
        if strict and (s==0 or len(A)==7):
            for d in (3,4,5):words(A,layers,S,d)
        for b,M in layers.items():
            assert len(set().union(*M))==2*len(M)
            for (i,j),(k,l) in choose(sorted(M),2):
                U={i,j,k,l}
                if any(S(u,v)==S(v,u) for u,v in choose(U,2)):
                    continue
                cross=(S(i,l)==S(j,k))
                assert cross == (((i,A[l]) in G) != ((k,A[j]) in G))
                if strict: assert cross
                out["missing_both_at_b"]+=not cross
                bad=not cross or S(i,k)==S(j,l)
                out['records']+=1
                out['bad']+=bad
                for a,d in choose(sorted(U),2):
                    z,u=sorted(A[x] for x in U-{a,d})
                    links[a,d][z,u]+=1
    costs=0
    for (a,d),weights in links.items():
        def pole(z):
            return ((a,z) in G)==((d,z) in G)
        costs+=sum(c for (z,u),c in weights.items() if pole(z)==pole(u))
        out['copies']+=sum(weights.values())
        out['triangles']+=sum(all(p in weights for p in choose(t,2)) for t in choose(range(n),3))
    assert costs==4*out['bad'] and out['copies']==6*out['records']
    assert out['triangles']<=costs*(n-2)
    if strict:
        assert out['records']==42 and not out['bad']
        rev=Counter()
        for p,t in product(range(n),repeat=2):
            labels=[b for b in range(n) if (b,p) in P and (b,t) in T]
            for s,b in product(labels,repeat=2):
                if (T[b,t],P[s,p]) in G and (T[s,t],P[b,p]) in G:
                    rev[(p,t) in G,b==s]+=1
        assert rev==Counter({(True,False):182,(False,True):91,(True,True):42})
    stats.update(out)
    return out


def fano(E):
    labels={0,1,2,3,5,6,7}
    columns={j:i for i,j,t in E if t==4}
    symbols={t:i for i,s,t in E if s==3}
    assert {columns[j] for i,j,t in E if i==4}==labels
    actual={(i if i!=4 else 8,columns.get(j,8),symbols.get(t,8)) for i,j,t in E}
    expected=set()
    for i in labels:
        expected.update(permutations((8,i,i)))
    for e in '025 013 067 172 165 236 357'.split():
        a,b,c=map(int,e)
        expected.update([(a,b,c),(b,c,a),(c,a,b)])
    assert actual==expected and len(actual)==42


if __name__=='__main__':
    verify_four()
    verify_cycles()
    small_parities()
    data=Path(__file__).parent/'tmp'/'wp-board-source.txt'
    for k,line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',data.read_text(),re.M):
        n=int(k)
        E=[(i,j,int(c,36)) for i,row in enumerate(line.split()) for j,c in enumerate(row) if c!='.']
        if n==8:
            fano(E)
        for perm in permutations(range(3)):
            counts=board(n,[tuple(e[i] for i in perm) for e in E],n==8)
            stats['boards']+=1
    print(dict(stats))
