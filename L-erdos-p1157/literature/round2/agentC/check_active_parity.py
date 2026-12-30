#!/usr/bin/env python3
"""Agent C (round 2): independent check of the two algebraic facts used in
ramsey/active-six-cycles.md §3 (not of its asymptotic counting).

(P1) For ANY sign families sigma_e, u_b(x), v_t(x) and ANY closed walk of
     length 6 in a bipartite label/symbol graph (coincidences allowed), with
     six arguments x_1..x_6, the product of the 36 predictions
     sigma_{e_j} u_{b_j}(x_k) v_{t_j}(x_k) equals +1.
(P2) If the 36 true signs f(i_j, x_k) satisfy f(i_j,x_j)=1 and
     f(i_j,x_k) f(i_k,x_j) = -1 for j<k, their product is -1.
Hence at least one of 36 predictions fails on every non-exceptional cycle.
(P3) Six-cycle homomorphism density >= (edge density)^6 on random bipartite
     graphs with unequal parts (the inequality behind active-six-cycles (3)).
"""
import random
from fractions import Fraction as Fr

rng = random.Random(29)
ok = True
for trial in range(2000):
    nb, nt, nl = rng.randint(1, 4), rng.randint(1, 4), 6
    u = [[rng.choice([-1, 1]) for _ in range(nl)] for _ in range(nb)]
    v = [[rng.choice([-1, 1]) for _ in range(nl)] for _ in range(nt)]
    walk_b = [rng.randrange(nb) for _ in range(3)]
    walk_t = [rng.randrange(nt) for _ in range(3)]
    # closed walk b0 t0 b1 t1 b2 t2 b0: edges (b0,t0),(b1,t0),(b1,t1),(b2,t1),(b2,t2),(b0,t2)
    edges = [(walk_b[0], walk_t[0]), (walk_b[1], walk_t[0]), (walk_b[1], walk_t[1]),
             (walk_b[2], walk_t[1]), (walk_b[2], walk_t[2]), (walk_b[0], walk_t[2])]
    sigma = [rng.choice([-1, 1]) for _ in range(6)]
    args = [rng.randrange(nl) for _ in range(6)]
    prod = 1
    for j, (b, t) in enumerate(edges):
        for k in range(6):
            prod *= sigma[j] * u[b][args[k]] * v[t][args[k]]
    ok &= (prod == 1)
print('(P1) product of 36 predictions is +1 on 2000 random closed 6-walks:', ok)

# (P2): any symmetric pattern with f(j,j)=1 and f(j,k)f(k,j)=-1
ok2 = True
for trial in range(2000):
    f = [[1] * 6 for _ in range(6)]
    for j in range(6):
        for k in range(j + 1, 6):
            a = rng.choice([-1, 1])
            f[j][k], f[k][j] = a, -a
    p = 1
    for j in range(6):
        for k in range(6):
            p *= f[j][k]
    ok2 &= (p == -1)
print('(P2) true-sign product is -1 under the 15 flips:', ok2)

ok3 = True
for trial in range(300):
    nb, nt = rng.randint(2, 7), rng.randint(2, 7)
    pr = rng.random()
    A = [[1 if rng.random() < pr else 0 for _ in range(nt)] for _ in range(nb)]
    e = sum(map(sum, A))
    # hom(C6) = trace((A A^T)^3)
    M = [[sum(A[i][t] * A[j][t] for t in range(nt)) for j in range(nb)] for i in range(nb)]
    M2 = [[sum(M[i][k] * M[k][j] for k in range(nb)) for j in range(nb)] for i in range(nb)]
    tr3 = sum(M2[i][k] * M[k][i] for i in range(nb) for k in range(nb))
    ok3 &= Fr(tr3, nb ** 3 * nt ** 3) >= Fr(e, nb * nt) ** 6
print('(P3) hom(C6)/(|B|^3|Z|^3) >= density^6 on 300 random graphs:', ok3)
