# Single-side curve test at length 2m, p=3, letters in F_27^*: fix u_j = a (random j in 1..m-1? we use j=1), solve the chain
# equations E_0..E_{m-3} for rational u's, check the closing equation E_{m-2} exactly. A curve in X_R(w) along which u_1
# varies gives successes for a positive fraction of a; a finite fibre gives essentially none (|fibre| << q).
import sys, random, time
import flint
p=3; J=15; m=int(sys.argv[1]); seed=int(sys.argv[2]); nsamp=int(sys.argv[3]); mode=sys.argv[4]; ntry=int(sys.argv[5]) if len(sys.argv)>5 else 40
random.seed(seed)
F=flint.fq_default_ctx(p,J); PR=flint.fq_default_poly_ctx(F); X=PR.gen()
P2_=p*p; ee=P2_-p; Q=p**J
g=F.gen(); z=g**((Q-1)//26); F27s=[z**i for i in range(26)]
assert len(set(str(a) for a in F27s))==26
U=(X-X**P2_)**(p-1)
def mk(S,T):
    N=[U*(T[i]-S[i]*X) for i in range(m)]; D=[(T[i]-S[i]*X**P2_)**p for i in range(m)]
    return N,D
def Gv(N,D,i,u):
    d=D[i](u)
    return None if d==0 else N[i](u)/d
def roots_of(N,D,i,val,c):   # u with G_i(u)=val, u!=0, u!=c (spurious)
    f=N[i]-D[i]*val
    out=[]
    for r,mult in f.roots():
        if r!=0 and r!=c and D[i](r)!=0: out.append(r)
    return out
def test(S,T):
    N,D=mk(S,T); c=[T[i]/S[i] for i in range(m)]
    succ=0
    for t in range(ntry):
        a=F.random_element()
        if a==0: continue
        g1=Gv(N,D,1,a)
        if g1 is None: continue
        # E_0: G_1(a) = G_0(u0) u0^ee  ->  N0(u0) u0^ee - g1 D0(u0) = 0
        f0=N[0]*X**ee-D[0]*g1
        u0s=[r for r,_ in f0.roots() if r!=0 and r!=c[0] and D[0](r)!=0]
        if not u0s: continue
        # forward from u1=a: u2.. u_{m-2}
        layers=[[(a,)]]
        cur=[[a]]
        for i in range(1,m-2):
            nxt=[]
            for path in cur:
                ui=path[-1]; val=Gv(N,D,i,ui)*ui**ee
                for r in roots_of(N,D,i+1,val,c[i+1]): nxt.append(path+[r])
            cur=nxt
            if not cur: break
        ok=False
        for path in cur:
            ulast=path[-1]; i=m-2
            lhs_val=Gv(N,D,i,ulast)*ulast**ee if m>2 else None
            prod_rest=F.one()
            for v in path: prod_rest=prod_rest*v
            for u0 in u0s:
                um1=1/(u0*prod_rest)
                gm1=Gv(N,D,m-1,um1)
                if gm1 is not None and gm1==lhs_val: ok=True; break
            if ok: break
        if ok: succ+=1
    return succ
def rand_word():
    w=[0]+[random.randrange(26) for _ in range(2*m-1)]
    if mode=='D1':
        s=sum(w[0::2]); t=sum(w[1::2][:-1]); w[-1]=(s-t)%26
    return tuple(w)
def ST(w): return [F27s[w[2*i]] for i in range(m)],[F27s[w[2*i+1]] for i in range(m)]
t0=time.time()
# controls: fully backtracking word (t_i = s_{i+1}) and nested pattern
ctrl=[0]
for i in range(m-1):
    x=random.randrange(26); ctrl+= [x,x]
ctrl+=[0]
print('control word',ctrl,'successes',test(*ST(tuple(ctrl))),'/',ntry,flush=True)
hist={}; hits=[]
for it in range(nsamp):
    w=rand_word(); s=test(*ST(w)); hist[s]=hist.get(s,0)+1
    if s>=2: hits.append(w); print(' hit',w,s,flush=True)
    if (it+1)%2000==0: print(' done',it+1,hist,round(time.time()-t0),flush=True)
print('final',hist,'time',round(time.time()-t0))
open(f'curvem{m}_{mode}_{seed}.txt','w').write('\n'.join(' '.join(map(str,h)) for h in hits))
