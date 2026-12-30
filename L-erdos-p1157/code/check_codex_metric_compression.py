"""Exact finite checks of the short-word and smoothing argument."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

from check_codex_group_colours import Group, dihedral, quaternion, symmetric


rng = Random(1157493)
totals = Counter()


def run(G):
    n,t,iv = G.n,G.t,G.inv
    e = range(n)
    # Product with an integer coordinate uses the bi-invariant max metric,
    # scaled by 10^8 on the integer factor and discrete on the other one.
    def mul(g,h):
        return t[g[0]][h[0]],g[1]+h[1]
    def inv(g):
        return iv[g[0]],-g[1]
    def dist(g,h):
        return max(10**8*(g[0]!=h[0]),abs(g[1]-h[1]))
    def prod(seq):
        a = (0,0)
        for z in seq:
            a = mul(a,z)
        return a

    # Permit simultaneous physical duplicates of both input labels.
    def get_axis(dup):
        q = rng.sample(list(e),n)
        if dup:
            for j in range(0,n-1,2):
                if rng.randrange(2):
                    q[j+1] = q[j]
        return [(a,rng.randrange(-2,3)) for a in q]
    A,B,C = get_axis(True),get_axis(True),get_axis(False)
    za = {c[0]:z for z,c in enumerate(C)}
    used = set()
    cells = []
    order = list(product(e,repeat=2))
    rng.shuffle(order)
    for x,y in order:
        z = za[t[A[x][0]][B[y][0]]]
        if (0,x,z) not in used and (1,y,z) not in used and rng.random()<.75:
            cells.append((x,y,z))
            used.update(((0,x,z),(1,y,z)))
            assert dist(mul(A[x],B[y]),C[z])<=6

    letters = {(0,1):A,(1,2):B,(0,2):C}
    for st,labels in list(letters.items()):
        letters[st[::-1]] = list(map(inv,labels))
    for inc in range(3):
        for i,j,k in permutations(range(3)):
            # Use ij followed by jk on the three-edge walk and jk,jk^-1
            # over the opposite shadow on the four-edge walk.
            pos = {frozenset((0,1)):0, frozenset((1,2)):1, frozenset((0,2)):2}
            def board(a,b):
                return [(w[pos[frozenset(a)]],w[pos[frozenset(b)]],
                         w[3-pos[frozenset(a)]-pos[frozenset(b)]]) for w in cells]
            def path(edges,steps):
                left = defaultdict(list)
                right = defaultdict(list)
                for x,y,z in edges:
                    left[x].append((y,z))
                    right[y].append((x,z))
                u = rng.randrange(n)
                v = u
                keys = []
                for h in range(steps):
                    p = (right if h%2 else left)[v]
                    if not p:
                        return
                    v,z = rng.choice(p)
                    keys.append(z)
                return u,v,keys
            p = path(board((i,j),(j,k)),3)
            if p is not None:
                x,y,keys = p
                L = letters[i,k]
                q = prod((L[keys[0]],inv(L[keys[1]]),L[keys[2]]))
                assert dist(mul(letters[i,j][x],letters[j,k][y]),q)<=18
                totals['length_three'] += 1
            p = path(board((j,k),(i,k)),4)
            if p is not None:
                y,r,keys = p
                L = letters[i,j]
                q = prod(inv(L[a]) if h%2==0 else L[a] for h,a in enumerate(keys))
                assert dist(mul(letters[j,k][y],inv(letters[j,k][r])),q)<=24
                totals['length_four'] += 1

    # Verify both factorizations by grouped differences, including test signs.
    a,b,c = [[x[0] for x in k] for k in (A,B,C)]
    test = [rng.choice([-1,1]) for _ in e]
    V = Counter(t[u][iv[v]] for u in b for v in b)
    W = Counter(t[iv[u]][v] for u in a for v in a)
    PQ = Counter(t[u][v] for u in a for v in b)
    assert sum(v*v for v in PQ.values())==sum(W[u]*V[u] for u in e)
    PV = Counter()
    for x in a:
        for u,w in V.items():
            PV[t[x][u]]+=w
        for seq,r in ((b,x),(c,iv[x])):
            for y in seq:
                law = Counter(t[y][iv[z]] for z in b)
                assert max(law.values())<=2
                assert (sum(test[t[t[r][y]][iv[z]]] for z in b)==
                        sum(test[t[r][u]]*law[u] for u in e))
                totals['factor_tests'] += 1
        for y in b:
            l = Counter(t[iv[x]][z] for z in a)
            r = Counter(t[y][iv[z]] for z in b)
            assert sum(l[j]*r[j] for j in e)==PQ[t[x][y]]
            totals['collision_tests'] += 1
    assert (sum((n*V[t[iv[x]][u]]-PV[u])**2 for x in a for u in e)==
            n*(n*n*sum(v*v for v in V.values())-sum(v*v for v in PV.values())))
    assert sum(sum(W[t[j][u]]*V[u] for u in e) for j in e)==n**4
    D = {t[iv[a[0]]][v] for v in a}
    D |= {iv[z] for z in D}
    H = {0}
    for h in range(1,14):
        old = H
        H = {t[u][v] for u in old for v in D}
        if old==H:
            break
    assert {t[u][v] for u in H for v in H}==H
    for _ in range(100):
        p,q,r = rng.choices(list(H),k=3)
        w = ((p,rng.randrange(-50,51)),(q,rng.randrange(-50,51)),(r,rng.randrange(-50,51)))
        left = mul((t[p][q],rng.randrange(-50,51)),w[2])
        right = mul(w[0],(t[q][r],rng.randrange(-50,51)))
        assert dist(left,right)<=200 and dist(left,prod(w))<=150
        totals['rounded_triples'] += 1
    for x,y,z in cells:
        newx = mul(inv(A[0]),A[x])
        newy = mul(B[y],inv(B[0]))
        newz = prod((inv(A[0]),C[z],inv(B[0])))
        assert dist(mul(newx,newy),newz)<=6
        totals['translated_cells'] += 1
    totals['boards'] += 1


if __name__ == '__main__':
    for g in (dihedral(3),quaternion(),dihedral(5),symmetric(4,True),symmetric(4,False)):
        for _ in range(30):
            run(g)
    print(dict(totals))
