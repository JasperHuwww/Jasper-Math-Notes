"""Agent E finite checks (stdlib only). Run: python3 -I -B audit_checks.py
1. Random search + hill-climb against ramsey/cycle-surplus.md (1): t >= phi(p).
2. Deletion duality (counterexamples.md CE-1): exhaustive check on small instances.
3. Thresholds of the polynomial caps in attack-log 12.281/12.282.
"""
import itertools, random, math

random.seed(20261229)

# ---------- 1. directed triangle inequality ----------
def tp(W):
    n = len(W)
    p = sum(map(sum, W)) / n**2
    t = sum(W[x][y]*W[y][z]*W[z][x] for x in range(n) for y in range(n) for z in range(n)) / n**3
    return p, t

def phi(p):
    return max(max(2*p-1, 0)**2, 3*p-2)

worst = 1.0
for trial in range(400):
    n = random.choice([2, 3, 4, 5])
    W = [[random.random() for _ in range(n)] for _ in range(n)]
    p, t = tp(W)
    gap = t - phi(p)
    # hill climb to minimise t - phi(p)
    for it in range(300):
        x, y = random.randrange(n), random.randrange(n)
        old = W[x][y]
        W[x][y] = min(1.0, max(0.0, old + random.uniform(-.3, .3)))
        p2, t2 = tp(W)
        g2 = t2 - phi(p2)
        if g2 <= gap:
            gap = g2
        else:
            W[x][y] = old
    worst = min(worst, gap)
print("[1] min over searches of t - phi(p):", round(worst, 6), "(should be >= 0)")

# ---------- 2. deletion duality ----------
# tips h with m_h representations, of which H_h are 'good' (high score).
# A retained good occurrence survives iff its tip keeps > T reps.
# Claims: (a) min over deletions of size <= B of #surviving good occurrences
#        >= sum_h min(H_h, (m_h-T)_+) - B;  (b) that minimum is 0 iff
#        sum_h min(H_h, (m_h-T)_+) <= B.  (Lower bound (a) is not always tight.)
def brute(tips, T, B):
    occ = [(h, g) for h, (m, H) in enumerate(tips) for g in [1]*H + [0]*(m-H)]
    best = None
    idx = range(len(occ))
    for k in range(0, B+1):
        for S in itertools.combinations(idx, k):
            Sset = set(S)
            ret = {}
            for i, (h, g) in enumerate(occ):
                if i not in Sset:
                    ret.setdefault(h, []).append(g)
            surv = sum(sum(v) for h, v in ret.items() if len(v) > T)
            best = surv if best is None else min(best, surv)
    return best

bad = 0
cases = 0
for trial in range(300):
    tips = []
    for _ in range(random.randint(1, 3)):
        m = random.randint(1, 4)
        tips.append((m, random.randint(0, m)))
    T = random.randint(0, 3)
    B = random.randint(0, 4)
    if sum(m for m, _ in tips) > 9:
        continue
    cost = sum(min(H, max(m - T, 0)) for m, H in tips)
    cases += 1
    b = brute(tips, T, B)
    if b < cost - B or ((b == 0) != (cost <= B)):
        bad += 1
print("[2] deletion duality: %d cases, %d mismatches" % (cases, bad))

# ---------- 3. polynomial caps ----------
def root(f, lo, hi):
    for _ in range(200):
        mid = (lo+hi)/2
        if f(lo)*f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo+hi)/2
r281 = root(lambda d: 6*d**4 - (1-4*d+6*d*d), 0.5, 0.99)
print("[3] 12.281 cap root of 6d^4=1-4d+6d^2:", round(r281, 8))
for m in [4, 8, 12, 16, 32, 64, 128, 256]:
    r = root(lambda d: d**m - (m-1+d)*(1-d)**(m-1), 0.5000001, 0.999)
    print("    12.282 m=%5d  cap d*=%.6f  excess=%.5f  log(2m)/(4m)=%.5f" % (m, r, r-.5, math.log(2*m)/(4*m)))
