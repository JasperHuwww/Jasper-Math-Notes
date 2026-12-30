"""Direct tests of the all-size proof. Run with Python 3 and assertions enabled."""
from collections import Counter
from itertools import combinations as choose, product
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_components import components,span
from check_closures import closure

stats=Counter()
seed=1157135


def table():
    cells={}
    for bits in product([0,1],repeat=6):
        f=bits[:3]
        o=bits[3:]
        h,g=sum(f),sum(o)
        s=0
        for a,b in zip(f,o):
            j=1+h-a+b
            if j==1:s-=1
            if j==3:s+=2*b-1
            if j==4:s+=0 if (h,g)==(2,1) else 2
        cells[h,g]=max(cells.get((h,g),-100),s)
        assert s+int((h,g)==(1,0))<=3*max(0,g-1)
        stats['local_patterns']+=1
    assert [[cells[i,j] for j in range(4)] for i in range(4)]==[
        [-3,-2,-1,0],[-1,0,1,2],[-1,0,3,4],[-3,0,3,6]]


def reduce_rows(rows):
    basis={}
    for r in rows:
        while r:
            p=r.bit_length()
            if p not in basis:
                basis[p]=r
                break
            r^=basis[p]
    return len(basis)


def order(H,B,K):
    a,b=min(K)
    result=[a,b]
    points=H[a]|H[b]
    while len(result)<len(B):
        i=next(i for i in sorted(B-set(result)) if len(H[i]&points)>=2)
        assert len(H[i]&points)==2
        result.append(i)
        points=points|H[i]
    return {i:t for t,i in enumerate(result)}


def flag_counts(H,B,K,L):
    pairs={frozenset(p):i for i in B for p in choose(H[i],2)}
    join={a:[k for k in B if k not in a and H[k]&(H[a[0]]-H[a[1]]) and
             H[k]&(H[a[1]]-H[a[0]])] for a in K}
    pos=order(H,B,K)
    Z=sum(all(pos[k]>max(pos[i],pos[j]) for k in v) for (i,j),v in join.items())
    D=sum(len(v)==2 and not H[v[0]]&H[v[1]] for v in join.values())
    Q=sum(len(v)==4 for v in join.values())
    E=3*L-2*len(K)
    assert Z>=1 and E==Q-D-3*Z+int(L==0),(B,E,Q,D,Z)
    clean=set()
    excess=0
    Y=0
    requests=[]
    triangles={tuple(sorted([*a,k])) for a in K for k in join[a]}
    assert len(triangles)==L
    for T in triangles:
        i,j,k=T
        leaves=H[i]^H[j]^H[k]
        assert len(leaves)==3
        U=H[i]|H[j]|H[k]
        X=U-leaves
        h=sum(frozenset((H[b]&leaves)|(X-H[b])) in pairs for b in T)
        arms=[pairs[frozenset(z)] for z in choose(sorted(leaves),2) if frozenset(z) in pairs]
        g=len(arms)
        assert g==len(set(arms))
        for a in choose(T,2):
            assert len(join[a])==1+sum(
                frozenset((H[b]&leaves)|(X-H[b])) in pairs for b in a)+int(
                frozenset((H[a[0]]|H[a[1]])&leaves) in pairs)
            if len(join[a])==4 and (h,g)==(2,1):clean.add((a,next(iter(set(T)-set(a)))))
        if (h,g)==(1,0):Y+=1
        if g>=2:
            excess+=g-1
            requests.append((T,tuple(sorted(arms))))
            for z in choose(arms,2):
                assert tuple(sorted(z)) not in K and span(H,(*T,*z))==8
    used=set()
    for a,v in join.items():
        if len(v)!=4:continue
        for x,y in choose(v,2):
            if H[x]&H[y] and (a,x) in clean and (a,y) in clean:
                third=next(i for i in a if not (H[x]&H[y]&H[i]))
                T=tuple(sorted([third,x,y]))
                assert T in triangles and T not in used
                used.add(T)
    assert 2*len(clean)-4*Q<=len(used)<=Y+2*D
    assert E<=2*len(clean)-6*Q-Y+3*excess
    assert E<=excess-2*Z
    if E>=-1:
        assert len(B)>=8
        if len(B)<=13:
            for C in choose(B,4):
                assert any(x not in C and y not in C for x,y in K)
                stats['cover_tests']+=1
        stats['high']+=1
    stats['full_angles']+=Q
    stats['good_pairs']+=len(used)
    stats['triangles']+=L
    return requests


