"""Finite checks for the six positions, clock schedule and odd-group pins."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations as choose, permutations, product
from random import Random

rng = Random(860)
counts = Counter()
pairs = tuple(choose(range(3),2))
def projection(t,p):
    return tuple(t[i] for i in p)
def latin(E):
    return all(len({projection(t,p) for t in E}) == len(E) for p in pairs)
def shadows(E):
    return tuple({projection(t,p) for t in E} for p in pairs)

def record(M,t,look):
    old = tuple(look[p].get(projection(t,p)) for p in ((1,2),(0,2),(0,1)))
    if None in old or t in M:
        return None
    outer = tuple(old[i][i] for i in range(3))
    rev = tuple(tuple(t[j] if j==i else outer[j] for j in range(3)) for i in range(3))
    sites = tuple((p,projection(outer,p)) for p in pairs)
    for i,(r,p) in enumerate(zip(rev,((1,2),(0,2),(0,1)))):
        a,b = p
        ea = look[tuple(sorted((a,i)))]
        eb = look[tuple(sorted((b,i)))]
        assert ea[projection(r,tuple(sorted((a,i))))][b] == t[b]
        assert eb[projection(r,tuple(sorted((b,i))))][a] == t[a]
    assert latin(old+(outer,)) and latin((t,)+rev)
    assert shadows(old+(outer,)) == shadows((t,)+rev)
    return old, outer, rev, sites

def actions(records):
    P = [p for p,v in records]
    for i,(a,b) in enumerate(((1,2),(0,2),(0,1))):
        dom = {(p[i],p[b]):p[a] for p in P}
        old = [t for p,v in records for t in v[0]]
        mat = {(t[i],t[a]):t[b] for t in old}
        actual = {(z,x):mat[z,dom[z,y]] for (z,x),y in mat.items() if (z,y) in dom}
        desired = {(p[i],v[1][a]):v[1][b] for p,v in records}
        assert actual == desired
        counts["partial compositions"] += 1

def checks(M,n,exhaustive=False):
    assert latin(M)
    look = {p:{projection(t,p):t for t in M} for p in pairs}
    raw = {p:record(M,p,look) for p in product(range(n),repeat=3)}
    raw = {p:v for p,v in raw.items() if v}
    counts["false triangles"] += len(raw)
    for i in range(3):
        assert len({v[2][i] for v in raw.values()}) == len(raw)
    R = {p:v for p,v in raw.items() if not any(t in look[a] for a,t in v[3])}
    counts["admissible"] += len(R)
    for p,v in R.items():
        loads = [sum(w in u[3] for u in R.values()) for w in v[3]]
        neigh = sum(bool(set(v[3]) & set(u[3])) for u in R.values())
        mult = sum(v[1]==u[1] for u in R.values())
        assert sum(loads)-2*mult == neigh
    if not R:
        return
    for (p,v),(r,w) in choose(R.items(),2):
        ps = [q for q in pairs if projection(p,q)==projection(r,q)]
        ns = set(v[3]) & set(w[3])
        assert len(ps)<=1 and (not ps or not ns)
        assert len(ns)<=1 or v[1]==w[1]
    for mode in (0,1):
        # Greedily test all compatibility conclusions, without claiming the optimal bound.
        buckets = []
        for p,v in R.items():
            pos = set(v[0]) if mode else {(a,projection(p,a)) for a in pairs}
            for data in buckets:
                if not pos & data[0] and not set(v[3]) & data[1]:
                    break
            else:
                data = [set(),set(),[]]
                buckets.append(data)
            data[0].update(pos)
            data[1].update(v[3])
            data[2].append((p,v))
        for _,_,lst in buckets:
            actions(lst)
            O = [v[1] for p,v in lst]
            assert latin(list(M)+O)
            assert latin([p for p,v in lst]+O)
            for i in range(3):
                assert latin([v[2][i] for p,v in lst])
            if mode:
                L = [t for p,v in lst for t in (p,)+v[2]]
                A = [t for p,v in lst for t in v[0]+(v[1],)]
                assert latin(L) and latin(A) and shadows(L)==shadows(A)
                counts["switch classes"] += 1
    if exhaustive:
        for z in range(n):
            mat = {x:y for x,y,t in M if t==z}
            for x in permutations(mat,3):
                src = [(x[i],mat[x[(i+1)%3]],z) for i in range(3)]
                if not all(p in R for p in src):
                    continue
                P = {p[0]:p[1] for p in src}
                Ri = {R[p][2][2][1]:R[p][2][2][0] for p in src}
                assert all(P[Ri[P[a]]] == mat[a] for a in x)
                counts["actual 3-cycles"] += 1

def clock_check():
    # A finite universe with two intersecting heavy records and genuinely small records.
    xyz = [(0,0,0),(0,0,1),(1,0,0),(0,1,1),(1,1,1),(1,1,0),(0,1,0)]
    m = (7,5,4,3,2,1,1)
    near = [{j for j,u in enumerate(xyz) if sum(a==b for a,b in zip(u,t))>=2} for t in xyz]
    d = max(sum(m[j] for j in s) for s in near)
    B = d+2
    for cutoff in (2,3,4,5,6):
        lg = {i for i,w in enumerate(m) if w>=cutoff}
        law = defaultdict(F)
        for perm in permutations(lg):
            pr = F(1)
            for i,j in enumerate(perm):
                pr *= F(m[j],sum(m[k] for k in perm[i:]))
            win = [j for i,j in enumerate(perm) if not near[j]&set(perm[:i])]
            for bits in product(range(2),repeat=len(win)):
                prob = pr
                for j,bit in zip(win,bits):
                    retain = F(sum(m[k] for k in near[j]&lg),B)
                    prob *= retain if bit else 1-retain
                law[frozenset(j for j,bit in zip(win,bits) if bit)] += prob
        assert sum(law.values()) == 1
        for i in range(len(xyz)):
            if i in lg:
                assert sum(prob for W,prob in law.items() if i in W)==F(m[i],B)
            else:
                pi = sum(prob for W,prob in law.items() if not W&near[i])
                assert B*pi >= sum(m[j] for j in near[i]-lg)+2
            counts["clock probabilities"] += 1

if __name__=="__main__":
    clock_check()
    for n in range(3,10):
        for _ in range(32):
            cells = list(product(range(n),repeat=3))
            rng.shuffle(cells)
            M = set()
            taken = set()
            for e in cells:
                occ = {(a,projection(e,a)) for a in pairs}
                if not occ & taken and rng.random() < 0.19:
                    M.add(e)
                    taken |= occ
            checks(M,n,True)
    # Force a directed 3-cycle and a collision at one vacant outer triple.
    checks({(i,i,0) for i in range(3)} | {(i,(i+1)%3,i+1) for i in range(3)},4,True)
    checks({t for i in range(1,6) for t in [(0,i,i),(i,0,i),(i,i,0)]},6,True)
    print(dict(counts))
