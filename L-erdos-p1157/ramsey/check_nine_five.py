"""Rooted search for high-density eight-block components of a partial S(4,5).
The chosen root tree has five, six or seven edges and at most two absent neighbours.
"""
from collections import Counter
from itertools import combinations, permutations
from time import monotonic

W = [bin(i).count("1") for i in range(1<<14)]
root=31
labels=[i for i in range(32) if W[i]==3]
def act(p,a):
    return sum(1<<p[j] for j in range(5) if a>>j&1)
actions=[{x:act(p,x) for x in labels} for p in permutations(range(5))]
stats=Counter()
profiles=Counter()
exceptions=Counter()
examples={}


def trees(n):
    def code(E,n):
        def rep(x,p):
            return tuple(sorted(rep(v,x) for v in range(n)
                                if v!=p and {v,x} in E))
        return min(rep(x,-1) for x in range(n))
    level={():[]}
    for size in range(2,n+1):
        nxt={}
        for E in level.values():
            for i in range(size-1):
                F=E+[{i,size-1}]
                nxt[code(F,size)]=F
        level=nxt
    assert len(level)=={6:6,7:11,8:23}[n]
    for T in level.values():
        # A fixed ordering, starting with a central pair.
        deg=Counter(x for e in T for x in e)
        yield [sum(1<<(x+5) for x in e) for e in
               sorted(T,key=lambda e:-sum(deg[x] for x in e))]


def extend(T,H,group,defects,cap):
    if not T:
        stats["trees"]+=1
        if cap==8:
            check(H,7)
        elif cap==6:
            regular(H)
        else:
            for B in extra:
                missing=defects+1
                for D in H[1:]:
                    if W[B&D]>=4:
                        break
                    missing+=W[B&D]<3
                    if missing>8:
                        break
                else:
                    check(H+[B],6)
        return
    for a in labels:
        if any(g[a]<a for g in group):
            continue
        B=a|T[0]
        bad=defects
        for D in H[1:]:
            p=W[B&D]
            if p>=4:
                break
            bad+=p<3
            if bad>cap:
                break
        else:
            extend(T[1:],H+[B],[g for g in group if g[a]==a],bad,cap)


extra=[b|4096 for b in range(4096) if W[b]==4 and W[b&root]<3]


def row_parts(H,K):
    c=0
    used=[]
    for i,e in enumerate(H):
        row=[]
        for a,b in K:
            if i in (a,b):
                q=H[a+b-i]&~e
                rem=[]
                for p in row:
                    if p&q: q|=p
                    else: rem.append(p)
                row=rem+[q]
        c+=len(row)
        used.append(sum(row))
    return c,used


def valid(H):
    for i in range(2,8):
        for J in combinations(H,i):
            v=0
            for b in J: v|=b
            if W[v]<i+5:
                return False
    return True


# A connected root of degree five in a 5-regular member graph. An absent
# block may be a geometric neighbour in another component.
def regular(H):
    candidates=[]
    for b in range(1<<13):
        if W[b]!=5 or W[b&root]>3:continue
        if W[b&root]==3 and b&6144!=6144:continue
        hits=[W[b&d] for d in H[1:]]
        if max(hits)<=3 and hits.count(3)>=4:
            candidates.append(b)
    for a,b in combinations(candidates,2):
        if (a|b)&6144!=6144 or W[a&b]>3:continue
        check(H+[a,b],5)


def check(H,deg):
    stats["hosts"]+=1
    assert len(H)==8
    # Take the angle component containing the chosen tree.
    K={(0,i) for i in range(1,deg+1)}
    others=[(i,j) for i,j in combinations(range(8),2) if W[H[i]&H[j]]==3 and (i,j) not in K]
    while True:
        found=set()
        for i,j in others:
            for p,q in K:
                if i in (p,q) and H[p+q-i]&H[j]&~H[i]:
                    found.add((i,j))
                    break
                if j in (p,q) and H[p+q-j]&H[i]&~H[j]:
                    found.add((i,j))
                    break
        if not found: break
        K.update(found)
        others=[a for a in others if a not in found]
    A=len(K)
    if A<20 or len(set().union(*K))<8:
        return
    if deg==5 and any(sum(i in a for a in K)!=5 for i in range(8)):return
    C,R=row_parts(H,K)
    if 2*A<5*C: return
    assert valid(H)
    # Require absence even in the full geometric projection within the family.
    for i,B in enumerate(H):
        for D in H:
            if W[B&D]==3:
                R[i]|=D&~B
    # Search for a prefix on at most five blocks. Its extension to eight
    # must be possible with only one additional point per new block.
    requests=set()
    for a,b in K:
        core=H[a]|H[b]
        others=set(range(8))-{a,b}
        for j in range(4):
            for J in combinations(others,j):
                v=core
                for d in J:v|=H[d]
                if W[v]>7+j:continue
                for i in (a,b):
                    z=v&~(R[i]|H[i])
                    while z:
                        x=z&-z
                        z-=x
                        requests.add((i,x))
    profiles[A,C,len(requests)]+=1
    if 2*A>=5*(C+len(requests)):
        key=(A,C,len(requests))
        exceptions[key]+=1
        examples.setdefault(key,H)


def run():
    start=monotonic()
    for n in (6,7,8):
        for T in trees(n):
            extend(T,[root],actions,0,n)
        print(n,stats,profiles,exceptions,examples,round(monotonic()-start,3),flush=True)
    assert not exceptions


if __name__=="__main__":
    run()
