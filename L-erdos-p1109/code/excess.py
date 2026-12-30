import sys, random, itertools
sys.argv=['x','7','3']
exec(open('split.py').read().split("polys=[")[0])
q=7; d=3; D=6
polys=[list(c)+[1] for c in itertools.product(range(q),repeat=d)]
def kernel(fs,k):
    n=4*(k+1); m=k+D+1
    M=[[0]*n for _ in range(m)]
    for i,f in enumerate(fs):
        for s in range(k+1):
            for t,c in enumerate(f): M[s+t][i*(k+1)+s]=c
    # nullspace via rref
    M=[r[:] for r in M]; piv=[]; r=0
    for c in range(n):
        p=None
        for i in range(r,m):
            if M[i][c]: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]; inv=pow(M[r][c],q-2,q); M[r]=[x*inv%q for x in M[r]]
        for i in range(m):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%q for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; basis=[]
    for fc in free:
        v=[0]*n; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-M[i][fc])%q
        basis.append(v)
    return basis
random.seed(7); found=0
while found<6:
    P=[random.choice(polys) for _ in range(4)]
    if len(set(map(tuple,P)))<4: continue
    fs=[mul(p,p) for p in P]
    if splitting(fs)!=(1,1,4): continue
    found+=1
    # roots of each P, and pairwise differences
    roots=[[t for t in range(q) if sum(c*pow(t,i,q) for i,c in enumerate(p))%q==0] for p in P]
    diffs=[[ (a-b) for a,b in zip(P[i],P[j])] for i in range(4) for j in range(i+1,4)]
    degs=[max([k for k,c in enumerate(df) if c%q]+[-1]) for df in diffs]
    print('P',P,'roots',roots,'deg(Pi-Pj)',degs)
    for v in kernel(fs,1): print('   rel(deg<=1)',[v[2*i:2*i+2] for i in range(4)])
