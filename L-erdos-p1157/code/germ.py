# Germs g(z)=z*h(z^p), h in F_Q[[w]] mod w^N. Test freeness of <M, F^{-1} M F>, F(z)=z U(z)^{p^2-p}, U=1+zU^{p^2}.
import sys, itertools, random
sys.path.insert(0,'/Users/jasperhu/ProofMesh-work/notes/L-erdos-p1157/code')
from tf import build
p,k,N=map(int,sys.argv[1:4]); mode=sys.argv[4] if len(sys.argv)>4 else 'mid'
q,exp,log,add,sub=build(p,k); n=q-1
def mul(a,b): return 0 if a==0 or b==0 else int(exp[(log[a]+log[b])%n])
def inv(a): return int(exp[(-log[a])%n])
def ad(a,b): return int(add(a,b))
def sb(a,b): return int(sub(a,b))
def fr(a): return 0 if a==0 else int(exp[(log[a]*p)%n])
def smul(f,g):
    r=[0]*N
    for i,a in enumerate(f):
        if a:
            for j in range(N-i):
                if g[j]: r[i+j]=ad(r[i+j],mul(a,g[j]))
    return r
def spow(f,e):
    r=[1]+[0]*(N-1); b=f[:]
    while e:
        if e&1: r=smul(r,b)
        b=smul(b,b); e>>=1
    return r
def subst(h,s):   # h(s(w)), s(0)=0
    r=[0]*N; pw=[1]+[0]*(N-1)
    for c in h:
        if c: r=[ad(r[i],mul(c,pw[i])) for i in range(N)]
        pw=smul(pw,s)
    return r
def comp(h1,h2):  # germ g1∘g2 : H(w)=h2(w)*h1(w*h2^sigma(w^p))
    h2s=[0]*N
    for j,c in enumerate(h2):
        if j*p<N: h2s[j*p]=fr(c)
    arg=[0]+h2s[:N-1]           # w*h2^sigma(w^p)
    return smul(h2,subst(h1,arg))
def ginv(h):      # inverse germ by fixed point: find g with comp(h, g) = id  (g = h^{-1}); iterate Newton-free
    g=[inv(h[0])]+[0]*(N-1)
    for it in range(N+2):
        c=comp(h,g)              # h∘g, want [1,0,...]
        # correct: g <- g∘(h∘g)^{-1} approx: first-order: g_new = g * (2 - c) on leading terms (multiplicative correction)
        corr=[sb(0,x) for x in c]; corr[0]=ad(corr[0],2%p if p>2 else 0)
        # use exact: g_new(z) = g(z/(c-term))... simpler: g_new = g ∘ (c^{-1}) approximated by z*(2-c(z^p))
        g=comp(g,[sb(2%p,c[0])]+[sb(0,x) for x in c[1:]])
    assert comp(h,g)==[1]+[0]*(N-1), 'inverse failed'
    return g
# F
nj=[]; j=0
while True:
    v=(p**(2*j)-1)//(p*p-1)
    if v>=N: break
    nj.append(v); j+=1
Up=[0]*N
for v in nj: Up[v]=1
hF=spow(Up,p-1)
hFi=ginv(hF)
def m(l): return [l]+[0]*(N-1)
Kc={}
def K(l):
    if l not in Kc: Kc[l]=comp(hFi,comp(m(l),hF))
    return Kc[l]
nonid=[x for x in range(1,q) if x!=1]
print('F coefficients (w-series):',hF[:8],' K_b sample:',K(nonid[0])[:6])
if mode=='mid':
    L={}
    for a1,b1,a2,b2,a3 in itertools.product(nonid,repeat=5):
        h=comp(m(a1),comp(K(b1),comp(m(a2),comp(K(b2),m(a3)))))
        L.setdefault(tuple(h),[]).append((a1,b1,a2,b2,a3))
    cnt=0; ex=[]
    for c1,c2,c3,c4,c5 in itertools.product(nonid,repeat=5):
        h=comp(K(c1),comp(m(c2),comp(K(c3),comp(m(c4),K(c5)))))
        t=tuple(h)
        if t in L:
            cnt+=len(L[t])
            if len(ex)<3: ex.append((L[t][0],(c1,c2,c3,c4,c5)))
    print('Q',q,'N',N,'reduced length-10 relations (truncated):',cnt,' examples',ex)
