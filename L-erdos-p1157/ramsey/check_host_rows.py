"""Finite change of variables and the examples in paired-arm-tables §§9-10."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_paired_arm_tables import linear


def example(q,labels):
    return ({(s^t,s,t) for s,t in product(range(q),repeat=2)}
            | {(q+t,s,q+(s^linear(t))) for s,t in product(range(q),repeat=2)}
            | {(q+(t^b),q+b,t) for b in labels for t in range(q)})


def verify_example(q):
    E=example(q,[0])
    P={(a,j):z for a,j,z in E}
    T={(j,z):a for a,j,z in E}
    G={(a,z):j for a,j,z in E}
    assert len(E)==2*q*q+q==len(P)==len(T)==len(G)
    m=Counter()
    for s,t in product(range(q),repeat=2):
        a=T[s,t]
        c=P[T[q,t],s]
        assert a==s^t and c==q+(s^linear(t))
        assert (a,c) not in G and (a,q) not in P and (q,c) not in T
        m[a,c]+=1
        assert sum((2*int((a,u) in G)-1)*(2*int((q+u,c) in G)-1)
                   for u in range(q))==q
    assert len(m)==q*q and set(m.values())=={1}
    small=set()
    for x,s,v in product(range(q),range(q),range(1,q)):
        cells=frozenset((i,j,P[i,j]) for i in [x,x^v] for j in [s,s^v])
        assert len(cells)==4 and len({c for a,b,c in cells})==2
        small.add(cells)
    assert len(small)==q*q*(q-1)//4
    return len(small)


def check(E,n,bs,rng,stats):
    P={(a,b):z for a,b,z in E}
    T={(b,z):a for a,b,z in E}
    G={(a,z):j for a,j,z in E}
    assert len(E)==len(P)==len(T)==len(G)
    by_t=defaultdict(dict)
    for b in bs:
        D={}
        for s,t in T:
            if (b,t) not in T or (T[b,t],s) not in P:
                continue
            a,c=T[s,t],P[T[b,t],s]
            if (a,b) not in P and (a,c) not in G and (b,c) not in T:
                D[s,t]=(a,c)
        rows=defaultdict(set)
        for s,t in D:
            rows[s].add(t)
        K=defaultdict(set)
        for s,ts in rows.items():
            for t,u in product(ts,repeat=2):
                if rng.randrange(5):
                    K[t,u].add(s)
        for (t,u),ss in K.items():
            by_t[t,u][b]=ss
            for s,i in product(ss,repeat=2):
                a,c=D[s,t]
                a1,c1=D[s,u]
                x,y,z=int((a,i) in P),int((i,c) in T),int((a,u) in G)
                x1,y1=int((a1,i) in P),int((i,c1) in T)
                assert a==T[s,t] and c==P[T[b,t],s]
                assert a1==T[s,u] and c1==P[T[b,u],s]
                agree=int((T[b,u],c) in G)==z
                same_row=(x,y)==(x1,y1)
                same_col=int((D[i,t][0],u) in G)==int((T[b,u],D[i,t][1]) in G)==z
                if s!=i and t!=u:
                    stats['ordered']+=1
                    stats['agree']+=agree
                    stats['row repeat']+=agree and same_row
                    stats['column repeat']+=agree and same_col
                    stats['types'].add((x,y,z))
    for (t,u),lists in by_t.items():
        lhs=Counter()
        rhs=Counter()
        count=angles=0
        for b,ss in lists.items():
            for s,i in product(ss,repeat=2):
                x=int((T[s,t],i) in P)
                y=int((i,P[T[b,t],s]) in T)
                lhs[x,y]+=1
                count+=1
                angles+=x==int((T[i,t],s) in P)
        assert abs(sum(v*(2*x-1) for (x,y),v in lhs.items()))<=angles
        positions={}
        for r,s in P:
            if (r,t) not in G:
                continue
            b=G[r,t]
            if s not in lists.get(b,()):
                continue
            positions[r,s]=P[r,s]
        assert len(positions)==sum(map(len,lists.values()))
        assert len({(r,c) for (r,s),c in positions.items()})==len(positions)
        assert len({(s,c) for (r,s),c in positions.items()})==len(positions)
        # One mask at (r,i), the other at (s,i).
        mask1={(r,i) for r in range(n) if (r,t) in G
               for i in lists.get(G[r,t],())}
        mask2={(s,i):int((T[s,t],i) in P) for s,i in product(range(n),repeat=2)
               if (s,t) in T}
        for (r,s),c in positions.items():
            for i in range(n):
                if (r,i) in mask1:
                    rhs[mask2[s,i],int((i,c) in T)]+=1
        assert lhs==rhs
        stats['slices']+=1
        stats['positions']+=len(positions)
        stats['several b']+=len(lists)>1
        stats['row pairs']+=count
        stats['row errors']+=angles


if __name__=="__main__":
    rng=Random(1157416)
    stats=Counter()
    stats['types']=set()
    print("Four-edge examples",[(q,verify_example(q)) for q in (4,16,64)])
    for q in (4,16):
        for rep in range(5):
            n=2*q
            E={e for e in sorted(example(q,range(q))) if rng.random()<.78}
            check(E,n,range(q,n),rng,stats)
    for n in range(8,19):
        for rep in range(4):
            E={(a,b,(a+b)%n) for a,b in product(range(n),repeat=2) if rng.random()<.5}
            check(E,n,range(n),rng,stats)
    seen=stats.pop('types')
    assert len(seen)==8
    print("Host patterns",len(seen))
    print(stats)

