# Nondegeneracy checks for the degree-2 FF model (over prime fields F_q).
# M_p(T): 8x6 matrix with columns (R2(p^2),0),(R2(Tp^2),0),(0,R3(p^2)),(0,R3(Tp^2)),(-R2(q1^2),-R3(q1^2)),(-R2(Tq1^2),-R3(Tq1^2)).
# (i)  rank M_p = 6 for generic p;   (ii) Im M_p1 ∩ Im M_p2 ∩ Im M_p3 = I (the span of the last two columns).
import sys, random
q = int(sys.argv[1]); ntrip = int(sys.argv[2]); NP = int(sys.argv[3])
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
    return r
def pmod(f, m):
    f = list(f); dm = len(m)-1
    for k in range(len(f)-1, dm-1, -1):
        c = f[k] % q
        if c:
            for j in range(dm+1): f[k-dm+j] = (f[k-dm+j] - c*m[j]) % q
    return [x % q for x in (f[:dm] + [0]*dm)[:dm]]
def rank(rows):
    M = [list(r) for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % q), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], q-2, q)
        M[rk] = [(x*inv) % q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % q:
                f = M[i][c]; M[i] = [(x - f*y) % q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def cols(p, T):
    q1, q2, q3 = T; m2 = pmul(q2, q2); m3 = pmul(q3, q3)
    p2 = pmul(p, p); Tp2 = pmul([0,1], p2); s = pmul(q1, q1); Ts = pmul([0,1], s)
    z = [0]*4
    return [pmod(p2, m2)+z, pmod(Tp2, m2)+z, z+pmod(p2, m3), z+pmod(Tp2, m3),
            [(-x)%q for x in pmod(s, m2)+pmod(s, m3)], [(-x)%q for x in pmod(Ts, m2)+pmod(Ts, m3)]]
rng = random.Random(5)
monic2 = [[e, b, 1] for b in range(q) for e in range(q)]
irr = [P for P in monic2 if all((t*t + P[1]*t + P[0]) % q for t in range(q))]
bad_i = bad_ii = 0; worst_rankdrop = 0
for t in range(ntrip):
    T = rng.sample(irr, 3)
    # (i) count p (all monic deg 2) with rank drop
    drops = sum(1 for p in monic2 if rank(cols(p, T)) < 6)
    worst_rankdrop = max(worst_rankdrop, drops)
    if drops == len(monic2): bad_i += 1
    # (ii) dim of intersection of Im M_p over 3 random p = 18 - rank of stacked complement... compute via
    # dim(U∩V∩W) using: dim(U∩V) = dimU+dimV-dim(U+V); intersect iteratively with explicit bases.
    def inter(B1, B2):   # bases as lists of vectors in F_q^8; return basis of intersection
        n1 = len(B1)
        # solve sum x_i B1_i - sum y_j B2_j = 0 ; nullspace
        A = [[B1[i][k] for i in range(n1)] + [(-B2[j][k]) % q for j in range(len(B2))] for k in range(8)]
        # nullspace via row reduction
        M = [r[:] for r in A]; nc = len(M[0]); piv = []; rk = 0
        for c in range(nc):
            pr = next((i for i in range(rk, 8) if M[i][c] % q), None)
            if pr is None: continue
            M[rk], M[pr] = M[pr], M[rk]; inv = pow(M[rk][c], q-2, q); M[rk] = [(x*inv)%q for x in M[rk]]
            for i in range(8):
                if i != rk and M[i][c] % q:
                    f = M[i][c]; M[i] = [(x - f*y) % q for x, y in zip(M[i], M[rk])]
            piv.append(c); rk += 1
        free = [c for c in range(nc) if c not in piv]; out = []
        for fc in free:
            v = [0]*nc; v[fc] = 1
            for r, pc in enumerate(piv): v[pc] = (-M[r][fc]) % q
            out.append([sum(v[i]*B1[i][k] for i in range(n1)) % q for k in range(8)])
        return out
    ps = rng.sample(monic2, NP)
    B = cols(ps[0], T)
    for p in ps[1:]: B = inter(B, cols(p, T))
    d = rank(B) if B else 0
    if d != 2: bad_ii += 1; print("   T=",T,"dim",d, flush=True)
print(f"q={q}: {ntrip} triples; (i) fails (generic rank<6) for {bad_i}; max #rank-drop p per triple = {worst_rankdrop} (of {q*q}); "
      f"(ii) fails (dim ∩ of 3 random images != 2) for {bad_ii}")
