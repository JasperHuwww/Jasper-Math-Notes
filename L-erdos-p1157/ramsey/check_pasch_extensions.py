"""Exact finite tests for six roles, auxiliary labels, and random masking."""
from collections import Counter
from itertools import product

stats = Counter()


def flag(a,b):
    return ((a&1)*(b&1)) ^ ((a>>1)&1) ^ ((b>>2)&1)


def model(m):
    # Work in F_2^3 x Z/mZ with m an odd multiple of three.
    assert m%2==1 and m%3==0
    V = list(product(range(8),range(m)))
    def plus(u,v):
        return u[0]^v[0],(u[1]+v[1])%m
    old = {(a,b,plus(a,b)) for a,b in product(V,repeat=2) if flag(a[0],b[0])}
    assert len(old)*2==len(V)**2
    projections = [(0,1),(0,2),(1,2)]
    vacant = [set(product(V,repeat=2))-{(e[i],e[j]) for e in old}
              for i,j in projections]
    seen = set()
    all_roles = []
    for t in range(m):
        if t%3==0:
            continue
        owners = [Counter() for _ in range(3)]
        holes = [Counter() for _ in range(3)]
        rounds = [Counter() for _ in range(3)]
        added = set()
        for a,b in vacant[0]:
            r = 1 | ((1-(b[0]&1))<<1) | ((1-(a[0]&1))<<2)
            x,y = plus(a,(r,t)),plus(b,(r,t))
            z,c = plus(x,b),plus(x,y)
            assert z==plus(a,y)
            tip = (a,b,c)
            entries = ((a,y,z),(x,b,z),(x,y,c))
            assert all(e in old for e in entries)
            assert len(set(entries+(tip,)))==4
            assert all(len(set(col))==2 for col in zip(*entries,tip))
            assert all(all(v==2 for v in Counter(col).values())
                       for col in zip(*entries,tip))
            added.add(tip)
            steps = (a[1]-b[1])%3
            rounds[steps].update(entries)
            roles = list(entries)
            for k,(i,j) in enumerate(projections):
                owners[k][entries[k]]+=1
                pair = tip[i],tip[j]
                assert pair in vacant[k]
                holes[k][pair]+=1
                roles.append(pair)
            all_roles.append((tip,roles))
            stats["Pasches"]+=1
        assert not (added & seen)
        seen |= added
        assert len(old|added)==len(V)**2
        for i,j in projections:
            assert len({(e[i],e[j]) for e in old|added})==len(V)**2
        assert all(r==Counter(old) for r in owners+rounds)
        assert all(h==Counter(u) for h,u in zip(holes,vacant))
        stats["extensions"]+=1
    return all_roles


def mask_check(rows):
    # All affine binary functions of the tip index have pairwise independent bits.
    assert len({tip for tip,_ in rows})==len(rows)
    bits = (len(rows)-1).bit_length()
    f = Counter((i,v) for _,roles in rows for i,v in enumerate(roles))
    assert set(f.values())=={2}
    dsum = Counter()
    second = 0
    for slope,bias in product(range(1<<bits),range(2)):
        d = Counter()
        for k,(_,roles) in enumerate(rows):
            if (bin(k&slope).count('1')+bias)%2:
                d.update((i,v) for i,v in enumerate(roles))
        dsum.update(d)
        second += sum((d[v]-1)**2 for v in f)
        stats["masks"]+=1
    count = 2<<bits
    assert all(dsum[v]==count for v in f)
    # Here each surviving edge has weight 1. The original weights were 1/2.
    assert second*4==count*6*len(rows)


def labels(q):
    for overlap in range(7):
        shared = [i for i in range(3) if overlap>>i&1]
        free = [i for i in range(3) if i not in shared]
        hist = Counter()
        for a in product(range(q),repeat=3):
            for t in product(range(q),repeat=len(free)):
                b = list(a)
                for i,x in zip(free,t):
                    b[i] = x
                f = lambda u:(u[0]+u[1]-u[2])%q
                hist[f(a),f(b)]+=1
        assert len(hist)==q*q and len(set(hist.values()))==1
        stats["label overlaps"]+=1


if __name__=="__main__":
    mask_check(model(3))
    model(9)
    for k in (2,3,4,5):
        labels(k)
    print(sorted(stats.items()))
