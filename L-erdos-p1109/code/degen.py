import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
phi=lambda x:-math.log2(1-x)
P=primes(5000)[10:]
def ratio(f,d): return (1/d)/(sum(phi(1-best_density(p,f)) for p in P)/len(P))
ex=[('g=u(u-1)^2+3, k=2 [g(0) crit]',lambda x:x*x*(x*x-1)**2+3,6),
    ('g=u(u-1)^2+3, k=4',lambda x:x**4*(x**4-1)**2+3,12),
    ('g=u(u-1)^2+3, k=3',lambda x:x**3*(x**3-1)**2+3,9),
    ('g=u(u-1)(u+2), k=2 [g(0)=0]',lambda x:x*x*(x*x-1)*(x*x+2),6),
    ('g=u(u-1)(u+2), k=3',lambda x:x**3*(x**3-1)*(x**3+2),9),
    ('g=u^2(u-3)+1, k=2 [g\'(0)=0]',lambda x:x**4*(x*x-3)+1,6),
    ('g=u^2(u-3)+1, k=3',lambda x:x**6*(x**3-3)+1,9),
    ('D6=D3(x^2-2), k=2',lambda x:x**6-6*x**4+9*x*x-2,6),
    ('D8, k=2',lambda x:((x*x-2)**2-2)**2-2,8),
    ('D3(x^3)?? g=D3, k=3',lambda x:x**9-3*x**3,9),
    ('D2(x^3)-ish: x^6-2 ... g=u^2-2,k=3',lambda x:x**6-2,6),
    ('g=u(u-2)^2? +... x^2(x^2-2)^2-? ',lambda x:x*x*(x*x-2)**2-2,6)]
for name,f,d in ex: print('%-38s ratio %.3f'%(name,ratio(f,d)))
