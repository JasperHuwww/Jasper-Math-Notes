"""Exhaust the oriented Steiner apex test after normalizing a first vertex."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations



def regular(m, U=None, ordered=False):
    # All labelled regular tournaments, by completing one row at a time.
    rows = [[0]*m for _ in range(m)]
    need = [m//2]*m
    def assign(i):
        if i==m:
            yield tuple(tuple(r) for r in rows)
            return
        if not 0<=need[i]<m-i:
            return
        for plus in choose(range(i+1,m), need[i]):
            if ordered and i==0 and plus!=tuple(range(m//2+1,m)):
                continue
            for j in range(i+1,m):
                rows[i][j] = 1 if j in plus else -1
                rows[j][i] = -rows[i][j]
                need[j] -= rows[i][j]<0
            if all(0<=need[j]<=m-i-2 for j in range(i+1,m)):
                if U is None or all(dot(rows[k],rows[i])+dot(U[k],U[i])==-2 and
                                    dot(rows[k],U[i])==dot(rows[i],U[k]) for k in range(i)):
                    yield from assign(i+1)
            for j in range(i+1,m):
                need[j] += rows[i][j]<0
    yield from assign(0)


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def gram(U):
    return tuple(dot(x,y) for x,y in choose(U,2))


def make(U,V):
    m=len(U)
    S=[[0]*(2*m+1) for _ in range(2*m+1)]
    for i in range(m):
        a,b=i+1,m+i+1
        S[0][a]=S[a][b]=S[b][0]=1
        S[a][0]=S[b][a]=S[0][b]=-1
        for j in range(m):
            if i==j:
                continue
            c,d=j+1,m+j+1
            S[a][c]=U[i][j]
            S[b][d]=-U[i][j]
            S[a][d]=S[b][c]=V[i][j]
    return S


def options(S,x,forced):
    out=[i for i in range(len(S)) if S[x][i]>0]
    inn=[i for i in range(len(S)) if S[x][i]<0]
    fixed=[e for e in forced if x in e]
    cand={i:[j for j in inn if S[i][j]>0 and
             all(i not in e or j in e for e in fixed) and
             all(j not in e or i in e for e in fixed)] for i in out}
    def solve(left,pairs):
        if not left:
            yield frozenset(frozenset((x,i,j)) for i,j in pairs)
            return
        def ok(i,j):
            return all(j!=l and S[i][k]==-S[j][l] and S[i][l]==S[j][k]
                       for k,l in pairs)
        moves={i:[j for j in cand[i] if ok(i,j)] for i in left}
        i=min(left,key=lambda i:len(moves[i]))
        for j in moves[i]:
            yield from solve([a for a in left if a!=i],pairs+[(i,j)])
    yield from solve(out,[])


def extend(S, m, stats):
    initial=frozenset(frozenset((0,i,i+m)) for i in range(1,m+1))
    assert initial in list(options(S,0,initial))
    choices=[]
    for x in range(1,len(S)):
        opt=list(options(S,x,initial))
        if not opt:
            stats['no extension at vertex '+str(x)] += 1
            return
        choices.append((x,opt))
    stats['all local'] += 1
    def search(remaining,used):
        if not remaining:
            assert len(used)*6==len(S)*(len(S)-1)
            yield used
            return
        x,opts=remaining[0]
        for option in opts:
            if all(x not in e or e in option for e in used):
                edges=used|option
                incidences={p for e in edges for p in choose(sorted(e),2)}
                if len(incidences)==3*len(edges):
                    yield from search(remaining[1:],edges)
    yield from search(sorted(choices,key=lambda w:len(w[1])),initial)


def check_apex(m):
    stats=Counter()
    ts=list(regular(m))
    stats['regular']=len(ts)
    table=defaultdict(list)
    for V in ts:
        table[gram(V)].append(V)
    for U in ts:
        if tuple(sorted(U[0][1:]))!=U[0][1:]:
            continue
        stats['U']+=1
        for V in table[tuple(-2-z for z in gram(U))]:
            stats['sum']+=1
            if any(dot(U[i],V[j])!=dot(U[j],V[i]) for i,j in choose(range(m),2)):
                continue
            stats['commuting']+=1
            S=make(U,V)
            assert all(sum(x)==0 for x in S) and all(t==-1 for t in gram(S))
            for blocks in extend(S,m,stats):
                stats['oriented']+=1
    print(m,dict(stats),flush=True)
    return stats


def reduced(m):
    # Representative set for the subgroup fixing vertex zero and its two classes.
    seen=set()
    stats=Counter()
    for U in regular(m,ordered=True):
        stats['ordered']+=1
        if U in seen:
            continue
        stats['representatives']+=1
        for L in permutations(range(1,1+m//2)):
            for R in permutations(range(1+m//2,m)):
                p=(0,)+L+R
                seen.add(tuple(tuple(U[i][j] for j in p) for i in p))
        for V in regular(m,U=U):
            S=make(U,V)
            assert all(sum(x)==0 for x in S) and all(t==-1 for t in gram(S))
            stats['commuting']+=1
            for blocks in extend(S,m,stats):
                stats['oriented']+=1
    assert len(seen)==stats['ordered']
    print('reduced',m,dict(stats),flush=True)
    return stats


if __name__=='__main__':
    for m in (1,3,7):
        full=check_apex(m)
        short=reduced(m)
        assert bool(full["oriented"])==bool(short["oriented"])==(m<=3)
    print("order 19", flush=True)
    assert reduced(9)["oriented"]==0
