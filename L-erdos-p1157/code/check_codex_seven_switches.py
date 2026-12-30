"""Audit primary face and load identities, including the anchored graph."""
from itertools import product, permutations
from collections import Counter
from random import Random


def audit(group,rng):
    n=len(group)
    v=range(n)
    mul=[[group.index(tuple(g[j] for j in h)) for h in group] for g in group]
    inv=[row.index(0) for row in mul]
    def f(*args):
        t=0
        for a in args:
            t=mul[t][a]
        return t
    def faces(p,r,u,v,h):
        t,s=f(p,r),f(p,h,r)
        c=f(inv[r],inv[p],u)
        a=f(p,h,inv[p],u)
        b=f(p,h,r,v)
        w=f(inv[r],h,r,v)
        assert f(a,inv[c])==s==f(b,inv[v])
        assert f(u,inv[c])==t==f(b,inv[w])
        return (a,b,c,w,t,s)
    masks=[{(i,j) for i in v for j in v if rng.randrange(8)<k} for k in (3,5,7)]
    mask=masks[2]
    F=[[rng.randrange(2) for _ in v] for _ in v]
    full=Counter()
    cnt=[Counter() for _ in range(7)]
    face_cnt=[Counter() for _ in range(4)]
    roots,corners=set(),set()
    for h,p,r,j in product(v,repeat=4):
        u=f(p,r,j)
        a,b,c,w,t,s=faces(p,r,u,j,h)
        assert c==j and a==b
        for i in range(4):
            path=(p,r,u,j)
            face_cnt[i][h,path[:i]+path[i+1:]]+=1
        if {(u,j),(b,j),(b,w)}<=mask:
            roots.add((h,p,r,j))
            corners.add((t,j,w))
    assert all(len(z)==n**4 and max(z.values())==1 for z in face_cnt)
    assert len(roots)==len(corners)*n
    assert len(corners)==sum({(f(t,j),j),(f(t,w),w),(f(t,w),j)}<=mask
                               for t,j,w in product(v,repeat=3))
    for h,p,x,r,z,j in product(v,repeat=6):
        u=f(p,r,j)
        corners2={}
        for P,R in ((p,r),(x,r),(x,z),(p,z)):
            corners2[P,R]=faces(P,R,u,j,h)
        a,b,c,w,t,s=corners2[p,r]
        A,B,C,W,T,S=corners2[x,r]
        d,e,k,l,m,o=corners2[x,z]
        D,E,K,L,M,O=corners2[p,z]
        assert a==b==D and c==j and W==w and d==A and l==L
        path=((a,j),(u,w),(B,C),(A,j),(e,k),(u,l),(E,K),(a,j))
        slots=[(t,j,w),(T,C,w),(S,C,j),(o,k,j),(m,k,l),(M,K,l),(O,K,j)]
        marked=set()
        flipped=0
        for i,(s0,c1,c2) in enumerate(slots):
            cnt[i][s0,c1,c2]+=1
            r1,r2=mul[s0][c1],mul[s0][c2]
            marked.update(((r1,c1),(r2,c2)))
            pos1,pos2=path[i:i+2]
            assert {pos1,pos2}=={(r1,c2),(r2,c1)}
            flipped+=F[r1][c2]^F[r2][c1]
        assert flipped%2==0 and flipped<7
        all_cells=set()
        for a,b,c,w,_,_ in corners2.values():
            all_cells.update(((u,c),(a,c),(b,w),(b,j)))
        assert all_cells==marked|{(path[0])}
        if all_cells<=mask:
            assert (h,p,r,j) in roots
            full["retained"]+=1
            if all(y!=z0 for _,y,z0 in slots):
                full["nontrivial"]+=1
        full["all"]+=1
    assert all(len(c)==n**3 and set(c.values())=={n**3} for c in cnt)
    print(n,dict(full),"roots",len(roots),"corners",len(corners))
    return full


if __name__=="__main__":
    rng=Random(735)
    total=Counter()
    for n in (2,3,4,5):
        total.update(audit([tuple((g+i)%n for i in range(n)) for g in range(n)],rng))
    total.update(audit([tuple(i^g for i in range(4)) for g in range(4)],rng))
    total.update(audit(list(permutations(range(3))),rng))
    print("total",dict(total))
