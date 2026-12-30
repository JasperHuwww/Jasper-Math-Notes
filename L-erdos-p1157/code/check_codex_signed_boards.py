"""Exact finite checks of signed boards and small difference tables."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng=Random(1157338)
counts=Counter()


def prefixes():
    for q in (2,3,4,5,7,19):
        steps=[(1,0),(1,1),(0,1)]
        if q!=2:
            steps += [(0,-1),(-1,0),(-1,-1)]
        def vtx(axis,t,i):
            return axis,t%q,i if t%q else 0
        vertices={(a,0,0) for a in range(3)}
        edges={tuple(sorted(vertices))}
        for j in range(1,201):
            i,idx=divmod(j-1,len(steps))
            x,y=steps[idx]
            e=vtx(0,x,i+1),vtx(1,y,i+1),vtx(2,x-y,i+1)
            assert all(len(set(e)&set(f))<=1 for f in edges)
            edges.add(e)
            vertices.update(e)
            assert len(edges)==j+1
            assert len(vertices)==len(edges)+2+int(j%len(steps)!=0)
            counts["prefixes"]+=1


def add(u,v):
    return tuple(x+y for x,y in zip(u,v))


def sub(u,v):
    return tuple(x-y for x,y in zip(u,v))


def neg(u):
    return tuple(-x for x in u)


def support(u):
    return tuple(i for i,x in enumerate(u) if x)


def varying_slot():
    # The binary weights have distinct subset sums but may have a
    # relation with coefficients in {-2,-1,0,1,2}.
    for d in (2,3,4):
        patterns=list(product((-1,0,1),repeat=d))
        for base in (2,3):
            values=tuple(base**i for i in range(d+3))
            labels={v:tuple(sum(x*values[i] for x,i in zip(v,pos)) for pos in
                           permutations(range(d+3),d)) for v in patterns}
            for x,y in combinations(patterns,2):
                if support(x)==support(y):
                    continue
                j=next(j for j in range(d) if bool(x[j])!=bool(y[j]))
                found=set()
                for pos,a,b in zip(permutations(range(d+3),d),labels[x],labels[y]):
                    if a!=b:
                        continue
                    key=pos[:j]+pos[j+1:]
                    assert key not in found
                    found.add(key)
                    counts["bad injections"]+=1
                counts["support tests"]+=1


def collision_models():
    for d in range(1,5):
        for kind in (0,1,2):
            # Each selected group has two independent binary bits.
            # In the split model their sum has order two, although
            # each alone has order >2.
            def image(v):
                if kind==0:
                    return tuple(v)
                if kind==1:
                    return tuple(x%2 for x in v)
                return tuple((v[j]-v[j+1],v[j+1]%2) for j in range(0,len(v),2))
            dim=2*d
            binary=list(product(range(2),repeat=dim))
            assert len({image(v) for v in binary})==2**dim
            flags=[]
            for j in range(d):
                def embed(a):
                    return (0,)*(2*j)+a+(0,)*(2*d-2*j-2)
                signed=[embed(w) for w in product((-1,0,1),repeat=2)]
                collisions=[(x,y) for x,y in combinations(signed,2) if image(x)==image(y)]
                for x,y in collisions:
                    assert support(x)==support(y)
                    z=tuple(-a if a==b else 0 for a,b in zip(x,y))
                    w=add(x,z)
                    assert w==neg(add(y,z)) and image(w)==image(neg(w))
                    counts["sign flip reductions"]+=1
                if collisions:
                    x,y=collisions[0]
                    flags.append(tuple(a if a!=b else 0 for a,b in zip(x,y)))
                else:
                    assert kind==0
            if len(flags)!=d:
                continue
            def word(i):
                return tuple(sum((i>>j&1)*v[k] for j,v in enumerate(flags)) for k in range(dim))
            words=[word(i) for i in range(2**d)]
            assert len({image(v) for v in words})==len(words)
            for i,j in product(range(2**d),repeat=2):
                assert image(sub(words[i],words[j]))==image(words[i^j])
                counts["block sums"]+=1


def line_exposure():
    # Test the zero-root exposure on nonempty blocks of varying sizes,
    # including simultaneous positive and negative signs in other slots.
    for q in (2,3,7):
        for d in range(1,5):
            n=d*2+1
            fixed=[rng.randrange(q) for _ in range(n)]
            def letters(u):
                return (1,)+tuple(x for x in u for _ in range(2))
            for u in product((-1,0,1), repeat=d):
                if not any(u):
                    continue
                j=1+2*support(u)[-1]
                seen=set()
                for bit in (1,2):
                    value=tuple((a*(bit if t==j else 1)+x)%(2*q+1)
                                for t,(a,x) in enumerate(zip(letters(u),fixed)))
                    assert value not in seen
                    seen.add(value)
                    counts["signed exposures"]+=1


def graphs():
    # All rooted bipartite cubic edge-coloured graphs through 8 nodes
    # with colour one made diagonal and connectivity checked explicitly.
    for m in (3,4):
        for p,q in product(permutations(range(m)),repeat=2):
            edge=[(x,m+y) for x in range(m) for y in (x,p[x],q[x])]
            if len(set(edge))!=3*m:
                continue
            if min(sum(((mask>>x)^(mask>>y))&1 for x,y in edge)
                   for mask in range(1,1<<(2*m-1)))<3:
                continue
            for root in range(2*m):
                rows=[set() for _ in range(2*m)]
                for i,(x,y) in enumerate(edge):
                    rows[x].add(i)
                    rows[y].add(i)
                allowed=sorted(set(range(3*m))-rows[root])
                cycles=[]
                for l in range(4,len(allowed)+1,2):
                    for c in combinations(allowed,l):
                        if all(len(row.intersection(c)) in (0,2) for row in rows):
                            cycles.append(c)
                names=[[] for _ in edge]
                for cycle in cycles:
                    signs={}
                    for i in cycle:
                        if i in signs:
                            continue
                        signs[i]=1
                        stack=[i]
                        while stack:
                            e=stack.pop()
                            for x in edge[e]:
                                f,=rows[x].intersection(cycle)-{e}
                                if f not in signs:
                                    signs[f]=-signs[e]
                                    stack.append(f)
                                assert signs[f]==-signs[e]
                    for i in range(len(edge)):
                        names[i].append(signs.get(i,0))
                for mod in (2,5):
                    ids=[tuple(t%mod for t in name) for name in names]
                    for h in range(3):
                        assert len(set(ids[h::3]))==m
                    assert all(not any(ids[j]) for j in rows[root])
                    for row in rows:
                        assert all(sum(ids[j][i] for j in row)%mod==0 for i in range(len(cycles)))
                    counts["rooted cycle embeddings"]+=1


if __name__=="__main__":
    prefixes()
    varying_slot()
    collision_models()
    line_exposure()
    graphs()
    print(dict(counts))
