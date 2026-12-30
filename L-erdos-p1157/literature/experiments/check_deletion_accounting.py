"""Agent C checks (stdlib only, run with python3 -I).
1. Exact deletion thresholds delta* for the mean-score route under several accountings.
2. Crossing of the two pieces of phi(p)=max((2p-1)^2,3p-2) at p=3/4 (cycle-surplus (1)).
3. Lemma S: |E a J b| <= sqrt(E|a| * nu(J)) for |J|,|a|,|b|<=1, nu = cut norm with full denominators,
   brute force on random small matrices (nu computed exactly over sign vectors)."""
from fractions import Fraction as F
import itertools, random, math

c = F(2936, 10000)          # asymmetric-shifts (1) constant
kappa = F(66, 100)          # coefficient of (1-p) in (1)
third = F(1, 3)

# (a) current: U = c + kappa(1-p), lower = 1/3-(1-p)  ->  delta* = (1/3-c)/(1+kappa)
d_cur = (third - c) / (1 + kappa)
# (b) kappa -> 0, constant still unscaled: delta* = 1/3 - c
d_k0 = third - c
# (c) fully proportional U = c p : p - 2/3 > c p  -> delta* = (1-3c)/(3(1-c))
d_prop = (1 - 3 * c) / (3 * (1 - c))
print("delta*(current)      =", d_cur, float(d_cur))
print("delta*(kappa=0)      =", d_k0, float(d_k0))
print("delta*(proportional) =", d_prop, float(d_prop))
assert d_cur == F(149, 6225)
# (d) quarter: proportional needs c < 1/9 ; with per-unit deleted charge k': 3c + k' < 1/3
p = F(3, 4)
assert (2 * p - 1) ** 2 == 3 * p - 2 == F(1, 4)
need_c = (p - F(2, 3)) / p
print("quarter needs proportional constant c <", need_c)
assert need_c == F(1, 9)
for q in [F(k, 100) for k in range(50, 101)]:
    lin, quad = 3 * q - 2, (2 * q - 1) ** 2
    assert (lin >= quad) == (q >= F(3, 4) or q == 1 or q <= F(3,4) and lin >= quad)
# (e) sqrt-resilient deletion charge: 1/3 - c = delta + K*sqrt(delta*Lam): print delta* for a few K*sqrt(Lam)
for s in [0.0, 0.01, 0.05, 0.1, 0.2]:
    A = float(third - c)
    x = (-s + math.sqrt(s * s + 4 * A)) / 2  # x = sqrt(delta)
    print(f"  K*sqrt(Lam)={s:5.2f}: delta* = {x*x:.5f} (unscaled constant), vs linear .66 charge {float(d_cur):.5f}")
# (f) cutoff-optimised first term constant: 2(1+xi)sqrt(14 beta), xi=7/25
K1 = 2 * (1 + 7 / 25) * math.sqrt(14)
print("first-term constant 2(1+xi)sqrt(14) =", K1, "; beta needed for c<4/35:", (4 / 35 / K1) ** 2)

# 3. Lemma S brute force
random.seed(1157500)
def cutnorm(J):
    n, m = len(J), len(J[0]); best = 0.0
    for b in itertools.product((-1, 1), repeat=m):
        rows = [sum(J[i][j] * b[j] for j in range(m)) for i in range(n)]
        best = max(best, sum(abs(r) for r in rows) / (n * m))
    return best
worst = 0.0; trials = 0
for t in range(400):
    n, m = random.randint(2, 7), random.randint(2, 8)
    mode = t % 3
    if mode == 0:
        J = [[random.uniform(-1, 1) for _ in range(m)] for _ in range(n)]
    elif mode == 1:
        J = [[random.choice((-1, 1)) for _ in range(m)] for _ in range(n)]
    else:  # nearly rank one plus noise
        u = [random.choice((-1, 1)) for _ in range(n)]; v = [random.choice((-1, 1)) for _ in range(m)]
        J = [[max(-1, min(1, u[i] * v[j] * random.uniform(0, 1) + random.uniform(-.3, .3))) for j in range(m)] for i in range(n)]
    nu = cutnorm(J)
    for _ in range(20):
        k = random.randint(1, n)
        S = random.sample(range(n), k)
        a = [random.uniform(-1, 1) if i in S else 0.0 for i in range(n)]
        if random.random() < .5:
            a = [(1.0 if x > 0 else -1.0) if i in S else 0.0 for i, x in enumerate(a)]
        # adversarial b for this a: sign of column sums
        col = [sum(a[i] * J[i][j] for i in range(n)) for j in range(m)]
        val = sum(abs(x) for x in col) / (n * m)
        bound = math.sqrt(sum(abs(x) for x in a) / n * nu)
        worst = max(worst, val / bound if bound > 0 else 0); trials += 1
        assert val <= bound + 1e-12, (val, bound)
print(f"Lemma S: {trials} tests, max ratio value/bound = {worst:.4f} (<=1 required)")
