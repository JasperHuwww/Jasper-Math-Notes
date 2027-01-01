"""Pinched cubic traces and the surviving three-edge tree configurations."""
from collections import Counter
from itertools import product
from random import Random
from check_crossed_name_trace import groups
from check_six_arm_returns import base_test, power_rows, trace
from check_split_returns import transpose


def drop_flags(w):
    a,b,c,d,e,f=w
    return (a==b and c==d and e==f,b==c and d==e and f==a)


def trees(G,legal):
    m=len(G)
    H=range(m)
    P=[[row.index(z) for z in H] for row in G]
    Q=[[col.index(z) for z in H] for col in zip(*G)]
    out=Counter()
    for w in legal:
        if sorted(Counter(w).values())!=[2,2,2]:
            continue
        flags=drop_flags(w)
        for start in H:
            x=start
            cells=[]
            for j,z in enumerate(w):
                y=P[x][z] if j%2 else Q[x][z]
                cells.append((x,y) if j%2 else (y,x))
                x=y
            assert x==start
            if len(set(cells))>3:
                out["singleton-cell"]+=1
                continue
            assert len(set(cells))==3
            degrees=[Counter(e[t] for e in set(cells)) for t in (0,1)]
            leaves=[(t,x) for t in (0,1) for x,d in degrees[t].items() if d==1]
            assert len(leaves) in (2,3)
            out["path" if len(leaves)==2 else "star"]+=1
            for axis in (0,1,2):
                if flags[axis%2]:
                    continue
                choices=[(t,x) for t,x in leaves if t!=axis]
                assert choices
                for t,x in choices:
                    i,j=[b for b,e in enumerate(cells) if e[t]==x]
                    assert (j-i)%6 in (1,5) and w[i]==w[j]
                out["surviving"]+=1
    return out


def gram_test(A,h):
    AT=transpose(A)
    full=sum(v*v for _,r in power_rows(A) for v in r.values())
    def name(p):
        return tuple(v//h for v in p)
    D={}
    for i,r in A.items():
        d=Counter()
        for j,c in r.items():
            for k,v in AT[j].items():
                if name(i)==name(k):
                    d[k]+=c*v
        D[i]=d
    pin=sum(v*w*D[l][i] for i,r in D.items() for j,v in r.items()
            for l,w in D[j].items() if v and w)
    assert 0<=pin<=full
    return full,pin


def physical(G,h,legal,rng,separated=False):
    m=len(G)
    n=m*h
    H=range(h)
    I=range(n)
    perm={(i,j):[rng.sample(H,h) for _ in range(3)] for i,j in product(range(m),repeat=2)}
    T=[]
    for x in I:
        row=[]
        for y in I:
            a,b,c=perm[x//h,y//h]
            row.append(G[x//h][y//h]*h+c[(a[x%h]+b[y%h])%h])
        T.append(row)
    W=[[rng.choice((-1,1,1,0)) for y in I] for x in I]
    M=[[r.index(z) for z in I] for r in T]
    N=[[list(col).index(z) for z in I] for col in zip(*T)]
    A={}
    for p in product(I,repeat=3):
        x,l,r=p
        row=Counter()
        if separated and l//h==r//h:
            A[p]={}
            continue
        for z in I:
            a,b,y=N[l][z],N[r][z],M[x][z]
            for t in H:
                c=y//h*h+t
                row[c,a,b]+=W[a][l]*W[b][r]*(h*(c==y)-1)
        A[p]={x:q for x,q in row.items() if q}
    tot=Counter()
    pins=0
    for names in legal:
        flags=drop_flags(names)
        eq=[]
        if sorted(Counter(names).values())==[2,2,2]:
            eq=[tuple(i for i,s in enumerate(names) if s==t) for t in set(names)]
        freq=Counter()
        for letters in product(H,repeat=6):
            w=tuple(z*h+v for z,v in zip(names,letters))
            root=trace(M,N,w)
            aux=Counter()
            for start in I:
                v=start
                val=1
                for i,z in enumerate(w):
                    if i%2:
                        t=M[v][z]
                        val*=W[v][t]
                    else:
                        t=N[v][z]
                        val*=W[t][v]
                    v=t
                if v==start:
                    aux[start//h]+=val
                    for a,b in eq:
                        if letters[a]==letters[b]:
                            freq[start//h,a,b]+=1
            c=(root-m)*sum(a*b for i,a in aux.items() for j,b in aux.items()
                           if not separated or i!=j)
            tot["full"]+=c
            for side in (0,1):
                if flags[side]:
                    tot[side]+=c
        for a,b in eq:
            for j in range(m):
                assert freq[j,a,b]==h**5
                pins+=1
    for side,U in enumerate((A,transpose(A))):
        full,drop=gram_test(U,h)
        assert full==tot["full"]*h**6 and drop==tot[side]*h**6
    return len(legal)*h**6,pins,int(tot[0]!=tot[1])


if __name__=="__main__":
    rng=Random(11571348)
    gs=dict(groups())
    stats=Counter()
    out=[]
    for k in ("C2","C3","C5","S3","D8"):
        G=gs[k]
        legal,K=base_test(G)
        stats+=trees(G,legal)
        if k in ("C2","C3"):
            out.append(physical(G,2,legal,rng))
        if k=="C2":
            out.append(physical(G,3,legal,rng))
    print("tree counts",stats)
    print("signed side tests",2*len(out),"words, conditional pins, unequal sides",
          tuple(map(sum,zip(*out))))
