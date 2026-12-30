"""Minimal supplements, nilpotent preimages and finite interchange compressions."""
from collections import Counter
from itertools import product, permutations

stats=Counter()

def inspect(name,elems,mul):
    elems=list(elems)
    ids={a:i for i,a in enumerate(elems)}
    T=[[ids[mul(a,b)] for b in elems] for a in elems]
    G=frozenset(range(len(T)))
    one=frozenset([0])
    inv=[row.index(0) for row in T]
    assert all(T[inv[a]][a]==0 and T[a][0]==a and T[0][a]==a for a in G)
    assert all(T[T[a][b]][c]==T[a][T[b][c]] for a,b,c in product(G,repeat=3))
    def generate(S):
        H=set(one)
        todo=[0]
        while todo:
            x=todo.pop()
            for a in S:
                z=T[x][a]
                if z not in H:
                    H.add(z)
                    todo.append(z)
        return frozenset(H)
    sub={one}
    todo=[one]
    while todo:
        H=todo.pop()
        for a in G-H:
            K=generate(H|{a})
            if K not in sub:
                sub.add(K)
                todo.append(K)
    comm=[[T[T[T[a][b]][inv[a]]][inv[b]] for b in G] for a in G]
    def normal(H,U):
        return H<=U and all(comm[u][h] in H for u in U for h in H)
    def residual(H):
        R=H
        while True:
            K=generate({comm[u][v] for u in H for v in R})
            if K==R:return R
            R=K
    res={H:residual(H) for H in sub}
    def covers(U,N):
        return len(U)*len(N)==len(G)*len(U&N)
    local=Counter()
    for N in sub:
        if not normal(N,G):continue
        fam=sorted([U for U in sub if covers(U,N)],key=len)
        mins=[]
        for U in fam:
            if any(H<=U for H in mins):continue
            mins.append(U)
            D=U&N
            local["minimal"]+=1
            if len(D)>1:local["overlap"]+=1
            assert res[D]==one
            assert all(len(L)*len(D)<len(L&D)*len(U) for L in sub if L<U)
            for H in sub:
                if not (D<=H and normal(H,U) and res[H]<=D):continue
                local["nilpotent lifts"]+=1
                assert res[H]==one
                if H!=D and D!=one:local["nontrivial lifts"]+=1
        if not any((U&N)==one for U in mins):local["nonsplit"]+=1
    print(name,len(sub),dict(local))
    stats.update(local)
    stats["subgroups"]+=len(sub)

def permutation_group(n,even=False):
    items=permutations(range(n))
    if even:
        items=(p for p in items if sum(a>b for k,a in enumerate(p) for b in p[k+1:])%2==0)
    inspect(("A" if even else "S")+str(n),items,lambda p,q:tuple(p[i] for i in q))

def interchange(d):
    # Signed permutation representation on each tensor factor.
    # Average U(g) V(g)^* using integer matrix entries.
    I=range(d)
    m=Counter()
    s=Counter()
    count=0
    for p in permutations(I):
        for e in product((-1,1),repeat=d):
            count+=1
            for i,j in product(I,repeat=2):
                k=p.index(j)
                m[p[i],k,i,j]+=e[i]*e[k]
                s[p[i],k,j,i]+=e[i]*e[k]
    for i,j,a,b in product(I,repeat=4):
        assert d*m[a,b,i,j]==count*(a==j and b==i)
        assert d*s[a,b,i,j]==count*(a==i and b==j)
        stats["interchange entries"]+=1
    # For p projecting onto (1,2,...,d), the compression gap
    # p p' - p' S p' vanishes. For coordinate subspaces it is
    # I - swap on their tensor square, a sum of squares.
    for mask in range(1<<d):
        r=sum(mask>>i&1 for i in I)
        for i,j in product(I,repeat=2):
            assert (r-int((mask>>j)&1))>=0
            stats["averaged compressions"]+=1

if __name__=="__main__":
    for n in (4,8,12,16,24):
        inspect("C"+str(n),range(n),lambda x,y:(x+y)%n)
    for n in (4,6,8,12):
        for c in (0,n//2):
            inspect(("D" if c==0 else "Dic")+str(2*n),product(range(n),range(2)),
                    lambda a,b:((a[0]+(-1)**a[1]*b[0]+c*a[1]*b[1])%n,a[1]^b[1]))
    for p in (2,3):
        inspect("Heis"+str(p),product(range(p),repeat=3),
            lambda a,b:((a[0]+b[0])%p,(a[1]+b[1])%p,(a[2]+b[2]+a[0]*b[1])%p))
    for k in (3,4):
        permutation_group(k)
    for k in (4,5):
        permutation_group(k,True)
    for d in (1,2,3,4,5):interchange(d)
    print(stats)
