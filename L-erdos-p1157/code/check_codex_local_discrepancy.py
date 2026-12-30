"""Finite accounting checks for local-discrepancy.md, with no limit assertions."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random


def board(n, seed, stats):
    rng = Random(seed)
    ids = range(n)
    perm = [rng.sample(list(ids), n) for _ in range(3)]
    p, t, m = {}, {}, {}
    for x, b in product(ids, repeat=2):
        c = perm[2][(perm[0][x] + perm[1][b]) % n]
        if rng.randrange(100) < 33 + (seed % 43):
            p[b,x], t[b,c], m[x,c] = c, x, b
    rows = {b: {x for x in ids if (b,x) in p} for b in ids}
    cols = {c: {x for x in ids if (x,c) in m} for c in ids}
    holes = defaultdict(dict)
    for (s,a), u in p.items():
        for b in ids:
            if (b,a) in p or (b,u) not in t:
                continue
            x = t[b,u]
            if (s,x) not in p:
                continue
            c = p[s,x]
            if (a,c) in m or (b,c) in t or rng.randrange(7)==0:
                continue
            holes[a,b][s] = c
    bad = Counter()
    for c, d in permutations(ids,2):
        bad[c,d] = sum((y,c) in t and (y,d) in t and
                       t[y,c] in cols[d] and t[y,d] in cols[c] for y in ids)
    pairs = set()
    for (a,b), out in holes.items():
        d0 = {x for x in rows[b] if rng.randrange(5)}
        w = {x for x in rows[b] if (a,p[b,x]) in m}
        for s,j in product(out, repeat=2):
            c, d = out[s], out[j]
            rec = c,d,b,s,j
            assert a==t[s,p[b,t[s,c]]]==t[j,p[b,t[j,d]]]
            assert rec not in pairs
            pairs.add(rec)
            masked = rows[b] & rows[s] & rows[j] & (cols[c]^cols[d])
            assert masked <= (((cols[c]^w)&rows[b]&rows[s]) |
                              ((cols[d]^w)&rows[b]&rows[j]))
            if c==d:
                stats["repeated outputs"] += int(s!=j)
                continue
            y0 = {y for y in ids if t.get((y,c)) in d0}
            y1 = {y for y in ids if t.get((y,d)) in d0}
            assert len(y0)==len(cols[c]&d0)
            assert len(y0 & y1) <= bad[c,d]+len((cols[c]^cols[d])&d0)
            assert len((cols[c]^cols[d])&d0) <= len((cols[c]^w)&d0)+len((cols[d]^w)&d0)
            stats["distinct output tests"] += 1
        # Classwise use of the cut with movement to and from a centre.
        classes = defaultdict(list)
        for s in out:
            classes[rng.randrange(3)].append(s)
        for js in classes.values():
            v = cols[out[js[0]]]
            disagree = (v ^ w) & rows[b]
            cut = abs(2*sum(len(disagree & rows[j]) for j in js)-len(disagree)*len(js))
            unmasked = sum(len((cols[out[j]] ^ w)&rows[b]) for j in js)
            active = sum(len((cols[out[j]] ^ w)&rows[b]&rows[j]) for j in js)
            move = sum(len(cols[out[j]] ^ v) for j in js)
            assert unmasked <= 2*active + 3*move + cut
            stats["class costs"] += 1
    jp = {(c,d) for c,d in product(ids,repeat=2) if c==d or bad[c,d] or rng.randrange(3)==0}
    for l in (2,3,4):
        cnt = Counter(r[:l]+r[l+1:] for r in pairs if r[:2] in jp)
        assert sum(v for v in cnt.values() if v<3)<=2*len(jp)*n*n
        assert max(cnt.values(),default=0)<=n
        stats["letter fibres"] += len(cnt)
    # A rectangle transports to the product of the two partial images.
    def subset():
        return {x for x in ids if rng.randrange(3)}
    u, v, s0 = subset(), subset(), subset()
    for z in ids:
        im = {(t[y,z],m[x,z]) for x,y in product(u,v) if (y,z) in t and (x,z) in m}
        target = set(product({t[y,z] for y in v if (y,z) in t},
                             {m[x,z] for x in u if (x,z) in m} & s0))
        assert target <= im
        assert len(im) == len(v & {y for y in ids if (y,z) in t})*len(u & cols[z])
        stats["rectangle moves"] += 1
    assert sum(len({m[x,z] for x in u if (x,z) in m}&s0) for z in ids)==sum(len(u&rows[y]) for y in s0)
    stats["boards"] += 1


def support(n, seed, stats):
    rng = Random(seed)
    ids = range(n)
    L = [{j for j in ids if rng.randrange(3)} for _ in ids]
    H = [{j for j in ids if rng.randrange(3)} for _ in ids]
    a = rng.randrange(1,n+1)
    b = rng.randrange(1,n+1)
    c = set(rng.sample(list(ids),b))
    # If all a by b rectangles in H contain >=mu cells, all but a-1
    # row sums on c are >=ceil(mu/a). Test the two successive thresholds.
    def threshold(M, size):
        best = min(sum(sorted(len(row.intersection(B)) for row in M)[:a])
                   for B in combinations(ids,size))
        return (best + a - 1)//a
    t = threshold(H,b)
    u = threshold(L,t)
    assert sum(len(row & c)<t for row in H)<a
    failures = sum(len(row & col & c)<u for row,col in product(L,H))
    assert failures <= (2*n-a+1)*(a-1)
    stats["joint thresholds"] += 1
    stats["nontrivial thresholds"] += int(u>0)


def main():
    stats = Counter()
    for n in range(5,16):
        for i in range(32):
            board(n,76500+100*n+i,stats)
            if n<=10:
                support(n,80700+100*n+i,stats)
    assert stats["repeated outputs"] and stats["nontrivial thresholds"]
    print(dict(stats))


if __name__ == "__main__":
    main()
