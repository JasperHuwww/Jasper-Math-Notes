"""Search candidate changes of variables for two real paths.
Positive hits require separate checks of denominators, masks and insertion order.
"""
from functools import lru_cache
from itertools import combinations

base = "xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV".split()
marks = "xo ot dt et jv kV jU Ri".split()
facets = "Yjw aiV cku rlQ How aoA hlw".split()


def search(cells, other, target, verbose=True):
    # Discard leaf names, keeping their required two-coordinate predicates.
    cells = cells[:]
    other = other[:]
    while True:
        used = ''.join(cells+other)+target
        remove = next((v for v in used if used.count(v)==1
                       and any(v in c for c in cells)), None)
        if remove is None:
            break
        c = next(c for c in cells if remove in c)
        cells.remove(c)
        other.append(c.replace(remove,''))
    vertices = sorted(set(''.join(cells+other)+target))
    code = {v: 1 << i for i,v in enumerate(vertices)}
    encode = lambda a: sum(code[v] for v in set(a))
    triples = [encode(c) for c in cells]
    allbits = encode(vertices)
    masks = [encode(c) for c in cells+other]
    assert len(vertices)-len(cells) == 7

    @lru_cache(maxsize=250000)
    def close(start):
        seen = start
        while True:
            prev = seen
            rem = allbits ^ seen
            for edge in triples:
                a = edge & rem
                if a & (a-1) == 0:
                    seen |= edge
            if prev == seen:
                return seen

    for test, output in [target, target[::-1]]:
        pool = [v for v in vertices if v not in (test,output)]
        positions = hits = 0
        near = set()
        for basis in combinations(pool,6):
            pos = encode(basis)
            full = pos | code[test]
            if close(full) != allbits:
                continue
            region = close(pos)
            if not (region & code[output]):
                continue
            positions += 1
            views = [region]
            for a in basis:
                face = full ^ code[a]
                if close(face | code[output]) == allbits:
                    views.append(close(face))
            fail = tuple(c for c, mask in zip(cells+other, masks)
                         if not any((v & mask) == mask for v in views))
            if len(fail)==1:
                near.add(fail[0])
            if not fail:
                hits += 1
                if verbose and hits <= 2:
                    print('hit', test,output, ''.join(basis),
                          [''.join(v for v in vertices if code[v]&view)
                           for view in views])
        if verbose:
            print('test',test,'out',output,'count',positions,'hits',hits,'near',sorted(near))
        if hits:
            return True
    return False


if __name__ == '__main__':
    search(base+facets,marks+"Yd dU ye eu ak jQ".split(),'ci')
    search(base+facets,marks+"Rd dU ye eu ak ci".split(),'jQ')

