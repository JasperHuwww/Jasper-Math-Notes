# Count n <= N lying in the "character half" H_p for all odd primes p <= y; compare with N * prod (1/2)(1-1/p).
import sys, math
N=int(sys.argv[1]); ys=[int(a) for a in sys.argv[2:]]
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def prim_root(p):
    fac=[q for q in primes(p) if (p-1)%q==0]
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
for y in ys:
    ps=[p for p in primes(y) if p>2]
    # for each p: table of membership for residues mod p. chi(g^k)=zeta^k (order 2^v): exponent k mod 2^v; U = {0..2^{v-1}-1}
    tabs=[]
    for p in ps:
        v=((p-1)&-(p-1)).bit_length()-1
        g=prim_root(p); M=2**v
        ok=bytearray(p); x=1
        for k in range(p-1):
            ok[x]= 1 if (k%M)<M//2 else 0
            x=x*g%p
        tabs.append((p,ok))
    cnt=0
    for n in range(1,N+1):
        good=True
        for p,ok in tabs:
            if not ok[n%p]: good=False;break
        if good: cnt+=1
    pred=N*math.prod(0.5*(1-1/p) for p in ps)
    lvl=math.prod(p*p for p in ps)
    print(f"y={y} primes={len(ps)} count={cnt} pred={pred:.1f} ratio={cnt/pred:.3f} prod p^2/N={lvl/N:.2e}")
