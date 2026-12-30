import math, random
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
def ev(c,x,p):
    r=0
    for a in c: r=(r*x+a)%p
    return r
P=primes(3000)[10:]
random.seed(7)
polys=[[1,0,1],[1,0,-4,0,2],[1,2,3,-1],[1,0,0,1,0,3],[1,-2,0,1,3,1],[2,1,0,-3,1,0,5],[1,3,-1,0,2,-5,1]]
for c in polys:
    d=len(c)-1; bad=0; S=R=B=0
    for p in P:
        cnt=[0]*p
        for x in range(p): cnt[ev(c,x,p)]+=1
        cost=(cnt[0]+sum(min(cnt[v],cnt[p-v]) for v in range(1,(p+1)//2)))/p
        N=sum(cnt[v]*cnt[-v%p] for v in range(p)); T=sum(cnt[v]**2*cnt[-v%p] for v in range(p))
        if T and cost < N*N/(4*p*T)-1e-12: bad+=1
        S+=T/p; R+=N/p; B+=-math.log2(1-cost)
    k=len(P); h,s=R/k,S/k
    print('d=%d'%d,'viol',bad,'avg r %.3f'%h,'avg s %.3f'%s,'(off h\' %.3f)'%(s-h),
          'ratio %.3f'%((1/d)/(B/k)),'P2 bound %.3f'%((1/d)/(-math.log2(1-1/(2*d)))),
          'CS bound %.3f'%((1/d)/(-math.log2(1-h*h/(4*s)))))
