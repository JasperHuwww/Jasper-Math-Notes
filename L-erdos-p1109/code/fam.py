import itertools, sys
def best_density(p, f):
    # max |T|, T subset F_p, f(x)+f(y) != 0 mod p for all x,y in T (x=y allowed); exact via value-pair blocks
    val = {}
    for x in range(p): val.setdefault(f(x)%p, []).append(x)
    tot=0; seen=set()
    for v in range(p):
        if v in seen: continue
        w=(-v)%p; seen.add(v); seen.add(w)
        a=len(val.get(v,[])); b=len(val.get(w,[]))
        if v==w: tot+=0   # v=0: 2f=0 forbidden
        else: tot+=max(a,b)
    return tot/p
def brute(p,f):
    best=0
    for r in range(p,0,-1):
        for T in itertools.combinations(range(p),r):
            if all((f(x)+f(y))%p for x in T for y in T): return r/p
    return 0
for p in [5,7,11,13]:
    print(p, best_density(p,lambda x:x*x+1), brute(p,lambda x:x*x+1))
import math
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
fams={'x^2+1':lambda x:x*x+1,'x^2':lambda x:x*x,'x^4+1':lambda x:x**4+1,'x^3+1':lambda x:x**3+1,'x^2+x+3':lambda x:x*x+x+3,'x^4':lambda x:x**4,'x^6+1':lambda x:x**6+1}
deg={'x^2+1':2,'x^2':2,'x^4+1':4,'x^3+1':3,'x^2+x+3':2,'x^4':4,'x^6+1':6}
P=primes(3000)[5:]
for k,f in fams.items():
    b=sum(-math.log2(best_density(p,f)) for p in P)/len(P)
    print(k,'avg bits %.3f'%b,'theta/b = %.3f'%((1/deg[k])/b))
print('random halves: theta/b = 1')
