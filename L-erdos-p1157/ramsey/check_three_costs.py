"""Exact ranks, amplitudes and private integral Heisenberg tests for parallel substitutions."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from check_ladder_lengths import split, piece, rank
from check_shared_pin import raw, tables
from check_prism_pages import norm2

stats = Counter()
one = (0,0,0)


def mul(*args):
    a,b,c = one
    for u,v,w in args:
        a,b,c = a+u,b+v,c+w+a*v
    return a,b,c


def inv(g):
    a,b,c = g
    return -a,-b,a*b-c


def grid():
    return [edge for h in '12' for edge in (
        ('a'+h,'b'+h,'c'+h),('d'+h,'e'+h,'f'+h),
        ('x','b'+h,'f'+h),('d'+h,'y','c'+h),('a'+h,'e'+h,'z'))]


def substitution(slot, seq, prefix):
    rows = [slot]
    val = {}
    witness = None
    for j,key in enumerate(seq):
        rel = grid() if key == 'I' else piece(key)
        names = dict(zip(rel[0],rows[0]))
        for v in set(sum(rel,())):
            names.setdefault(v, prefix+str(j)+'_'+v)
        repl = [tuple(names[v] for v in e) for e in rel[1:]]
        rows = repl+rows[1:]
        if key == 'I' and j == len(seq)-1:
            e,b = (1,0,0),(0,1,0)
            a,d = inv(e),mul(b,inv(e))
            c,f = mul(inv(b),e),inv(b)
            y = mul(e,inv(b),inv(e),b)
            val = {names[k]:v for k,v in zip(('e2','b2','a2','d2','c2','f2','y'),
                                              (e,b,a,d,c,f,y))}
            witness = repl[2]
            assert y == (0,0,-1)
            assert all(mul(inv(g),y,g) == y for g in product(range(-1,2),repeat=3))
    return rows, val, witness


def schedule(h, kind):
    out = []
    if kind != 2:
        out.append(10 if kind == 0 else 'I')
        h -= 8
    if h == 8:
        out.append('I')
    elif h >= 20 and h%4 == 0:
        out += [12,h-8]
    else:
        out.append(h+2)
    return out[::-1]


def initial(l, two=False, pairs=1):
    if l == 7:
        initial_rows = split('x','s','A')
        # Cutting the s endpoint leaves the x tip in the seven-slot proof.
        owner = initial_rows.pop(4)
        extras = [owner,('x','p',owner[2]),('x',owner[1],'w')]
        return initial_rows, extras[:pairs], ('x',owner[1],owner[2])
    old = [('x','y','z')]+split('x','s','A')
    if l == 9:
        return old,([('s','y','w')] if two else [('s','p','z'),('s','y','w')]),('s','y','z')
    old += [(b,a,c) for a,b,c in split('y','t','B')]
    return old,[('s','p','z'),('u','t','z'),('s','t','w')],('s','t','z')


def projection(rows,target):
    # Initially all nonboundary names used by proofs occur twice.
    counts = Counter(sum(rows,()))
    assert all(v in counts for v in target)
    assert all(n == (1 if v in target else 2) for v,n in counts.items())
    signs = {rows[0]:1}
    todo = [rows[0]]
    bip = True
    pairs = {}
    for e in rows:
        for v in e:
            pairs.setdefault(v,[]).append(e)
    while todo:
        e = todo.pop()
        for v in e:
            for f in pairs[v]:
                if f == e:
                    continue
                if f in signs:
                    bip &= signs[f] != signs[e]
                else:
                    signs[f] = -signs[e]
                    todo.append(f)
    assert len(signs) == len(rows)
    if bip:
        assert len({signs[pairs[v][0]] for v in target}) == 1
    return bip


def check(l, costs, two=False, pairs=1):
    old,owners,target = initial(l,two,pairs)
    slot = old.pop(1)
    runs, val, distinguished = [], {}, None
    for kind,L in enumerate(costs):
        extra,values,hit = substitution(slot,schedule(L-l,kind),'K'+str(kind))
        assert len(extra) == 1+L-l
        assert projection(old+extra,target) == (kind != 0)
        if kind == 1:
            val,distinguished = values,hit
            assert hit is not None
        runs += extra
    all_slots = old+owners+runs
    assert target not in all_slots and slot not in all_slots
    assert all(len(set(e)&set(f)) <= 1 for e,f in combinations(all_slots,2))
    assert sum(len(set(e)&set(target)) == 2 for e in all_slots) == (pairs if l == 7 else 2 if two else 3)
    if val:
        assert all(val.get(v,one) == one for v in target+slot)
        for e in all_slots:
            assert mul(*(val.get(v,one) for v in e)) == ((0,0,-1) if e == distinguished else one)
        stats["central tests"] += 1
    # In each coefficient problem all differences between the admitted
    # parallel choices are dependencies. Full minor ranks bound nullity above.
    for mode in range(3):
        prime = 2 if mode == 0 else 1009
        admitted = max(0,len(costs)-mode)
        cols = all_slots if mode != 2 or not val else [e for e in all_slots if e != distinguished]
        r = rank(cols,prime)
        assert r == len(cols)-max(0,admitted-1)
        assert rank(cols+[target],prime) == r+int(admitted == 0)
        stats["rank pairs"] += 1
    stats["parallel patterns"] += 1


def two_owners(n, table):
    F = {(x,y):z for x,y,z in table}
    H,J = raw([(y,z,x) for x,y,z in table])
    cubes = sum(norm2(row) for row in H.values())
    deg = Counter(x for x,y,z in table)
    total = sum(sum(k for x,k in row.items() if (x,y) in F)**2
                for row in H.values() for y in range(n))
    count = Counter()
    for x,y,z in table:
        for s in range(n):
            if (s,y) in F:
                count[s,y,z] += J[x,s]
    assert sum(count.values()) == total
    assert n*total >= min(deg.values(),default=0)**2*sum(J.values())
    assert norm2(count) <= n*norm2(J) <= n**5*cubes
    stats["two-owner orientations"] += 1


if __name__ == "__main__":
    for length in (7,9,17):
        low = 23 if length == 7 else 33
        for num in (1,2,3):
            for costs in combinations_with_replacement(range(low,low+12,2),num):
                check(length,costs)
    for num in (1,2,3):
        for costs in combinations_with_replacement(range(25,37,2),num):
            check(9,costs,True)
    for cnt in (0,2,3):
        for num in (1,2,3):
            for costs in combinations_with_replacement(range(23,35,2),num):
                check(7,costs,pairs=cnt)
    for n,T in tables():
        for j in range(3):
            two_owners(n,[e[j:]+e[:j] for e in T])
    print(sorted(stats.items()))
