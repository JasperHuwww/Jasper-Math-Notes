"""Primal and dual checks for three continuous schedules and a six-letter law."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product, permutations
from math import prod
from check_sign_balance import direct, opts, allcost, pairs
from correlated_schedule import edges, options
from sign_balance_lp import inner

chart=(1,0,1,0)
offset=(1,2,1,2)
dual={False:(-6,-1,-3,1,-4,-1,-3,-4,1,-4),
      2:(-4,-3,-3,-1,-4,-5,-3,-4,3,-4),
      None:(-4,-1,-3,-1,0,-1,-3,2,1,-4)}
# In sorted triple order. Each character means one equally weighted choice.
# The symbols x,y are handled separately for translations.
from itertools import combinations_with_replacement
index=list(combinations_with_replacement(range(4),3))
rules={False:"bcd a bc aaaabc cd ab c x b bbbbcd a bc y cd bc cd a bc b bcd".split(),
       None:"abcdef bd bd bd a b ae b be ce bdf ace f adf e df bdf e ce abcdef".split()}

def weights(a,pivot,t):
    p=sorted(range(3),key=a.__getitem__)
    word=rules[pivot][index.index(tuple(a[i] for i in p))]
    if word in ("x","y"):
        r=1/(2*t)
        w={0:r,1 if word=="x" else 3:1-r}
    else:w={ord(i)-97:Q(word.count(i),len(word)) for i in set(word)}
    out=Counter()
    for i,b in w.items():
        e=opts(pivot)[i]
        out[tuple(e[p.index(j)] for j in range(3))]+=b
    return out

def polynomial(t,pivot):
    if pivot is False:return (31-45*t+30*t*t-4*t**3)/2
    if pivot==2:return 16-20*t+Q(25,2)*t*t
    return (63-81*t+39*t*t+13*t**3)/4

def check(tab,pivot,t):
    p=((1-t)/2,t/2,t/2,(1-t)/2)
    cond,sign=Counter(),Counter()
    total=0
    for co in product(range(4),repeat=3):
        a=tuple(i+4*chart[i] for i in co)
        o=offset[co[0]]^offset[co[1]]^offset[co[2]]
        row=options(a,o,pivot)
        reduced={e:v[0]-inner(dual[pivot],v[1:]) for e,v in zip(opts(pivot),row)}
        for e,v in zip(opts(pivot),row):assert v[0]==direct(tab,a,o,e)
        d=min(reduced.values())
        total+=d*prod(p[i] for i in co)
        if pivot==2:
            for e,v in reduced.items():
                if v>d:sign[co[:2],-e[2]]+=p[co[2]]
        else:
            w=weights(co,pivot,t)
            assert sum(w.values())==1 and min(w.values())>=0
            for e,v in w.items():
                assert reduced[e]==d
                for i,j in pairs:
                    k=3-i-j
                    cond[i,j,co[i],co[j]]+=e[k]*v*p[co[k]]
    assert total==polynomial(t,pivot)
    if pivot==2:assert max(sign.values())<=Q(1,2)
    else:assert len(cond)==48 and not any(cond.values())

def bit(a):return a>>5
def change(i):return (0,1,3,2)[i]
def six(tab,row):
    total=0
    for x,y in product(row,repeat=2):
        prices=[]
        for z in row:
            a=tuple((u%4)+4*bit(u) for u in (x,y,z))
            r=x^y^z
            o=r//4%4
            if r&16:o=change(o)
            costs=[direct(tab,a,o,e) for e in opts(2)]
            prices.append((costs[1]-costs[0],z,costs))
        prices.sort()
        for i,(_,z,costs) in enumerate(prices):
            total+=costs[int(2*i<len(row))]
    return total/(324*len(row)**3)

if __name__=="__main__":
    tab=allcost()
    for pivot in [False,2,None]:
        for t in (Q(1,2),Q(2,3),Q(3,4),Q(4,5),Q(1)):
            check(tab,pivot,t)
        print("verified dual and conditional means",pivot)
    law=[7]*4+[45]*4+[22,4,46,56]
    ans=six(tab,law)
    assert ans==Q(215,8748)<Q(2,81)
    print("preassigned",ans)
