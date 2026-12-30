"""Finite checks for five-swaps and three-moves, without asymptotic inputs."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random


class Table:
    def __init__(self, m, table):
        self.m = m
        self.t = table
        self.d = {}
        for (x,y),s in table.items():
            assert 0 <= x < m <= y < 2*m and 0 <= s < m
            assert (x,s) not in self.d and (y,s) not in self.d
            self.d[x,s] = y
            self.d[y,s] = x
        self.p = self.d.copy()
        for s in range(m):
            xs = [x for x in range(m) if (x,s) not in self.d]
            ys = [y for y in range(m,2*m) if (y,s) not in self.d]
            for x,y in zip(xs,reversed(ys)):
                self.p[x,s] = y
                self.p[y,s] = x

    def trace(self, x, word):
        for i in word:
            x = self.d.get((x,i))
            if x is None:
                return None
        return x

    def swap(self, x, a, b):
        t = self.trace(x,(a,b))
        return a != b and t is not None and t == self.trace(x,(b,a))

    def odd(self):
        # Linear elimination over F_2 on occupied positions only.
        pivots = {}
        variables = {cell:1 << i for i,cell in enumerate(self.t)}
        for e,g in combinations(self.t,2):
            if self.t[e] != self.t[g]:
                continue
            x,y = e
            u,v = g
            if (x,v) not in self.t or (u,y) not in self.t:
                continue
            eq = variables[e]^variables[g]^variables[x,v]^variables[u,y]
            r = 1
            while eq:
                p = eq.bit_length()-1
                if p not in pivots:
                    pivots[p] = eq,r
                    break
                mat,k = pivots[p]
                eq,r = eq^mat,r^k
            if not eq and r:
                return False
        return True

    def success(self, x, seq):
        z = x
        for i in range(4):
            for j in range(4,i,-1):
                u = z
                for a in seq[i:j]:
                    u = self.p[u,a]
                if not self.swap(u,seq[j],seq[i]):
                    return False
        return True


def test_swaps(T, stats):
    m = T.m
    assert T.odd()
    f = {}
    for a,b in product(range(m), repeat=2):
        f[a,b] = sum(T.swap(x,a,b) for x in range(m))
        assert f[a,b] == sum(T.swap(y,a,b) for y in range(m,2*m))
    excess = 0
    holes, deg = [set() for _ in range(5)], [set() for _ in range(5)]
    # Repeated labels have zero excess and cannot pass all swaps.
    for seq in permutations(range(m),5):
        d = max(0, m-sum(m-f[a,b] for a,b in combinations(seq,2)))
        cnt = 0
        for x in range(m):
            if not T.success(x,seq):
                continue
            cnt += 1
            path = [x]
            for a in seq*2:
                path.append(T.d[path[-1],a])
            assert path[0] == path[-1]
            bad = False
            for i in range(5):
                step = (seq*2)[i:i+5]
                e = tuple(sorted([path[i],path[i+5]]))
                if e not in T.t:
                    key = e,step[:4]
                    assert key not in holes[i]
                    holes[i].add(key)
                    bad = True
                if path[i+1] == path[i+5]:
                    key = path[i+1],step[:4]
                    assert key not in deg[i]
                    deg[i].add(key)
                    bad = True
            assert bad
        assert cnt >= d
        excess += d
        stats['five_tuples'] += 1
        stats['passed_returns'] += cnt
    assert excess <= 5*((m*m-len(T.t))*m**4 + m**5)
    stats['signable'] += 1
    stats['hole_keys'] += sum(map(len,holes))
    stats['repeat_keys'] += sum(map(len,deg))


def check_faces(T,z,h,a,c,x,s,classes):
    b = T.trace(x,(a,h))
    d = T.trace(x,(c,h))
    u = T.trace(x,(s,h))
    if None in (b,d,u):
        return None
    if T.trace(b,(c,h)) != u or T.trace(d,(a,h)) != u:
        return None
    assert s == T.t[z,T.trace(z,(a,h,c))]
    assert x == T.trace(b,(h,a)) == T.trace(d,(h,c))
    assert T.t[x,T.d[u,h]] == s
    assert set((a,c,h,s)) <= classes[0]
    return a,c,b,d


def test_paths(T,classes,stats):
    m = T.m
    A,B,C = classes
    t = T.t
    rows = range(m)
    cols = range(m,2*m)
    roots = defaultdict(set)
    pairs = defaultdict(list)
    for x in rows:
        for i,j in product(B,repeat=2):
            u = T.trace(x,(i,j))
            if u is not None:
                pairs[x].append((i,j,u))
    for z,u,y,l in product(rows,rows,cols,cols):
        a,h,c,s = (t.get(e) for e in ((z,y),(u,y),(u,l),(z,l)))
        if not set((a,h,c,s)) <= A:
            continue
        for v in cols:
            i,j = t.get((z,v)),t.get((u,v))
            if not set((i,j)) <= B:
                continue
            for w in rows:
                k,r = t.get((w,y)),t.get((w,l))
                if not set((k,r)) <= C:
                    continue
                stats['rectangles'] += 1
                if not all(T.trace(z,(i,j,g)) is not None and
                           T.trace(z,(i,j,g)) == T.trace(z,(g,i,j))
                           for g in (h,c)):
                    continue
                if not all(T.trace(z,(k,r,g)) is not None and
                           T.trace(z,(k,r,g)) == T.trace(z,(g,k,r))
                           for g in (a,h)):
                    continue
                if T.trace(y,(j,i,k,r)) is None or (
                        T.trace(y,(j,i,k,r)) != T.trace(y,(k,r,j,i))):
                    continue
                assert T.trace(z,(c,h,a)) == l
                stats['reversals'] += 1
                if z != u and y != l:
                    stats['proper_reversals'] += 1
                if T.trace(l,(h,)) is None:
                    continue
                for p,q,x in pairs[z]:
                    words = [(a,h,c),(c,h,a),(s,)]
                    if not all(T.trace(x,W) == T.trace(l,(p,q)) for W in words):
                        continue
                    rec = check_faces(T,z,h,a,c,x,s,classes)
                    if rec is not None:
                        roots[z,h].add(rec)
                        stats['transport'] += 1
    for (z,h),tuples in roots.items():
        stats['roots'] += len(tuples)
        for i in range(4):
            assert len({q[:i]+q[i+1:] for q in tuples}) == len(tuples)
        # Test all possible independent choices at these fixed anchors.
        outputs = Counter()
        for a,c in {(q[0],q[1]) for q in tuples}:
            s = t[z,T.trace(z,(a,h,c))]
            for b,d in product(rows,repeat=2):
                x = T.trace(b,(h,a))
                u = T.trace(d,(h,c))
                y = T.trace(b,(c,h,h))
                v = T.trace(d,(a,h,h))
                if None in (x,u,y,v) or t.get((x,y)) != s or t.get((u,v)) != s:
                    continue
                if not set((t.get((x,v)),t.get((u,y)))) <= A:
                    continue
                assert (x==u) == (y==v)
                outputs[x,u,y,v] += 1
                stats['independent'] += 1
                stats['proper_output'] += int(x!=u)
        assert max(outputs.values(),default=0) <= m
    stats['path_boards'] += 1


def main():
    stats = Counter()
    rng = Random(569)
    for m in (5,6,7,8):
        for law in (lambda x,y:(x+y)%m,lambda x,y:x^y):
            full = {(x,m+y):law(x,y) for x,y in product(range(m),repeat=2)
                    if law(x,y)<m}
            for h in (0,1,3,7,11,15,19):
                sample = dict(rng.sample(list(full.items()),max(1,len(full)-h)))
                T = Table(m,sample)
                if T.odd():
                    test_swaps(T,stats)
                choices = list(range(m))
                rng.shuffle(choices)
                test_paths(T,tuple(map(set,(choices[:-4],choices[-4:-2],
                                            choices[-2:]))),stats)
    # A noncommutative full board and a larger elementary binary one.
    def dihedral(i,j):
        return 4*((i//4+j//4)%2)+(i+(-1)**(i//4)*j)%4
    for m,op in [(8,dihedral),(16,lambda x,y:x^y)]:
        T = Table(m,{(x,m+y):op(x,y) for x,y in product(range(m),repeat=2)})
        test_paths(T,(set(range(4)),{4,5},{6,7}),stats)
    for k in range(2,7):
        edges = list(combinations(range(k),2))
        for mask in range(1<<len(edges)):
            hot = {p for j,p in enumerate(edges) if mask>>j&1}
            cold = set()
            for S in combinations(range(k),5):
                miss = set(combinations(S,2))-hot
                if not miss:
                    break
                if len(miss) == 1:
                    cold |= miss
            else:
                degree = [0]*k
                for i,j in edges:
                    w = 4 if (i,j) in hot else int((i,j) not in cold)
                    degree[i] += w
                    degree[j] += w
                assert min(degree) <= 3*k and sum(degree) <= 3*k*(k+1)
                stats['weighted_graphs'] += 1
    print(dict(stats))
    assert all(stats[k] for k in ('passed_returns','proper_reversals',
                                  'roots','proper_output','hole_keys'))


if __name__ == '__main__':
    main()
