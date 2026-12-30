"""Finite diagram tests for three-brackets.md, with unrelated role labels."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

stats=Counter()
rng=Random(589)

def latin(D):
    assert len(D)==len({(a,v) for (a,b),v in D.items()})
    assert len(D)==len({(b,v) for (a,b),v in D.items()})

def run(n,terms):
    F,H,G,E,M,L=[{} for _ in range(6)]
    graphs=defaultdict(dict)
    seen=set()
    for a,b,c,s,t,u,z in terms:
        for B,i,j,k in ((F,a,b,s),(H,a,c,t),(G,b,c,u),(E,s,c,z),(M,t,b,z),(L,u,a,z)):
            assert B.setdefault((i,j),k)==k
        assert (a,b,c) not in seen
        seen.add((a,b,c))
        p,q=(s,c),(t,b)
        X=graphs[z]
        for edge in ((0,p,q),(1,p,a),(2,q,a)):
            assert edge not in X
            X[edge]=(a,b,c)
    for D in (F,H,G,E,M,L):
        latin(D)
    rows=defaultdict(dict)
    for z,edges in graphs.items():
        for (f,p,q),(d,b,c) in edges.items():
            if f:
                continue
            assert p==(F[d,b],c) and q==(H[d,c],b)
            for a0 in range(n):
                if (1,p,a0) not in edges or (2,q,a0) not in edges:
                    continue
                bp=edges[1,p,a0][1]
                cp=edges[2,q,a0][2]
                key=b,c,bp,cp
                assert a0 not in rows[key]
                rows[key][a0]=d
                assert G[bp,c]==G[b,cp]
                assert F[a0,bp]==F[d,b] and H[a0,cp]==H[d,c]
                stats["corner roots"]+=1
                stats["nongenerating"]+=a0!=d
    assert len(rows)<=n**3
    assert sum(map(len,rows.values()))**2<=n**3*sum(len(v)**2 for v in rows.values())
    arrays=set()
    bb=defaultdict(dict)
    cc=defaultdict(dict)
    for (b,c,bp,cp),k in rows.items():
        for a0,a in product(k,repeat=2):
            d=k[a0]
            key=a0,a,b,c,d
            assert key not in arrays
            arrays.add(key)
            assert bb[a0].setdefault((d,b),bp)==bp
            assert cc[a0].setdefault((d,c),cp)==cp
            assert (a,b,cp) in seen and (a,bp,c) in seen
            assert E[F[a,b],cp]==M[H[a,c],bp]
            stats["mixed arrays"]+=1
            stats["fresh inputs"]+=int(len({a,a0,d})==3)
    for D in list(bb.values())+list(cc.values()):
        latin(D)
    stats["systems"]+=1
    stats["successes"]+=len(terms)

def independent(n):
    v=range(n)
    for it in range(5):
        perms=[rng.sample(v,n) for _ in range(7)]
        terms=[]
        for a,b,c in product(v,repeat=3):
            if it and rng.randrange(it+3)==0:
                continue
            z=(a+b+c)%n
            values=(a,b,c,(a+b)%n,(a+c)%n,(b+c)%n,z)
            terms.append(tuple(p[x] for p,x in zip(perms,values)))
        run(n,terms)

def fano(n):
    v=range(1,n)
    for it in range(3):
        keep={tuple(sorted((i,j,i^j))) for i,j in product(v,repeat=2)
              if i!=j and (it==0 or rng.randrange(3)==0)}
        for e in range(6):
            terms=[]
            for a,b,c in permutations(v,3):
                if a^b==c:
                    continue
                w=(a,b,c,a^b,a^c,b^c,a^b^c)
                i,j,k=((0,1,3),(0,2,4),(1,2,5),(3,2,6),(4,1,6),(5,0,6))[e]
                if tuple(sorted((w[i],w[j],w[k]))) in keep:
                    terms.append(w)
            run(n,terms)

def reverse(n):
    # The array based on addition has every position successful.
    v=range(n)
    data=defaultdict(set)
    loads=Counter()
    for c,d,Bp in product(v,repeat=3):
        B=(c+d)%n
        cp,dp=(Bp-d)%n,(Bp-c)%n
        by=lambda a:(a+c-cp)%n
        hx=lambda b:(b+d-dp)%n
        gz=lambda z:(z+B-Bp)%n
        for z in v:
            loads[z,gz(z)]+=1
        for a,b in product(v,repeat=2):
            z=(a+b)%n
            assert (by(a)+b)%n==(a+hx(b))%n==gz(z)
            data[c,d,Bp].add((a,b,z,gz(z)))
    assert max(loads.values())==n*n
    for it in range(6):
        prior=set()
        records=[]
        for j in v:
            idx=tuple(rng.randrange(n) for _ in range(3))
            new=set()
            for a,b,z,Z in data[idx]:
                if (z,Z) in prior:
                    continue
                new.add((z,Z))
                records.append((j,a,b,Z))
            prior.update(new)
        for k in range(3):
            assert len({q[:k]+q[k+1:] for q in records})==len(records)
        stats["reverse roots"]+=len(records)

if __name__=="__main__":
    for n in range(2,10):
        independent(n)
        reverse(n)
    for n in (8,16):
        fano(n)
    print(dict(stats))
