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
def stats(c,p):
    cnt=[0]*p
    for x in range(p): cnt[ev(c,x,p)]+=1
    cost=cnt[0]+sum(min(cnt[v],cnt[p-v]) for v in range(1,(p+1)//2))
    Np=sum(cnt[v]*cnt[(-v)%p] for v in range(p))
    return cost/p, Np
d_viol=0
P=primes(1500)[3:]
polys=[[1,0,1],[1,0,0,1],[1,0,0,0,1],[1,0,-4,0,2],[1,2,3,-1],[1,0,0,0,0,0,1],[2,-1,0,5,3]]
random.seed(1)
for _ in range(20): polys.append([1]+[random.randint(-5,5) for _ in range(random.randint(2,6))])
worst=1e9
for c in polys:
    d=len(c)-1
    for p in P:
        cost,Np=stats(c,p)
        lb=(Np-d*d)/(2*d*p)
        if cost<lb-1e-12: d_viol+=1
        if Np>d*d+p: worst=min(worst,cost/((Np-d*d)/(2*d*p)))
print('violations of 1-c >= (N_p-d^2)/(2dp):',d_viol,' min ratio cost/lb:',round(worst,3))
# rho(d)
for d in [1,2,3,4,6,10,100]: print(d, round((1/d)/(-math.log2(1-1/(2*d))),4))
print('2ln2',2*math.log(2))
# Dickson D_32 finite-size: predicted ratio using actual count of p=+-1 mod 64 below 4000 and exact cost 1-c_p
P4=primes(4000)[5:]
k=sum(1 for p in P4 if p%64 in (1,63)); print('frac p=+-1 mod 64:',k/len(P4),'vs 2/32=',2/32)
