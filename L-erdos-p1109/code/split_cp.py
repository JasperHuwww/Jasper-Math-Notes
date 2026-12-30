# Splitting type of the syzygy module of (P1^2,...,P4^2) over F_q[T], P_i monic deg d.
import itertools, sys, collections, random
q=int(sys.argv[1]); d=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'all'
D=2*d
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return r
def rank(M,ncols):
    M=[row[:] for row in M]; r=0
    for c in range(ncols):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]%q: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],q-2,q)
        M[r]=[x*inv%q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%q for x,y in zip(M[i],M[r])]
        r+=1
    return r
def splitting(fs):
    # h(k)=dim of syzygies with deg<=k ; columns = unknown coeffs, rows = coeff of product
    h=[]
    for k in range(D+1):
        n=4*(k+1); m=k+D+1
        M=[[0]*n for _ in range(m)]
        for i,f in enumerate(fs):
            for s in range(k+1):
                for t,c in enumerate(f): M[s+t][i*(k+1)+s]=c
        h.append(n-rank(M,n))
    # number of lambda_i <= k equals h(k)-h(k-1) ... multiplicity via second differences
    lam=[]
    prev=0; prevd=0
    for k in range(D+1):
        dk=h[k]-(h[k-1] if k else 0)   # = #{i: lambda_i<=k}
        lam += [k]*(dk-prevd); prevd=dk
    return tuple(lam)
def pmod(a,b):
    a=a[:]
    while len(a)>=len(b) and any(a):
        if a[-1]==0: a.pop(); continue
        f=a[-1]*pow(b[-1],q-2,q)%q; sh=len(a)-len(b)
        for i,c in enumerate(b): a[sh+i]=(a[sh+i]-f*c)%q
        a.pop()
    while a and a[-1]==0: a.pop()
    return a
def coprime(a,b):
    a=a[:];b=b[:]
    while b:
        a,b=b,pmod(a,b)
    return len(a)==1
def codim(l):
    return sum(max(0,l[j]-l[i]-1) for i in range(len(l)) for j in range(len(l)) if i!=j)
polys=[list(c)+[1] for c in itertools.product(range(q),repeat=d)]  # low->high, monic
cnt=collections.Counter()
if mode=='all':
    it=itertools.product(polys,repeat=4)
else:
    N=int(mode); random.seed(1); it=(tuple(random.choice(polys) for _ in range(4)) for _ in range(N))
tot=0
for P in it:
    if len(set(map(tuple,P)))<4: continue
    if not all(coprime(P[i],P[j]) for i in range(4) for j in range(i+1,4)): continue
    tot+=1
    cnt[splitting([mul(p,p) for p in P])]+=1
for l,c in sorted(cnt.items()):
    print(l,'sum',sum(l),'codim',codim(l) if sum(l)==D else '-', 'count',c,'frac',c/tot)
print('tot',tot)
