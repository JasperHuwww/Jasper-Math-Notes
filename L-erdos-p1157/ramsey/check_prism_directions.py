"""Finite audit of the no-cross parameters, the binary lift and the parity edits."""
from itertools import permutations, product, combinations
from collections import Counter, defaultdict
from random import Random

from check_prism_obstruction import template, links, old
from check_prism_slopes import fill, triangles, check_template

rng = Random(29982)
stats = Counter()


def macro(q,D):
    assert 3*(max(D)-min(D)) < q
    assert all(x==z==y or (u*x+v*y-(u+v)*z)%q
               for x,y,z in product(D,repeat=3) for u,v in product(range(1,4),repeat=2)
               if u+v<=3 or q>=64)  # Only sums at most three enter the table tests.
    E = set()
    for a,d in product(range(q),D):
        i,j,t = (q+(a+k*d)%q for k in (1,2,3))
        E.update([(a,j,t),(i,a,t),(i,j,a)])
    assert len(E)==3*q*len(D)
    pairs(E,2*q,q,D,1)
    return E


def pairs(E,n,q,D,h):
    at = links(E)
    # List every loose triangle before applying the three outer-hole tests.
    G = defaultdict(list)
    for i,j,c in E:
        for t in range(n):
            if t==c:
                continue
            a = at.get((1,2,j,t))
            b = at.get((0,2,i,t))
            if a is None or b is None:
                continue
            if (0,1,a,b) in at or (0,2,a,c) in at or (1,2,b,c) in at:
                assert a//h==i//h and b//h==j//h and c//h==t//h
                stats['inside_one'] += 1
                continue
            assert a//h==b//h==c//h < q
            assert (a%h)^(b%h)==c%h
            d = (i//h-a//h)%q
            assert d in D and [z//h for z in (i,j,t)]==[q+(a//h+k*d)%q for k in (1,2,3)]
            G[a,b,c].append(((i,j,t),d))
    assert len(G)==q*h*h and set(map(len,G.values()))=={h*len(D)}
    cnt = 0
    for A in G.values():
        for (u,d),(v,e) in permutations(A,2):
            hits = sum((i,j,u[i],v[j]) in at for i,j in permutations(range(3),2))
            assert hits == (6 if d==e else 0)
            cnt += int(hits!=0)
            stats['blocked' if not hits else 'active'] += 1
    assert cnt==q*h*h*len(D)*h*(h-1)
    stats['tips'] += len(G)


def lift(E,h):
    return {(i*h+x,j*h+y,t*h+(x^y)) for i,j,t in E for x,y in product(range(h),repeat=2)}


def parity(q,s):
    h = 2*q
    l = 2*q*h

    def bit(x):
        return (x//(2*q))%2

    def index(x):
        a,b = divmod(x,2*q)
        return a//2*q+b//2

    deleted = set()
    for x,y in product(range(l),repeat=2):
        z,_ = old(x,y,2*q)
        _,label = old(index(x),index(y),q)
        if label < (1+2*bit(x)*bit(y))*s*h//4:
            deleted.add((x,y,z))
    for k in range(3):
        losses = Counter(e[k] for e in deleted)
        for x in range(l):
            assert losses[x] == (1+(bit(x)^int(k==2)))*s*h
            stats['losses'] += 1
    return deleted


def full(A,W,tips,q,D):
    s,h = len(D),2*q
    l = 2*q*h
    base = fill(A,2*q)
    lost = parity(q,s)
    oldE = set(base)-{tuple(a*l+x for x in e) for e in lost for a in range(6)}
    new = lift(macro(q,D),h)
    newE = set()
    for a,b,c in sorted(W):
        maps = []
        for k in range(3):
            values = []
            for role in range(2):
                U = [x for x in range(l) if ((x//(2*q))%2)^int(k==2)==role]
                rng.shuffle(U)
                values.extend(U)
            maps.append(values)
        U,V,R = maps
        newE.update((a*l+U[x],b*l+V[y],c*l+R[z]) for x,y,z in new)
    E = oldE|newE
    assert len(E)==18*l*l
    for k in range(3):
        assert Counter(e[k] for e in E)==Counter({v:3*l for v in range(6*l)})
    G = defaultdict(Counter)
    if q <= 4:
        for w,h0,arms in triangles(E,6*l):
            G[w][sum(e in newE for e in arms)] += 1
        for w,V in G.items():
            assert not V[2] and not V[1]*V[3]
            if tuple(v//l for v in w) in tips:
                assert V[0] <= 1
            if V[3]:
                assert V[3]==s*h
            stats['full_other_pairs'] += sum(V.values())*(sum(V.values())-1)-V[3]*(V[3]-1)
        assert sum(V[3]**2 for V in G.values())==6*q*s*s*h**4
        stats['full_tips'] += len(G)
    stats['full_tables'] += 1


if __name__ == '__main__':
    A,W = template()
    tips = check_template(A)
    for q,D,h in [(4,[1,2],8),(8,[1,2],8),(16,[1,2,6],4),(64,[1,2,7,8],2)]:
        T = macro(q,D)
        pairs(lift(T,h),2*q*h,q,D,h)
    for q,D in [(2,[1]),(4,[1]),(4,[1,2])]:
        full(A,W,tips,q,D)
    for q,s in [(8,2),(16,3)]:
        parity(q,s)
    print(dict(stats))

