"""Finite diagnostics for six-affine-boxes.md and eight-affine-boxes.md.

All linear algebra here is over the binary field.  The proofs of the
rank inequalities are over every finite field of characteristic two.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(11571186)


def parity(x):
    return bin(x).count("1") % 2


def reduce_vector(v, basis):
    while v:
        t = basis.get(v.bit_length())
        if not t:
            break
        v ^= t
    return v


def echelon(vectors):
    basis = {}
    for v in vectors:
        u = reduce_vector(v, basis)
        if u:
            basis[u.bit_length()] = u
    return basis


def spaces(d):
    # Unique reduced row bases with pivots read from high to low.
    for k in range(d + 1):
        for piv in combinations(range(d), k):
            slots = [(i, j) for i in range(k) for j in range(piv[i]) if j not in piv]
            for mask in range(1 << len(slots)):
                rows = [1 << x for x in piv]
                for bit, (i, j) in enumerate(slots):
                    rows[i] |= ((mask >> bit) & 1) << j
                yield rows


def grid(a, b, boolean=False, shift=0, offset=0):
    cells = range(offset, offset+a+b)
    left, right = list(cells[:a]), list(cells[a:])
    return ({(i, k): ((i-offset) ^ (k-offset-a) ^ shift if boolean
                      else i+k-a-2*offset+shift) for i in left for k in right},
            [[(i, k), (i, right[-1]), (left[-1], k), (left[-1], right[-1])]
             for i in left[:-1] for k in right[:-1]])


def boolean_flows():
    count = 0
    for a, b in ((2, 2), (2, 3), (2, 4), (3, 3)):
        for rows in combinations(range(4), a):
            for cols in combinations(range(4), b):
                _, basis = grid(a, b)
                for space in spaces(len(basis)):
                    if not space:
                        continue
                    L, R = [], []
                    for v in space:
                        lr, rr = [0]*a, [0]*b
                        for z, cycle in enumerate(basis):
                            if (v >> z) & 1:
                                for i, k in cycle:
                                    t = rows[i] ^ cols[k-a]
                                    lr[i] ^= 1 << t
                                    rr[k-a] ^= 1 << t
                        L += lr
                        R += rr
                    assert len(echelon(L)) + len(echelon(R)) > len(space)
                    count += 1
    return count


def ordered_flows():
    count = 0
    for a, b in ((3, 3), (3, 4), (3, 5), (4, 3), (5, 3), (4, 4)):
        t, cycles = grid(a, b)
        width = a+b-2
        # The last coordinate of a zero-sum row is redundant.
        # For each possible containing row space, compute the dimension
        # of all flows whose rows lie in that space by direct elimination.
        for space in spaces(width):
            if not space:
                continue
            generators = [v << (width*i) for v in space for i in range(a)]
            images = [sum(1 << (width*i+t[i, k]) for i, k in cycle
                          if t[i, k] < width) for cycle in cycles]
            dim = len(cycles) - (len(echelon(generators+images))-len(generators))
            assert dim < 2*len(space), (a, b, space, dim)
            count += 1
    t, _ = grid(4, 5)
    edges = [e for e in t if 2 <= t[e] <= 5]
    assert len(edges) == 14
    assert len(edges)-len(echelon([(1 << i) | (1 << k) for i, k in edges])) == 6
    return count


def check_joint_rank(grids, R, direct=False):
    edges = {e: idx for t, _ in grids for e, idx in t.items()}
    cycles = [cycle for _, g in grids for cycle in g]
    l = 1+max(edges.values())
    b = R+l+1
    vertices = sorted(set(sum(list(edges), ())))
    rows = {i: [rng.getrandbits(R) for _ in range(b)] for i in vertices}
    # Independent tests of the coefficient rank and, for small grids,
    # of the full map from pads, potentials, and two shared lists.
    mat = []
    for cycle in cycles:
        for j in range(b):
            val = 0
            for i, k in cycle:
                val ^= (rows[i][j] | (rows[k][j] << R)) << (2*R*edges[i, k])
            mat.append(val)
    assert len(echelon(mat)) == len(mat)
    if direct:
        full = []
        for n, (i, k) in enumerate(edges):
            for h, z in enumerate([i, k]):
                for j in range(b):
                    v = rows[z][j] << (R*(2*edges[i, k]+h))
                    v ^= 1 << (2*l*R+b*n+j)
                    v ^= 1 << (2*l*R+b*(len(edges)+z)+j)
                    full.append(v)
        assert len(echelon(full)) == len(full)
    return len(mat), len(full) if direct else 0


def role_tests():
    ids = list(product((0, 3), (1, 2), (0, 3)))
    for law in range(2):
        names = ids if not law else [(a-c, 5+b-d, c+d) for a,b,c,d in product(range(2),repeat=4)]
        neg = (1,6,0) if law else (0,1,0)
        cells = Counter()
        for i,k,s in names:
            j, w = (i+s, k+s) if law else (i^s, k^s)
            if law:
                assert (w-i)%11 not in (0,1,2) and (j-k)%11 not in (0,1,2)
                assert i+w == k+j
            else:
                assert i^w == k^j and i^w in (1,2)
            cells.update([(i,j),(i,w),(k,j),(k,w)])
        assert names.count(neg) == 1
        assert all(x%2 == 0 for x in cells.values())
        print("roles, max triple multiplicity, cells", len(names), max(Counter(names).values()), len(cells))


def sampled_stars(a, b, boolean, trials):
    # Plant all columns once for each star, evaluate both actual crosses,
    # and count assignments at which neither matched box needs repair.
    idx, _ = grid(a, b, boolean)
    l = 1+max(idx.values())
    R = 12
    d = R+l
    count, valid = 0, 0
    for _ in range(trials):
        w = [rng.getrandbits(d+1) for i in range(a+b)]
        free = [[rng.getrandbits(d+1) for j in range(R)] for i in w]
        reserved = [[rng.getrandbits(d+1) for j in range(l)] for i in w]
        freq = [[(rng.getrandbits(R) << l) | (1 << t) for t in range(l)] for h in range(2)]
        chosen = rng.choice(list(idx))
        for (i,k),t in idx.items():
            r = rng.getrandbits(d+1)
            for h,z in enumerate([i,k]):
                v = w[z]^r^((h*((i,k)==chosen)) << d)
                for j in range(R):
                    if (freq[h][t] >> (j+l)) & 1:
                        v ^= free[z][j]
                reserved[z][t] = v
        mats = [u+v for u,v in zip(reserved,free)]
        proper = [len(echelon([v % (1 << d) for v in mat])) == d for mat in mats]
        for (i,k),t in idx.items():
            letter = rng.getrandbits(d) | (1 << d)
            x, xp = [rng.getrandbits(d) for h in range(2)]
            y, yp = [row ^ sum(parity(letter&v)<<z for z,v in enumerate(mats[name]))
                     for row,name in ((x,i),(xp,k))]
            p, q = freq[0][t], freq[1][t]
            sign = parity(w[i]&letter)^parity(w[k]&letter)
            sign ^= parity(x&p)^parity(yp&q)^parity(xp&q)^parity(y&p)
            assert sign == ((i,k)==chosen)
            count += 1
            valid += proper[i] and proper[k]
    return count, valid


if __name__ == "__main__":
    print("nonzero Boolean flow spaces", boolean_flows())
    print("ordered row spaces", ordered_flows())
    role_tests()
    joint = [grid(2,2,False,offset=i) for i in (0,4)]
    cases = [([grid(3,3,True)],52,False), ([grid(4,4)],100,False),
             ([grid(3,5)],88,False), (joint,25,True), ([grid(2,3,True)],24,True)]
    print("rank checks (reduced, direct)", [check_joint_rank(*params) for params in cases])
    print("actual sign tests, unrepaired", sampled_stars(4,4,True,500), sampled_stars(4,5,False,500))
