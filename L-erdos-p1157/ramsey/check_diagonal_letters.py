"""Finite identities for diagonal-letters.md and binary-cubic.md §9."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(1157888)


def op(x, y):
    return x ^ y if x != y else x


def parity(z):
    return (-1)**bin(z).count("1")


def check_local(a):
    alphabet = range(1, a+1)
    pairs = list(permutations(alphabet, 2))
    transitions = Counter()
    U = {v for v in alphabet if rng.randrange(2)}
    for x, y in pairs:
        move = Counter()
        z = x ^ y
        for u in alphabet:
            v = op(x, op(u, y))
            if y == u:
                assert v == z
                transitions[x,y,u,v] += (y in U)
            elif x == v:
                assert u == z
                transitions[u,v,x,y] -= (x in U)
            else:
                move[u,v] += 1
        prediction = Counter({(u, u^z): 1 for u in alphabet if u != z})
        prediction[y,x] -= 1
        assert move == +prediction and sum(move.values()) == a-2
    assert not any(transitions.values())
    return a*(a-1)*a


def check_pins(a):
    n = a+1
    # Fresh weighted Fourier average, including the collision extension.
    count = 0
    for _ in range(32):
        omega = [rng.randint(-5,5) for _ in range(n)]
        left = [rng.randint(-2,2) for _ in range(n)]
        right = [rng.randint(-2,2) for _ in range(n)]
        def hat(f, t):
            return sum(parity(t & z)*f[z] for z in range(n))
        for e in range(n):
            raw = sum(left[p]*right[q]*omega[p ^ q ^ e]
                      for p,q in product(range(n),repeat=2))
            dual = sum(hat(left,t)*hat(right,t)*hat(omega,t)*parity(t & e)
                       for t in range(n))
            assert raw*n == dual
            count += 1
    return count


def check_six():
    rows = [(0,0,0), (1,1,1)]
    columns = [(0,1,2), (1,2,0), (2,0,1)]
    for x,y in product(rows,columns):
        equal = [a for a,b in zip(x,y) if a == b]
        assert len(equal) == 1 and equal[0] in (0,1)
    tests = []
    for j,k in combinations(range(3),2):
        for a,b in ((j,k),(k,j)):
            if all((1+u-v)%3 == 0 for u,v in zip(columns[a],columns[b])):
                tests.append((a,b))
                break
    assert len(tests) == 3
    for bits in product((-1,1), repeat=6):
        outcomes = [bits[a]*bits[a+3]*bits[b]*bits[b+3] for a,b in tests]
        assert outcomes.count(-1) in (0,2)
    for a in (3,7,15):
        # The allowed set can be sum-free.
        U = list(range(1,a+1,2))
        for x,y in permutations(U,2):
            phi = x,y,x^y
            for j,k in tests:
                for u,v in zip(columns[j],columns[k]):
                    assert op(phi[1],phi[u]) == op(phi[0],phi[v])
    return len(tests), 2**6


def check_signs():
    count = 0
    for signs in product((-1,0,1), repeat=4):
        a,b,c,d = signs
        event = abs(a*b*c*d)
        plus = (b == c == 1) and a == d and a != 0
        minus = (b == c == -1) and a == d and a != 0
        assert 4*(plus-minus) == (b*abs(c)+abs(b)*c)*(abs(a*d)+a*d)
        if event:
            assert a*d+b*c == 2*(int(a==d and b==c)-int(a!=d and b!=c))
        count += 1
    return count


if __name__ == "__main__":
    print("local subtraction, adjoints", {a:check_local(a) for a in (3,7,15,31)})
    print("weighted Fourier", sum(check_pins(a) for a in (3,7,15,31)))
    print("six cells", check_six())
    print("signed deletion identities", check_signs())



def check_injections(r, D):
    small, large = (1 << r)-1, (1 << D)-1
    H = [x for x in range(1,small+1) if x & 1]
    subspaces, pairs, singleton = Counter(), Counter(), Counter()
    for basis in permutations(range(1,large+1),r):
        phi = [0]
        for b in basis:
            phi += [x ^ b for x in phi]
        if len(set(phi)) != small+1:
            continue
        image = tuple(sorted(phi[x] for x in H))
        subspaces[image] += 1
        singleton[image,phi[1]] += 1
        pairs[phi[1],phi[2]] += 1
    assert len(set(subspaces.values())) == 1
    assert len(set(singleton.values())) == 1
    assert len(pairs) == large*(large-1)
    assert len(set(pairs.values())) == 1
    for A in subspaces:
        assert len(A) == len(H) and 0 not in A
        assert all((x^y^z) in A for x,y,z in product(A,repeat=3))
    # A packing may cover an arbitrary portion. Check the first marginal
    # weighted by the good-index indicator, without conditioning other indices.
    for _ in range(25):
        chosen = {v for v in range(1,large+1) if rng.randrange(3)}
        covered = set()
        packing = set()
        for A in subspaces:
            if set(A) <= chosen-covered:
                packing.add(A)
                covered.update(A)
        marks = {v for v in range(1,large+1) if rng.randrange(2)}
        good_mark = sum(n for (A,z),n in singleton.items() if A in packing
                        and z in marks)
        assert good_mark*len(H)*len(subspaces) == len(covered & marks)*sum(singleton.values())
    return r,D,len(subspaces),sum(subspaces.values())


if __name__ == "__main__":
    print("affine maps", [check_injections(r,D) for r,D in
                          [(2,3),(2,4),(3,3),(3,4),(3,5),(4,4)]])

