"""Integer checks for rectangle-residuals. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random


def case(rnd, n):
    I = list(range(n))
    xs, ys, zs = (rnd.sample(I, n) for _ in range(3))
    E = {(x,j,zs[(xs[x]+ys[j]) % n]) for x,j in product(I,repeat=2)
         if rnd.randrange(9) < 6}
    P = {(x,j):u for x,j,u in E}
    T = {(j,u):x for x,j,u in E}
    L = {(x,u):j for x,j,u in E}
    S = {j for j in I if rnd.randrange(6) < 5}
    assert len(E) == len(T) == len(L) == len(P)

    def g(p,u):
        return 2*int((p,u) in L)-1

    def h(e,u):
        return 2*int((e,u) in T)-1

    # An arbitrary unbounded test. All flip costs are retained.
    U = {(p,u): rnd.randint(-4,4)+g(p,u) for p,u in product(I,repeat=2)}
    D = {(p,u): g(p,u)-U[p,u] for p,u in U}
    full = []
    for j,o in product(S,repeat=2):
        J = [u for u in I if (j,u) in T and (o,u) in T]
        for u,v in product(J, repeat=2):
            full.append((j,o,u,v,T[j,u],T[j,v],T[o,u],T[o,v]))
    sel = [b for b in full if rnd.randrange(6)]
    assert len(full) == sum(sum((j,u) in T and (o,u) in T for u in I)**2
                            for j,o in product(S,repeat=2))
    q = Counter((x,a,y,r) for j,o,u,v,x,a,y,r in sel)
    W = Counter((y,r) for j,o,u,v,x,a,y,r in sel)
    weighted = balance = charge = signed = mixed = filtered = 0
    star = Counter()
    swap = Counter()
    flips = Counter()
    trips = Counter()
    step = [set() for _ in range(5)]
    w = set()
    for j,o,u,v,x,a,y,r in sel:
        assert (x,y,r,v) not in w
        w.add((x,y,r,v))
        star[x,y,v] += 1
        trips[x,o,r,a] += 1
        assert L[x,P[y,o]] == j and T[j,P[r,o]] == a
        for e in S:
            if (y,e) not in P:
                continue
            z = P[y,e]
            filtered += U[r,z]**2
            if (r,e) in P:
                step[0].add((r,y,z,j,o))
                if (e,v) in T:
                    step[1].add((r,y,e,o,j))
                    if (e,u) not in T:
                        step[2].add((r,o,y,e,j))
                        if (x,e) in P:
                            step[3].add((r,y,o,j,e))
                            if (a,e) in P:
                                step[4].add((o,y,j,v,e))
            if (x,e) not in P:
                continue
            c = P[x,e]
            p1, p2 = U[a,c], U[r,z]
            hv = h(e,v)
            weighted += p1*p2
            balance += hv*p2*p2
            charge += hv*D[r,z]*p2
            signed += (p1-hv*p2)**2
            assert (p1-hv*p2)**2 == (
                2*int(hv == 1)*(p1-p2)**2 - hv*(p1*p1+p2*p2)+2*p1*p2)
            if (e,v) in T:
                swap[x,v,j,e] += 1
                common = U[T[e,v],u]
                assert p1-p2 == (p1+common)-(p2+common)
                assert p1 == U[T[j,v],P[x,e]] and p2 == U[T[o,v],P[y,e]]
            if (a,e) in P and (r,e) in P:
                flips[x,a,e] += 1
                p3, p4 = U[x,P[a,e]], U[y,P[r,e]]
                hu = h(e,u)
                # Compare the signed equation on both column orders.
                assert (hu-hv)*p2 == ((p1-hv*p2)+(p3-hu*p4) -
                                      (p1+p3)+hu*(p2+p4))
                if hu != hv:
                    mixed += p2*p2
                    assert p2*p2 <= ((p1-hv*p2)**2+(p3-hu*p4)**2+
                                     (p1+p3)**2+(p2+p4)**2)
    assert max(star.values(), default=0) <= n
    assert max(trips.values(), default=0) <= 1
    assert max(swap.values(), default=0) <= n
    assert max(flips.values(), default=0) <= n**2
    assert max(q.values(), default=0) <= n
    assert max(W.values(), default=0) <= n*n and len(w) == len(sel)
    assert len(step[0]) >= len(step[1]) >= len(step[2]) >= len(step[3]) >= len(step[4])
    assert filtered == sum(c*U[r,z]**2 for (y,r),c in W.items() for z in I
                           if L.get((y,z)) in S)
    assert weighted == sum(c*U[a,P[x,e]]*U[r,P[y,e]]
                           for (x,a,y,r),c in q.items() for e in S
                           if (x,e) in P and (y,e) in P)
    bal2 = ch2 = 0
    for x,y,r in set(key[:3] for key in w):
        for e in S:
            if (x,e) not in P or (y,e) not in P:
                continue
            C = sum(h(e,v) for v in I if (x,y,r,v) in w)
            z = P[y,e]
            bal2 += C*U[r,z]**2
            ch2 += C*U[r,z]*g(r,z)
    assert bal2 == balance and ch2 == balance+charge
    return (len(sel),len(q),sum(swap.values()),sum(flips.values()),
            int(bool(weighted)),int(bool(charge)),int(bool(signed)),
            int(bool(mixed))) + tuple(map(len,step))


def pairs(rnd,n):
    I = list(range(n))
    xs, ys, zs = (rnd.sample(I, n) for _ in range(3))
    E = {(x,j,zs[(xs[x]+ys[j]) % n]) for x,j in product(I,repeat=2)
         if rnd.randrange(9) < 6}
    D = {(j,e) for j,e in product(I,repeat=2) if rnd.randrange(7) < 4}
    d = {(j,o): sum((j,e) in D and (o,e) in D for e in I)
         for j,o in product(I,repeat=2)}
    counts = Counter()
    for dual in (False,True):
        T = {(j,u):x for x,j,u in E}
        P = {(x,j):u for x,j,u in E}
        L = {(x,u):j for x,j,u in E}
        seen = [set() for _ in I]
        high = {}
        for j,o in product(I,repeat=2):
            J = [u for u in I if (j,u) in T and (o,u) in T]
            for u,v in product(J, repeat=2):
                key = (T[j,u],T[j,v],T[o,u],T[o,v])
                for e in I:
                    if (j,e) in D and (o,e) in D:
                        seen[e].add(key)
                if 3*d[j,o] >= n:
                    high[key] = (j,o,u,v)
        marks = [set() for _ in range(4)]
        atoms = [set() for _ in range(3)]
        for (x,a,y,r),(j,o,u,v) in high.items():
            assert L[x,P[y,o]] == j and T[j,P[r,o]] == a
            for index,key in enumerate([(x,y,r,a),(x,o,r,a),(x,o,y,a)]):
                assert key not in atoms[index]
                atoms[index].add(key)
            for e in I:
                if (j,e) not in D or (o,e) not in D:
                    continue
                def unique(i,key):
                    assert key not in marks[i]
                    marks[i].add(key)
                unique(0,(j,o,u,v,e))
                if (e,v) in T:
                    unique(1,(o,v,j,u,e))
                    if (x,e) in P:
                        unique(2,(j,v,o,u,e))
                        if (y,e) in P:
                            unique(3,(x,y,r,o,P[x,e]))
                            assert L[x,P[x,e]] == e
        counts[0] += len(high)
        for i,m in enumerate(marks):
            counts[i+1] += len(m)
        counts[5] += sum(map(len,seen))
        E = {(z,j,x) for x,j,z in E}
    assert 3*counts[5] <= 3*n*counts[0]+2*n**5
    return tuple(counts[i] for i in range(6))


if __name__ == "__main__":
    rnd = Random(1157263)
    cases = [case(rnd,n) for n in range(3,12) for _ in range(9)]
    totals = list(map(sum,zip(*cases)))
    print("Boards, rectangles, tuples, swaps, flips:",len(cases),*totals[:4])
    print("Nonzero tests: pairing, head charge, signed cost, mixed cost:",*totals[4:8])
    print("Five insertion counts with the row threshold omitted:",*totals[8:])

# Separate seed for the directed neighbourhood checks.
    rng = Random(22631157)
    data = [pairs(rng,n) for n in range(3,12) for _ in range(9)]
    print("Both orientations: high tuples, initial and three marked masses, support sum:",
          *map(sum,zip(*data)))
