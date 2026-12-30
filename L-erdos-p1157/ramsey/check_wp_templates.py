"""Independent tree, root and prism accounting for Wu--Peng sections 4 and 4.1."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F


def tree_key(G):
    def rec(x, before):
        return tuple(sorted(rec(y,x) for y in G[x] if y!=before))
    return min(rec(x,None) for x in G)


def trees(n):
    layer = {():{0:set()}}
    for j in range(1,n):
        following = {}
        for G in layer.values():
            for i in G:
                G1={v:set(a) for v,a in G.items()}
                G1[i].add(j)
                G1[j]={i}
                following[tree_key(G1)] = G1
        layer=following
    for G in layer.values():
        yield [(x+3,y+3) for x in G for y in sorted(G[x]) if x<y]


def projections(H):
    arrays=[]
    for i,e in enumerate(H):
        comps=[]
        for j,f in enumerate(H):
            if len(e&f)!=1:
                continue
            edge=f-e
            old=[(a,b) for a,b in comps if a&edge]
            vertices=set(edge).union(*(a for a,b in old))
            indices={j}.union(*(b for a,b in old))
            comps=[pair for pair in comps if pair not in old]+[(vertices,indices)]
        arrays.append(comps)
    return arrays


def roots(H):
    P=projections(H)
    full={i for i,p in enumerate(P) if any(len(s)==len(H) and len(j)==len(H)-1 for s,j in p)}
    return P,full


def data(H):
    P,full=roots(H)
    r=len(H)
    assert 0 in full
    u=len(full)
    sizes=[]
    for i,p in enumerate(P):
        if i in full:continue
        vs,js=next((v,j) for v,j in p if 0 in j)
        if len(vs)<=len(js):return None
        assert len(vs)==len(js)+1<r
        if r>=5 and u==3:assert len(vs)==4
        sizes.append(len(vs))
    charged=u*r+sum(sizes)
    assert r<5 or u<=3
    wp=F(sum(r-t for t in sizes),r*charged)
    # Component of the angle graph with adjacency defined by shared projected vertices.
    hit={tuple(sorted((0,j))) for j in range(1,r)}
    used=set()
    while True:
        prev=len(used)
        for i,p in enumerate(P):
            for d,(vs,js) in enumerate(p):
                pairs={tuple(sorted((i,j))) for j in js}
                if pairs&hit:
                    if len(vs)<=len(js):return None
                    used.add((i,d))
                    hit.update(pairs)
        if prev==len(used):break
    C=len(used)
    A=len(hit)
    assert sum(len(P[i][d][0]) for i,d in used)==2*A+C
    b=F(C,A)
    assert F(2,2+b)<=F(r-1,r)-wp
    return wp,b,(u,tuple(sorted(sizes)))


def check_six():
    lines=[
      ('012 034 145 056 167', '012 145 056', [4,4], ['034 7 04 156','167 3 16 045']),
      ('012 034 145 056 267', '012 056', [3,4,4], ['145 7 15 026','267 4 26 015']),
      ('012 034 145 256 067', '012', [3,3,4,4], ['145 7 15 026','256 3 25 014']),
      ('012 034 135 236 067', '012 034 236', [4,4], ['067 5 06 123','135 7 13 026'])]
    for line,fs,sizes,extra in lines:
        H=list(map(set,line.split()))
        P,full=roots(H)
        assert sorted(line.split()[i] for i in full)==sorted(fs.split())
        assert data(H)[2]==(len(full),tuple(sizes))
        for record in extra:
            f,x,p,I=record.split()
            i=H.index(set(f))
            assert set(p)<H[i] and x not in H[i] and all(x not in v for v,j in P[i])
            assert any(set(I)<=v and 0 in j for v,j in P[i])
            ok=[]
            for triple in combinations(H,3):
                counts=Counter(a for h in triple for a in h)
                if counts==Counter(p+x+I+I):
                    ok.append(triple)
            assert len(ok)==1
    print('six: 4 presentations, 8 tip witnesses checked')


def run(r):
    numbers=Counter()
    best={}
    for tree in trees(r):
        numbers['trees']+=1
        for cols in product(range(3),repeat=r-1):
            H=[{0,1,2}]+[{i,j,d} for (i,j),d in zip(tree,cols)]
            numbers['all']+=1
            linear=all(len(e&f)<=1 for e,f in combinations(H,2))
            out=data(H)
            if out is None:continue
            wp,b,profile=out
            for host in ['simple']+(['linear'] if linear else []):
                numbers[host]+=1
                for index,value in [('wp',wp),('allflags',b)]:
                    name=(host,index)
                    if name not in best or value<best[name][0]:
                        best[name]=(value,profile,H)
    print(r,dict(numbers))
    for (host,index),(v,pro,H) in best.items():
        score=(F(r-1,r)-v)/9 if index=='wp' else F(2,9)/(2+v)
        print(host,index,v,'density',score,pro,' '.join(''.join(map(str,sorted(e))) for e in H))
    if r==7:
        assert numbers['all']==8019 and best['simple','wp'][0]==F(6,301)


if __name__=='__main__':
    check_six()
    for r in range(4,9):
        run(r)

