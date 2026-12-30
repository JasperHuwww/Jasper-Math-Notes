# Which orthomorphisms theta of Z_n (theta(0)=0) have all anti-diagonal maps phi_sigma(s)=s+theta(sigma-s)-theta(s) bijective?
import sys
n=int(sys.argv[1])
res=[]; th=[None]*n; usedv={0}; usedd={0}; th[0]=0
def bt(i):
    if i==n: res.append(tuple(th)); return
    for v in range(n):
        d=(v-i)%n
        if v in usedv or d in usedd: continue
        th[i]=v; usedv.add(v); usedd.add(d); bt(i+1); usedv.discard(v); usedd.discard(d)
bt(1)
def H(t):
    for sg in range(n):
        if len({(s+t[(sg-s)%n]-t[s])%n for s in range(n)})<n: return False
    return True
def oddcyc(t):
    tot=0
    for sg in range(n):
        f=[(s+t[(sg-s)%n]-t[s])%n for s in range(n)]
        seen=[False]*n; fix=None
        for s in range(n):
            if seen[s]: continue
            L=0; x=s
            while not seen[x]: seen[x]=True; x=f[x]; L+=1
            if L%2==1 and not (L==1 and f[s]==s and (2*s)%n==sg): tot+=1
    return tot
hs=[t for t in res if H(t)]
lin=lambda t: all((t[i]-i*t[1])%n==0 for i in range(n))
print("n",n,"orthomorphisms",len(res),"with H",len(hs),"nonlinear with H",sum(1 for t in hs if not lin(t)))
for t in hs[:40]: print(t, "linear" if lin(t) else "NONLINEAR", "oddcycles",oddcyc(t),"3n",3*n)
