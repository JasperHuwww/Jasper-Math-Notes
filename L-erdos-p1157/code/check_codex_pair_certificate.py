"""Verify the double path starting with three ordered label filters.
Uses no search executable or imported route results.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

core="xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV KkV".split()
keys="xtojkil"
marks="dt et jv jo io oe".split()
extra={"rl":"rlQ","ku":"cku","iV":"aiV"}
schedule="""ik ijklotu i -
il ijklotu i -
jl eijlorx j -
je eijlorx e -
eu eijlorx e jx
Yj eijlorx j elx
rl deilotx l it
iV ijkltxy i jltxy
ku aeiloux u elo
ye eijkrxY e jkY
Rd rtxyRVY R rtxy
dU aijloxU U ijo
ak diklotx k ilot
ci eiklrxy i ely
jQ cjklotz j cklotz
dZ djklxyR d jkly
kQ dikloxV k ioV
Kd adeilox d aeilo"""
stats=Counter()

def close(given, edges):
    seen=set(given)
    while True:
        old=len(seen)
        for e in edges:
            if len(set(e)-seen)<=1:
                seen.update(e)
        if old==len(seen):
            return seen

def decode(basis,edges):
    assert len(basis)==len(set(basis))==7
    deps={j:{j} for j in basis}
    todo=list(edges)
    while todo:
        before=len(todo)
        for e in todo[:]:
            if len(set(e)-deps.keys())==1:
                c,=set(e)-deps.keys()
                a,b=set(e)-{c}
                deps[c]=deps[a]|deps[b]
                todo.remove(e)
        assert len(todo)<before,(basis,todo)
    assert set(keys)<=deps.keys()
    return lambda word:set().union(*(deps[t] for t in word))

def verify():
    edges=list(core)
    cond=list(marks)
    for line in schedule.splitlines():
        target,basis,t,omit=line.split()
        assert t in target and t in basis
        dep=decode(basis,edges)
        decode(keys,edges)
        b,=set(target)-{t}
        if omit=='-':
            assert b in basis
            omit=b
            stats["cuts"]+=1
        else:
            assert b not in basis and t not in dep(b)
            indices=set(basis)-{t}
            domain=[e for e in edges if t not in dep(e)]
            for a in omit:
                assert a in indices
                assert a in close((indices-{a})|{b},domain),(target,basis,a)
                stats["injections"]+=1
            stats["insertions"]+=1
        for word in edges+cond:
            assert set(t+omit)-dep(word),(target,word,basis,dep(word))
            stats["faces"]+=1
        if target in extra:
            edges.append(extra[target])
        else:
            cond.append(target)
    return edges,cond

edges,cond=verify()
edges+="Yjw ciP Ddt Eet Jjv bdU meu yeL RdB akN IjQ qow aoA hlw".split()
decode(keys,edges)
P={(p,b):s for p,b,s in edges}
T={(b,s):p for p,b,s in edges}
assert len(P)==len(T)==len(set((p,s) for p,b,s in edges))==len(edges)
def loads(prescribed):
    assert len(set(prescribed))==len(prescribed)
    for rem in combinations(sorted(set(keys)-set(prescribed)),7-len(prescribed)):
        if set(keys)<=close(set(prescribed)|set(rem),edges):
            stats["loads"]+=1
            return
    raise AssertionError(prescribed)

# Additional opposite incidences used down the chain, in derivation order.
for tri in "xjk til Yjo Vio xje Yjl".split():
    loads(tri)
path="DZ Ez rL mv JZ hv qQ IU cQ RP cA yN Kz bV YB DZ".split()
swaps={1:"dext",2:"eiyt",6:"lorw",11:"koau",14:"odRU"}
pos=iter("youer xjueJ YjwlJ YjwoI xjukI ritlc aiVoc aiVky xkUdK RltdY".split())
for l,(left,right) in enumerate(zip(path,path[1:]),1):
    if l in swaps:
        b,s,x,t=swaps[l]
        assert {T[b,t]+P[x,s],T[s,t]+P[x,b]}=={left,right}
        loads(b+s+x+t)
        stats["swaps"]+=1
    else:
        x,b,t,s,p=next(pos)
        assert P[x,b]==t and b!=s and p!=x
        c,a,z=P[x,s],T[s,t],P[p,b]
        assert {p+c,a+z}=={left,right}
        loads(b+t+s+p)
        for tri in (x+b+s,a+s+b,x+a+s):
            assert set(x+b+s+t+a+c)<=close(tri,edges)
            loads(tri)
        if b+s in cond:
            stats["filters"]+=1
        else:
            assert p+s in cond or s+z in cond
            stats["activations"]+=1
assert not next(pos,None)
assert path[0]==path[-1] and stats["swaps"]==5
assert stats['filters']==7 and stats['activations']==3

# Numerical margins, natural logarithm. exp(5)>128 by a lower Taylor sum.
from math import factorial
assert sum(Q(5**k,factorial(k)) for k in range(10))>128
assert Q(100+21*5,99)*100 < 220
assert Q(7,5)*(Q(1,4)-Q(44,800)-Q(110,1600))/1600 > Q(1,10000)
for scaled,denom in [(True,36),(False,16)]:
    eps=Q(1,denom)
    factor=Q(1,32) if scaled else Q(3,256)
    # upper bound = factor*eps/(2-eps) normalized by rho^4
    assert (1-eps/(2-eps))**2/2048 > factor*eps/(2-eps)
doc=Path(__file__).resolve().parents[1]/"pair-charts.md"
if doc.exists():
    assert schedule in doc.read_text()
print(dict(stats))
