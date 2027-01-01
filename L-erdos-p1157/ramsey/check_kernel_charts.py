"""Finite chart and distance tests for kernel-charts.md."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F

tags=(1,2,3)
cells=list(product(tags,repeat=3))
P=list(permutations(tags))

def mul(a,b):
    v=(b if a&1 else 0)^(2*b if a&2 else 0)
    return v^(7 if v&4 else 0)

def chart(x,a):
    return x if x==a else x^a

def cube(b,pair,a,mask):
    table=[]
    for xyz in cells:
        hits=[]
        for c in range(4):
            x,y,z=[chart(v,a) if c in pair and (mask>>i)&1 else v
                   for i,v in enumerate(xyz)]
            if x^y^z==mul(b,c):
                hits.append(c)
        if len(hits)!=1:
            return None
        table.append(hits[0])
    return tuple(table)

def count():
    checks=0
    for b,pair,a,mask in product(tags,combinations(range(4),2),tags,range(8)):
        c=cube(b,pair,a,mask)
        good=a==mul(b,pair[0]^pair[1])
        assert (c is not None)==(good or mask==0)
        if c is not None:
            assert [c.count(i) for i in range(4)]==[6,7,7,7]
        checks+=1
    print("line tests",checks)
    d=cube(1,(2,3),1,1)
    hist=Counter()
    for f,g,h in product(P,repeat=3):
        v=[f[x-1]^g[y-1]^h[z-1] for x,y,z in cells]
        for s in permutations(range(4)):
            hist[sum(s[i]!=j for i,j in zip(v,d))]+=1
    assert min(hist)==4 and hist[4]==6 and sum(hist.values())==5184
    assert F(4,3)*F(15,32)/9==F(5,72)
    print("common chart comparisons",sum(hist.values()),"minimum",min(hist))

def graph():
    def q(t):
        return (t&1)*((t>>1)&1)^((t>>2)&1)*((t>>3)&1)
    def val(t):
        return 2 if not t else 1+2*q(t)
    for forbidden in tags:
        reach={t:{t} for t in range(16)}
        for x,y in combinations(range(16),2):
            b=val(x)^val(y)^val(x^y)
            assert b in tags and (b==2)==(x*y==0)
            if b!=forbidden:
                reach[x].add(y)
                reach[y].add(x)
        for t in range(16):
            for x in range(16):
                if t in reach[x]:
                    reach[x].update(reach[t])
        assert all(len(reach[t])==(16 if forbidden!=2 else (15 if t else 1))
                   for t in range(16))
    print("three projection connectivity tests passed")

if __name__=="__main__":
    count()
    graph()
