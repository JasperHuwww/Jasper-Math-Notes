"""Exact integer checks at order 40. Optional index selects one of eight heads."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, combinations, product
import sys
from check_codex_relative28 import diag, options, pair, flip, tot, verify_list, exclude

sizes = (6,2,2,6,6,6,6,6)
N = sum(sizes)
pat = (N,)+(0,)*5


def heads():
    raw = 0
    for head in combinations_with_replacement(options(6,6,True),5):
        raw += 1
        short, = options(6,2,True)
        row = (diag(6),short,short)+head
        if tot(pair(x,x) for x in row)==pat:
            yield row
    assert raw==252


@lru_cache(None)
def contribution(block,earlier):
    # All digits are signed exact dot products. The final absolute error
    # in any one digit is at most 80, strictly less than 256.
    value = 0
    for other in (block,)+earlier:
        for x in pair(block,other):
            value = value*256+x
    return value


def canonical_five(first,row):
    # Columns 1..7 may all rotate by the same amount, compensated
    # by the opposite rotation on 0. If 01 is constant, 1 can rotate freely.
    base = tuple(block[0] for block in row[2:])
    groups = []
    for j in range(2,8):
        if j==2 or first[j]!=first[j-1]:
            groups.append([])
        groups[-1].append(j-2)
    if any(base[i]>base[j] for g in groups for i,j in zip(g,g[1:])):
        return False
    for shift in range(1,5):
        cand = tuple(h for g in groups for h in sorted(
                     base[i][shift:]+base[i][:shift] for i in g))
        if cand<base:
            return False
    return True


def visit(rows,stats):
    i = len(rows)
    if sizes[0]==5 and i==2:
        stats['uncut']+=1
        if not canonical_five(*rows):
            return
    stats['states',i]+=1
    if i==len(sizes):
        H = [sum((A[j] for A in row),()) for row,s in zip(rows,sizes) for j in range(s)]
        assert all(sum(a*b for a,b in zip(u,v))==0 for u,v in combinations(H,2))
        I = tuple(range(N))
        M = []
        for l in sizes:
            base = len(M)
            M.extend(base+(x+1)%l for x in range(l))
        for p in (I,M):
            verify_list(H,p)
        exclude(H,I,M,stats)
        return
    row = tuple(flip(prev[i]) for prev in rows)+(diag(sizes[i]),)
    cols = list(zip(*rows))
    goal = N*256**(sum(sizes[:i+1])-1)
    goal -= sum(contribution(a,cols[j]) for j,a in enumerate(row))
    lists = [tuple((a,contribution(a,cols[j])) for a in options(sizes[i],sizes[j])
                   if sizes[0]!=5 or len(set(rows[0][1][0]))==1 or len(set(a[0]))>1)
             for j in range(i+1,len(sizes))]
    middle = len(lists)//2
    left,right = lists[:middle],lists[middle:]
    # A split of two by two or smaller dominates the work on long rows.
    def sums(parts):
        if len(parts)==2:
            for a,x in parts[0]:
                for b,y in parts[1]:
                    yield (a,b),x+y
        elif len(parts)==1:
            for a,x in parts[0]:
                yield (a,),x
        else:
            for entry in product(*parts):
                yield tuple(p[0] for p in entry),sum(p[1] for p in entry)
    lookup = {}
    for xs,u in sums(left):
        lookup.setdefault(u,[]).append(xs)
    for ys,v in sums(right):
        for xs in lookup.get(goal-v,()):
            visit(rows+(row+xs+ys,),stats)


def arithmetic():
    # A lift of sqrt(2) reducing to 3 at 7.
    t = 3
    for j in range(1,6):
        t, = [t+k*7**j for k in range(7) if ((t+k*7**j)**2-2) % 7**(j+1)==0]
    assert (36+2*t)**5 % 7**6 in [i*7**5 for i in range(1,7)]
    assert all((a*a+b*b)%7 for a,b in product(range(7),repeat=2) if a or b)
    print("sqrt lift",t,"norm residue",(36+2*t)**5 % 7**6,flush=True)


if __name__=="__main__":
    arithmetic()
    if "five" in sys.argv:
        sizes = (5,)*8
        menu = options(5,5,True)
        count = 0
        for seq in combinations_with_replacement(range(len(menu)),7):
            head = (diag(5),)+tuple(menu[i] for i in seq)
            if tot(pair(h,h) for h in head)!=(40,0,0,0,0):
                continue
            assert seq in ((0,1,2,2,2,3,3),(1,1,1,1,2,2,3))
            if 0 not in seq:
                head = (head[0],head[7])+head[1:7]
            if len(sys.argv)==2 or count==int(sys.argv[2]):
                stats = Counter()
                visit((head,),stats)
                print(seq,stats['uncut'],[stats['states',i] for i in range(1,9)],stats['certificates'],stats['nodes'],flush=True)
            count+=1
        assert count==2
        sys.exit(0)
    initial = list(heads())
    assert len(initial)==8
    for j,row in enumerate(initial):
        if len(sys.argv)>1 and j!=int(sys.argv[1]):
            continue
        stats = Counter()
        visit((row,),stats)
        print(j, [stats['states',i] for i in range(1,9)],stats['certificates'],stats['nodes'],flush=True)
