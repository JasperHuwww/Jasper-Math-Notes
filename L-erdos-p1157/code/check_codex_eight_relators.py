"""Finite controls for eight-relators, rigid-free-tables and rigid-predictions."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng = Random(934011)
out = Counter()


def diagram(i, j, aux):
    # First two coordinates of each edge in the local drawing are X,Z.
    u, r, a, b, d, e, f, *p = aux
    return [(u,p[0],a),(r,p[1],a),(r,p[2],b),(u,p[3],b),
            (i,p[0],d),(f,p[1],d),(f,p[2],e),(j,p[3],e)]


def perm(n):
    v = list(range(n))
    rng.shuffle(v)
    return v


def table(n, full):
    a,b,c = [perm(n) for _ in range(3)]
    return [(a[i],b[j],c[(i+j)%n]) for i,j in product(range(n),repeat=2)
            if full or (j-i) % n != 0]


def joins(n, full):
    tables = [table(n, full) for _ in range(8)]
    shadows = [{(x,z):y for x,y,z in E} for E in tables]
    step = [{((x if i%2==0 else z),y):(z if i%2==0 else x)
             for x,y,z in E} for i,E in enumerate(tables)]
    direct, load, L = Counter(), Counter(), Counter()
    for u,a,r,b in product(range(n),repeat=4):
        pairs = [(u,a),(r,a),(r,b),(u,b)]
        cols = tuple(shadows[i].get(t) for i,t in enumerate(pairs))
        if None in cols:
            continue
        L[cols] += 1
        for s in range(n):
            pos = [s]
            for i,y in enumerate(cols):
                pos.append(step[4+i].get((pos[-1],y)))
                if pos[-1] is None:
                    break
            if pos[-1] is None:
                continue
            direct[s,pos[-1]] += 1
            rest = [(pos[i],pos[i+1]) if i%2==0 else (pos[i+1],pos[i])
                    for i in range(4)]
            for i,(x,z) in enumerate(pairs+rest):
                load[i,x,cols[i%4],z] += 1
    assert max(load.values(),default=0)<=n**3
    assert sum(load.values())==8*sum(direct.values())
    assert max(L.values(),default=0)<=n
    for s,t in product(range(n),repeat=2):
        paths,co = [], Counter()
        for d,f,e in product(range(n),repeat=3):
            cols = tuple(shadows[4+i].get(v) for i,v in enumerate(
                [(s,d),(f,d),(f,e),(t,e)]))
            if None not in cols:
                paths.append(cols)
                co.update(enumerate(cols))
        assert len(paths)==len(set(paths))
        assert max(co.values(),default=0)<=n*n
        assert sum(L[c] for c in paths)==direct[s,t]
        out["endpoint tests"]+=1
    out["realizations"]+=sum(direct.values())
    out["loads"]+=len(load)


def mul(a,b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def words():
    S = list(permutations(range(3)))
    for x,b,c,d in product(S,repeat=4):
        end = mul(mul(mul(x,inv(b)),c),inv(d))
        wrong = mul(mul(mul(x,inv(b)),inv(d)),c)
        for u in S:
            v = u
            for i,p in enumerate((x,b,c,d)):
                v = mul(v,inv(p) if i%2 else p)
            assert v == mul(u,end)
            out["ordered word tests"]+=1
            if end==S[0] and wrong!=S[0]:
                out["wrong return"]+=1
    assert out["wrong return"]>0


def structural():
    # A finite portion with cyclic orientations, ordinary diagrams and bridges.
    sizes = 6000
    adj = defaultdict(set)
    blocks = []
    def add(vertices):
        for v in vertices:
            for w in vertices:
                if v[0]!=w[0]:
                    assert w not in adj[v]
                    assert not (adj[v]&adj[w])
        for v in vertices:
            adj[v].update(w for w in vertices if v[0]!=w[0])
        blocks.append(set(vertices))

    def insert(axis,i,j,bridge):
        local = lambda k:(axis+k)%3
        i,j=(axis,i),(axis,j)
        vs=[i,j]
        parts = (1,2) if bridge else (0,0,2,2,2,2,0,1,1,1,1)
        for k in parts:
            while True:
                w=(local(k),rng.randrange(sizes))
                if all(w!=v and w not in adj[v] and not (adj[v]&adj[w]) for v in vs):
                    break
            vs.append(w)
        if bridge:
            add(vs)
        else:
            for e in diagram(i,j,vs[2:]):
                add(e)
    for i in range(60):
        for a in range(3):
            insert(a,i,i+1,False)
    for i in range(60):
        for a in range(3):
            insert(a,i,i+1,True)

    seen={}
    for b,B in enumerate(blocks):
        for v,w in permutations(B,2):
            if v[0]!=w[0]:
                assert (v,w) not in seen
                seen[v,w]=b
    for (v,w),b in seen.items():
        for u in adj[v]&adj[w]:
            assert seen[u,v]==seen[u,w]==b
            out["support triangles"]+=1
    # Substitute a free order-three path with random incidence permutations.
    actual = []
    for B in blocks:
        lists = []
        for i in range(3):
            parts = sorted(v for v in B if v[0]==i)
            a = [(parts[0],k) for k in perm(3)]
            if len(parts)==2:
                a[0]=(parts[1],rng.randrange(3))
            lists.append(a)
        for x,y,z in ((0,0,0),(1,1,0),(2,0,1),(2,2,2)):
            actual.append((lists[0][x],lists[1][y],lists[2][z]))
    for a in range(3):
        part = defaultdict(list)
        pairs = set()
        for t in actual:
            x,y=t[(a+1)%3],t[(a+2)%3]
            assert (x,y) not in pairs
            pairs.add((x,y))
            part[t[a]].append((x,y))
        for li in part.values():
            for (x,y),(u,v) in combinations(li,2):
                out["actual angles"]+=1
                assert not ((x,v) in pairs and (u,y) in pairs)
    out["blocks"]+=len(blocks)
    k=10**6
    assert 13*(1+(126*k)**2)*5<3*k**3
    assert 3*(1+(3*(62*k+4))**2)*2<k**3
    assert (24*k+6)*2<60*k


def decode():
    for m in (3,5,7):
        n=m*10
        # The second cyclic coordinate is a nuisance. Sample whole copies.
        vals=list(product(range(m),range(10)))
        T={(x,y):((x[0]+y[0])%m,(x[1]+y[1])%10) for x,y in product(vals,repeat=2)}
        keep={z for z in vals if z[1] in (0,1,3,5,6)}
        for x,u in combinations(vals,2):
            P=[(T[x,y],T[u,y]) for y in vals if T[x,y] in keep and T[u,y] in keep]
            assert P and all((z[0]==w[0])==(x[0]==u[0]) for z,w in P)
            assert max(Counter(v for t in P for v in t).values())<=2
            out["sampled comparisons"]+=len(P)


for n in (2,3,4,5,6,7,8):
    for full in (False,True):
        for _ in range(3):
            joins(n,full)
words()
structural()
decode()
print(dict(out))
