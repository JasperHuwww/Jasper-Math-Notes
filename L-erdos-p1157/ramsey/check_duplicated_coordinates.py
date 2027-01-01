"""Exact checks for duplication, conjugation on pairs and the aligned contrast."""
from collections import Counter
from itertools import permutations, product, combinations
from random import Random
from fractions import Fraction as Q
from check_overlapping_moves import latin


def energy(field, tables):
    h = len(tables[0])
    out = Counter()
    for x,v in field.items():
        for a in range(h):
            out[tuple(T[a][i] for T,i in zip(tables,x))] += v
    return Q(sum(x*x for x in out.values()),h**(len(tables)+2))


def projected(F,h):
    # The simultaneous permutation invariant projection on the first pair.
    m = Counter()
    for (a,b,*y),v in F.items():
        m[a==b,tuple(y)] += v
    return {t:Q(m[t[0]==t[1],t[2:]],h if t[0]==t[1] else h*(h-1)) for t in F}


def trial(h,rng):
    H = range(h)
    cells = [latin(h,rng) for _ in range(4)]
    X,Z,Y,W = cells
    pairs = list(product(H,repeat=2))
    four = list(product(H,repeat=4))
    A,B,C,D = [{e:rng.choice((-1,1)) for e in pairs} for i in range(4)]
    v = {(x,y,w):Q(h*A[x,y]*B[x,w]-sum(A[b,y]*B[b,w] for b in H),2*h)
         for x,y,w in product(H,repeat=3)}
    u = {(x,z,y,w):v[x,y,w]*C[z,y]*D[z,w] for x,z,y,w in four}
    U = {(x,t,y,w):v[x,y,w]*v[t,y,w] for x,t,y,w in four}
    doubled = [X,X,Y,W]
    assert energy(u,cells)**2 <= energy(U,doubled)
    J = projected(U,h)
    assert sum(j*j for j in J.values()) <= Q(h**4,h-1)
    assert (energy(J,doubled)+energy({t:U[t]-J[t] for t in U},doubled)
            == energy(U,doubled))
    V0 = {(x,t,w):sum(U[x,t,y,w] for y in H)/h for x,t,w in product(H,repeat=3)}
    V1 = {(x,t,y,w):U[x,t,y,w]-V0[x,t,w] for x,t,y,w in four}
    assert energy(V0,[X,X,W])+energy(V1,doubled)==energy(U,doubled)
    parts = Counter()
    # Expand v v as a signed average over two independently frozen row tags.
    for p,q in pairs:
        for i,j in product((0,1),repeat=2):
            c = {}
            b = {}
            for x,t in pairs:
                r,s = (p if i else x),(q if j else t)
                for y in H:
                    b[x,t,y] = Q(h*A[r,y]*A[s,y]-sum(A[r,a]*A[s,a] for a in H),2*h)
                    c[x,t,y] = B[r,y]*B[s,y]
            term = {(x,t,y,w):b[x,t,y]*c[x,t,w] for x,t,y,w in four}
            for k,val in term.items():
                parts[k] += (-1)**(i+j)*val/(2*h*h)
            new = {(x,t,y,w):b[x,t,y]*b[x,t,w] for x,t,y,w in four}
            assert energy(term,doubled)**2 <= energy(new,[X,X,Y,Y])
    assert parts==V1
    return 4*h*h


def conjugation(h):
    H = range(h)
    perms = list(permutations(H))
    tests = 0
    peak = 0
    for D in perms:
        if any(D[i]==i for i in H):
            continue
        # The cases for initial (0,0) and (0,1) suffice by conjugation symmetry.
        for j in [0,1]:
            law = Counter((p.index(D[p[0]]),p.index(D[p[j]])) for p in perms)
            diff = sum(abs(Q(law[x,y],len(perms)) -
                           Q((x==y)==(j==0),h if j==0 else h*(h-1)))
                       for x,y in product(H,repeat=2))
            assert diff <= Q(4,h-1)+Q(8,h)
            peak = max(peak,h*diff)
            tests += 1
    return tests,peak


def obstruction(h):
    H = range(h)
    perms = list(permutations(H))
    triples = [Counter() for _ in range(4)]
    seen = set()
    for L,M,R,S in product(perms,repeat=4):
        blocks = tuple(tuple(a[b[i]] for i in H) for a,b in product([L,M],[R,S]))
        for law,idx in zip(triples,combinations(range(4),3)):
            law[tuple(blocks[i] for i in idx)]+=1
        seen.add(blocks)
        for i,j,a,z in product(H,H,H,(0,1)):
            assert (L.index(i)==M.index(j)) == (
                (a-blocks[z].index(i))%h == (a-blocks[2+z].index(j))%h)
    assert all(len(law)==len(perms)**3 and len(set(law.values()))==1 for law in triples)
    assert len(seen)==len(perms)**3
    return len(seen),len(perms)**4


if __name__=="__main__":
    rng = Random(11571361)
    print("first and second duplications",12,
          sum(trial(h,rng) for h in range(2,5) for i in range(4)))
    print("conjugated pairs",[conjugation(h) for h in range(2,7)])
    print("joint support vs independent",[obstruction(h) for h in range(2,4)])

