"""Exact checks for linked-six.md. No asymptotic count is inferred from small boards."""
from collections import Counter
from itertools import product
from random import Random


def relation(cells,signs):
    ans=Counter()
    for c,sgn in zip(cells,signs):
        for i,v in enumerate(c):
            ans[i,v]+=sgn
    return {k:v for k,v in ans.items() if v}


def check(n,tab,rng,stats):
    stats["boards"]+=1
    ids=range(n)
    pairs=list(product(ids,repeat=2))
    E={(a,b):z for a,b,z in tab}
    M={(a,z):b for a,b,z in tab}
    T={(b,z):a for a,b,z in tab}
    assert len(E)==len(T)==len(M)==len(tab)
    actual=set(E)
    mark={v for v in E if rng.randrange(3)}
    def moves(a,s):
        return {(T[s,t],M[a,t]) for t in ids if (s,t) in T and (a,t) in M}
    adj={v:moves(*v) for v in E}
    def active(a,s):
        return {p for p,k in adj[a,s]},{b for r,b in adj[a,s]}
    probe={v:active(*v) for v in E}
    links={(a,s,p,b) for a,s in mark for p,b in E
           if p in probe[a,s][0] and b in probe[a,s][1]}
    direct=set()
    for b in ids:
        kept={(a,s) for a,s in mark if (a,b) in E and (s,E[a,b]) in T}
        target={(s,z) for (s,z),p in T.items() if (p,b) in E}
        assert all((s,E[a,s]) in target for a,s in kept)
        assert len(kept)==len({(s,E[a,s]) for a,s in kept})==len({(a,E[a,s]) for a,s in kept})
        for a,s in kept:
            for z in ids:
                if (a,z) in M and (s,z) in target:
                    direct.add((a,s,T[s,z],b))
        stats["second triangles"]+=len(kept)
    assert links==direct
    stats["linked pairs"]+=len(links)
    for _ in range(600):
        u,v,x,y=[rng.randrange(n) for _ in range(4)]
        if (u,x) not in M or (u,y) not in M or (v,x) not in T or (v,y) not in T:
            continue
        c,d=T[v,x],T[v,y]
        r,s=M[u,x],M[u,y]
        if (c,r) not in E or (d,s) not in E:
            continue
        h,j=E[c,r],E[d,s]
        if len({h,j,x,y})!=4 or len({u,c,d})!=3 or len({r,s,v})!=3:
            continue
        core=((u,r,x),(u,s,y),(c,v,x),(d,v,y),(c,r,h),(d,s,j))
        A,B,C,D=core[:4]
        assert relation(core,[1,-1,1,-1,-1,1])=={(2,x):2,(2,y):-2,(2,h):-1,(2,j):1}
        assert set(core)<=tab
        stats["binary records"]+=1
        common=adj[c,r]&adj[d,s]
        probes=[probe[a,i] for a,i,t in core]
        targets=[(p,b) for p,b in actual if all(p in R and b in S for R,S in probes)]
        paid=0
        for p,b in targets:
            z,w=E[p,r],E[p,s]
            zp,wp=E[c,b],E[d,b]
            k,l=M[c,z],M[d,w]
            a1,a2=T[r,zp],T[s,wp]
            assert ((p,k) in common)==(k==l)
            assert ((a1,b) in common)==(a1==a2)
            stats["joint targets"]+=1
            if k==l or a1==a2:
                paid+=1
                continue
            L=((p,r,z),(c,k,z),C,A,B,D,(d,l,w),(p,s,w))
            R=((a1,r,zp),(c,b,zp),C,A,B,D,(d,b,wp),(a2,s,wp))
            assert set(L+R)<=tab
            signs=(1,-1,1,-1,1,-1,1,-1)
            assert relation(L,signs)=={(1,l):1,(1,k):-1}
            assert relation(R,signs)=={(0,a1):1,(0,a2):-1}
            stats["simultaneous identities"]+=1
            cells=set(core+L+R+((p,b,E[p,b]),))
            if len({(i,vv) for e in cells for i,vv in enumerate(e)})==21:
                assert len(cells)==15 and len(set(L)&set(R))==4
                assert all(len({(i,vv) for e in path for i,vv in enumerate(e)})==13
                           for path in (L,R))
                stats["full supports"]+=1
        assert paid<=2*n*len(common)


def main():
    stats=Counter()
    rng=Random(391)
    for n in range(3,10):
        for cut in (0,1,3,5):
            check(n,{(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)
                     if rng.randrange(8)>=cut},rng,stats)
    # Dihedral multiplication provides noncommutative test tables.
    for q in (6,9,13):
        n=2*q
        base={(a,b,((a//q+b//q)%2)*q+(a+(-1)**(a//q)*b)%q)
              for a,b in product(range(n),repeat=2)}
        for cut in (0,1,2):
            check(n,{e for e in base if rng.randrange(8)>=cut},rng,stats)
    assert stats["full supports"]>0
    print(dict(stats))


if __name__=="__main__":
    main()