def check(blocks,all_angles=False):
    H=[frozenset(e) for e in blocks]
    lab={x:1<<i for i,x in enumerate(sorted(set().union(*H)))}
    rows=[sum(lab[x] for x in e) for e in H]
    cs=list(components(H))
    owner={a:i for i,(_,K,_) in enumerate(cs) for a in K}
    parents=list(range(len(cs)))
    def find(i):
        while parents[i]!=i:i=parents[i]
        return i
    C=[]
    R=[]
    for i,(B,K,L) in enumerate(cs):
        assert span(H,B)==len(B)+3
        cl,v=closure(H,min(K))
        assert B<=cl and v==len(cl)+3
        assert reduce_rows(rows[j] for j in cl)==len(cl)
        if all_angles:
            for a in K:
                assert closure(H,a)[0]==cl
                stats['generators']+=1
        C.append(cl)
        R.append(flag_counts(H,B,K,L))
    assert len(set(C))==len(C)
    arrows=[]
    for i,requests in enumerate(R):
        for T,arms in requests:
            dest={owner[z] for z in choose(arms,2)}
            assert len(dest)==1
            j=next(iter(dest))
            assert C[j]<C[i]
            assert find(i)!=find(j)
            parents[find(i)]=find(j)
            arrows.append((i,j))
            stats['arrows']+=1
            A=C[i]
            # Test the kernel dimension against every connected remainder
            # reached without using any closure containing A.
            M={j}
            while True:
                N=M|{s for s in range(len(C)) if not A<=C[s] and
                    any(len(C[s]&C[t])>=2 for t in M)}
                if N==M:break
                M=N
            I=A&set().union(*(C[s] for s in M))
            assert not set(T)&I and span(H,I)==len(I)+3
            digits=[lab[x] for x in set().union(*(H[z] for z in I))]
            assert reduce_rows([rows[z] for z in A]+digits)==len(A)+2
            stats['kernel_tests']+=1
    values=Counter()
    for i,(_,K,L) in enumerate(cs):values[find(i)]+=3*L-2*len(K)
    assert all(v<=-2 for v in values.values())
    stats['systems']+=1
    stats['components']+=len(cs)
    stats['inward_pairs']+=sum(v*(v-1)//2 for v in Counter(j for _,j in arrows).values())


def glued(t):
    H=[(0,1,3),(1,2,4),(2,0,5)]
    for i in range(t):
        a,b,c,x,y,z=range(6+6*i,12+6*i)
        H.extend([(0,b,c),(1,a,c),(2,a,b),(0,a,x),(1,b,y),(2,c,z)])
    return H


def test():
    table()
    for m in (1,2,3,5,8):check(glued(m),True)
    check('abe bcd ceg def ach adi afj bfk cfl agm bgn dgo fgp'.split(),True)
    for m in (3,5,9,13,22,44):check([(i,i+2,i+3) for i in range(m)],True)
    rng=Random(seed)
    for m in (6,8,9,10,12,15,20,27):
        for _ in range(55):
            H=[(0,1,2),(0,3,4)]
            G={tuple(sorted(p)) for b in H for p in choose(b,2)}
            for v in range(5,m+3):
                x,y=rng.choice([a for a in choose(range(v),2) if a not in G])
                H.append((x,y,v))
                G.update(choose(H[-1],2))
            check(H,m<=12)
    root=Path(__file__).resolve().parent/'tmp'
    if '--census' in sys.argv:
        for m in range(2,9):
            for row in (root/'cores_v1'/f'{m}.txt').read_text().splitlines():
                check(row.split(),True)
        folder=root/'fans_v1'
        for f in sorted(folder.glob('*.txt')):
            with f.open() as inp:
                for i,row in enumerate(inp):
                    if i%500==0:check(row.split()[6:])
    print(dict(stats))


if __name__=='__main__':test()
