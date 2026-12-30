"""Finite gluing tests for prism-components.md.

Use blocks of a binary addition table with one common middle label.
Scale hypotheses on the ambient moment are replaced here by checking
all the local degree and reserve prerequisites on each tested graph.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from random import Random

rng=Random(1157700)
stats=Counter()


def trial(size,blocks,L):
    b=0
    roots=[]
    P={}
    J={}
    M={}
    def add(edge):
        x,y,z=edge
        assert (x,y) not in P and (y,z) not in J and (x,z) not in M
        P[x,y]=z
        J[y,z]=x
        M[x,z]=y
    arms={}
    family=[]
    for block in range(blocks):
        I=range(size*block,size*(block+1))
        for i in I:
            add((i,b,i))
        for r in range(size):
            a=block*size+r+blocks*size
            roots.append(a)
            for i in I:
                j=1+block*size+((i%size)^r)
                u=(a,i,j)
                arms[u]=((a,j,i),(i,j,a),(i,b,i))
                add(arms[u][0])
                add(arms[u][1])
            for i,k in combinations(I,2):
                family.append(((a,i,1+block*size+((i%size)^r)),
                               (a,k,1+block*size+((k%size)^r))))
    assert all((a,b) not in P and (b,a) not in J and (a,a) not in M for a in roots)
    rng.shuffle(family)
    seed=family[0]
    A=seed[0][0]
    SI={u[1] for u in seed}
    def slots(rec):
        return tuple((d,*sorted(u[d] for u in rec)) for d in (1,2))
    def cells(inc):
        return {e for u in inc for e in arms[u]}
    def cnt(E):
        return sum(len(set(v)) for v in zip(*E))
    def recover(rec):
        u,v=rec
        a,j1,t1=arms[u][0]
        i2,j2,c=arms[v][1]
        t2=P[a,j2]
        letter=M[i2,t2]
        i1=J[letter,t1]
        assert a==c and letter==b and rec==((a,i1,j1),(a,i2,j2))
    for rec in family:
        recover(rec)
        stats['decoded records']+=1
    extra=[u for u in arms if u[0]==A and u not in seed][:L+4]
    usedJ={u[2] for u in extra+list(seed)}
    chosen=[]
    for rec in family:
        if {u[1] for u in rec}!=SI or any(u[2] in usedJ for u in rec):
            continue
        chosen.append(rec)
        usedJ.update(u[2] for u in rec)
        if len(chosen)==3:
            break
    assert len(chosen)==3
    blockedI={u[1] for u in extra}
    spare=next(i for i in range(size*blocks) if i not in SI|blockedI)
    blockedI.add(spare)
    blockedJ=usedJ-{u[2] for u in seed}
    blockedA={rec[0][0] for rec in chosen}
    records=[rec for rec in family if not any(
        u[0] in blockedA or u[1] in blockedI or u[2] in blockedJ for u in rec)]
    # The small test boards can have singleton slots after blocking.
    # Take the 2-core explicitly and verify that the seed survived.
    while True:
        deg=Counter(slot for rec in records for slot in slots(rec))
        if min(deg.values())>=2:
            break
        kept=[rec for rec in records if all(deg[s]>=2 for s in slots(rec))]
        stats['peeled records']+=len(records)-len(kept)
        records=kept
    assert records[0]==seed
    adjacent=defaultdict(list)
    for rec in records:
        for slot in slots(rec):
            adjacent[slot].append(rec)
    assert min(map(len,adjacent.values()))>=2
    seen=set()
    inc=set()
    prefix=[]
    oldW=0
    for start in records:
        if start in seen: continue
        if inc:
            E=cells(inc)
            assert cnt(E)-len(E)<=1
        stats['components']+=1
        q=deque([start])
        seen.add(start)
        while q:
            rec=q.popleft()
            new=set(rec)-inc
            stats['steps with '+str(len(new))+' new incidences']+=1
            if new:
                inc.update(new)
                E=cells(inc)
                I0={u[1] for u in inc}
                J0={u[2] for u in inc}
                A0={u[0] for u in inc}
                d,v=len(E),cnt(E)
                assert d==2*len(inc)+len(I0)
                assert v==1+2*len(A0)+len(J0)+2*len(I0)
                slack=3+d-v
                W=d+(slack+1)//2
                assert slack>=0 and W<=oldW+9
                if slack: stats['positive slack']+=1
                if W<=230: prefix.append((W,slack,E))
                oldW=W
            for slot in slots(rec):
                for nxt in adjacent.pop(slot,[]):
                    if nxt not in seen:
                        q.append(nxt)
                        seen.add(nxt)
    assert cnt(cells(inc))-len(cells(inc))<=1 and oldW>230
    # Extra private matching for the disjoint padding step.
    off=3*blocks*size+2
    fill=[(off+i,off+i,off+i) for i in range(230)]
    for edge in fill: add(edge)
    for e in range(12,221):
        k=min(L//2,(e-12)//3)
        W,h,base=max((s for s in prefix if s[0]<=e-3*k-6),key=lambda p:p[0])
        r=e-W-3*k
        assert 6<=r<=14
        x,y=next((x,y) for x,y in product(range(5),range(4)) if 3*x+4*y==r)
        E=base|cells(extra[L:L+x])|cells([u for rec in chosen[:y] for u in rec])
        if h%2:
            E.add((spare,b,spare))
            stats['odd slack']+=1
        E.update(fill[:h//2])
        for pick in combinations(extra[:L],k):
            final=E|cells(pick)
            assert len(final)==e and cnt(final)==e+3
            assert all((u[1],b,u[1]) in final if u in pick else
                       (u[1],b,u[1]) not in final for u in extra[:L])
            stats['exact supports']+=1
    stats['boards']+=1


if __name__=='__main__':
    for _ in range(4):
        trial(32,2,4)
        trial(32,1,6)
    print(dict(stats))
