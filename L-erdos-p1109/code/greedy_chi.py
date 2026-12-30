# Greedy squarefree-sum set inside the character-half set S^chi(y) ∩ [1,N] (n ≡ 1 mod 4 too).
import sys
sys.path.insert(0,'')
N=int(sys.argv[1]); ys=[int(a) for a in sys.argv[2:]]
M=2*N+2
sf=bytearray([1])*M
r=int(M**0.5)+1
isp=bytearray([1])*(r+1); isp[0]=isp[1]=0
for i in range(2,r+1):
    if isp[i]:
        for j in range(i*i,r+1,i): isp[j]=0
        sf[i*i::i*i]=bytearray(len(sf[i*i::i*i]))
def primes(n): return [i for i in range(2,n+1) if all(i%q for q in range(2,int(i**.5)+1))]
def prim_root(p):
    fac=[q for q in primes(p-1) if (p-1)%q==0]
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
for y in ys:
    tabs=[]
    for p in [q for q in primes(y) if q>2]:
        v=((p-1)&-(p-1)).bit_length()-1; g=prim_root(p); Mv=2**v
        ok=bytearray(p); x=1
        for k in range(p-1):
            ok[x]=1 if (k%Mv)<Mv//2 else 0; x=x*g%p
        tabs.append((p,ok))
    A=[]
    for n in range(1,N+1,4):
        if all(ok[n%p] for p,ok in tabs) and sf[2*n] and all(sf[n+a] for a in A):
            A.append(n)
    print(f"y={y}: |A|={len(A)}")
