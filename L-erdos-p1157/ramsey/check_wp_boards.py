"""Independent board search. Read the witness literals as data only.
Run in ramsey/ with the v3 companion stored in tmp/wp-board-source.txt.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import re
from math import comb
from hashlib import md5


def valid(n,es):
    pairs = {}
    for e in es:
        for i,j in combinations(e,2):
            assert (i,j) not in pairs
            pairs[i,j] = e
    # In a linear family every four-edge obstruction contains a loose triangle,
    # and its fourth triple hits the triangle support at least twice.
    loose = 0
    for a,b in pairs:
        if a >= n:
            continue
        if b >= 2*n:
            continue
        for c in range(2*n,3*n):
            if (a,c) not in pairs or (b,c) not in pairs:
                continue
            t = {pairs[a,b],pairs[a,c],pairs[b,c]}
            if len(t)==1:
                continue
            assert len(t)==3
            v = set().union(*t)
            assert len(v)==6
            assert all(pairs.get((i,j)) in t or (i,j) not in pairs
                       for i,j in combinations(sorted(v),2))
            loose += 1
    return loose


def boards(n,total):
    # Choose the lexicographically least list of column masks after sorting by
    # decreasing degree, then increasing mask, over all row permutations.
    # Within each class with identical prefix the next mask must fill low bits
    # first. Enforce all rainbow biclique inequalities when inserting a column.
    N=1<<n
    size=[bin(s).count('1') for s in range(N)]
    subsets=[[u for u in range(s+1) if u&s==u and size[u]>=2] for s in range(N)]
    cap=[n//max(1,size[u]) for u in range(N)]
    masks=[[s for s in range(N) if size[s]==d] for d in range(n+1)]
    budget=[comb(n,t)*(n//t) for t in range(1,n+1)]
    def step(prefix,eq,rest,hi):
        l=n-len(prefix)
        if l==0:
            if rest==0:
                yield prefix
            return
        for d in range((rest+l-1)//l,min(hi,rest)+1):
            q,b=divmod(rest-d,max(1,l-1))
            cost=[comb(d,t) for t in range(1,n+1)]
            if any(cost[t-1]+(l-1-b)*comb(q,t)+b*comb(q+1,t)>budget[t-1]
                   for t in range(2,n+1)):
                continue
            for s in masks[d]:
                if prefix and hi==d and s<prefix[-1]:
                    continue
                # Adjacent equal row prefixes are indicated by 1's in eq.
                if (s>>1)&~s&eq or any(cap[u]==0 for u in subsets[s]):
                    continue
                for i,v in enumerate(cost):
                    budget[i]-=v
                for u in subsets[s]:
                    cap[u]-=1
                yield from step(prefix+[s],eq&~(s^(s>>1)),rest-d,d)
                for u in subsets[s]:
                    cap[u]+=1
                for i,v in enumerate(cost):
                    budget[i]+=v
    yield from step([], (1<<(n-1))-1,total,n)


def colourable(n,cols):
    # In a linear 3-partite obstruction, one part has at most two values.
    # On a board a repeated symbol across a rectangle is forbidden.
    # Also every union of two symbol matchings has components of <=3 edges.
    cells=[(i,j) for i in range(n) for j in range(n) if cols[j]>>i&1]
    m=len(cells)
    neighbours=[sum(1<<l for l,(a,b) in enumerate(cells)
                    if a==i or j==b) for i,j in cells]
    conflict=[sum(1<<l for l,(a,b) in enumerate(cells)
                  if cols[j]>>a&1 and cols[b]>>i&1) for i,j in cells]
    pc=lambda s:bin(s).count('1')
    order=sorted(range(m),key=lambda l:-pc(conflict[l]))
    def possible(x,group,other):
        reach=1<<x
        todo=reach
        while todo:
            bit=todo&-todo
            new=neighbours[bit.bit_length()-1]&(group|other)&~reach
            reach|=new
            if pc(reach)>3:
                return False
            todo=(todo^bit)|new
        return True
    def search(opened,colours):
        if not opened:
            return True
        choices=None
        for x in opened:
            ok=[i for i,g in enumerate(colours) if g&conflict[x]==0]
            if choices is None or len(ok)<len(choices):
                v,choices=x,ok
                if not ok:
                    break
        rest=[z for z in opened if z!=v]
        if len(colours)<n:
            choices.append(len(colours))
        for i in choices:
            g=colours[i] if i<len(colours) else 0
            if all(possible(v,g,h) for j,h in enumerate(colours) if j!=i):
                if search(rest,colours[:i]+[g|(1<<v)]+colours[i+1:]):
                    return True
        return False
    return search(order,[])


if __name__=='__main__':
    data=Path('tmp/wp-board-source.txt').read_bytes()
    assert md5(data).hexdigest()=='4e65580916eabaa64994a52b3ce2ea86'
    rows={int(k):v.split() for k,v in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',data.decode(),re.M)}
    sizes={3:6,4:12,5:16,6:22,7:30,8:42,9:48,10:57,12:75,15:121,20:192}
    assert rows.keys()==sizes.keys()
    for n,ss in rows.items():
        assert len(ss)==n and all(len(s)==n for s in ss)
        es=[(i,j+n,2*n+int(c,36)) for i,s in enumerate(ss)
            for j,c in enumerate(s) if c!='.']
        assert len(es)==sizes[n] and max(max(e) for e in es)<3*n
        L=valid(n,es)
        deg=Counter(p for e in es for p in e)
        budgets=[sum(comb(deg[i],2) for i in range(j*n,(j+1)*n)) for j in range(3)]
        assert all(t>=L for t in budgets)
        if n==8:
            assert budgets==[L]*3 and L==91
        print(n,len(es),L,budgets,flush=True)
        if n<=8:
            assert colourable(n,[sum(1<<i for i in range(n) if ss[i][j]!='.') for j in range(n)])
            count=0
            for board in boards(n,len(es)+1):
                count+=1
                assert not colourable(n,board),board
            print('Excluded size',len(es)+1,'tested boards',count,flush=True)
            if n>=6:
                assert count=={6:436,7:42,8:0}[n]
