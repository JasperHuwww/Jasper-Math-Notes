"""Exact local walk and chart checks. No asymptotic removal constant tested."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random


def bc(x):
    return bin(x).count("1")


def chart(groups, stats, perturb):
    # A common chart with several representations in every petal.
    tab, X, Y, Z = [], {}, {0:0}, {0:0}
    g = len(groups)
    n = g + sum(groups)
    for h,group in enumerate(groups):
        X[h] = 7 << (3*h)
        for j in range(group):
            x = len(tab)//3 + g
            c = r = x-g+1
            X[x] = 63 << (3*g + 6*(x-g))
            i,j = (j%3,(j+1)%3)
            Y[c] = X[x] ^ (1 << (3*h+j))
            Z[r] = X[x] ^ (1 << (3*h+i))
            tab += [(x,0,r),(x,c,0),(h,c,r)]
    # One extra bit on all names reduces the normalized minimum
    # distance slightly and introduces genuine pairwise overlaps.
    if perturb:
        shared = 1 << (3*g+6*n)
        X = {k:v^shared for k,v in X.items()}
    else:
        shared = 0
    rho = Q(6,100001) if perturb else 0
    def wt(v):
        return Q(100000*bc(v & ~shared) + bc(v & shared), 100001 if perturb else 100000)

    H = {(t,d):x for x,t,d in tab}
    P = {(x,t):r for x,t,r in tab}
    T = {(x,r):t for x,t,r in tab}
    assert len(tab)==len(H)==len(P)==len(T)
    assert all(wt(X[a]^X[b]) >= 6-rho for a,b in product(X,repeat=2) if a != b)
    errors = {e:X[e[0]]^Y[e[1]]^Z[e[2]] for e in tab}
    assert all(wt(v)<=1 for v in errors.values())
    fam,mat = defaultdict(list),defaultdict(Counter)
    for x,t,r in tab:
        for d in Z:
            c = T.get((x,d))
            if (c,r) in H:
                fam[t,d].append((x,c,r,H[c,r]))
    assert Counter(h for x,c,r,h in fam[0,0]) == dict(enumerate(groups))
    for (t,d),li in fam.items():
        for (x,c,r,h),(b,y,s,j) in product(li,repeat=2):
            if h == j:
                continue
            e = (x,t,r)
            f = (b,t,s)
            assert wt(errors[e] & errors[f]) <= rho/2
            assert wt(errors[e] & (X[h]^X[j])) >= 1-rho
            stats["petal pairs"] += 1
            if len({x,b,h,j})<4 or len({t,c,y})<3 or len({d,r,s})<3:
                continue
            mat[e][h,j] += 1
    for A,M in mat.items():
        for i in [0,1]:
            marg = Counter()
            for v,w in M.items():
                marg[v[i]] += w
            assert max(marg.values()) <= n
        assert sum(M.values()) <= n*n
        loss = sum(w*wt(errors[A] & ~(X[h]^X[j])) for (h,j),w in M.items())
        assert 2*loss <= rho*sum(M.values())
        stats["couplings"] += 1
    for (t,d),li in fam.items():
        peak = defaultdict(int)
        for x,c,r,h in li:
            peak[h] = max(peak[h],sum(mat[x,t,r].values()))
        assert sum(peak.values()) <= n**2 * len(peak)
        stats["chart keys"] += 1


def walk(dim,k,rng,stats):
    n = 2**dim
    weights = {(x,i):rng.randrange(1,9) for x,i in product(range(n),range(dim))
               if not x & (1<<i)}
    adjacency = defaultdict(list)
    for (x,i),v in weights.items():
        y = x^(1<<i)
        adjacency[x].append((y,i,v))
        adjacency[y].append((x,i,v))
    deg = [sum(w for y,i,w in adjacency[x]) for x in range(n)]
    total = sum(deg)
    norm = Q()
    marks_cap = max(Q(v,deg[x]) for x in range(n) for y,i,v in adjacency[x])
    loss1,loss2 = Q(),Q()
    hits = Counter()
    for x in range(n):
        def extend(p,seq,prob):
            nonlocal norm, loss1, loss2
            if len(seq)<k:
                for y,i,v in adjacency[p]:
                    extend(y, seq+[(p,y,i,v)], prob*Q(v,deg[p]))
                return
            norm += prob
            rev = Q(deg[p],total)
            mask = 0
            marks = [i for a,b,i,v in seq]
            for a,b,i,v in reversed(seq):
                rev *= Q(v,deg[b])
                mask ^= 1<<i
            assert prob == rev and mask == (x ^ p)
            pre = sum(i in marks[:j] for j,i in enumerate(marks))
            post = sum(i in marks[j+1:] for j,i in enumerate(marks))
            loss1 += prob*pre
            loss2 += prob*post
            ok = sum((mask>>i)&1 for i in marks)
            assert k-ok <= pre+post
            if ok*2>=k:
                hits[x,p] += prob
            stats["marked walks"] += 1
        extend(x,[],Q(deg[x],total))
    assert norm == 1 and loss1 == loss2 and loss1**2 <= k*k*k*marks_cap
    for (x,p),mass in hits.items():
        assert mass <= Q(deg[x],total)*2**k*(bc(x^p)*marks_cap)**((k+1)//2)
        stats["terminal lists"] += 1
    # The numerical estimates below apply even where these small
    # state examples do not meet the large-M assumption.
    assert 4*6*Q(5,2*8192) < Q(1,8)**2
    assert 25*(Q(1,4)-Q(3,8192)) >= 6
    stats["stationary laws"] += 1


def main():
    stats = Counter()
    rng = Random(383)
    for i in range(2,10):
        for j in range(4):
            groups = [rng.randrange(1,6) for _ in range(i)]
            for p in (False,True):
                chart(groups, stats, p)
    for d in range(2,5):
        for k in range(1,6):
            walk(d,k,rng,stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
