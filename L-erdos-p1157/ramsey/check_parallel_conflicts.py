"""Integer walk sums on graphs with parallel labels for ordered-conflicts §6."""
from collections import Counter
from fractions import Fraction as Q
from math import lcm
from random import Random


def run(n, rng, stats):
    V = range(2*n)
    # Symmetric conductances are proportional to mu_i mu_j w_ijt.
    mu = [rng.randrange(1,5) for i in V]
    E = [(i,j,t) for i in range(n) for j in range(n,2*n)
         for t in range(rng.randrange(1,4))]
    wt = {e: rng.randrange(1,5)*mu[e[0]]*mu[e[1]] for e in E}
    out = {v: [(i+j-v,(i,j,t)) for i,j,t in E if v in (i,j)] for v in V}
    deg = [sum(wt[e] for _,e in out[v]) for v in V]
    D = lcm(*deg)
    K = {e: {f for f in E if rng.randrange(5)==0} for e in E}
    cap = max(Q(sum(wt[f] for _,f in out[v] if f in K[e]),deg[v]) for v in V for e in E)
    stats['asymmetric graphs'] += int(any((e in K[f]) != (f in K[e]) for e in E for f in E))

    def powers(limit, supplier=None):
        answer = [[[int(i==j) for j in V] for i in V]]
        for _ in range(limit):
            A = answer[-1]
            answer.append([[sum(wt[e]*(D//deg[i])*A[u][j]
                                for u,e in out[i] if supplier not in K[e])
                            for j in V] for i in V])
        return answer

    W = powers(22)
    # The count of k-step paths containing any test for one supplier
    # is the total minus those avoiding every such test.
    raw = Counter()
    for f in E:
        avoid = powers(11, f)
        for k in (3,5,7,11):
            a,b,_ = f
            for y,x in ((a,b),(b,a)):
                raw[k] += wt[f]*(D//deg[y])*sum(
                    (W[k][x][z]-avoid[k][x][z])*W[k-1][z][y] for z in V)
    for k in (3,5,7,11):
        T = Q(sum(W[2*k][a][a] for a in V),D**(2*k))
        S = Q(sum(W[2*k-2][a][a] for a in V),D**(2*k-2))
        L = Q(sum(W[2][a][a] for a in V),D**2)
        assert T >= 1 and S**(k-1) <= L*T**(k-2)
        assert Q(raw[k],D**(2*k))**2 <= k*cap*T*S
        stats['path estimates'] += 1
        stats['positive counts'] += int(raw[k] > 0)
    stats['graphs'] += 1
    stats['parallel positions'] += len(E)-n*n


if __name__ == '__main__':
    rng = Random(649)
    stats = Counter()
    for n in (2,3,4,5):
        for trial in range(5):
            run(n,rng,stats)
    print(dict(stats))

