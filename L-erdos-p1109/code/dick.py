import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
P=primes(4000)[5:]
def dick(n,p):
    def f(x):
        a,b=2%p,x%p
        if n==0: return a
        for _ in range(n-1): a,b=b,(x*b-a)%p
        return b
    return f
for n in [2,3,4,5,6,8,12,16,32]:
    bb=sum(-math.log2(best_density(p,dick(n,p))) for p in P)/len(P)
    print('D_%d'%n,'bits %.4f'%bb,'theta/b %.3f'%((1/n)/bb))
