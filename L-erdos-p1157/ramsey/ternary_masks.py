"""Local binary projective constraints with a private ternary completion."""
from itertools import product, permutations, combinations
from collections import Counter
V = range(1,8)
def line(a,b):
    return next((x,y,x^y) for x,y in permutations((a,b,a^b),2)
                if (x&-x)<(y&-y) and not x&(y&-y))
lines = sorted(set(line(a,b) for a,b in combinations(V,2)))
T = sorted(t for t in product(range(3),repeat=3) if sum(t)%3==1)
types = range(9)
masks = range(1,512)
def view(B,i,p):
    return T[i][B.index(p)]
def finish(p,q,x,y):
    B=line(p,q)
    a={p:x,q:y,p^q:(1-x-y)%3}
    return T.index(tuple(a[j] for j in B))
def mask(S):
    return sum(1<<j for j in set(S))
def ids(b):
    return tuple(i for i in types if (b>>i)&1)
def direction(p,h):
    B=line(p,h)
    return int((B.index(p)+1)%3 != B.index(h))
def local():
    sails=set()
    pairs=set()
    edges={h:[] for h in V}
    triangles=set()
    for h in V:
        planes=[B for B in lines if h not in B]
        for B in planes:
            for a,x in product(types,range(3)):
                hits = [(finish(p,h,view(B,a,p),x),direction(p,h)) for p in B]
                sails.add((mask([a]+[j for j,s in hits]),sum(1<<(2*j+s) for j,s in set(hits))))
        for B,D in combinations(planes,2):
            z,=set(B)&set(D)
            x,y=set(B)-{z}
            u,v=x^h,y^h
            for a,b in product(types,repeat=2):
                if view(B,a,z)!=view(D,b,z):
                    continue
                i=finish(x,u,view(B,a,x),view(D,b,u))
                j=finish(y,v,view(B,a,y),view(D,b,v))
                pairs.add((mask([a,b,i,j]),min(i,j),max(i,j)))
                edges[h].append(((B,a),(D,b),i,j))
        for tri in combinations(planes,3):
            for a in product(types,repeat=3):
                P={}
                for B,i in zip(tri,a):
                    if any(P.get(x,u)!=u for x,u in zip(B,T[i])):
                        break
                    P.update(zip(B,T[i]))
                else:
                    # Three opposite leaf pairs, each with a common private profile.
                    three=sorted(finish(x,x^h,P[x],P[x^h]) for x in P if x<x^h)
                    assert len(three)==3
                    triangles.add((mask(list(a)+three),tuple(three)))
    return sorted(sails), sorted(pairs), sorted(triangles), edges

sails,pairs,triangles,edges=local()
def bounds(b):
    D=ids(b)
    fixed=0
    for m,s in sails:
        if b&m==m:
            fixed |= s
    mult={i:4 >> bin((fixed>>(2*i))&3).count("1") for i in D}
    rules=set([(i,j) for m,i,j in pairs if m&b==m])
    rules.update(t for m,t in triangles if m&b==m)
    cap={i:4 for i in D}
    for t in rules:
        for i in set(t):
            cap[i]=min(cap[i],1+(4-len(t))//t.count(i))
    best=0
    win=[]
    for xs in product(*(range(1,cap[i]+1) for i in D)):
        w=sum(mult[i]*x for i,x in zip(D,xs))
        if w<best: continue
        x=dict(zip(D,xs))
        if any(sum(x[i] for i in t)>4 for t in rules):continue
        if w>best:
            best=w
            win=[]
        win.append(xs)
    return best,mult,win

if __name__=="__main__":
    print("types",T)
    print("sail, pair and triangle constraints",len(sails),len(pairs),len(triangles))
    tab = [(bounds(b),b) for b in masks]
    print(Counter(x[0][0] for x in tab))
    # Restrict to the three outside-equal types.
    R = {i for i in types if T[i][0]==T[i][2]}
    assert max(sum(mu[i]*k for i,k in zip(ids(b),win) if i in R)
               for (_,mu,ws),b in tab for win in ws)==3
    print("maximum combined weight of the three middle types",3)
