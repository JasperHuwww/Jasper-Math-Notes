from allwords import *
from operator import xor
from functools import reduce

def form(a,b,L,T):
    right=b
    vals={i:1<<j for j,i in enumerate("TXijklo")}
    vals["d"]=reduce(xor,map(vals.get,a))
    vals["e"]=reduce(xor,map(vals.get,b))
    E=[]
    for j,w in (('d',a),('e',b)):
        E.append(('X',j,'X'+w[::-1]))
    for root, words in zip(('T','X'),(L,T)):
        for w in sorted(words - ({'d','e'} if root=='X' else set()),key=lambda z:(len(z),z)):
            b=w[-1]
            name=root+w
            prev={"Xd":"X"+a[::-1],"Xe":"X"+right[::-1]}.get(name[:-1],name[:-1])
            vals[name]=vals[prev]^vals[b]
            E.append((prev,b,name))
    return E,vals

def peel(E,P):
    while True:
        count = Counter(x for e in E+P for x in e)
        z=next(((i,x) for i,e in enumerate(E) for x in e if count[x]==1),None)
        if z is None:break
        i,x=z
        P=P+[tuple(y for y in E[i] if y!=x)]
        E=E[:i]+E[i+1:]
    return E,P
def forest(E):
    if not E:return True
    c=Counter(x for e in E for x in e)
    F=[e for e in E if min(c[x] for x in e)>1]
    return len(F)<len(E) and forest(F)
def valid(E,S):
    # one tree or a triple with attached trees
    cur=set()
    pairs=[]
    for e in E:
        z=set(e)&S
        if len(z)==3:
            if cur:return False
            cur=z
        elif len(z)==2:pairs.append(z)
        elif len(z)==1:return False
    if not cur:cur.add(next(iter(S)))
    if len(S)!=len(cur)+len(pairs):return False
    while pairs:
        left=[]
        for e in pairs:
            if e&cur:cur|=e
            else:left.append(e)
        if len(left)==len(pairs):return False
        pairs=left
    return cur==S
def find(E,P,v,cutonly=False):
    live={x for e in E+P for x in e}
    opens={x for p in P for x in p}
    supports={frozenset(x for x in live if bin(v[x]&i).count("1")%2) for i in range(1,128)}
    small=sorted((s for s in supports if s&opens and valid(E,s)),key=len)
    for T in small:
        crossing=[(x,y) if x in T else (y,x) for x,y in P if (x in T)!=(y in T)]
        if not crossing:continue
        pos=sorted({s-T for s in small if not T&s},key=len)
        used=Counter(y for x,y in crossing)
        for U in pos:
            if sum(used[x] for x in U)==1:
                if not forest([e for e in E if not (T|U).intersection(e)]): continue
                return T,U,U,next((x,y) for x,y in crossing if y in U)
        if cutonly:continue
        for i,U in enumerate(pos):
            for W in pos[:i]:
                if sum(used[x] for x in W&U)!=1:continue
                if not valid(E,U|W):continue
                if not forest([e for e in E if not (T|U|W).intersection(e)]): continue
                return T,U,W,next((x,y) for x,y in crossing if y in U&W)
    return None

def reduce_graph(E,v,report=False):
    P=[]
    record=[]
    while True:
        E,P=peel(E,P)
        if len(E)==0 or not P:return E,P,record
        z=find(E,P,v)
        if z is None:return E,P,record
        record.append(z)
        x,y=z[3]
        P.remove((x,y) if (x,y) in P else (y,x))

def allpatterns(depth,cross=False):
    for a,b in product(('ijo','ioj','oij'),('lko','lok','olk')):
        for h,U,V in generate((a,b[::-1]),(b,a[::-1]),depth,0,True,cross):
            for g,U1,V1 in generate(('d',b[::-1]),(b,'d'),3,1):
                for f,U2,V2 in generate(('e',a[::-1]),(a,'e'),3,1):
                    yield a,b,h,g,f,U|U1|U2,V|V1|V2
if __name__=='__main__':
    samples=[]
    for a,b,h,g,f,U,V in allpatterns(10):
        E,v=form(a,b,U,V)
        R,Q,c=reduce_graph(E,v)
        samples.append((len(R),len(Q),-len(c),a,b,h,R,Q,c))
    print(len(samples))
    for z in sorted(samples)[:2]:
        print(z[:6],z[6],z[7],[(len(t),len(u),len(v),pair) for t,u,v,pair in z[8]])

