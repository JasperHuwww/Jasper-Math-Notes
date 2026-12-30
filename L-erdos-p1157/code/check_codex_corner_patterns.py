"""Finite checks for the marked overlap and the collision ledger."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations
from random import Random

rng=Random(1157500)
stats=Counter()
patterns=set()


def varied(n):
    V=range(n)
    unused=[set(V) for _ in V]
    table={}
    for x in V:
        occupied={}
        def extend(y,seen):
            todo=sorted(unused[y])
            rng.shuffle(todo)
            for s in todo:
                if s in seen:
                    continue
                seen.add(s)
                if s not in occupied or extend(occupied[s],seen):
                    occupied[s]=y
                    return True
            return False
        for y in V:
            assert extend(y,set())
        for s,y in occupied.items():
            unused[y].remove(s)
            table[x,y]=s
    assert len(table)==n*n
    return table


def audit(n,density,randomized=False):
    V=range(n)
    pairs=list(product(V,repeat=2))
    base=varied(n) if randomized else {(x,y):(x+y)%n for x,y in pairs}
    E={p:base[p] for p in pairs if rng.random()<density}
    H=[{} for y in V]
    for (x,y),a in E.items():
        H[y][a]=x
    B={(k,l):sum((H[k][s],l) in E and (H[l][s],k) in E
                 for s in H[k].keys() & H[l].keys()) for k,l in pairs}
    Q={(y,b) for y in V for b in H[y] if rng.randrange(7)}
    mark={(y,j,b) for y,b in Q for j in V
          if (H[y][b],j) in E and rng.randrange(5)}
    groups=defaultdict(list)
    bykey=defaultdict(list)
    words={}
    rectangles=Counter()
    for (x,y),a in E.items():
        for j in V:
            if (x,j) not in E or rng.randrange(7)==0:
                continue
            u=E[x,j]
            values=[]
            for b in V:
                if b not in H[y]:
                    values.append('*')
                elif (y,j,b) in mark:
                    values.append('+')
                    rectangles[a,u,b,E[H[y][b],j]]+=1
                elif (y,b) in Q and (H[y][b],j) not in E:
                    values.append('-')
                else:
                    values.append('?')
            words[y,j]=values
            groups[a,u,rng.randrange(2)].append((y,j))
            bykey[a,u].append((y,j))
    path=defaultdict(Counter)
    count=pos=err=0
    for group in groups.values():
        maj=[sum(1 if words[y,j][b]=='+' else -1 if words[y,j][b]=='-' else 0
                 for y,j in group)>=0 for b in V]
        for y,j in group:
            count+=1
            pos+=words[y,j].count('+')
            err+=sum(t in ('+','-') and (t=='+')!=p
                     for t,p in zip(words[y,j],maj))
            for z,k in group:
                path[y,z,j][k]+=Fraction(1,len(group))
    act=loss=angle=0
    for (y,z,j),w in path.items():
        rho=sum(w.values())
        I={H[z][b] for b in V if words[y,j][b]=='+' and (z,b) in Q}
        active=sum(t for r in I for k,t in w.items() if (r,k) in E)
        fail=len(I)*rho-active
        assert fail==sum(t for k,t in w.items() for b in V
                         if words[y,j][b]=='+' and words[z,k][b]=='-')
        budget=sum(w[k]*w[l]*B[k,l] for k,l in product(w,repeat=2))
        assert active**2<=n*(budget+2*rho*fail)
        act+=active
        loss+=fail
        angle+=budget/rho
        stats["marked fibres"]+=1
        stats["ordered loss"]+=int(fail>0)
    assert act*(n*count)>=pos**2
    assert loss<=err
    assert act**2<=n*count*(angle+2*loss)
    stats["boards"]+=1
    stats["positive positions"]+=pos
    repeated=0
    # Enumerate ordered pairs of wedges and one query. Record a 2-by-2
    # matrix only when all chosen new rows and letters really are fresh.
    for (a,u),wedges in bykey.items():
        for (y,j),(z,k) in product(wedges,repeat=2):
            for b in V:
                if words[y,j][b]==words[z,k][b]=='+' and (
                    E[H[y][b],j]==E[H[z][b],k]):
                    repeated+=1
            if a==u or len({y,j,z,k})<4:
                continue
            root={H[y][a],H[z][a]}
            assert len(root)==2
            choices={}
            for b in V:
                if b in (a,u) or '?' in (words[y,j][b],words[z,k][b]):
                    continue
                rows=[H[c][b] for c in (y,z) if b in H[c]]
                assert len(rows)==len(set(rows))
                letters=[E[H[c][b],d] for c,d in ((y,j),(z,k)) if words[c,d][b]=='+']
                assert b not in letters
                if root.isdisjoint(rows) and len({a,u,*letters})==len(letters)+2:
                    choices[b]=(rows,letters)
            for b,c in permutations(choices,2):
                r,l=choices[b]
                t,v=choices[c]
                if not set(r).isdisjoint(t) or len({b,c,*l,*v})!=2+len(l)+len(v):
                    continue
                pat=tuple(words[w][s] for w in ((y,j),(z,k)) for s in (b,c))
                assert '?' not in pat
                patterns.add(pat)
                stats["fresh 2-by-2 assignments"]+=1
    assert repeated==sum(v*v for v in rectangles.values())
    stats["same-query collisions"]+=repeated


for n in (3,4,5,6,7,9,11,13):
    for prob in (.4,.6,.75,1):
        audit(n,prob)
for n in (8,10,12,14):
    for prob in (.52,.68,.8):
        audit(n,prob,True)
assert patterns==set(product('+-*',repeat=4))
print(dict(stats),len(patterns),"distinct patterns")
