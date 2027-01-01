"""Independent sixth trace, controlled label multiplicities, and word enumeration."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random
from check_crossed_name_trace import groups


def power_rows(mat):
    rev=defaultdict(dict)
    for i,rr in mat.items():
        for j,a in rr.items():
            rev[j][i]=a
    for i,rr in mat.items():
        p=Counter()
        for j,a in rr.items():
            for u,b in rev[j].items():
                p[u]+=a*b
        r=Counter()
        for u,w in p.items():
            if w:
                for v,a in mat[u].items():
                    r[v]+=w*a
        yield i,r


def base_test(G):
    m=len(G)
    inv=[r.index(0) for r in G]
    base={}
    for i,j in product(range(m),repeat=2):
        base[i,j]={(G[i][s],G[s][j]):1 for s in range(m)}
    tr6=sum(v*v for _,row in power_rows(base) for v in row.values())
    K=Q(tr6,m**6)
    assert K>=1
    # Compute the fifth power directly on the base.
    for i,r in power_rows(base):
        for j in base[i]:
            fifth=sum(r[v]*two2 for v,two2 in Counter(
                b for a in base[j] for b in base[a]).items())
            assert Q(fifth,m**5)==K/m**2
    legal=[]
    for a,b,c,d,e in product(range(m),repeat=5):
        u=G[G[d][inv[c]]][G[b][inv[a]]]
        f=G[inv[u]][e]
        if G[G[inv[a]][b]][G[G[inv[c]][d]][G[inv[e]][f]]]==0:
            legal.append((a,b,c,d,e,f))
    assert len(legal)==K*m**4
    return legal,K


def trace(M,N,w):
    out=0
    for i in range(len(M)):
        j=i
        for z in w:
            j=M[j][z]
            M,N=N,M
        out+=int(j==i)
    return out


def check(G,h,rng,use_bundle=True):
    legal,K=base_test(G)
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
    M=[[r.index(z) for z in I] for r in T]
    N=[[list(col).index(z) for z in I] for col in zip(*T)]
    totals=[0,0]
    no_single=wrong=0
    for l in legal:
        first=0
        for ts in product(H,repeat=6):
            w=tuple(a*h+b for a,b in zip(l,ts))
            r=trace(M,N,w)
            s=trace(N,M,w)
            first+=r
            wrong+=int(s!=r)
            no_single+=int(min(Counter(w).values())>=2)
            totals[0]+=(r-m)*s
            totals[1]+=(r-m)*s*s
        assert first==m*h**6
    assert no_single<=3**6*n**3
    if use_bundle:
        for t in (1,2):
            A={}
            for p in product(I,repeat=t+1):
                x,*vs=p
                r=Counter()
                for z in I:
                    us=tuple(N[v][z] for v in vs)
                    y=M[x][z]
                    for b in H:
                        j=y//h*h+b
                        r[(j,)+us]+=h*(j==y)-1
                A[p]=r
            sixth=sum(v*v for _,r in power_rows(A) for v in r.values())
            assert sixth==totals[t-1]*h**6
    return len(legal)*h**6,wrong,no_single,2*int(use_bundle)


def fixed_points(h,m):
    counts=Counter(sum(i==x for i,x in enumerate(p)) for p in permutations(range(h)))
    v=Counter({0:1})
    for _ in range(m):
        u=Counter()
        for i,a in counts.items():
            for j,b in v.items():u[i+j]+=a*b
        v=u
    assert sum(i*a for i,a in v.items())==m*sum(v.values())
    assert sum(i**3*a for i,a in v.items())<=(m**3+3*m*m+m)*sum(v.values())


if __name__=="__main__":
    rng=Random(11571335)
    gs=dict(groups())
    results=[check(gs[name],h,rng,b) for name,h,b in [
        ("C2",2,True),("C3",2,True),("C2",3,True),("S3",2,False),("D8",2,False)]]
    for h,m in product(range(1,8),range(1,12)):
        fixed_points(h,m)
    print("lifts",len(results),"legal physical words, changed by reversal, no singleton, bundle traces",
          tuple(map(sum,zip(*results))),"permutation moments",77)
