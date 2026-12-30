import random, itertools, flint
p=3; J=7; F=flint.fq_default_ctx(p,J); random.seed(7)
def rnd():
    while True:
        a=F([random.randrange(p) for _ in range(J)])
        if a!=0: return a
def C2(lam,m,ex):
    s=F(0); L=F(0)
    for i in range(m):
        L = lam[0] if i==0 else L-lam[2*i-1]+lam[2*i]
        s=s+(lam[2*i]-lam[2*i+1])**ex*L
    return s
for m in (3,4):
  for ex in (1,p,p*p,p**3):
    res=[]
    for t in range(5):
        lev=[rnd() for _ in range(m)]
        for perm in itertools.permutations(range(m)):
            lam=[None]*(2*m); lam[0::2]=lev; lam[1::2]=[lev[j] for j in perm]
            res.append(C2(lam,m,ex)==0)
    print('m',m,'exponent',ex,'matchings with C2=0:',sum(res),'of',len(res))
def is_tree(m,perm):
    par={}
    def f(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    for j in range(m):
        i=perm[j]   # odd edge e_{2j+1}=(x_{j+1},y_j) matched with even e_{2i}=(x_i,y_i)
        u(('x',(j+1)%m),('x',i)); u(('y',j),('y',i))
    V=set(f(('x',i)) for i in range(m))|set(f(('y',i)) for i in range(m))
    E=set()
    for i in range(m):
        E.add((f(('x',i)),f(('y',i)))); E.add((f(('x',(i+1)%m)),f(('y',i))))
    return len(E)==len(V)-1
for m in (3,4,5):
    lev=[rnd() for _ in range(m)]
    agree=0; tot=0; stats={}
    for perm in itertools.permutations(range(m)):
        lam=[None]*(2*m); lam[0::2]=lev; lam[1::2]=[lev[j] for j in perm]
        key=(is_tree(m,perm), C2(lam,m,p*p)==0)
        stats[key]=stats.get(key,0)+1
    print('m',m,'(is_tree, C2==0) counts:',stats)
m=3; lev=[rnd() for _ in range(m)]
for perm in itertools.permutations(range(m)):
    lam=[None]*(2*m); lam[0::2]=lev; lam[1::2]=[lev[j] for j in perm]
    print('m3 perm (odd e_{2j+1} gets even index)',perm,'tree',is_tree(m,perm),'C2==0',C2(lam,m,p*p)==0)
print('--- lambda constant on Gamma*-edge classes ---')
def classes(m,perm):
    par={}
    def f(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    for j in range(m):
        i=perm[j]; u(('x',(j+1)%m),('x',i)); u(('y',j),('y',i))
    ed=[]
    for i in range(m):
        ed.append((f(('x',i)),f(('y',i)))); ed.append((f(('x',(i+1)%m)),f(('y',i))))
    V=set(a for e in ed for a in e)
    return ed, len(set(ed))==len(V)-1
for m in (3,4,5):
    stats={}
    for perm in itertools.permutations(range(m)):
        ed,tree=classes(m,perm)
        for t in range(3):
            val={e:rnd() for e in set(ed)}
            lam=[val[e] for e in ed]
            key=(tree, C2(lam,m,p*p)==0)
            stats[key]=stats.get(key,0)+1
    print('m',m,'(is_tree, C2==0):',stats)
print('--- discrimination: other exponents / other L conventions on trees, m=5 ---')
def C2alt(lam,m,ex,shiftL):
    s=F(0); L=F(0)
    for i in range(m):
        L = lam[0] if i==0 else L-lam[2*i-1]+lam[2*i]
        Li = L - lam[2*i] if shiftL else L
        s=s+(lam[2*i]-lam[2*i+1])**ex*Li
    return s
m=5
for ex in (1,3,9,27):
  for sh in (False,True):
    bad=0; tot=0
    for perm in itertools.permutations(range(m)):
        ed,tree=classes(m,perm)
        if not tree: continue
        val={e:rnd() for e in set(ed)}; lam=[val[e] for e in ed]
        tot+=1; bad+= (C2alt(lam,m,ex,sh)!=0)
    print('exp',ex,'L excludes own edge' if sh else 'L includes own edge','trees with C!=0:',bad,'of',tot)
