"""Integer comparisons for positive walks and independent colour profiles."""
from collections import Counter
from itertools import permutations, product, combinations
from math import factorial
from fractions import Fraction as Q

cnt=Counter()


def traces(n,a,b,ell):
    D=range(n)
    pp=list(permutations(D))
    states=list(product(permutations(D,a),permutations(D,b)))
    idx={v:i for i,v in enumerate(states)}
    maps={}
    for p in pp:
        maps[p]=[idx[tuple(p[x] for x in X),tuple(p.index(y) for y in Y)] for X,Y in states]
    law=Counter()
    traces=Counter()
    for menu in product(pp,repeat=n):
        labels=range(len(states))
        latin=all(len(set(row))==n for row in zip(*menu))
        # Unnormalized W^t W maps a column i to its equal-output neighbours.
        cols=[[maps[p][i] for p in menu] for i in labels]
        back=[[] for i in labels]
        for j in labels:
            for t in cols[j]:
                back[t].append(j)
        gram=[Counter(j for t in row for j in back[t]) for row in cols]
        assert all(sum(gi.values())==n*n for gi in gram)
        tr=0
        for i in labels:
            dist={i:1}
            for h in range(ell):
                nxt=Counter()
                for j,w in dist.items():
                    for k,u in gram[j].items():
                        nxt[k]+=w*u
                dist=nxt
            tr+=dist[i]
        assert tr>=n**(2*ell)
        for tag in [0,1] if latin else [0]:
            law[tag]+=1
            traces[tag]+=tr
        cnt['trace powers']+=1
    # Maximum actual ratio for all partial Latin constraints.
    hits=Counter()
    for menu in product(pp,repeat=n):
        if not all(len(set(row))==n for row in zip(*menu)):
            continue
        triples=[(i,x,p[x]) for i,p in enumerate(menu) for x in D]
        for h in range(min(n*n,2*ell*(a+b))+1):
            for pattern in combinations(triples,h):
                hits[pattern]+=1
    ratio=max(Q(c*n**len(pat),law[1]) for pat,c in hits.items())
    for pat,c in hits.items():
        cc=Counter(i for i,x,y in pat)
        independent=Q(1)
        for j in cc.values():
            independent*=Q(factorial(n-j),factorial(n))
        assert Q(c,law[1])<=ratio*independent
        cnt['containment comparisons']+=1
    assert Q(traces[1],law[1])<=ratio*Q(traces[0],law[0])


def profile(A,n):
    D=range(n)
    marg=[[sum(A[x,y,s] for s in D) for y in D] for x in D]
    full=partial=0
    for x,y,u,v,s in product(D,repeat=5):
        h=A[x,y,s]*A[u,v,s]
        full+=h*marg[x][v]*marg[u][y]
        partial+=h*A[x,v,s]*marg[u][y]
    delta=Q(sum(A.values()),n**3)
    t=Q(full,n**7)
    assert t>=delta**6
    cnt['palette powers']+=1
    return delta,t,Q(partial,n**6)


def colours():
    D=range(2)
    for mask in range(256):
        for perm in permutations(range(3)):
            A={xyz:(mask>>sum(xyz[perm[j]]<<j for j in range(3)))&1
               for xyz in product(D,repeat=3)}
            d,t,_=profile(A,2)
            direct=sum(A[x,y,s]*A[u,v,s]*A[x,v,z]*A[u,y,w]
                       for x,y,u,v,s,z,w in product(D,repeat=7))
            assert t==Q(direct,128)
            cnt['seven independent variables']+=1
    d,t,_=profile({w:int(len(set(w))>1) for w in product(D,repeat=3)},2)
    assert (d,t)==(Q(3,4),Q(19,64))
    signed={(x,y,s): (1+(Q(1,2) if s else Q(-1))*(-1)**(x+y))/2
            for x,y,s in product(range(4),repeat=3)}
    d,t,l=profile(signed,4)
    assert l/d**4==1-Q(5,256)
    assert t/d**4==1+Q(7,16)*Q(1,8)**2
    for m in (3,5,7,9,11):
        for size in (1,2,3):
            for S in combinations(range(m),size):
                if any((a+b-2*c)%m==0 for a,b,c in permutations(S,3)):
                    continue
                E=[(a,(a+d)%m,(a+2*d)%m) for a in range(m) for d in S]
                for i in range(3):
                    pairs=[(e[(i+1)%3],e[(i+2)%3],e[i]) for e in E]
                    shadow={(x,y) for x,y,z in pairs}
                    assert len(shadow)==len(E)
                    count=sum(z==w and (x,v) in shadow and (u,y) in shadow
                              for x,y,z in pairs for u,v,w in pairs)
                    assert count==len(E)
                    cnt['three progression orientations']+=1


if __name__=='__main__':
    for n in (2,3):
        for a,b in ((1,1),(2,0),(2,1),(2,2)):
            traces(n,a,b,a+b+1)
    colours()
    print(cnt)
