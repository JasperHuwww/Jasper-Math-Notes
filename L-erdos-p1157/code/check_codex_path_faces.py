"""Dependency certificates for moving-glue insertions on the two paths."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache

CORE = "xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV".split()
CELLS = CORE + "cku aiV rlQ ciP Jjv KkV IjQ".split()
# Marks after the insertions of coloured-paths, including its new final test.
MARKS = "xo ot dt et Yj eu dU jU Ri ye Rd ak".split()
KEYS = "xtjkoil"
OPTIONS = ["Yd dZ", "Kd dV", "re ev", "Je ev", "Jl lv",
           "yk kz", "co oP", "cl lP", "Io oQ", "Ik kQ"]
TARGETS = list(dict.fromkeys(" ".join(OPTIONS).split()))


def closure(keys, cells):
    seen = set(keys)
    while True:
        old = len(seen)
        for tri in cells:
            if len(set(tri)-seen) <= 1:
                seen.update(tri)
        if old == len(seen):
            return seen


def certificate(keys, test, out, predicates, cells=CELLS):
    """The output must omit test. Every face must omit test or one
    coordinate interchangeable with output. Also check one derivation
    working for all the faces, so varying witnesses cannot disagree."""
    assert test in keys and len(set(keys))==len(keys)==7
    free = set(keys)-{test}
    assert out in closure(free,cells)
    assert set(KEYS)<=closure(keys,cells)
    assert set(keys)<=closure(KEYS,cells)
    swappable = {w for w in free if w in closure(set(keys)-{w,test}|{out},cells)}
    assert swappable
    origins = {x:{x} for x in keys}
    missing = list(cells)
    while missing:
        old = len(missing)
        for tri in missing[:]:
            if len(set(tri)-origins.keys())==1:
                new, = set(tri)-origins.keys()
                p,q = set(tri)-{new}
                origins[new] = origins[p]|origins[q]
                missing.remove(tri)
        assert len(missing)<old
    assert test not in origins[out]
    support = {}
    for pred in list(cells)+list(predicates):
        deps = set.union(*(origins[x] for x in pred))
        support[pred] = sorted((swappable|{test})-deps)
        assert support[pred], (pred, keys, swappable, deps)
    return support


def last():
    fixed = "ckt"
    keys = fixed+"ozRj"
    cells = CELLS[:-1]
    cert = certificate(keys,"j","Q",MARKS,cells)
    for r in "ozR":
        assert r in closure(set(keys)-{r,"j"}|{"Q"},cells)
    # Last two comparisons use free labels and the row T_j Q.
    for known in ("jowIikl","jkuIilo"):
        assert set(KEYS)<=closure(known,CELLS+["Yjw"])
    return len(cert)


def localized():
    # Path comparisons used in angular-rectangles, with the original free slots.
    # The vertices at the ends of the segment are joined by two cells of
    # a single symbol. Check the n^4 completion by naming four extra keys.
    positions = [("xju","you","tikl"), ("xkU","YoU","tijl"),
                 ("xju","cku","toil"), ("rov","Jjv","xikl"),
                 ("RoV","KkV","xijl"), ("RoV","aiV","xjkl"),
                 ("rlQ","IjQ","xiko")]
    radius = {"x":1, "r":4, "R":4}
    for l,r,extra in positions:
        assert l in CELLS and r in CELLS and l[2]==r[2]
        given = l[1:]+r[1]+extra
        assert len(set(given))==len(given)==7
        assert set(KEYS)<=closure(given,CELLS), (l,r,given)
        radius[r[0]] = radius[l[0]]+3
    tests = "rJJIIccyKY"
    meetings = "xyraR"
    assert max(radius[x] for x in tests+meetings)<10
    return len(positions), len(tests), len(meetings)


def partial():
    # One order of insertions with three of the ten activations.
    steps = (("kQ","Vdiklox","k","Q"), ("Kd","QUdilox","d","K"),
             ("dZ","RUVdlxy","d","Z"))
    prev = []
    total = 0
    for t,basis,test,out in steps:
        assert set(t)=={test,out}
        total+=len(certificate(basis,test,out,MARKS+prev))
        prev.append(t)
    return total


if __name__=="__main__":
    print("Final insertion checks:",last())
    print("Localized loads / test rows / meeting rows:",localized())
    print("Additional face checks:",partial())

def search():
    # Bitmasks for views in a single acyclic derivation. A generator
    # occurring exactly once can be recovered by tracing its unique path.
    vertices = sorted(set(''.join(CELLS)))
    def indices(s):
        return tuple(vertices.index(x) for x in s)
    cells = [indices(t) for t in CELLS]
    marks = [indices(t) for t in MARKS]
    tests = [indices(t) for t in TARGETS]
    byview = [dict() for _ in tests]
    caps = (1<<len(tests))-1
    visited = 0
    for basis in combinations(range(len(vertices)),7):
        dep = [0]*len(vertices)
        dup = dep[:]
        for j,k in enumerate(basis):
            dep[k] = 1<<j
        todo = cells
        while todo:
            wait = []
            for a,b,c in todo:
                if dep[a] and dep[b]:
                    pass
                elif dep[b] and dep[c]:
                    a,b,c = b,c,a
                elif dep[a] and dep[c]:
                    a,b,c = a,c,b
                else:
                    wait.append((a,b,c))
                    continue
                if dep[c]:
                    wait = todo
                    break
                dep[c] = dep[a]|dep[b]
                dup[c] = dup[a]|dup[b]|(dep[a]&dep[b])
            if len(wait)==len(todo):
                break
            todo = wait
        if todo:
            continue
        visited += 1
        views = {dep[x]|dep[y]|dep[z] for x,y,z in cells}
        views.update(dep[x]|dep[y] for x,y in marks)
        for pos,(p,q) in enumerate(tests):
            for x,y in [(p,q),(q,p)]:
                if y not in basis or dep[x]&dep[y]:
                    continue
                req = (dep[x]&~dup[x])|dep[y]
                if any((v&req)==req for v in views):
                    continue
                ok = sum(1<<j for j,(a,b) in enumerate(tests)
                         if (dep[a]|dep[b])&req != req)
                if any(ok&v==ok for v in byview[pos]):
                    continue
                byview[pos] = {v:w for v,w in byview[pos].items() if v&ok!=v}
                byview[pos][ok] = (''.join(vertices[i] for i in basis),
                                   vertices[y],vertices[x])
    print("Recovering bases:",visited)
    for t,vs in zip(TARGETS,byview):
        print(t,[(k," ".join(r for j,r in enumerate(TARGETS)
                           if not v>>j&1)) for v,k in vs.items()])
    @lru_cache(None)
    def solve(bits):
        if not bits:
            return []
        for j,t in enumerate(TARGETS):
            if bits>>j&1:
                sub = bits^(1<<j)
                for v,k in byview[j].items():
                    if v&sub == sub:
                        route = solve(sub)
                        if route is not None:
                            return route+[(t,k)]
        return None
    opts = [set(TARGETS.index(y) for y in x.split()) for x in OPTIONS]
    for size in range(len(opts),0,-1):
        for chosen in combinations(range(len(opts)),size):
            for idx in product(*(opts[i] for i in chosen)):
                bits = sum(1<<i for i in set(idx))
                route = solve(bits)
                if route is not None:
                    print("Tests:",size,chosen,route)
                    prev = []
                    for t,(key,test,out) in route:
                        certificate(key,test,out,MARKS+prev)
                        prev.append(t)
                    return route


if __name__=="__main__":
    import sys
    if "--search" in sys.argv:
        search()
