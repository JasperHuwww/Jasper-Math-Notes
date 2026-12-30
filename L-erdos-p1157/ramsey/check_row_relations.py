"""Exact integer checks of the energy, activation and both-list estimates."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157150)
counts = Counter()


def parity(x):
    return bin(x).count("1") % 2


def convolve(A, B):
    return [sum(c*B[i ^ z] for i, c in enumerate(A)) for z in range(len(A))]


def power(A, k):
    out = [1]+[0]*(len(A)-1)
    for _ in range(k):
        out = convolve(out, A)
    return out


def evaluate(A, k, kernel):
    return sum(a*b for a, b in zip(power(A, k), kernel))


def jensen():
    for _ in range(150):
        d = 2**rng.randint(1,4)
        l = rng.randint(2,7)
        m = 2*rng.randint(2,5)
        vectors = [[rng.randrange(8) for _ in range(d)] for _ in range(l)]
        A = [sum(col) for col in zip(*vectors)]
        B = [rng.randrange(5) for _ in range(d)]
        kernels = [[1]+[0]*(d-1), convolve(B,B),
                   [sum((-1)**parity(z & u) for u in range(d//2+1))**4 for z in range(d)]]
        for kernel in kernels:
            assert evaluate(A, m, kernel) <= l**(m-1)*sum(evaluate(a,m,kernel) for a in vectors)
            p = evaluate(A, m-2, kernel)
            assert all(evaluate(A, m-2, [kernel[z^shift] for z in range(d)]) <= p
                       for shift in range(d))
            counts["energy_tests"] += 1


def glued(a, m):
    # Keep integer multiplicities before dividing by the unnormalized P_{k-1} count.
    N = len(a)
    A = [a.count(i) for i in range(1 << max(a).bit_length())]
    L = power(A, m-2)[0]
    lists = [[] for _ in range(N)]
    for w in product(range(N), repeat=m):
        r = 0
        for x in w:
            r ^= a[x]
        if not r:
            lists[w[0]].append(w)
    assert sum(map(len, lists)) == power(A, m)[0] <= L*N*N
    for z, group in enumerate(lists):
        assert len(group) <= L*N
        assert all(max(Counter(t[j] for t in group).values(), default=0) <= L
                   for j in range(1,m))
    for j in range(m):
        for h in range(m):
            if j+h:
                pair = Counter()
                for group in lists:
                    s = Counter(w[j] for w in group)
                    t = Counter(w[h] for w in group)
                    for x, u in s.items():
                        for y, v in t.items():
                            pair[x,y] += u*v
                assert max(pair.values(), default=0) <= L*L*N
                counts["pair_histograms"] += 1
    counts["ordered_gluings"] += sum(len(group)**2 for group in lists)
    # Check the model parity with arbitrary repeated rows and either sign factor.
    for _ in range(100):
        group = rng.choice(lists)
        if not group:
            continue
        s, t = rng.choices(group,k=2)
        b = [rng.randrange(8) for _ in range(N)]
        row = rng.choices((0,1), k=N)
        col = rng.choices((0,1), k=N)
        def entry(x,p):
            return row[x] ^ col[p] ^ parity(a[x] & b[p])
        bits = [entry(x,p) ^ entry(p,x) for j,x in enumerate(s)
                for h,p in enumerate(t) if j+h]
        assert sum(bits) % 2 == 0 and min(bits) == 0
        counts["paired_signs"] += 1


def finite():
    for n in range(2, 13):
        for rep in range(100):
            U = rng.sample(range(n),rng.randint(1,n))
            W = set(rng.sample(range(n),rng.randint(1,n)))
            N, M = len(U), len(W)
            rows = rng.choices(range(8), k=n)
            cols = rng.choices(range(8), k=n)
            signs = rng.choices((0,1), k=n)
            phases = rng.choices((0,1), k=n)
            g = [[parity(rows[x]&cols[z]) ^ signs[x] ^ phases[z] for z in range(n)]
                 for x in range(n)]
            mistakes = 0
            active = [[] for _ in range(n)]
            degrees = Counter()
            for x, z in product(U,W):
                if rng.randrange(6) == 0:
                    g[x][z] ^= 1
                    mistakes += 1
                if rng.randrange(5) or rep%5 == 0:
                    active[(x+z)%n].append((x,z))
                    degrees[x] += 1
            epsilon = sum(g[x][u]==g[p][z] for group in active
                          for (x,z),(p,u) in product(group,repeat=2))
            A = [sum(rows[x]==r for x in U) for r in range(8)]
            for m in (4,6,8):
                P, Q = power(A,m)[0], power(A,m-2)[0]*N*N
                active_mass = sum(power([sum(rows[x]==r for x,z in group)
                                         for r in range(8)],m)[0] for group in active)
                for s in (M,n//2,min(degrees[x] for x in U)):
                    dev = sum(max(0,s-degrees[x]) for x in U)
                    # lhs root of (10) with denominator Q*n^m*N
                    D = Q*n**m*N
                    L = max(0,P*s**m*N-m*dev*Q*n**(m-1))
                    assert L*Q*n <= active_mass*D
                    assert L**2*n*N*N <= (m*m-1)*(epsilon+2*N*mistakes)*D**2
                    counts["finite_bounds"] += 1


def six():
    for dim in range(5):
        M = 1 << dim
        # Directly check all active subsets of small affine spaces.
        for n in (M, 2*M, 3*M):
            for _ in range(50):
                a = [x % M for x in range(n)]
                b = rng.choices(range(M),k=n)
                signs = rng.choices((0,1),k=n)
                phase = [signs[x] ^ parity(a[x] & b[x]) for x in range(n)]
                def model(x,p):
                    return signs[x] ^ parity(a[x] & b[p]) ^ phase[p]
                active = [x for x in range(n) if rng.randrange(3)]
                bad = sum(model(x,p) == model(p,x) for x,p in product(active,repeat=2))
                freq = [sum(a[x] == r for x in active) for r in range(M)]
                four, six_count = power(freq,4)[0], power(freq,6)[0]
                assert six_count <= 15*bad*four
                # S6/S4 >= 2 alpha^(5/2)/(1+sqrt(alpha)), squared exactly.
                size = len(active)
                assert n*six_count**2 >= size*max(0,2*size**2*four-six_count)**2
                counts["matching_tests"] += 1
        for support in product((0,1),repeat=M):
            size = sum(support)
            four, six_count = power(support,4)[0], power(support,6)[0]
            assert M*six_count**2 >= size*max(0,2*size**2*four-six_count)**2
            counts["coset_tests"] += 1
    # Rational certification of the displayed decimal bracket.
    N = 10**12
    for d,lower in [(24596217451,True),(24596217452,False)]:
        A = N//2-d
        # 2*(A/N)^2*sqrt(A/N) > 15*d/(2*N) * (1+sqrt(A/N)).
        diff = 4*A*A - 15*d*N
        assert diff>0 and (A*diff**2 > N*(15*d*N)**2)==lower


if __name__ == "__main__":
    jensen()
    for N in range(2,8):
        for m in (4,6):
            if N**m < 50000:
                for a in [list(range(N)),rng.choices(range(4),k=N),[1]*N]:
                    glued(a,m)
    finite()
    six()
    print(dict(counts))
