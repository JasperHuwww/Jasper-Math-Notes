"""Exact finite checks of the triangle flags, opposite pairs, and chain roles."""
from itertools import product, permutations, combinations
from collections import Counter
import random

rng = random.Random(87819)
counts = Counter()


def maps(A):
    F = {(p,b): t for p,b,t in A}
    G = {(p,t): b for p,b,t in A}
    H = {(b,t): p for p,b,t in A}
    assert len(A) == len(F) == len(G) == len(H)
    return F,G,H


def triangles(A):
    F,G,H = maps(A)
    return {(p,b,z) for p,b,_ in A for _,c,z in A
            if c == b and (p,z) in G and F[p,b] != z}


def flags(L,F,G):
    return {(b,F[p,b],G[p,z],z) for p,b,z in L}


def board(A,n,check_brute=False):
    overall = 0
    pair_counts = set()
    for turn in range(3):
        F,G,H = maps(A)
        pair_total = sum(all((u,v) in T for u,v,T in [
            (p,s,F),(x,b,F),(p,z,G),(x,t,G),(s,t,H),(b,z,H)])
                         for p,b,t in A for x,s,z in A)
        pair_counts.add(pair_total)
        L = triangles(A)
        assert len(L) == sum(1 for (b,z),a in H.items() for p in range(n)
                              if p != a and (p,b) in F and (p,z) in G)
        packed = 0
        for a,b,z in A:
            I = [p for p in range(n) if (p,b) in F and (p,z) in G]
            for p,x in product(I,repeat=2):
                t,s = F[p,b],G[x,z]
                triple = ((p,s) in F,(x,t) in G,(s,t) in H)
                packed += all(triple)
                if p == x and p != a:
                    overall += triple[2]
                    assert triple[0] and triple[1]
                counts["board positions"] += 1
        assert packed == pair_total
        for sub in [L, {q for q in L if rng.randrange(3)}, {q for q in L if
                 (G[q[0],q[2]], F[q[0],q[1]]) not in H}]:
            T = flags(sub,F,G)
            faces = [{t[:i]+t[i+1:] for t in T} for i in range(4)]
            assert all(len(U)==len(T) for U in faces)
            for u in product(range(n),repeat=4):
                b,t,s,z = u
                alpha = all(u[:i]+u[i+1:] in W for i,W in enumerate(faces))
                if (b,t) in H and (s,z) in H:
                    p,x = H[b,t],H[s,z]
                    beta = ((p,b,z) in sub and (x,b,z) in sub
                            and (p,s) in F and (x,t) in G
                            and (p,b,F[p,s]) in sub and (x,G[x,t],z) in sub)
                    if alpha:
                        counts["four-face copies"] += 1
                        if p == x:
                            assert u in T
                        else:
                            assert len({(p,b,z),(x,b,z),(p,b,F[p,s]),(x,G[x,t],z)}) == 4
                            assert G[p,F[p,s]] == s and F[x,G[x,t]] == t
                            if H[b,F[p,s]] == H[G[x,t],z]:
                                counts["row coincidences"] += 1
                else:
                    beta = False
                assert alpha == beta
                counts["tested face assignments"] += 1
        A = {(b,z,p) for p,b,z in A}
    assert len(pair_counts)==1
    if check_brute:
        brute = Counter(sum(len(set(q)) for q in zip(*S))
                        for S in combinations(A,4))
        assert not sum(brute[i] for i in range(6))
        assert overall == 12*brute[6] + 2*brute[7]
        counts["literal four-sets"] += sum(brute.values())
    counts["boards"] += 1


def chain_roles(n,h,law):
    A = {(p,b,law(p,b)) for p,b in product(range(n),repeat=2)}
    F,G,H = maps(A)
    loads = Counter()
    I = list(range(h))
    slots = [(i,i) for i in I] + list(permutations(I,2))
    for a,b,z in A:
        for ps in permutations([p for p in range(n) if p!=a],h):
            ts = [F[p,b] for p in ps]
            ss = [G[p,z] for p in ps]
            W = {(i,i):(ps[i],b,z) for i in I}
            for i,j in combinations(I,2):
                W[i,j] = ps[i],b,F[ps[i],ss[j]]
                W[j,i] = ps[j],G[ps[j],ts[i]],z
            if len(set(W.values())) != h*h:
                continue
            for (i,j),(p,c,w) in W.items():
                assert (G[p,w],F[p,c]) == (ss[max(i,j)],ts[min(i,j)])
                assert F[p,c] != w and p == ps[i]
            rows = {a,*ps}
            cols = {b,*ss}
            labels = {z,*ts}
            good = True
            used = {(a,b,z)}
            used.update((p,b,F[p,b]) for p in ps)
            used.update((p,G[p,z],z) for p in ps)
            for i,j in combinations(I,2):
                _,_,w = W[i,j]
                _,c,_ = W[j,i]
                u,v = H[b,w],H[c,z]
                if w in labels or c in cols or u in rows or v in rows:
                    good = False
                labels.add(w)
                cols.add(c)
                rows.update([u,v])
                used.update([(ps[i],ss[j],w),(ps[j],c,ts[i]),(u,b,w),(v,c,z)])
            if good:
                assert len(used) == 2*h*h+1 and used <= A
                assert len(cols)==len(labels)==1+h+h*(h-1)//2
                counts["clean chains allowing same-pair coincidence"] += 1
            for u,v in combinations(slots,2):
                loads[u,v,W[u],W[v]] += 1
            counts["chain descriptions"] += 1
    assert max(loads.values(),default=0) <= n**(h-2)
    counts["ordered position loads"] += len(loads)


def binary():
    def bit(x):
        return 1-2*(sum(((x>>i)&3)==3 for i in (0,2,4,6))%2)
    for m in (4,16,64):
        for i,j in product(range(m),repeat=2):
            assert sum(bit(i^a)*bit(j^a) for a in range(m)) == (m if i==j else 0)
            counts["orthogonality checks"] += 1
        for z in range(m):
            for x,y in product(range(m),repeat=2):
                # Decomposition of the shifted product into two signs.
                assert bit(x^y)*bit(x^y^z) == bit(x)*bit(x^z)*bit(y)*bit(y^z)*bit(z)
                counts["affine checks"] += 1


if __name__=="__main__":
    for n in range(2,8):
        for j in range(7):
            A = {(p,b,(p+b)%n) for p,b in product(range(n),repeat=2)
                 if rng.randrange(12)>=j}
            board(A,n,n<=5)
    for n in (2,4,8):
        board({(p,b,p^b) for p,b in product(range(n),repeat=2)},n,n<=4)
    for n,h in [(4,2),(5,3),(6,3),(7,3)]:
        chain_roles(n,h,lambda p,b:(p+b)%n)
    chain_roles(4,3,lambda p,b:p^b)
    chain_roles(8,2,lambda p,b:p^b)
    binary()
    for name in sorted(counts):
        print(name,counts[name])
