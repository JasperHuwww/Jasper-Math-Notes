"""Integer checks for universal-switching.md. No removal or limiting inference."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random

from check_codex_pivots import partial_latin

rng = Random(12227)
counts = Counter()


def prism(E,n):
    L = {(x,i):v for x,i,v in E}
    N = {(v,x):i for x,i,v in E}
    T = {(i,v):x for x,i,v in E}
    assert len(L) == len(N) == len(T) == len(E)
    labels = range(n)
    roots = defaultdict(list)
    for (a,s),t in L.items():
        for b in labels:
            r = T.get((b,t))
            if (r,s) in L:
                roots[a,b,L[r,s]].append((r,s,t))
    color = {e:rng.choice([-1,1]) for e in L}
    minus,plus = set(),set()
    loads,loadp = Counter(),Counter()
    same = squares = allsame = 0
    for (a,b,c), reps in roots.items():
        marked = sum(color[a,s]==color[r,b] for r,s,t in reps)
        same += marked * len(reps)
        squares += marked**2
        for (r,s,t),(p,j,u) in product(reps, repeat=2):
            assert N[t,r]==b and T[s,t]==a
            assert T[s,L[p,j]]==r and N[L[a,j],p]==b
            assert T[N[t,r],u]==p and N[u,T[s,t]]==j
            assert L[r,s]==L[p,j]==c
            km = (a,s,p,j)
            kp = (r,s,t,u)
            assert km not in minus and kp not in plus
            minus.add(km)
            plus.add(kp)
            loads[a,s,r,b] += 1
            loadp[r,s,p,j] += 1
            allsame += color[a,s]==color[r,b]
    assert allsame==same and squares<=same
    assert max(loads.values(),default=0)<=n
    assert max(loadp.values(),default=0)<=n
    assert len(minus)==len(plus)==sum(len(S)**2 for S in roots.values())
    counts["systems"]+=1
    counts["representation pairs"]+=len(minus)
    # Sign test only at actual triangular angles, leaving flip errors explicit.
    for i,j in combinations(labels,2):
        agree = mult = bad = 0
        for t in labels:
            a,r=T.get((i,t)),T.get((j,t))
            if a is None or r is None:
                continue
            d = int((a,j) in L)+int((r,i) in L)
            bad += d!=1
            if color[a,i]==color[r,j]:
                agree+=1
                mult+=d
        assert abs(agree-mult)<=bad
        counts["pair tests"]+=1


def paths(n,latin,ell):
    # On a subset of a full letter table choose a short list of restricted
    # maps in both directions.  Do not assume either map is an involution.
    r = range(n)
    perms = list(permutations(r))
    arcs=set()
    maps=[]
    for typ, p,q in rng.sample(list(product((1,-1),perms,perms)),min(12*n,2*len(perms)**2)):
        M={}
        for (a,d),v in latin.items():
            dest = (p[a],q[d]) if typ==1 else (p[d],q[a])
            if latin.get(dest)==v and dest!=(a,d) and (typ,(a,d),dest) not in arcs:
                M[a,d]=dest
                arcs.add((typ,(a,d),dest))
        if M:
            maps.append((typ,p,q,M))
        if len(maps)>=n*2:
            break
    if not maps:
        return
    inv = lambda p:tuple(p.index(k) for k in r)
    for typ,p,q,M in maps[:]:
        maps.append((typ,inv(p if typ==1 else q),inv(q if typ==1 else p),
                     {v:k for k,v in M.items()}))
    m=len(maps)
    B=max(Counter((a,b) for _,_,_,M in maps for a,b in M.items()).values())
    assert B<=4

    def chains(j):
        A=defaultdict(list)
        for start in latin:
            current=[((),1,start)]
            for step in range(j):
                cur=[]
                for word,sgn,x in current:
                    for m0,(sign,p,q,M) in enumerate(maps):
                        if x not in M:
                            continue
                        y=M[x]
                        assert y==((p[x[0]],q[x[1]]) if sign>0 else (p[x[1]],q[x[0]]))
                        cur.append((word+(m0,),sgn*sign,y))
                current=cur
            degree=Counter()
            for word,sgn,x in current:
                assert latin[x]==latin[start]
                A[start,sgn].append((word,x))
                degree[x]+=1
            assert max(degree.values(),default=0)<=m**(j-1)*B
        return A

    for rlen in range(1,ell):
        slen=ell-rlen
        left,right=chains(rlen),chains(slen)
        faces=[Counter() for _ in range(4)]
        outputs=Counter()
        walkcount = 0
        for a,d in latin:
            for b,(x,i) in left[(a,d),1]:
                for c,(y,j) in right[(a,d),-1]:
                    if (x,j) not in latin or (y,i) not in latin:
                        continue
                    assert latin[x,i]==latin[y,j]==latin[a,d]
                    if (x,i)==(y,j):
                        walkcount+=1
                        for face,key in zip(faces,[(a,d,b),(a,d,c),(a,b,c),(d,b,c)]):
                            face[key]+=1
                    else:
                        outputs[(x,i),(y,j)]+=1
        for face,bd in zip(faces,(B*m**(slen-1),B*m**(rlen-1),1,1)):
            assert max(face.values(),default=0)<=bd
        assert max(outputs.values(),default=0)<=n*B*B*m**(ell-2)
        assert all(sum(f.values())==walkcount for f in faces)
        counts["splits"]+=1
        counts["closed path pairs"]+=walkcount
        counts["distinct output pairs with multiplicity"]+=sum(outputs.values())


def cuts(n):
    r=range(n)
    A=[[0]*n for _ in r]
    for i,j in combinations(r,2):
        A[i][j]=A[j][i]=rng.randrange(5)
    parts=[rng.randrange(3) for _ in r]
    # Block test in units with pair weight the same on an entire block.
    P=[[rng.randrange(5) for j in range(3)] for i in range(3)]
    H=[rng.randrange(2) for _ in r]
    col=[rng.randrange(2) for _ in r]
    def uncut(s):
        return sum(P[parts[i]][parts[j]] for i,j in product(r,repeat=2) if s[i]==s[j])
    low=min(uncut(s) for s in product((0,1),repeat=n))
    z=Counter(parts)
    a=Counter((parts[i],col[i]) for i in r if H[i])
    b=Counter(parts[i] for i in r if H[i])
    real=sum(P[parts[i]][parts[j]] for i,j in product(r,repeat=2)
             if H[i] and H[j] and col[i]==col[j])
    assert real==sum(P[i][j]*a[i,k]*a[j,k] for i,j,k in product(range(3),range(3),range(2)))
    # Diagonal loss at most 4n. Each factor in the doubled active block
    # changes by abs(2b-z) in total over signs, by the chosen proportions.
    err=sum(abs(2*b[i]-z[i]) for i in range(3))
    assert 4*real+4*n+12*n*err>=low
    counts["block tests"]+=1


if __name__=="__main__":
    for n in range(1,4):
        for E in partial_latin(n):
            prism(E,n)
    for n in range(2,7):
        for h in range(25):
            E={(a,b):(a+b)%n for a,b in product(range(n),repeat=2)
               if h<3 or rng.randrange(5)}
            prism([(*e,v) for e,v in E.items()],n)
            if n<=5:
                paths(n,E,4 if n<=4 else 3)
            cuts(n)
    print(dict(counts))
