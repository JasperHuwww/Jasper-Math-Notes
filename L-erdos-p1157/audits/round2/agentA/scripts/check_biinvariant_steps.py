"""Finite sanity check (NOT a proof) of the elementary bi-invariant-metric
inequalities used in rounded-directions.md, bounded-kernel.md, diagonal-boards.md,
in SU(2) with the Frobenius distance d(g,h)=||g-h||_F (left and right invariant).
python3.9 stdlib only.  Usage: python3 -I check_biinvariant_steps.py [trials] [seed]"""
import sys, random, cmath, math
T = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
def su2(scale=1.0):
    # random element exp(i*scale*(unit vector . pauli)*theta)
    th = scale * random.random() * math.pi
    v = [random.gauss(0, 1) for _ in range(3)]; nv = math.sqrt(sum(x*x for x in v)); v = [x/nv for x in v]
    c, s = math.cos(th), math.sin(th)
    return ((complex(c, s*v[2]), complex(s*v[1], s*v[0])), (complex(-s*v[1], s*v[0]), complex(c, -s*v[2])))
def mul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(a):  # unitary: conjugate transpose
    return tuple(tuple(a[j][i].conjugate() for j in range(2)) for i in range(2))
def d(a, b):
    return math.sqrt(sum(abs(a[i][j]-b[i][j])**2 for i in range(2) for j in range(2)))
def comm_err(a, b):
    return d(mul(a, b), mul(b, a))
tol = 1e-9; bad = {k: 0 for k in "ABCDEFG"}
for _ in range(T):
    a, a2, b, b2, q, q2, r, r2, t = [su2(random.choice([1.0, 0.05, 0.002])) for _ in range(9)]
    # A: d(a^-1 b, a2^-1 b2) <= d(a,a2)+d(b,b2)   (used for (5) and D_j bounds)
    if d(mul(inv(a), b), mul(inv(a2), b2)) > d(a, a2) + d(b, b2) + tol: bad['A'] += 1
    # B: d(a b^-1, a2 b2^-1) == d(a2^-1 a, b2^-1 b)  (rounded-directions §1, property 2)
    if abs(d(mul(a, inv(b)), mul(a2, inv(b2))) - d(mul(inv(a2), a), mul(inv(b2), b))) > tol: bad['B'] += 1
    # C: d(q r, q2 r2) >= d(r, r2) - d(q, q2)       (packing lemma)
    if d(mul(q, r), mul(q2, r2)) < d(r, r2) - d(q, q2) - tol: bad['C'] += 1
    # D: d(H t H^-1, H2 t H2^-1) == comm_err(H2^-1 H, t)  (property 1 colouring)
    if abs(d(mul(mul(a, t), inv(a)), mul(mul(a2, t), inv(a2))) - comm_err(mul(inv(a2), a), t)) > tol: bad['D'] += 1
    # E: diagonal-boards §1: if c_ik, c_jk commutators, then
    #    comm_err(r_j^-1 r_i, r_k) == d(c_ik, c_jk)
    ri, rj, rk = a, b, t
    cik = mul(mul(mul(ri, rk), inv(ri)), inv(rk)); cjk = mul(mul(mul(rj, rk), inv(rj)), inv(rk))
    if abs(comm_err(mul(inv(rj), ri), rk) - d(cik, cjk)) > tol: bad['E'] += 1
    # F: comm_err(e, f r) <= comm_err(e, f) + comm_err(e, r)  (products of commuting errors add)
    if comm_err(a, mul(b, t)) > comm_err(a, b) + comm_err(a, t) + tol: bad['F'] += 1
    # G: conjugate closeness: d(b^-1 u b, u) == comm_err(u, b)   (bounded-kernel §1)
    if abs(d(mul(mul(inv(b), a), b), a) - comm_err(a, b)) > tol: bad['G'] += 1
print("trials", T, "violations", bad)
