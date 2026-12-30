import math
exec(open('sp/fam.py').read().split("for p in [5,7,11,13]")[0])
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(3,n+1) if s[i]]
phi=lambda x:-math.log2(1-x)
P=primes(8000)[10:]
def ratio(f,d): return (1/d)/(sum(-math.log2(best_density(p,f)) for p in P)/len(P))
tests=[('x^3+x+1 (S3, case I)',lambda x:x**3+x+1,3,(1/3)/phi(0.25)),
       ('x^4+x+1 (S4, case I)',lambda x:x**4+x+1,4,(1/4)/phi(276/576/2)),
       ('(x^2+1)^2+3 (D4, case I)',lambda x:(x*x+1)**2+3,4,(1/4)/phi(20/64/2)),
       ('x^3+1 (C3 cosets)',lambda x:x**3+1,3,(1/3)/((phi(1/2)+phi(1/6))/2)),
       ('x^4+1 (C4 cosets)',lambda x:x**4+1,4,(1/4)/(0.5*phi(1/4)+0.5*phi(1/8)))]
for name,f,d,pred in tests: print(name,'numeric %.4f'%ratio(f,d),'predicted %.4f'%pred)
for name,f,d in [('(x^2+1)^3+2',lambda x:(x*x+1)**3+2,6),('(x^3+1)^2+2',lambda x:(x**3+1)**2+2,6),
                 ('(x^2+2)^2-2 [B=-B]',lambda x:(x*x+2)**2-2,4),('(x^2+1)^2-1/2.. use (2x^2+1)^2-2',lambda x:(2*x*x+1)**2-2,4),
                 ('D3(x^2)=x^6-3x^2',lambda x:x**6-3*x*x,6),('D3(x)^2-2... D2(D3)',lambda x:(x**3-3*x)**2-2,6),
                 ('(x^2-2)^3 ... x^3 o D2 +1',lambda x:(x*x-2)**3+1,6),('D4(x)+... (x^2-2)^2-2+1',lambda x:(x*x-2)**2-1,4)]:
    print(name,'numeric %.4f'%ratio(f,d))
print('C1 =',1/(2*math.log2(4/3)))
