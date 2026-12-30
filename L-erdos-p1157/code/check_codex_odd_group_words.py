"""Free reduction first, then exact distribution and sign counts on small groups."""
from collections import Counter
from itertools import product, permutations
from random import Random

stats=Counter()
rng=Random(607)
def expand(a,b,c,i,j,mul,inv,one):
    d=mul(c,mul(b,a))
    letters=[mul(a,d),mul(inv(d),b),mul(c,d),inv(d),inv(c),inv(b),inv(a)]
    x=y=one
    squares=[]
    def crossing(x,y,i,j,t,short):
        z=mul(y,inv(t))
        if not short:
            squares.append((x,z,t))
        squares.append((x,z,mul(t,j)))
        h=mul(inv(i),t)
        squares.append((mul(x,i),mul(z,i),h))
        squares.append((mul(x,i),mul(z,i),mul(h,j)))
        return mul(x,t),z,j,i
    for t in letters:
        x,y,i,j=crossing(x,y,i,j,t,False)
    assert x==y==one
    crossing(x,y,j,i,one,True)
    assert len(squares)==31
    return letters,squares

def red(a,b):
    s=list(a)
    for x in b:
        if s and s[-1]==-x:
            s.pop()
        else:
            s.append(x)
    return tuple(s)

def free():
    letters,Q=expand(*[(i,) for i in range(1,6)],red,lambda w:tuple(-i for i in w[::-1]),())
    M=Counter()
    for x,y,t in Q:
        assert 1 in Counter(map(abs,t)).values()
        M.update(product((x,red(x,t)),(y,red(y,t))))
    assert all(v%2==0 for v in M.values())
    stats["free word square labels"]=len(Q)
    stats["free word positions"]=len(M)

def finite(G,mul,check=True):
    n=len(G)
    e=G[0]
    inv={a:next(b for b in G if mul(a,b)==e) for a in G}
    D=[Counter() for _ in range(31)]
    for v in product(G,repeat=5):
        _,Q=expand(*v,mul,inv.get,e)
        if check:
            M=Counter()
            for x,y,t in Q:
                M.update(product((x,mul(x,t)),(y,mul(y,t))))
            assert all(i%2==0 for i in M.values())
        for h,(_,_,t) in enumerate(Q):
            D[h][t]+=1
        stats["direction tuples"]+=1
    assert all(all(row[g]==n**4 for g in G) for row in D)
    stats["uniform laws"]+=len(D)
    xy=list(product(G,repeat=2))
    matching={(x,y):mul(x,inv[y]) for x,y in xy}
    for _ in range(220):
        f={p:rng.choice([-1,1]) for p in xy}
        p=r=pos=0
        for x,y,t in product(G,repeat=3):
            xt,yt=mul(x,t),mul(y,t)
            assert matching[x,y]==matching[xt,yt]
            a,b,c,d=f[x,y],f[x,yt],f[xt,y],f[xt,yt]
            p+=a==b==c==d
            pos+=a*b*c*d==1
            r+=f[x,y]*f[xt,mul(y,inv[t])]
        l=[sum(sum(f[k] for k in xy if key(k)==h)**2 for h in G)
           for key in (lambda k:k[0],lambda k:k[1],matching.get)]
        assert 31*pos>=n**3 and 8*p==2*pos+r+2*l[0]+2*l[1]+l[2]
        stats["pair expansions"]+=1
free()
for n in range(1,6):
    finite(list(range(n)),lambda a,b:(a+b)%n)
finite(list(permutations(range(3))),lambda a,b:tuple(a[j] for j in b))
finite(list(product(range(4),range(2))),lambda a,b:((a[0]+(-1)**a[1]*b[0])%4,(a[1]+b[1])%2))
assert 217*(2*16-31)==31*(8-1)
print(dict(stats))
