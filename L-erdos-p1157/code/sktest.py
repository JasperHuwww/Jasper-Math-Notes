# sigma-k (x0 -> 0) boundary conditions for curves in row fibres, m=5 (attack-log 12.98).
# lambda_e = X_u Y_v / sigma_e for the sigma-k leading walk X_u Y_v^p = s_e, s_e^p = -sigma_e/kappa.
# Conditions on B_R words: De1(lam)=0, C2(lam)=0; exceptional (p<=m-2) adds De3=De4=0 (V6).
# mode tree : check De_j and C2 vanish on y-star tree words (sanity check of the formulas)
# mode v6   : random points of V6 = {De1=De3=De4=De5=0}, evaluate C2 over all orderings
import sys, random, itertools
import flint
p=int(sys.argv[1]); J=int(sys.argv[2]); mode=sys.argv[3]; N=int(sys.argv[4]); seed=int(sys.argv[5]); random.seed(seed)
m=5
F=flint.fq_default_ctx(p,J); PR=flint.fq_default_poly_ctx(F); Yv=PR.gen()
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(J)])
        if a!=0: return a
def esym(v):
    e=[F(1)]+[F(0)]*len(v)
    for x in v:
        for j in range(len(v),0,-1): e[j]=e[j]+e[j-1]*x
    return e
def De(lam):
    ev=esym(lam[0::2]); od=esym(lam[1::2]); return [ev[j]-od[j] for j in range(m+1)]
def C2(lam):
    # sum_i (lam_{2i}-lam_{2i+1})^{p^2} * L_i,  L_i = sum_{j<=2i} (-1)^j lam_j
    s=F(0); L=F(0)
    for i in range(m):
        L=L+lam[2*i] if i==0 else L-lam[2*i-1]+lam[2*i]
        s=s+(lam[2*i]-lam[2*i+1])**(p*p)*L
    return s
def proot(a):  # p-th root in F_{p^J}
    return a**(p**(J-1))
def lam_from_word(sig,kappa):
    s=[proot(-x/kappa) for x in sig]
    X=[F(1)]; Yp=[]   # Yp[i] = Y_i^p
    for i in range(m):
        Yp.append(s[2*i]/X[i]); X.append(s[2*i+1]/Yp[i])
    assert X[m]==X[0], 'Lambda != 1'
    Y=[proot(t) for t in Yp]
    lam=[]
    for i in range(m):
        lam.append(X[i]*Y[i]/sig[2*i]); lam.append(X[i+1]*Y[i]/sig[2*i+1])
    return lam
if mode=='tree':
    assert J%2==0
    kappa=rnd(); bad=0
    for t in range(N):
        beta=[]
        while len(beta)<m:
            b=rnd()
            if b**(p*p-1)==1: beta.append(b)
        gam=[rnd() for _ in range(m)]
        sig=[None]*(2*m)
        for i in range(m):
            sig[2*i]=beta[i]*gam[i]; sig[2*i-1]=beta[i-1]*gam[i]
        lam=lam_from_word(sig,kappa)
        d=De(lam); c=C2(lam)
        ok = all(x==0 for x in d[1:]) and c==0
        if not ok: bad+=1; print('FAIL',[x==0 for x in d],c==0)
    print('tree words tested',N,'failures',bad)
elif mode=='tree2':
    # closed walk on the tree A-B, C-B, C-D: x-classes [A,C,C,A,A], y-classes [B,D,B,B,B]
    xc=['A','C','C','A','A']; yc=['B','D','B','B','B']
    kappa=rnd(); bad=0
    for t in range(N):
        al=[];be=[]
        while len(al)<m:
            a=rnd()
            if a**(p-1)==1: al.append(a)
        while len(be)<m:
            b=rnd()
            if b**(p*p-1)==1: be.append(b)
        gam={}
        sig=[None]*(2*m)
        for i in range(m):
            for e,(u,v) in ((2*i,(i,i)),(2*i+1,((i+1)%m,i))):
                key=xc[u]+yc[v]
                if key not in gam: gam[key]=rnd()
                sig[e]=al[u]*be[v]*gam[key]
        lam=lam_from_word(sig,kappa)
        d=De(lam); c=C2(lam)
        if not (all(x==0 for x in d[1:]) and c==0): bad+=1
    print('tree2 words',N,'failures',bad)
elif mode in ('xstar','rand'):
    kappa=rnd(); cnt=[0,0]
    for t in range(N):
        if mode=='xstar':
            al=[]
            while len(al)<m:
                a=rnd()
                if a**(p-1)==1: al.append(a)
            gam=[rnd() for _ in range(m)]
            sig=[None]*(2*m)
            for i in range(m):
                sig[2*i]=al[i]*gam[i]; sig[2*i+1]=al[(i+1)%m]*gam[i]
        else:
            sig=[rnd() for _ in range(2*m-1)]
            pe=F(1); po=F(1)
            for i in range(0,2*m-2,2): pe=pe*sig[i]
            for i in range(1,2*m-1,2): po=po*sig[i]
            sig.append(pe*sig[2*m-2]/po if False else None)
            # choose sigma_9 so that Lambda=1: prod even = prod odd
            pe=F(1); po=F(1)
            for i in range(0,2*m,2): pe=pe*sig[i]
            for i in range(1,2*m-1,2): po=po*sig[i]
            sig[2*m-1]=pe/po
        lam=lam_from_word(sig,kappa)
        d=De(lam); c=C2(lam)
        cnt[0]+= (d[1]==0); cnt[1]+= (c==0)
    print(mode,N,'De1==0:',cnt[0],'C2==0:',cnt[1])
elif mode=='v6':
    tot=0; zer=0; pts=0
    while pts<N:
        lev=[rnd() for _ in range(m)]; c=rnd()
        Fev=PR(1)
        for x in lev: Fev=Fev*(Yv+x)
        Fod=Fev+c*Yv**3
        rts=Fod.roots()
        if len(rts)!=m or any(mult!=1 for _,mult in rts): continue
        lod=[-r for r,_ in rts]
        if any(x==0 for x in lod): continue
        pts+=1; z=0
        for pe in itertools.permutations(lev):
            for po in itertools.permutations(lod):
                lam=[None]*(2*m); lam[0::2]=pe; lam[1::2]=po
                if pts==1 and z==0 and tot==0:
                    d=De(lam); assert d[1]==0 and d[3]==0 and d[4]==0 and d[5]==0 and d[2]!=0
                tot+=1
                if C2(lam)==0:
                    z+=1
                    if pts<=2: print('  zero: even order',[lev.index(x) for x in pe],'odd order',[lod.index(x) for x in po], 'De2', De(lam)[2]!=0)
        zer+=z
        print('point',pts,'orderings',120*120,'C2 zeros',z,flush=True)
    print('total orderings',tot,'C2 zeros',zer)
