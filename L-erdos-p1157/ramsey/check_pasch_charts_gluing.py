"""Local exact tests of the punctured Pasch constraints. No imported packages."""
from collections import Counter
from itertools import permutations, product, combinations


def invert(f):
    return tuple(f.index(i) for i in range(len(f)))


def transitions(q, fields):
    identity = tuple(range(q))
    out = {(0,i):identity for i in (1,2,3)}
    out.update(dict(zip([(1,2),(1,3),(2,3)],fields)))
    out.update({(j,i):invert(f) for (i,j),f in out.items()})
    return out


def split(k, c, phi, i, j):
    """Vertex i uses its own chart on every edge. Try every split at ij."""
    r,s = [a for a in range(4) if a!=i and a!=j]
    for v in range(1,k):
        for x in range(1,k):
            a = c[r]^v^phi[i,r][x]
            if not a:
                continue
            for y in range(1,k):
                b = c[s]^phi[r,s][v]^phi[i,s][y]
                z = c[i]^x^y
                if b and z:
                    w = c[j]^phi[r,j][a]^phi[s,j][b]
                    if w and phi[i,j][z]!=w:
                        return i,j,v,x,y
    return None


def first_split(k,c,phi):
    for i,j in combinations(range(4),2):
        bad = split(k,c,phi,i,j)
        if bad:
            return bad
    return None


def four():
    p = [(0,)+s for s in permutations(range(1,4))]
    counts = Counter()
    reps = {}
    for fields in product(p,repeat=3):
        phi = transitions(4,fields)
        for c in product(range(1,4),repeat=4):
            w = first_split(4,c,phi)
            test = all(t==p[0] for t in fields), c[0]^c[1]^c[2]^c[3]==0
            assert (w is None)==all(test)
            counts[bool(w),test]+=1
            if not w:
                reps.setdefault(test,(fields,c))
    print("order 4",counts,reps)


def t_d(d):
    return tuple(x if x in (0,d) else x^d for x in range(8))


def linear(p):
    return all(p[i]^p[j]==p[i^j] for i,j in product(range(len(p)),repeat=2))


def eight():
    # Normalization by left composition with GL(3,2) only.
    zero_fixing=[(0,)+s for s in permutations(range(1,8))]
    norm=[p for p in zero_fixing if p[:3]==(0,1,2) and
          (p[3]==4 or (p[3]==3 and p[4]==4))]
    assert len(norm)==30
    counts=Counter()
    for p in norm:
        for f in zero_fixing:
            valid = []
            for z in range(8):
                xs = [x for x in range(1,8) if x!=z]
                # At most one further exception, f(x)=t, so two of three agree.
                u,v,w = (p[x^z]^f[x] for x in xs[:3])
                t = u if u==v else w
                if all(t==f[x] or p[x^z]==f[x]^t for x in xs):
                    valid.append((z,t))
            if len(valid)>=6:
                assert len(valid)==8 and linear(f)
                if f==p:
                    counts['linear']+=1
                else:
                    dirs=[d for d in range(1,8) if all(p[x]==f[t_d(d)[x]] for x in range(8))]
                    assert len(dirs)==1
                    d,=dirs
                    assert valid==[(z,f[z^d]) for z in range(8)]
                    counts['exception']+=1
            else:
                counts['rejected']+=1
    print("order 8",counts)
    phi={(i,j):t_d(1) for i,j in permutations(range(4),2)}
    no_split=[c for c in product(range(1,8),repeat=4) if first_split(8,c,phi) is None]
    assert not no_split
    print("exceptional, surviving constant lists",len(no_split),no_split[:4])


if __name__=="__main__":
    four()
    eight()
