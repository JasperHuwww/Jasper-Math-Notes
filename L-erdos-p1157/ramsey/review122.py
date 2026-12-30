"""Independent exact arithmetic checks for the symmetric/alternating return scores.
Use unordered pairs as coordinates, with signed transport in the alternating copy.
No code from the peer's test is imported.
"""
from itertools import product, permutations, combinations
from collections import Counter
from math import comb
from random import Random


def projection(n,sign):
    edges=list(combinations(range(n),2))
    den=n*(n-1)*(n-2)
    # star incidence vectors for +, oriented differences for -
    B=[[int(i==u)+sign*int(i==v) for i in range(n)] for u,v in edges]
    def entry(a,b):
        cross=sum(x*y for x,y in zip(B[a],B[b]))
        correction=n*((n-1)*cross-2) if sign==1 else (n-1)*(n-2)*cross
        return den*int(a==b)-correction
    P=[[entry(a,b) for b in range(len(edges))] for a in range(len(edges))]
    for a,row in enumerate(P):
        for i in range(n):
            assert sum(x*v[i] for x,v in zip(row,B))==0
        for b,row2 in enumerate(P):
            assert sum(x*y for x,y in zip(row,row2))==den*row[b]
    assert sum(row[a] for a,row in enumerate(P))==den*(comb(n,2)-n+(sign<0))
    return P


def scores(n,f):
    d=len(f)
    fixed=sum(i==j for i,j in f.items())
    both=len(set(f)&set(f.values()))
    c2=sum(i<j and f.get(j)==i for i,j in f.items())
    den=n*(n-1)*(n-2)
    a=fixed*(d-1)
    b=both-fixed
    return {1:den*(comb(fixed,2)+c2) - n*(n-1)*(a+b) + n*d*(d-1),
           -1:den*(comb(fixed,2)-c2) - (n-1)*(n-2)*(a-b)}


def transport(f,edge):
    i,j=edge
    if i not in f or j not in f:
        return None
    a,b=f[i],f[j]
    return ((a,b),1) if a<b else ((b,a),-1)


def all_injections(n):
    edges=list(combinations(range(n),2))
    ind={e:i for i,e in enumerate(edges)}
    P={s:projection(n,s) for s in (1,-1)}
    k=0
    for d in range(n+1):
        for dom in combinations(range(n),d):
            pairs=list(combinations(dom,2))
            for img in permutations(range(n),d):
                f=dict(zip(dom,img))
                s=scores(n,f)
                t1=t2=0
                for edge in pairs:
                    target,parity=transport(f,edge)
                    a,b=ind[edge],ind[target]
                    t1+=P[1][a][b]
                    t2+=parity*P[-1][a][b]
                assert (t1,t2)==(s[1],s[-1])
                k+=1
    return k


def check_words(n,H,length,restricted):
    edges=list(combinations(range(n),2))
    ind={e:i for i,e in enumerate(edges)}
    P={s:projection(n,s) for s in (1,-1)}
    G=[{v:k for k,v in f.items()} for f in H]
    halves=[w for w in product(range(n),repeat=length)
            if not restricted or all(i!=j for i,j in zip(w,w[1:]))]
    def motion(w,x,y):
        for a in w:
            if x[0] not in H[a] or x[1] not in H[a] or y[0] not in G[a] or y[1] not in G[a]:
                return None
            x,y=tuple(G[a][i] for i in y),tuple(H[a][i] for i in x)
        return (ind[tuple(sorted(x))],ind[tuple(sorted(y))],x[0]>x[1],y[0]>y[1])
    # Sum norms of rows via the projection Gram matrix. All half-words
    # have equal parity, even when they swap the two input symmetry types.
    norm=Counter()
    for x,y in product(edges,repeat=2):
        paths=Counter(filter(lambda t:t is not None,(motion(w,x,y) for w in halves)))
        for (u,p),(v,q) in product(paths.items(),repeat=2):
            for a,b in product([1,-1],repeat=2):
                parity=(a if u[2]!=v[2] else 1)*(b if u[3]!=v[3] else 1)
                norm[a,b]+=p*q*parity*P[a][u[0]][v[0]]*P[b][u[1]][v[1]]
    def track(w,h,g):
        t=dict(enumerate(range(n)))
        for i in w:
            t={k:h[i][v] for k,v in t.items() if v in h[i]}
            h,g=g,h
        return scores(n,t)
    rhs=Counter()
    for left,right in product(halves,repeat=2):
        w=left+right
        R,C=track(w,H,G),track(w,G,H)
        for a,b in product([1,-1],repeat=2):
            rhs[a,b]+=R[a]*C[b]
    assert all(norm[a,b]==rhs[a,b]>=0 for a,b in product([1,-1],repeat=2))
    return 4


