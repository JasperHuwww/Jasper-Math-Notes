# Small sanity checks for two barrier constructions (Erdos 1109).
def primes(n):
    s=[1]*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
# (1) odd squares occupy <= (p^2-1)/2 classes mod p^2, all p up to 60
ok=True
for p in primes(60):
    occ=len({(s*s)%(p*p) for s in range(1,4*p*p,2)})
    if 2*occ>p*p-1: ok=False; print("fail",p,occ)
print("odd squares half-occupancy for p<=60:",ok)
# (2) J=2: s with all prime factors = 1 mod 8; every prime factor of s^4+s'^4 is 2 (once) or = 1 mod 8
P=[q for q in primes(400) if q%8==1]
S=sorted({1}|set(P)|{a*b for a in P for b in P if a*b<400})
bad=0
for i,a in enumerate(S):
    for b in S[i:]:
        f=factor(a**4+b**4)
        for q,e in f.items():
            if q==2 and e!=1: bad+=1
            if q!=2 and q%8!=1: bad+=1
print("J=2 family size",len(S),"violations of 'factors are 2^1 or 1 mod 8':",bad)
