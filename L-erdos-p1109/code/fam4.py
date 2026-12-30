import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
P=primes(6000)[10:]
out=[]
for c in range(-4,5):
    for name,g,d in [('D2',lambda x:x*x-2,2),('D4',lambda x:x**4-4*x*x+2,4),('D8',lambda x:((x*x-2)**2-2)**2-2,8),('x^4',lambda x:x**4,4)]:
        f=lambda x,g=g,c=c:g(x)+c
        b=sum(-math.log2(best_density(p,f)) for p in P)/len(P)
        out.append(((1/d)/b,name,c))
out.sort(reverse=True)
for r in out[:8]: print('%.4f'%r[0],r[1],'+',r[2])
print('1/(2 log2(4/3)) =',1/(2*math.log2(4/3)))
