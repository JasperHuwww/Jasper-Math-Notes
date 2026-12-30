import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
phi=lambda x:-math.log2(1-x)
P=primes(6000)[10:]
def run(name,f,d,k):
    costs={p:1-best_density(p,f) for p in P}
    allb=sum(phi(c) for c in costs.values())/len(P)
    triv=[c for p,c in costs.items() if p%k==1]
    tb=sum(phi(c) for c in triv)/len(triv)
    print('%-22s ratio %.3f | only p≡1 mod %d: mean cost %.4f (cost_g/k=%.4f) ratio %.3f'%(name,(1/d)/allb,k,sum(triv)/len(triv),0.25/k,(1/d)/tb))
for k in [2,3,4,5,6]:
    run('(x^%d+1)^2+1'%k,lambda x,k=k:(x**k+1)**2+1,2*k,k)
for k in [3,5]:
    run('D2(x^%d+2)'%k,lambda x,k=k:(x**k+2)**2-2,2*k,k)
print('rho(d) for d=4,6,8,10,12:',[round((1/d)/phi(1/(2*d)),3) for d in (4,6,8,10,12)])
