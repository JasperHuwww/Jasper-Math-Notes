import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
P=primes(20000)[10:]
for name,f in [('x^4+4x^2+2',lambda x:x**4+4*x*x+2),('D4',lambda x:x**4-4*x*x+2)]:
    by={}
    for p in P:
        by.setdefault(p%8,[]).append(1-best_density(p,f))
    print(name,{k:round(sum(v)/len(v),4) for k,v in sorted(by.items())})
