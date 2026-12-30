"""Finite accounting for the five-partite removal construction, without removal."""
from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

rng = Random(1157270)
stats = Counter()


class Square:
    def __init__(self, n, L):
        self.n = n
        self.R = range(n)
        self.L = L
        self.T = {(v,e):x for (x,e),v in L.items()}
        self.N = {(v,x):e for (x,e),v in L.items()}
        assert len(L) == len(self.T) == len(self.N)
        self.K, self.J = {}, {}
        for d in product(self.R,repeat=2):
            r,s = d
            K = {v:L[s,j] for (v,t),j in self.N.items() if t == r and (s,j) in L}
            J = {e:self.N[v,r] for (t,e),v in L.items() if t == s and (v,r) in self.N}
            assert len(set(K.values())) == len(K) and len(set(J.values())) == len(J)
            self.K[d] = {a:K[m] for a,m in K.items() if m in K}
            self.J[d] = J

    def shifts(self, B):
        # Produce up to n^3 shifts directly from two pivots and a symbol permutation.
        # Their domain support is checked on B rather than inferred from the pivots.
        L = self.L
        family = {}
        for i,j,z in product(self.R,repeat=3):
            g = {m:(m+z) % self.n for m in self.R}
            f = {x:self.T[g[L[x,j]],j] for x in self.R if (x,j) in L
                 and (g[L[x,j]],j) in self.T}
            h = {y:self.N[g[L[i,y]],i] for y in self.R if (i,y) in L
                 and (g[L[i,y]],i) in self.N}
            S = {(x,y) for x,y in B if x in f and y in h and
                 (f[x],y) in B and (x,h[y]) in B and
                 L[f[x],y] == L[x,h[y]] == g[L[x,y]]}
            if S:
                family[i,j,z] = f,h,g,S,{s:x for x,s in f.items()}
        lf = Counter(pair for f,h,g,S,_ in family.values() for pair in f.items())
        lg = Counter(pair for f,h,g,S,_ in family.values() for pair in g.items())
        assert max(lf.values(),default=0) <= self.n**2
        assert max(lg.values(),default=0) <= self.n**2
        stats["shift_indices"] += len(family)
        return family

    def lists(self, B):
        L,T,N = self.L,self.T,self.N
        choices = defaultdict(set)
        for f,h,g,S,_ in B.values():
            # For these small cases use an actual walk whenever available.
            for x,e in product({x for x,y in S},{y for x,y in S}):
                c = f[x]
                for p,j in S:
                    if (x,j) not in S or (p,e) not in S:
                        continue
                    v = N[L[c,j],x]
                    w = T[L[p,v],j]
                    y = N[L[w,e],p]
                    assert v == h[j] and w == f[p] and y == h[e]
                    choices[x,e,c].add(y)
                    stats["walks"] += 1
                    if (x,e) not in S:
                        stats["missing_endpoint_walks"] += 1
        return choices

    def prune(self, B):
        # Implement the averaging and codegree choices in grid-five §2.1.
        n = self.n
        for index,(f,h,g,S,inv) in list(B.items()):
            # Use s = |S| / n^2. The following comparisons are integral.
            row = {x:{j for t,j in S if t == x} for x in self.R}
            keep = {x for x in row if 2*n*len(row[x]) >= len(S)}
            star = {j:{x for x in keep if j in row[x]} for j in self.R}
            bad = {(x,y) for x,y in product(keep,repeat=2)
                   if 32768*n**7*len(row[x]&row[y]) < len(S)**4}
            U = max((C for C in star.values()
                    if 4*n*len(C) >= len(S) and
                    4096*n**4*sum((x,y) in bad for x,y in product(C,repeat=2)) <= len(S)**3),
                    key=len)
            P = {x for x in U if
                 128*n**3*sum((x,y) in bad for y in U) <= len(S)**2}
            Q = {j for j in self.R if 32*n**3*len(P&star[j]) >= len(S)**2}
            new = {(x,e) for x,e in S if x in P and e in Q}
            assert 32*n*n*len(new) >= len(S)**2
            for x,e in product(P,Q):
                paths = sum(len(row[x]&row[t]) for t in P&star[e])
                assert 128*32768*n**10*paths >= 3*len(S)**6
                stats['pruned_endpoint_pairs'] += 1
            B[index] = f,h,g,new,inv

    def designated(self):
        L,T,N,n = self.L,self.T,self.N,self.n
        B = self.shifts(set(L))
        choices = self.lists(B)
        self.prune(B)
        mload = defaultdict(list)
        fibres = defaultdict(list)
        for b,(f,h,g,S,_) in B.items():
            for x,e in S:
                mload[x,e,g[L[x,e]]].append(b)
            for m,z in g.items():
                fibres[m,z].append(b)
        rich = {(x,e) for x,e in L if sum(bool(mload[x,e,z]) for z in self.R)
                >= max(1,n//3)}
        second = self.shifts(rich)
        records = Counter()
        for f,h,g,S,_ in second.values():
            for z in self.R:
                common = {m:rng.choice(fibres[m,z]) for m in self.R if fibres[m,z]}
                kept = {(r,e) for r,e in S if g[L[r,e]] in common
                        and (f[r],e) in B[common[g[L[r,e]]]][3]}
                for r,e in kept:
                    for rp,D in kept:
                        if r == rp or (r,D) not in kept or (rp,e) not in kept:
                            continue
                        if L[r,D] != L[rp,e]:
                            continue
                        x,xp,d = f[r],f[rp],(r,rp)
                        a,m,W = L[x,e],L[x,D],L[xp,D]
                        assert m == L[xp,e] == L[r,h[D]] == L[rp,h[e]]
                        assert self.J[d][e] == D and self.K[d][a] == W
                        F,H,G,S0,_ = B[common[m]]
                        c,y = F[x],H[e]
                        assert L[c,D] == L[xp,y] == z
                        assert y in choices[x,e,c]
                        stats["image_squares"] += 1
                        for b in mload[xp,D,z]:
                            u,v,w,_,_ = B[b]
                            assert (u[xp],v[D],w[W]) == (c,y,z)
                            records[a,b,c,d,e] += 1
        assert max(records.values(),default=0) <= n**2
        votes = defaultdict(Counter)
        for a,b,c,d,e in records:
            votes[a,e,c][B[b][1][self.J[d][e]]] += 1
        Y = {k:v.most_common(1)[0][0] for k,v in votes.items()}
        for (x,e,c),vals in choices.items():
            if (x,e) in L:
                key = L[x,e],e,c
                Y.setdefault(key,min(vals))
                assert Y[key] in vals
                stats['list_size_max'] = max(stats['list_size_max'],len(vals))
        chosen = {(a,b,c,d,e) for a,b,c,d,e in records
                  if B[b][1][self.J[d][e]] == Y[a,e,c]}
        stats["designated_raw"] += sum(records.values())
        stats["designated"] += len(chosen)
        faces = [Counter() for _ in range(5)]
        for t in chosen:
            for j in range(5):
                faces[j][t[:j]+t[j+1:]] += 1
        for counts,cap in zip(faces,[1,n*n,1,n,1]):
            assert max(counts.values(),default=0) <= cap
            stats["loaded_faces"] += len(counts)
        return B,Y,chosen

    def test(self):
        L,T,N,n = self.L,self.T,self.N,self.n
        B,Y,chosen = self.designated()
        faces = [set() for _ in range(5)]
        # Evaluate each face only on its own coordinates.
        for b,(f,h,g,S,inv) in B.items():
            for d,J in self.J.items():
                K = self.K[d]
                for c,x1 in inv.items():
                    for e,D in J.items():
                        if D in h and (c,D) in L and L.get((x1,h[D])) == L[c,D]:
                            faces[0].add((b,c,d,e))
                    for a,W in K.items():
                        if (g[W],x1) in N:
                            faces[4].add((a,b,c,d))
                for a,W in K.items():
                    for e,D in J.items():
                        if (W,D) in T and D in h and L.get((T[W,D],h[D])) == g[W]:
                            faces[2].add((a,b,d,e))
            for (a,e,c),y in Y.items():
                if c in inv and (inv[c],y) in L:
                    faces[3].add((a,b,c,e))
        for (a,e,c),y in Y.items():
            for d,J in self.J.items():
                if e in J and a in self.K[d]:
                    D,W = J[e],self.K[d][a]
                    if (W,D) in T and (c,D) in L and L.get((T[W,D],y)) == L[c,D]:
                        faces[1].add((a,c,d,e))
        matched,outputs,diagonal = set(),Counter(),0
        for b,c,d,e in faces[0]:
            for a in self.R:
                if ((a,c,d,e) not in faces[1] or (a,b,d,e) not in faces[2] or
                        (a,b,c,e) not in faces[3] or (a,b,c,d) not in faces[4]):
                    continue
                D,W = self.J[d][e],self.K[d][a]
                f,h,g,_,inv = B[b]
                x,t = inv[c],T[W,D]
                y,j = h[D],Y[a,e,c]
                v,u = L[c,D],g[W]
                assert L[x,y] == L[t,j] == v and L[t,y] == u
                if x == t:
                    assert y == j and v == u
                    diagonal += 1
                    if (a,b,c,d,e) in chosen:
                        matched.add((a,b,c,d,e))
                    continue
                assert y != j and u != v
                outputs[x,t,y,j,v,u] += 1
                triples = {(x,y,v),(t,j,v),(t,y,u),(x,j,L[x,j]),(x,N[u,x],u)}
                assert all(L[X,I] == V for X,I,V in triples)
                size = sum(len({triple[r] for triple in triples}) for r in range(3))
                assert len(triples) == 5 and size == 8 or len(triples) == 4 and size == 6
                stats['intercalate' if size == 6 else 'five'] += 1
        assert chosen == matched and diagonal <= n**7
        assert max(outputs.values(),default=0) <= n**5
        stats['diagonal'] += diagonal
        stats['outputs'] += len(outputs)
        stats['hosts'] += 1


if __name__ == "__main__":
    for n in range(2,6):
        for j in range(6):
            p,q = (list(range(n)) for _ in range(2))
            if j:
                rng.shuffle(p)
                rng.shuffle(q)
            table = {(x,y):(p[x]+q[y])%n for x,y in product(range(n),repeat=2)
                     if j < 2 or rng.random() < 0.8}
            Square(n,table).test()
    group = list(permutations(range(3)))
    Square(6,{(x,y):group.index(tuple(p[t] for t in q))
              for x,p in enumerate(group) for y,q in enumerate(group)}).test()
    print(dict(stats))
