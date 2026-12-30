"""Independent finite bookkeeping for the two marked paths; no external inputs."""
from collections import Counter
from itertools import product
from random import Random


def symbolic_checks():
    # Capitals denote extra vertices. The endpoint symbol names here are
    # T=t, U=u, W=u', Z=z, B=z', V=v, D=v' in the note.
    edges = [
        "xjU", "yoU", "yiZ", "xdZ", "riT", "roV",
        "xkW", "poW", "plB", "xeB", "slT", "soD",
        "bdT", "ceT", "ddW", "eeU", "pjQ", "aiD", "fkD",
        "gkU", "rlR", "akS", "hlQ",
    ]
    # p and s are y' and r'. gkU and rlR may need nondefault branches.
    graph, branches = {}, {}
    for x, b, t in edges:
        assert (x, b) not in graph and (t, b) not in graph
        graph[x, b] = t
        graph[t, b] = x
        branches[x, b] = branches[t, b] = int(x+b+t in ("gkU", "rlR"))

    def trace(x, word):
        for b in word:
            x = graph[x, b]
        return x

    assert trace("x", "joi") == trace("x", "d")
    assert trace("x", "kol") == trace("x", "e")
    assert trace("T", "lok") == "f"
    missing = {("W", "j"), ("s", "i")}

    def prescribed(p, b, reset):
        return branches[p, b] == int(reset and b in "lk")

    def sufficient(p, b, c, reset):
        # Do not infer the status of an unlisted edge.
        for first, last in ((b,c), (c,b)):
            if (p, first) not in graph or not prescribed(p, first, reset):
                continue
            q = graph[p, first]
            if (p, last) in graph:
                if prescribed(p, last, reset) or (q, last) in graph:
                    return True
            if (p, last) in missing and (q, last) in graph and prescribed(q, last, reset):
                return True
        return False

    count = 0

    def sequence(start, specs, reset):
        nonlocal count
        word = start
        sign = 1
        for offset, side, expected in specs:
            b,c = word[offset:offset+2]
            if side == "p":
                p = trace("T", word[:offset])
            else:
                p = trace("x", word[offset+2:][::-1])
            assert p == expected and sufficient(p,b,c,reset), (word, p,b,c,reset)
            word = word[:offset] + c+b + word[offset+2:]
            sign *= -1
            count += 1
        return sign, word.replace("oo", "")

    assert sequence("de", [(0,"s","x")],False) == (-1,"ed")
    assert sequence("dlok", [(0,"p","T"),(1,"s","W"),(2,"s","x")],False) == (-1,"lokd")
    assert sequence("eioj", [(0,"p","T"),(1,"s","U"),(2,"s","x")],False) == (-1,"ioje")
    assert sequence("iojlok", [(2,"s","p"),(1,"p","r"),(3,"s","W")],True) == (-1,"iljk")
    assert sequence("lokioj", [(2,"p","D"),(1,"p","s"),(3,"s","U")],True) == (-1,"likj")
    assert sequence("iljk", [(0,"p","T"),(2,"s","x")],True) == (1,"likj")
    assert count == 15
    # Variant without a branch reset. Use the actual opposite crosses at
    # two swaps, including the two extra flipped edges oQ and ao.
    for left, right, pair in [("r", "Q", "ol"), ("a", "U", "ko")]:
        for endpoint in (left, right):
            for b in pair:
                assert (endpoint, b) in graph or (endpoint,b) in {("Q","o"),("a","o")}
    assert trace("T", "loi") == "a" and trace("x","j") == "U"
    assert sequence("loiokj", [(1,"p","s")],False) == (-1,"likj")
    return count - 1


def counts(n, rng, cutoff, stats):
    rn = range(n)
    rows, cols, vals = [rng.sample(range(n), n) for _ in range(3)]
    p = {}
    for x,b in product(rn, repeat=2):
        if rng.randrange(10) < cutoff:
            p[x,b] = vals[(rows[x]+cols[b]) % n]
    # Marked table is p. Its host also contains some independent entries.
    host = {(x,b): vals[(rows[x]+cols[b]) % n] for x,b in product(rn,repeat=2)
            if (x,b) in p or rng.randrange(2)}
    t0 = {(b,u): x for (x,b),u in p.items()}
    head = {(x,u): b for (x,b),u in p.items()}
    inv = {(b,u): x for (x,b),u in host.items()}
    laws = [Counter() for _ in range(4)]
    for x,o,t in product(rn,repeat=3):
        if (x,o) not in p or (o,t) not in t0:
            continue
        paths = {}
        for j,i in product(rn,repeat=2):
            u = p.get((x,j))
            y = t0.get((o,u))
            z = p.get((y,i))
            d = head.get((x,z))
            r = t0.get((i,t))
            v = p.get((r,o))
            if (d,t) in t0 and (j,v) in t0:
                paths[j,i] = y,r,u,v,d,z
                assert head[x,p[y,i]] == d
        stats["paths"] += len(paths)
        assert len({(y,r) for y,r,*rest in paths.values()}) == len(paths)
        for j in rn:
            values = [rec[4] for (j0,i),rec in paths.items() if j == j0]
            assert len(values) == len(set(values))
        for (j,i),(k,l) in product(paths,repeat=2):
            y,r,u,v,d,z = paths[j,i]
            y1,r1,u1,v1,e,z1 = paths[k,l]
            for a, record in zip(laws, [(d,e),(d,l,k),(e,i,j),(i,j,l,k)]):
                a[(x,t,o) + record] += 1
            stats["pairs"] += 1
            if not ((y1,j) in p and (i,v1) in t0 and (d,u1) in t0 and (e,u) in t0):
                continue
            stats["crossed"] += 1
            # Reconstruct the other variables from the three changes of coordinates.
            assert head[x,p[y1,o]] == k and head[r1,t] == l
            assert head[t0[o,v1],t] == l and t0[o,p[x,k]] == y1
            assert t0[i,v1] == inv[i,v1] and head[t0[o,v1],t] == l
            if (j,u1) in inv or (r1,i) in host or (t0[i,v1],k) not in host:
                continue
            stats["signed"] += 1
            w = p[y1,j]
            # Charge any missing conclusion explicitly to its flip error.
            err1 = int(((k,u) in inv) == ((j,u1) in inv))
            err2 = int(((r,l) in host) == ((r1,i) in host))
            err3 = int(((e,u) in inv) == ((j,z1) in inv))
            err4 = int(((l,w) in inv) == ((j,z1) in inv))
            assert int((k,u) not in inv) + int((r,l) not in host) + int((l,w) not in inv) <= err1+err2+err3+err4
    for a,bound in zip(laws,(n*n,n,n,1)):
        assert max(a.values(),default=0) <= bound
    stats["hosts"] += 1


def main():
    rng = Random(19731025)
    stats = Counter(swaps=symbolic_checks())
    for n in (3,4,5,6,7):
        for cutoff in (4,5,6,7,8,8,8,9,9):
            counts(n,rng,cutoff,stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
