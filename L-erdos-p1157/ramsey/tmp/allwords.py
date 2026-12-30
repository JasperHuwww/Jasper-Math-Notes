from itertools import product
from word_search import *
from functools import lru_cache

@lru_cache(None)
def neighbors(z,extra):
    return set(moves(*z,extra))
@lru_cache(None)
def distances(end,ext):
    dist={end:0}
    Q=deque([end])
    while Q:
        z=Q.popleft()
        for u in neighbors(z,ext):
            if u not in dist:
                dist[u]=dist[z]+1
                Q.append(u)
    return dist

@lru_cache(None)
def conflict(S):
    return clashes(S)
@lru_cache(None)
def path(w):return frozenset(paths(w))
def refutes(S):
    # A common letter on two rays followed by the opposite first letter.
    for a in S:
        if len(a)!=3:continue
        if a[2]+a[1]+a[0] in S and a[0]!=a[2]:
            return True
    return False

def generate(start,end,R,parity,ext=False,no_cross=False,L=frozenset(),T=frozenset()):
    dist=distances(end,ext)
    L=L|path(start[0])|path(end[0])
    T=T|path(start[1])|path(end[1])
    if conflict(L) or conflict(T):return
    def dfs(h,I,J,z,r):
        if z==end:
            if (len(h)-1)%2==parity:yield h,I,J
            return
        if not r:return
        for w in sorted(neighbors(z,ext),key=lambda p:(dist.get(p,0),p)):
            if w in h or dist.get(w,0)>=r or len(w[0]+w[1])>6:
                continue
            U=I|path(w[0]);V=J|path(w[1])
            if conflict(U) or conflict(V) or (no_cross and (refutes(U) or refutes(V))):continue
            yield from dfs(h+[w],U,V,w,r-1)
    yield from dfs([start],L,T,start,R)

if __name__=='__main__':
    for a,b in product(('ijo','ioj','oij'),('lko','lok','olk')):
        print(a,b)
        w1,w2=a[::-1],b[::-1]
        l=list(generate(('d',w2),(b,'d'),5,1))
        m=list(generate(('e',w1),(a,'e'),5,1))
        print('outer',len(l),len(m))
        for d in (6,8,10,12,14):
            z=next(generate((a,w2),(b,w1),d,0,True,True),None)
            if z:
                print(d,z[0])
                break

