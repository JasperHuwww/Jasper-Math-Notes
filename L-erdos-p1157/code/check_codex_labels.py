"""Exact checks for binary-labels.md. The tests do not invoke a density theorem."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random


def cyclic(n, cnt):
    # The second coordinate is a small error, discarded in the record.
    D = list(range(n))
    A = [(a, (a*a+2)%7) for a in D]
    for targets in product(D, repeat=4):
        signed = tuple((t if i < 2 else -t) % n for i,t in enumerate(targets))
        decodings = set()
        for x in product(A, repeat=4):
            y = [A[(u[0]-t)%n] for u,t in zip(x,signed)]
            centers = tuple((x[(i+1)%4][0]-y[i][0])%n for i in range(4))
            assert sum(centers)%n == sum(signed)%n
            assert (centers,x[0]) not in decodings
            decodings.add((centers,x[0]))
            cnt['cyclic decodings'] += 1
        assert len(decodings) == n**4


def arrays(n, binary, T, E, m, cnt):
    plus = (lambda a,b:a^b) if binary else (lambda a,b:(a+b)%n)
    minus = (lambda a,b:a^b) if binary else (lambda a,b:(a-b)%n)
    def shift(U,g):
        t = 0
        for i,k in enumerate(g):
            if (U>>i)&1:
                t = plus(t,k)
        return t
    words = list(product(T,repeat=m))
    idx = range(1<<m)
    for u,v in product(idx,repeat=2):
        law = Counter((plus(a,shift(u,g)),plus(b,shift(v,g)))
                      for a,b in E for g in words)
        hits = 0
        for g,h in product(words,repeat=2):
            d = tuple(minus(i,j) for i,j in zip(g,h))
            hits += sum((plus(a,shift(u,d)),plus(b,shift(v,d))) in E for a,b in E)
        assert hits == sum(z*z for z in law.values())
        cnt['bin collisions'] += 1
    for u,v,I in product(idx,repeat=3):
        if not I or I&(u|v):
            continue
        atoms = Counter()
        repeated = 0
        for g,h in product(words,repeat=2):
            d = tuple(minus(i,j) for i,j in zip(g,h))
            for a,b in E:
                x,y = plus(a,shift(u,d)),plus(b,shift(v,d))
                p,q = plus(a,shift(u|I,d)),plus(b,shift(v|I,d))
                if not all(c in E for c in ((x,y),(p,y),(x,q),(p,q))):
                    continue
                assert plus(x,q) == plus(p,y)
                if binary:
                    assert plus(x,y) == plus(p,q)
                if x == p:
                    repeated += 1
                    continue
                assert y != q
                atoms[x,p,y,q] += 1
                cnt['nontrivial marked lines'] += 1
        bound = len(T)**(2*m-1)
        assert repeated <= len(E)*bound
        assert max(atoms.values(),default=0) <= bound
        cnt['atom tests'] += 1


def sampling(n, D, l, cnt):
    differences = {(a-b)%n for a,b in product(D,repeat=2)}
    def avg(a,ds):
        return sum((a-d)%n in differences for d in ds)
    true = [avg(a,D) for a in range(n)]
    total = sum(v*(len(D)-v) for v in true)
    records = defaultdict(list)
    good = 0
    for w in product(D,repeat=l):
        val = [avg(a,w) for a in range(n)]
        err = sum((x*len(D)-y*l)**2 for x,y in zip(val,true))
        if err > 2*l*total:
            continue
        good += 1
        for t in D:
            records[tuple((d-t)%n for d in w)].append((t,val))
    assert 2*good >= len(D)**l
    for rec in records.values():
        assert len(set(t for t,_ in rec)) == len(rec)
        for (t,f),(s,g) in product(rec,repeat=2):
            assert all(f[z] == g[(z+s-t)%n] for z in range(n))
            cnt['sampling shifts'] += 1


def auxiliary(n, E, cnt):
    F = {(a,b):c for a,b,c in E}
    G = {(a,c):b for a,b,c in E}
    H = {(b,c):a for a,b,c in E}
    lists = defaultdict(list)
    for r,b,t in E:
        for s in range(n):
            if (s,t) not in H or (r,s) not in F:
                continue
            a,c = H[s,t], F[r,s]
            if (a,b) not in F and (a,c) not in G and (b,c) not in H:
                lists[b,s].append((a,c,r,t))
    errors = Counter()
    for (b,s),ws in lists.items():
        assert all(len(set(col))==len(ws) for col in zip(*ws))
        for (a,c,r,t),(p,q,u,v) in permutations(ws,2):
            cnt['auxiliary pairs'] += 1
            if ((a,q) in G) != ((p,c) in G):
                continue
            if ((a,q) in G) == ((u,t) in G):
                errors[0,s,a,t,u,q] += 1
            elif ((p,c) in G) == ((r,v) in G):
                errors[1,s,p,v,r,c] += 1
            else:
                assert ((r,v) in G) == ((u,t) in G)
                errors[2,b,r,t,u,v] += 1
    assert max(errors.values(),default=0) <= n
    cnt['exceptional pairs'] += sum(errors.values())



def short_relations(cnt):
    for k in (4,6):
        for labels in product(range(k),repeat=k):
            if any(labels[i-1] == labels[i] for i in range(k)):
                continue
            balance = [sum((-1)**i for i,y in enumerate(labels) if y == t)
                       for t in range(k)]
            relation = sum(map(abs,balance)) == 2
            shape = k==6 and sum(labels[i] == labels[i+3] for i in range(3))==2
            assert relation == shape
            cnt['cycle labellings'] += 1
            if relation:
                cnt['six-term relations'] += 1

if __name__ == '__main__':
    cnt = Counter()
    short_relations(cnt)
    rng = Random(1157)
    for n in (2,3,4):
        cyclic(n,cnt)
    for n,T,binary in [(4,[0,1,2],True),(5,[1,3],False),(7,[0,2,6],False)]:
        E = [(a,b) for a,b in product(range(n),repeat=2) if rng.randrange(4)]
        arrays(n,binary,T,E,2,cnt)
    for n,D in [(11,[0,1,3,4]),(13,[2,4,5,7]),(8,[0,2,4])]:
        sampling(n,D,4,cnt)
    for n in range(4,17):
        for i in range(80):
            E = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2) if rng.randrange(2)]
            auxiliary(n,E,cnt)
    print(dict(cnt))

