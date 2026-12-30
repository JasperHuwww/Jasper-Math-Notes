"""Finite checks for prism-localization.md. No asymptotic removal test."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random

from check_isolated_arcs import systems
from check_prism_obstruction import L, template, links

parts = range(3)
orders = list(permutations(parts))
planes = [(i,j,k) for i,j,k in orders if i < j]
stats = Counter()
rng = Random(197303)


def arm(w,h,i):
    return h[:i]+(w[i],)+h[i+1:]


def support(C):
    return sum(len(set(row)) for row in zip(*C))


def check(n,E,keep=1):
    E = set(E)
    at = links(E)

    def edge(i,j,x,y):
        if (i,j,x,y) in at:
            k = 3-i-j
            return tuple({i:x,j:y,k:at[i,j,x,y]}[p] for p in parts)
        return None

    D,d = Counter(),Counter()
    for e,f in permutations(E,2):
        for i,j,k in planes:
            if e[k] == f[k] and (i,j,e[i],f[j]) not in at and (i,j,f[i],e[j]) not in at:
                D[e,k] += 1
                for p in (i,j):
                    d[p,e[p],f[p],k] += 1
    cap = {}
    for i,j,k in planes:
        for x,y in product(range(n),repeat=2):
            cap[(k,x),(k,y)] = d[k,x,y,i]*d[k,x,y,j]
            e = edge(i,j,x,y)
            cap[(i,x),(j,y)] = D[e,i]*D[e,j] if e else 0
    roots = defaultdict(list)
    for h in product(range(n),repeat=3):
        data = {(k,at[i,j,h[i],h[j]]) for i,j,k in planes if (i,j,h[i],h[j]) in at}
        if len(data) != 3:
            continue
        w = tuple(dict(data)[i] for i in parts)
        if any((i,j,w[i],w[j]) in at for i,j,k in planes):
            continue
        if rng.random() <= keep:
            roots[w].append(h)
    usedL,usedH = Counter(),Counter()
    seenL,seenH = set(),set()
    failures = {}
    for w,T in roots.items():
        for h,g in permutations(T,2):
            stats['records'] += 1
            base = {arm(w,v,k) for v in (h,g) for k in parts}
            assert len(base)==6 and base<=E and support(base)==9
            active = defaultdict(list)
            for i,j,k in orders:
                e = edge(i,j,h[i],g[j])
                if e:
                    active[k].append((i,j,e))
            if len(active)>1:
                stats['multiple'] += 1
                continue
            for i,j,k in planes:
                if not active or k in active:
                    key = k,h[k],g[k],w[i],w[j]
                    assert key not in seenL
                    seenL.add(key)
                    usedL[(k,h[k]),(k,g[k])] += 1
                    stats['L'] += 1
            if not active:
                failures[w,h,g] = None
                stats['blocked'] += 1
                continue
            k,cs = next(iter(active.items()))
            failed = True
            for i,j,e in cs:
                b = edge(j,k,w[j],e[k])
                a = edge(i,k,w[i],e[k])
                middle,first = arm(w,h,j),arm(w,g,i)
                for x,z in [(b,middle),(a,first)]:
                    if x:
                        assert len(base|{e,x})==8 and support(base|{e,x})==11
                        assert support({e,x,z})==6 and len({e,x,z})==3
                        failed = False
                stats['secondary_'+str(int(a is not None))+str(int(b is not None))] += 1
                if a or b:
                    continue
                assert not edge(j,k,g[j],h[k]) and not edge(i,k,h[i],g[k])
                assert D[e,i] and D[e,j]
                assert at[j,k,middle[j],first[k]] == g[i]
                assert at[i,k,first[i],middle[k]] == h[j]
                assert at[i,j,e[i],h[j]] == w[k]
                if i < j:
                    key = i,j,e,middle,first
                    assert key not in seenH
                    seenH.add(key)
                    usedH[(i,h[i]),(j,g[j])] += 1
                    stats['H'] += 1
            if failed:
                failures[w,h,g] = k
                stats['sole_failure'] += 1
    assert all(v <= cap[p] for C in (usedL,usedH) for p,v in C.items())

    for run in range(3):
        # Test random masks, products sorted globally, and no relation.
        if run == 0:
            pairs = [p for p in cap if rng.random() < .18]
        elif run == 1:
            pairs = sorted((p for p in cap if cap[p]),key=cap.get,reverse=True)[:3*n]
        else:
            pairs = []
        N = defaultdict(set)
        for u,v in pairs:
            N[u].add(v)
            N[v].add(u)
        W = sum(len(T)**2 for T in roots.values())
        boxes = defaultdict(set)
        typ = {}
        rare,rich2,dirty,blocked,same,fail = 0,0,0,0,0,0
        den = rng.choice([2,3,4,5])
        for w,T in roots.items():
            m = len(T)
            anchors = [(i,h[i]) for h in T for i in parts]
            assert len(set(anchors)) == 3*m
            rich = {}
            for h in T:
                rich[h] = []
                for i in parts:
                    v = sum(any((j,g[j]) in N[i,h[i]] for j in parts) for g in T if h!=g)
                    if v*den>=m:
                        rich[h].append(i)
                    else:
                        rare += v
                typ[w,h] = rich[h][0] if rich[h] else rng.randrange(3)
                if len(rich[h])>1:
                    rich2 += m
            for h,g in permutations(T,2):
                bad = any((j,g[j]) in N[i,h[i]] and (i,j)!=(typ[w,h],typ[w,g])
                          for i,j in product(parts,repeat=2))
                dirty += int(bad)
                if bad or (w,h,g) not in failures:
                    continue
                k = failures[w,h,g]
                same_type = typ[w,h]==typ[w,g]
                same += int(same_type)
                fail += 1
                outside = [i for i in parts if (i,g[i]) not in N[i,h[i]]]
                if k is None:
                    blocked += 1
                    assert len(outside) >= (2 if same_type else 3)
                elif same_type or k not in outside:
                    for i,j,z in orders:
                        if k==z and edge(i,j,h[i],g[j]):
                            assert (j,g[j]) not in N[i,h[i]]
            if run == 2 or m < 2:
                continue
            for i,j,k in planes:
                lengths = 0
                for u,v in product(anchors,repeat=2):
                    match = [h for h in T if (i,h[i]) in N[u] and (j,h[j]) in N[v]]
                    if not match:
                        continue
                    key = i,j,w[i],u,v
                    loc = boxes[key]
                    lengths += len(match)
                    stats['matching'] += 1
                    for h in match:
                        assert (h[i],h[j]) not in loc
                        loc.add((h[i],h[j]))
                        assert at[i,j,w[i],h[j]]==h[k]
                        for g in match:
                            if edge(i,j,h[i],g[j]) and edge(i,k,h[i],g[k]) and h!=g:
                                C = {arm(w,f,p) for f in (h,g) for p in parts}
                                C.update([edge(i,j,h[i],g[j]),edge(i,k,h[i],g[k])])
                                assert len(C)==8 and support(C)==11
                                stats['off_diagonal'] += 1
                count = sum(i in rich[h] and j in rich[h] for h in T)
                assert lengths*den**2 >= count*m**2
                stats['double_rich'] += count
        assert dirty <= 2*(rare+rich2) and rare*den<=3*W
        ell = [sum(v for (u,y),v in cap.items() if u[0]==y[0]==i and y not in N[u]) for i in parts]
        hcap = sum(v for (u,y),v in cap.items() if u[0]!=y[0] and y not in N[u])
        assert fail+blocked <= sum(ell)+2*hcap
        assert 2*same <= sum(ell)+4*hcap
        for i,j,k in planes:
            assert same <= ell[i]+ell[j]+2*hcap
            assert blocked <= ell[i]+ell[j]
            area = n*sum(x==i for A in N.values() for x,_ in A)*sum(x==j for A in N.values() for x,_ in A)
            assert sum(len(v) for key,v in boxes.items() if key[:2]==(i,j)) <= area
        stats['masks'] += 1
    stats['boards'] += 1


def separation(j,q,s):
    A,_ = template()
    r = 4**j
    l = r*q

    def add(x,y):
        return (x//q ^ y//q)*q+(x+y)%q

    def colour(x,y):
        return (L(x//q) ^ y//q)*q+(2*x+y)%q

    E = {(a*l+x,b*l+y,c*l+add(x,y)) for a,b,c in A for x,y in product(range(l),repeat=2)
         if not (a==b==c==2 and colour(x,y)<s)}
    at = links(E)
    assert len(E)==18*l*l-s*l
    D,d = Counter(),Counter()
    for i,j,k in planes:
        stars = defaultdict(list)
        for e in E:
            stars[e[k]].append(e)
        for T in stars.values():
            for e,f in permutations(T,2):
                if (i,j,e[i],f[j]) not in at and (i,j,f[i],e[j]) not in at:
                    D[e,k] += 1
                    for p in (i,j):
                        d[p,e[p],f[p],k] += 1
    assert sum(D.values()) >= 2*l*l*s and max(max(d.values()),max(D.values()))<=2*s
    roots = Counter()
    for x,y,t in product(range(l),repeat=3):
        a,b,c = at[1,2,4*l+y,3*l+t],at[0,2,3*l+x,3*l+t],at[0,1,3*l+x,4*l+y]
        assert a//l==1 and b//l==3 and c//l==0
        assert all((i,j,(a,b,c)[i],(a,b,c)[j]) not in at for i,j,k in planes)
        roots[a,b,c] += 1
    assert set(roots.values()) == {r}
    stats['separation_tips'] += len(roots)
    stats['separation_B'] += sum(D.values())


if __name__ == '__main__':
    for n,E in systems():
        check(n,E)
    for n in (8,16):
        for trial in range(30):
            rate = (.15,.35,.5,.75)[trial%4]
            E = {(x,y,x^y) for x,y in product(range(n),repeat=2) if (x or y)
                 and ((trial%2 and (x==y or not x or not y)) or rng.random()<rate)}
            check(n,E,[1,.65,.90][trial%3])
    for q,s in [(3,2),(5,5),(7,4)]:
        separation(1,q,s)
    print(dict(stats))

