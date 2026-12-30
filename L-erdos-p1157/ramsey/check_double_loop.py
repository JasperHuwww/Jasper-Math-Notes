"""Double loop in the order abcd with b,c on that loop. Integer check."""
from collections import Counter

from check_parity_circuit import rows, Q, draw, sums, diff, prefix, dot, rng

rng.seed(11571038)
stats = Counter()


def J(a, b, s):
    S = prefix(x*y for x, y in zip(sums(a), diff(b)))
    return [((i-s) % 2)*S[i]-(a[s]-(-1 if (i-s) % 2 else 1)*a[i])*b[i]
            for i in range(len(a))]


def recurrence(a, b, c, d, B):
    # Compute M^B and R_{i+1,i}, R_{i,i+1} via streaming sums.
    n = len(a)-1
    z = [0]*3
    T = prefix(x*y for x, y in zip(sums(d), diff(c)))
    H = [diff([(i-h) % 2*T[i]+(-1 if (i-h) % 2 else 1)*d[i]*c[i]
               for i in range(n+1)]) for h in (0, 1)]
    P, W = [0], [0]
    D = [[0]*4 for _ in range(2)]
    for i in range(n):
        U, L, l = a[i]+a[i+1], d[i]+d[i+1], b[i]+b[i+1]
        M = z[2]-U*z[1]-L*z[0]+U*L*B[i]
        R = []
        for h in ((i+1) % 2, i % 2):
            # h is the parity of v, opposite to s.
            x, y = a[i+int(h == i % 2)], d[i+int(h != i % 2)]
            t = D[h]
            R.append(x*t[0]-t[1]-x*y*t[2]+y*t[3])
            t[0] += l*H[h][i]
            t[1] += x*l*H[h][i]
            t[2] += l*(c[i+1]-c[i])
            t[3] += x*l*(c[i+1]-c[i])
        P.append(-W[-1]-M-R[0])
        W.append(-P[-2]-M-R[1])
        for k, w in enumerate((U, L, U*L)):
            z[k] += w*(B[i+1]-B[i])
    return P, W


def solve(a, b, c, d, B):
    n = len(a)-1
    F, G = [], []
    for j in range(1, n+1):
        e = [int(i == j) for i in range(n+1)]
        F.append(recurrence(a, b, c, e, B)[0])
        G.append(recurrence(e, b, c, d, B)[1])
    def synth(F, s):
        U = [0]*(n+2)
        for i in range(s-1, -1, -1):
            U[i] = U[i+2]+F[i][s]
        assert not U[0] and all(not row[s] for row in F[s:])
        return U[:n+1]
    return [[synth(A, s) for s in range(n+1)] for A in (F, G)]


def test(a, b, c, d, B):
    n = len(a)-1
    P, W = recurrence(a, b, c, d, B)
    assert not P[n] and not W[n], (P[n], W[n])
    assert (P[::-1], W[::-1]) == recurrence(*(x[::-1] for x in (a, b, c, d, B)))
    X, Y = solve(a, b, c, d, B)
    Xr, Yr = solve(*(x[::-1] for x in (a, b, c, d, B)))
    la, lb, ld = sums(a), sums(b), sums(d)
    dB, dc, dd = diff(B), diff(c), diff(d)
    Gbc = prefix(x*y for x, y in zip(lb, dc))
    Ubc = [B[i]+B[i+1]-Gbc[i]-lb[i]*c[i+1] for i in range(n)]
    for s in range(n+1):
        for F, Fr, l, T in ((X, Xr, ld, P), (Y, Yr, la, W)):
            F[s][s:] = Fr[n-s][:n-s+1][::-1]
            assert dot(diff(l), F[s][1:]) == 0
            assert dot(diff(l)[:max(s-1, 0)], F[s][1:s]) == T[s]
            stats["kernel tests"] += 1
    for s in range(n+1):
        for t in (s-1, s+1):
            if t < 0 or t > n:
                continue
            U = a[s]+a[t]
            Jab = J(a, b, s)
            Gab = prefix((x-U)*y for x, y in zip(la, diff(b)))
            Uab = [Jab[i]+Jab[i+1]-Gab[i]-(la[i]-U)*b[i+1] for i in range(n)]
            assert all(u == (a[t]-a[i+(i-t) % 2])*lb[i] for i, u in enumerate(Uab))
            Gabc = prefix((la[i]-U)*dB[i]+Uab[i]*dc[i] for i in range(n))
            assert X[s][t] == Gabc[t], (s, t, X[s][t], Gabc[t])
            Jcd = [(di-d[s])*ci-y for di, ci, y in zip(d, c, J(d, c, s))]
            Gbcd = prefix(lb[i]*(Jcd[i+1]-Jcd[i])+Ubc[i]*dd[i] for i in range(n))
            assert Y[s][t] == (d[t]-d[s])*B[t]-Gbcd[t]
            stats["pins"] += 2
            if s not in (0, n):
                Uabc = [X[s][i]+X[s][i+1]-Gabc[i]-(la[i]-U)*B[i+1]-
                        Uab[i]*c[i+1] for i in range(n)]
                for k in (s-1, s+1):
                    C = [(di-d[k])*ci-y for di, ci, y in zip(d, c, J(d, c, k))]
                    D = [(di-d[k])*bi-y for di, bi, y in zip(d, B, Y[k])]
                    G = prefix((la[i]-U)*(D[i+1]-D[i])+Uab[i]*(C[i+1]-C[i])+
                               Uabc[i]*dd[i] for i in range(n))
                    assert G[s] == G[-1] == 0, (s,t,k,G[s],G[-1])
                    stats["mixed words"] += 1


if __name__ == "__main__":
    R, Z = rows(5), Q(5)
    for _ in range(3):
        test(draw(R), draw(R), draw(R), draw(R), draw(Z))
    print(dict(stats))