def sign_counts():
    # Project the permutation representation of the row and column swaps
    # onto the four characters using exact traces on the seven supports.
    cells=list(product(range(2),repeat=2))
    D=[set(t) for r in range(5) for t in combinations(cells,r)
       if len({x for x,y in t})==len({y for x,y in t})==2]
    assert len(D)==7
    H=[]
    for a,b in product([1,-1],repeat=2):
        trace=0
        for u,v in product(range(2),repeat=2):
            trace+=a**u*b**v*sum({(x^u,y^v) for x,y in t}==t for t in D)
        H.append(trace//4)
    assert H==[3,1,1,2]
    return H


def join_checks(n,H,length):
    G=[{v:k for k,v in f.items()} for f in H]
    def track(w,h,g):
        t=dict(enumerate(range(n)))
        for i in w:
            t={k:h[i][v] for k,v in t.items() if v in h[i]}
            h,g=g,h
        fixed=sum(i==j for i,j in t.items())
        return scores(n,t),fixed*(fixed-1)
    def sequence(w):
        R,r=track(w,H,G)
        C,c=track(w,G,H)
        return {(a,b):R[a]*C[b] for a,b in product([1,-1],repeat=2)},r*c
    totals=Counter()
    for w in product(range(n),repeat=2*length):
        if any(w[k-1]==w[k] for k in range(1,len(w)) if k!=length):
            continue
        category=(w[0]==w[-1],w[length-1]==w[length])
        signs,_=sequence(w)
        for key,z in signs.items():
            totals[key,category]+=z
    vals={}
    shorter=sum(sequence(w)[1] for w in product(range(n),repeat=2*length-2))
    den=n*(n-1)*(n-2)
    for key in product([1,-1],repeat=2):
        a,b,c,d=[totals[key,q] for q in product([False,True],repeat=2)]
        # a = fully reduced, d = both joins identified
        assert min(a+b+c+d,b+d,c+d,d)>=0
        assert max(b+d,c+d,d)<=n*shorter*den*den
        assert -n*shorter*den*den<=b+c+d<=2*n*shorter*den*den
        vals[key]=(a+b+c+d,a)
    return vals


def test_joins():
    example=[{0:0,1:3},{0:1,1:0,2:3},{0:2,1:1,3:3},{0:3,3:0}]
    assert join_checks(4,example,1)[1,1]==(1248,-32)
    rng=Random(1157)
    count=0
    for n in (3,4,5):
        cases=[example] if n==4 else []
        for b in (1,0.93,0.75):
            cases.append([{x:(x+i)%n for x in range(n) if rng.random()<b} for i in range(n)])
        for H in cases:
            for length in (1,2,3):
                count+=len(join_checks(n,H,length))
    return count


if __name__=='__main__':
    print("join inequalities",test_joins(),flush=True)
    print("characters",sign_counts(),flush=True)
    rng=Random(20261227)
    tested=0
    for n in (3,4,5):
        for mask in (1,0.87,0.65):
            H=[{i:(i+a)%n for i in range(n) if rng.random()<mask} for a in range(n)]
            for length in (1,2,3):
                for restricted in (False,True):
                    tested+=check_words(n,H,length,restricted)
    print("word identities",tested,flush=True)
    print("partial injections",sum(all_injections(n) for n in range(3,8)),flush=True)
