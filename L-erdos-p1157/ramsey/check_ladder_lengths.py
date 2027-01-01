"""Integer walk counts and exact finite templates for ladder-lengths."""
from collections import Counter, defaultdict
from itertools import combinations, product
from check_shared_pin import tables, raw
from check_prism_pages import norm2, branch

stats = Counter()


def piece(s):
    if s == 10:
        return [e for h in '12' for e in (
            ('i','j'+h,'t'+h),('r'+h,'b'+h,'t'+h),
            ('r'+h,'j'+h,'v'+h),('x'+h,'b'+h,'c'),('x'+h,'l','v'+h))]
    if s in (14,18):
        edges = []
        for j,rows in zip("012",["12","13","23"]):
            for r in rows:
                a,d = 'a'+r,'d'+r
                if s == 14 and j == '0':
                    edges.append((a,d,'z00'))
                else:
                    b,c = 'b'+r+j,'c'+r+j
                    edges.extend([(a,b,'z'+j+'0'),(c,b,'z'+j+'1'),(c,d,'z'+j+'2')])
        return edges
    assert s >= 12 and s%4 == 0
    k = s//4
    return [edge for j in range(k) for h in '12' for edge in (
        ('a'+h+str(j),'b'+h+str(j),'z'+str(2*j)),
        ('a'+h+str((j+1)%k),'b'+h+str(j),'z'+str(2*j+1)))]


def check_piece(s):
    edges = piece(s)
    names = Counter(v for e in edges for v in e)
    assert len(edges) == s and len(names) == 3*s//2 and set(names.values()) == {2}
    assert all(len(set(e)&set(f)) <= 1 for e,f in combinations(edges,2))
    for root in edges:
        allowed = set(edges)-{root}
        colors = {next(iter(allowed)):1}
        frontier = list(colors)
        bip = True
        while frontier:
            e = frontier.pop()
            for f in allowed:
                if e == f or not set(e)&set(f):
                    continue
                if f in colors:
                    bip &= colors[f] != colors[e]
                else:
                    colors[f] = -colors[e]
                    frontier.append(f)
        assert set(colors) == allowed and bip == (s != 10)
        if bip:
            assert len({colors[e] for e in allowed if set(e)&set(root)}) == 1
        stats["punctures"] += 1


def split(x,s,h):
    out = []
    for j,key in enumerate((x,s)):
        u,v,w,t = [h+str(j)+letter for letter in 'uvwt']
        out.extend([(key,u,w),(h+'a',u,t),(h+'b',v,t),(h+'c',v,w)])
    return out


def rank(edges, prime):
    names = {v:i for i,v in enumerate(sorted(set(sum(edges,()))))}
    basis = {}
    for e in edges:
        row = {names[v]:1 for v in e}
        while row:
            k = min(row)
            if k not in basis:
                a = pow(row[k],prime-2,prime)
                basis[k] = {j:w*a%prime for j,w in row.items()}
                break
            c = row[k]
            for j,w in basis[k].items():
                row[j] = (row.get(j,0)-c*w)%prime
                if not row[j]:
                    del row[j]
    return len(basis)


def template(binary, double, length):
    make = branch if binary else split
    edges = [('x','y','z')] + make('x','s','A')
    if double:
        edges += [(b,a,c) for a,b,c in make('y','t','B')]
        target = ('s','t','z')
        owners = [('s','p','z'),('u','t','z'),('s','t','w')]
    else:
        target = ('s','y','z')
        owners = [('s','p','z'),('s','y','w')]
    delta = length-len(edges)
    incs = [10,delta-10] if delta >= 20 and delta%4 == 0 else [delta]
    for j,t in enumerate(incs,1):
        assert binary or t != 8
        parts = piece(t+2)
        rename = dict(zip(parts[0],edges[j]))
        repl = [tuple(rename.get(v,'U'+str(j)+v) for v in e) for e in parts[1:]]
        edges[j:j+1] = repl[:1]
        edges.extend(repl[1:])
    assert target not in edges and len(edges) == length
    cols = edges+owners
    assert all(len(set(a)&set(b)) <= 1 for a,b in combinations(cols,2))
    assert all(len({j for e in cols for j in range(3) if v == e[j]}) == 1
               for v in set(sum(cols,())))
    assert {v for v,k in Counter(sum(edges,())).items() if k%2} == set(target)
    assert rank(cols,2) == len(cols)
    # A full rank minor at an odd prime also proves full rank over Q.
    assert rank(cols+[target],1009) == len(cols) + int(binary)
    stats["expanded templates"] += 1


def walks(n,table):
    T = list(table)
    F = {(i,j):t for i,j,t in T}
    G = {(i,t):j for i,j,t in T}
    H = {(j,t):i for i,j,t in T}
    page,_ = raw([(j,u,x) for x,j,u in T])
    cubes = sum(norm2(A) for A in page.values())
    neigh = defaultdict(dict)
    for a,b,z in T:
        for e,f,t in T:
            if z == t and a != e:
                u,v = (0,a,e),(1,b,f)
                neigh[u][v] = neigh[v][u] = z
    A2 = Counter()
    A3 = Counter()
    cuts = [Counter() for _ in range(3)]
    for u in list(neigh):
        for w in neigh[u]:
            for y in neigh[w]:
                A2[u,y] += 1
                if u[0]:
                    continue
                for v in neigh[y]:
                    A3[u,v] += 1
                    for a,k in zip(cuts,(w,y,neigh[w][y])):
                        a[u,v,k] += 1
    assert norm2(A2) <= 2*cubes
    assert 2*norm2(A3) <= n*n*norm2(A2)
    assert all(norm2(c) <= n*norm2(A2) for c in cuts)
    stats["pair walks"] += sum(A3.values())
    # Count ordered common three-letter paths by their first word.
    words = Counter()
    paths = Counter()
    for a,b,z in T:
        for c in range(n):
            if (c,b) in F:
                for d in range(n):
                    if (c,d) in F:
                        code = z,F[c,b],F[c,d]
                        paths[code] += 1
                        if (a,d) in F:
                            words[code] += 1
    assert norm2(paths)-sum(paths.values()) == sum(A3.values())
    assert norm2(words)-sum(words.values()) == sum(
        k for ((_,a,e),(_,d,f)),k in A3.items() if (a,d) in F and (e,f) in F)
    counts = [Counter() for _ in range(6)]
    for i,j,t in T:
        for r in range(n):
            if i == r or (r,t) not in G or (r,j) not in F:
                continue
            b,v = G[r,t],F[r,j]
            for x in range(n):
                if (x,b) in F and (x,v) in G:
                    q = (i,G[x,v],F[x,b])
                    for ctr,a in zip(counts,(j,t,r,b,v,x)):
                        ctr[q,a] += 1
    assert all(norm2(C)**2 <= n**5*cubes for C in counts)
    stats["private role tests"] += len(counts)
    stats["tables"] += 1


if __name__ == "__main__":
    for s in [10,14,18]+list(range(12,65,4)):
        check_piece(s)
    for binary,double in product((False,True),repeat=2):
        for length in range(21 if binary else 27,72,2):
            template(binary,double,length)
    for n,T in tables():
        walks(n,T)
    print(sorted(stats.items()))
