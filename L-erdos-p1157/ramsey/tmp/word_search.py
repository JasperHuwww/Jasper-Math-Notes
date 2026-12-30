from collections import deque,Counter
letters='ijklo'
def step(word,c):
    return word[:-1] if word.endswith(c) else word+c
def moves(A,B,extend=False):
    if A:
        yield A[:-1],step(B,A[-1])
    if B:
        yield step(A,B[-1]),B[:-1]
    if A and B and A[-1]!=B[-1]:
        yield step(A[:-1],B[-1]),step(B[:-1],A[-1])
    if A and B and A[-1]==B[-1]:
        yield A[:-1],B[:-1]
    if len(A)+len(B)<=4 and extend:
        for i in 'o':
            if i not in A+B:
                yield A+i,B+i
    for v in (0,1):
        a,b = (A,B) if not v else (B,A)
        if len(a)>=2:
            q,r=a[-2:]
            p=a[:-2]
            s=step(step(b,q),r)
            yield (p,s) if not v else (s,p)

def paths(w):
    return {w[0:i+1] for i in range(len(w))}
def clashes(S):
    for w in S:
        if len(w)>=2:
            a,b=w[-2:]
            p=w[:-2]
            if step(step(p,b),a) in S:
                return True
            if len(w)>=3 and w[-3]==b and step(w[:-3],a) in S:
                return True
    return False
def allpaths(extend=False):
    start=('ioj','kol')
    end=('lok','joi')
    dist={end:0}
    Q=deque([end])
    while Q:
        z=Q.popleft()
        for u in moves(*z,extend):
            if u not in dist:
                dist[u]=dist[z]+1
                Q.append(u)
    print(len(dist),dist.get(start))
    u,v=start
    I,J=paths(u)|paths(end[0]),paths(v)|paths(end[1])
    def generate(history,I,J,R):
        z=history[-1]
        if z==end:
            if len(history)%2==1:
                yield history,I,J
            return
        if not R: return
        for w in set(moves(*z,extend)):
            if w in history or dist.get(w,0)>=R or len(w[0]+w[1])>6:
                continue
            L=I|paths(w[0])
            T=J|paths(w[1])
            if clashes(L) or clashes(T): continue
            yield from generate(history+[w],L,T,R-1)
    for r in range(dist.get(start,5),18):
        num=0
        for h,A,B in generate([start],I,J,r):
            print(r,h,sorted(A),sorted(B))
            num+=1
            if num==3:break
        print('depth',r,num,flush=True)
        if num: break

if __name__=='__main__':
    allpaths(True)

