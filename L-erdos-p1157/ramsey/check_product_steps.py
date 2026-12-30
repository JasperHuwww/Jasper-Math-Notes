"""Finite audit of product-steps.md. All step laws have integer weights."""
from collections import Counter
from itertools import product
from math import prod
from random import Random
from check_prism_chart import symmetric, quaternion, direct

rng = Random(1157764)
stats = Counter()


def cyclic(n):
    return [[(x+y)%n for y in range(n)] for x in range(n)]


def dihedral(k):
    return [[(x%k + (-1)**(x//k)*(y%k))%k + k*((x//k)^(y//k))
             for y in range(2*k)] for x in range(2*k)]


def steps(T):
    n = len(T)
    g = range(n)
    assert T[0] == list(g)
    inv = [T[x].index(0) for x in g]
    assert all(T[inv[x]][x] == 0 for x in g)
    return g,inv


def plan(T):
    g,_ = steps(T)
    gens = {}
    for x in g[1:]:
        seen = set()
        u = 0
        while u not in seen:
            seen.add(u)
            u = T[x][u]
        assert u == 0
        gens.setdefault(frozenset(seen),set()).add(x)
    order = sorted(gens,key=lambda S:(-len(S),sorted(S)))
    mass = Counter(g)
    out = []
    for H in order:
        assert all(mass[x]>=1 for x in H)
        assert all(T[x][y] in H and T[x][y] == T[y][x] for x,y in product(H,repeat=2))
        drop = gens[H]
        assert all(mass[x] == 1 for x in drop)
        assert 0 not in drop
        rest = mass.copy()
        rest.subtract(H)
        after = Counter(0 if x in drop else x for x in H)
        out.append((rest,Counter(H),after))
        mass = rest+after
        assert sum(mass.values()) == len(g) and mass[0] >= 1
        stats["cyclic_subgroups"] += 1
        stats["proper_nongenerators"] += len(H)-len(drop)-1
    assert mass == Counter({0:len(g)})
    stats["scheduled_groups"] += 1
    return out


def identities(T):
    g,inv = steps(T)
    n = len(g)
    for x,y,t,h in product(g,repeat=4):
        # The four pulled-back tests in (3) at input (x,y,h).
        first = T[x][inv[t]]
        other = T[x][h]
        last = T[T[y][inv[h]]][inv[t]]
        step = T[t][h]
        assert T[first][step] == other and T[y][inv[step]] == last
        assert T[last][inv[first]] == T[y][inv[other]]
        assert (T[y][inv[first]] == T[last][inv[other]]) == (T[step][step] == 0)
        stats["changed_order_failures"] += T[first][T[h][t]] != other
        stats["pullbacks"] += 1
    # Two-sided translate of a subgroup, regardless of commutation.
    for _ in range(3200):
        x0,y0,u,v,p,q,h = [rng.randrange(n) for _ in range(7)]
        x,y = T[T[x0][p]][inv[u]], T[T[y0][q]][v]
        step = T[T[u][h]][v]
        assert T[x][step] == T[T[x0][T[p][h]]][v]
        assert T[y][inv[step]] == T[T[y0][T[q][inv[h]]]][inv[u]]
        stats["translate_checks"] += 1
    # Composition on cells in the ordinary product convention in (6).
    for a,c,s,t in product(g,repeat=4):
        z = T[t][inv[s]]
        w = T[T[inv[s]][z]][s]
        x,y = T[s][inv[c]], T[inv[a]][s]
        assert (T[t][inv[y]],T[inv[x]][t]) == (T[z][a],T[c][w])
        stats["operator_checks"] += 1


def pmul(laws):
    out = Counter()
    for v in product(*(a.items() for a in laws)):
        k = tuple(x for x,w in v)
        out[k] = prod(w for x,w in v)
    return +out


def schedule(tables):
    ranges,inverses = zip(*(steps(T) for T in tables))
    plans = [plan(T) for T in tables]
    zero = (0,)*len(tables)
    group = list(product(*ranges))
    n = len(group)
    def mul(x,y):
        return tuple(T[a][b] for T,a,b in zip(tables,x,y))
    def inverse(x):
        return tuple(t[a] for t,a in zip(inverses,x))
    # Common tests may have arbitrary coordinate interactions.
    A = {(x,y) for x,y in product(group,repeat=2) if rng.random()<.54}
    success = {s:sum((mul(x,s),y) in A and (x,mul(y,inverse(s))) in A and
                     (mul(x,s),mul(y,inverse(s))) in A for x,y in A) for s in group}
    assert success[zero] == len(A)
    law = Counter(group)
    for k in range(max(map(len,plans))):
        rounds = [P[k] if k<len(P) else (Counter({0:len(T)}),Counter(),Counter())
                  for P,T in zip(plans,tables)]
        before,after = Counter(), Counter()
        for flags in product(range(2),repeat=len(rounds)):
            src = pmul([a[f] for a,f in zip(rounds,flags)])
            dst = pmul([a[2*f] for a,f in zip(rounds,flags)])
            if not src:
                assert not dst
                continue
            assert set(dst)<=set(src)
            assert sum(src.values()) == sum(dst.values())
            # Unselected coordinates are frozen in this conditional law.
            blocks = {}
            for s in src:
                key = tuple(x if not f else 0 for x,f in zip(s,flags))
                sub = tuple(x if f else 0 for x,f in zip(s,flags))
                assert mul(key,sub) == s == mul(sub,key)
                blocks.setdefault(key,[]).append(sub)
            for key,sub in blocks.items():
                assert len({src[mul(key,h)] for h in sub}) == 1
                assert all(mul(h,j) == mul(j,h) and mul(h,j) in sub
                           for h,j in product(sub,repeat=2))
                assert sum(src[mul(key,h)]-dst[mul(key,h)] for h in sub)==0
                stats["conditional_laws"] += 1
            before.update(src)
            after.update(dst)
        assert +before == law and sum(after.values()) == n
        assert sum(success[s]*c for s,c in after.items()) > 0
        law = +after
        stats["product_rounds"] += 1
    assert law == Counter({zero:n})
    assert sum(success[s]*c for s,c in law.items()) == n*len(A)
    stats["product_steps"] += n


def tetrahedron(n):
    hist = Counter()
    faces = [dict() for _ in range(4)]
    for v in product(range(n),repeat=4):
        h,p,q = sum(v)%n,(-v[2]-v[3])%n,(v[1]+v[3])%n
        hist[p,q,h]+=1
        for k in range(4):
            i,j = divmod(k,2)
            cell = ((p+i*h)%n,(q-j*h)%n)
            face = v[:k]+v[k+1:]
            assert faces[k].setdefault(face,cell)==cell
        stats["tetrahedra"] += 1
    assert len(hist)==n**3 and set(hist.values())=={n}


if __name__=="__main__":
    for n in range(1,13):
        tetrahedron(n)
    for T in [cyclic(1),cyclic(12),symmetric(3),quaternion(),dihedral(5),
              direct(cyclic(2),symmetric(3)),symmetric(4)]:
        plan(T)
        identities(T)
    for P in ([symmetric(3)]*2, [quaternion(),dihedral(3)],
              [cyclic(3),symmetric(3),cyclic(2)], [cyclic(8),cyclic(6)]):
        schedule(P)
    assert stats["changed_order_failures"] and stats["proper_nongenerators"]
    print(dict(stats))

