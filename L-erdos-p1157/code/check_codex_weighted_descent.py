"""Local finite accounting for weighted-descent.md. No asymptotic claims."""
from collections import Counter
from math import sqrt
from random import Random
from check_codex_spectrum import tr, mul, diag, eig, sym, scal


def dot(x,y):
    return sum(u*v for u,v in zip(x,y))


def norm2(x):
    return dot(x,x)


def frob2(A):
    return sum(map(norm2,A))


def inner(A,B):
    return sum(dot(x,y) for x,y in zip(A,B))


def eigens(A):
    return sorted(zip(*[eigval for eigval in decomp(A)]), key=lambda x:-x[0])


def decomp(A):
    lam,v = eig(A)
    return lam,tr(v)


def mv(A,u):
    return [dot(row,u) for row in A]


def zero(n):
    return [[0.]*n for _ in range(n)]


def check(n,rep,rng,hits):
    ids = range(n)
    bit = lambda: rng.choice((-1,1))
    G = [[bit() for _ in ids] for _ in ids]
    cols = tr(G)
    g = scal(cols,1/sqrt(n))
    mask = [[rng.randrange(2) for _ in ids] for _ in ids]
    perm = [rng.sample(list(ids),n) for b in ids]
    L = [[[rng.randrange(-5,7)*mask[b][p] for s in ids] for p in ids] for b in ids]
    op2 = [max(eig(mul(A,tr(A)))[0])/n**2 for A in L]
    y = [[bit() for k in range(4)] for c in ids]
    if rep%4==0:
        y = [[1]*4 for _ in ids]
    kernel = [[dot(x,v)**2 for v in y] for x in y]  # 16 times the squared pairing
    holes = {}
    for b in ids:
        for s in ids:
            # At each (b,s), the a-to-c map is a partial injection.
            var = (list(ids) if rep%3==0 else rng.sample(list(ids),n))
            for a,c in enumerate(var):
                if rng.randrange(5):
                    holes.setdefault((a,b),{})[s]=c
    count = len(holes)
    short = min(map(len,holes.values()))
    V = [zero(n) for _ in ids]
    pi = [0.]*n
    pair = gram = dual = mix = y2 = 0.
    obs = []
    for (a,b),mapping in holes.items():
        m = len(mapping)
        hmass = 1/(count*m)
        y2 += norm2([sum(y[c][k] for c in mapping.values())/(2*m) for k in range(4)])/count
        for c in mapping.values():
            pi[c] += hmass
        hits["holes"]+=1
        hits["repeated outputs"] += m>len(set(mapping.values()))
        W = {s:[G[p][c]*G[a][perm[b][p]] for p in ids] for s,c in mapping.items()}
        for s,c in mapping.items():
            U = [-L[b][p][s]*g[c][p] for p in ids]
            obs.append((hmass,b,s,c,U))
            # The first draw is frozen, and the second law is unchanged.
            q = [sum(kernel[c][d]*W[j][p] for j,d in mapping.items()) for p in ids]
            left = sum(-L[b][p][s]*G[p][c]*G[p][d]*kernel[c][d]
                       for p in ids for d in mapping.values())
            right = sum(L[b][p][s]*q[p]*(2*(W[s][p]<0)-1) for p in ids)
            assert left==right
            pos = sum(max(q[p],0) for p in ids if mask[b][p] and W[s][p]<0)
            deficit = sum(max(0,1-L[b][p][s]) for p in ids if mask[b][p] and W[s][p]<0)
            minus = sum(max(-q[p],0)*abs(L[b][p][s]) for p in ids if W[s][p]<0)
            centred = -sum(L[b][p][s]*q[p] for p in ids)
            assert left >= centred+2*(pos-16*m*deficit-minus)
            dual += deficit*hmass/n
            mix += left*hmass/(16*m*n)
            gram += sum(kernel[c][d] for d in mapping.values())*hmass/(16*m)
            for p in ids:
                if mask[b][p] and W[s][p]<0:
                    V[b][p][s]+=hmass*n*n
            hits["weighted pairings"]+=1
        for j,d in mapping.items():
            vec = [kernel[mapping[s]][d] if s in mapping else 0 for s in ids]
            t = dot(W[j],mv(L[b],vec))
            assert t*t <= op2[b]*n**2*n*norm2(vec)+1.e-5
            hits["centering"]+=1
    assert gram+1.e-9 >= y2*y2
    assert abs(sum(pi)-1)<1.e-8
    test = sum(V[b][p][s]*max(0,1-L[b][p][s])
               for b in ids for p in ids for s in ids)/n**3
    assert abs(dual-test)<1.e-9
    for b in ids:
        assert max(map(max,V[b]))<=n**3/(count*short)+1.e-9
    hits["dual normalizations"]+=1
    Dpi = sum(pi[c]*pi[d]*kernel[c][d]/16 for c in ids for d in ids)
    init = 0.
    for h,mapping in holes.items():
        M = Counter(mapping.values())
        init += sum((k/len(mapping))**2/pi[c] for c,k in M.items())/count
    assert init <= n*max(max(Counter(d.values()).values())/len(d) for d in holes.values())+1.e-8
    for ell in sorted({1,n//2,n}):
        J = []
        for c in ids:
            weights = [pi[d]*(kernel[c][d]/16)**2 for d in ids]
            basis = eigens(mul(tr(g),mul(diag(weights),g)))
            A = [v for _,v in basis[:ell]]
            J.append(mul(tr(A),A))
        proj = sum(w*norm2(mv(J[c],U)) for w,b,s,c,U in obs)
        assert proj <= n**3/(count*short)*ell*max(op2)+1.e-7
        hits["projected costs"]+=1
        for T in (1.,3.,7.):
            loss = rem = sq = 0.
            for wt,b,s,c,U in obs:
                mapping=holes[next(h for h in holes if h[1]==b and holes[h].get(s)==c)]
                pr=mv(J[c],U)
                if norm2(U)>T*T:
                    loss+=wt*norm2(U)/T
                    hits["discarded first draws"]+=1
                    continue
                v = [x-z for x,z in zip(U,pr)]
                scores = [dot(v,g[d])*kernel[c][d]/16 for d in ids]
                sq+=wt*sum(p*z*z for p,z in zip(pi,scores))
                rem+=wt*sum(scores[d] for d in mapping.values())/len(mapping)
            assert abs(mix-rem) <= sqrt(proj)+loss+1.e-8
            assert sq<=T*T*Dpi/ell+1.e-8
            assert abs(rem)<=sqrt(init*sq)+1.e-8
            hits["truncated estimates"]+=1
    # Test the low-mode admissible matrix and the Frobenius/nuclear budgets.
    cap = max(1.,max(max(map(max,A)) for A in V))
    for D in (1.,3.,11.):
        avg = zero(n)
        total = 0.
        for b in ids:
            lm,Q = eig(mul(V[b],tr(V[b])))
            low = [u<=n*n*(cap/(4*D))**2 for u in lm]
            lo = mul(sym(low,Q),V[b])
            hi = [[x-y for x,y in zip(row,r)] for row,r in zip(V[b],lo)]
            candidate = scal(lo,D/cap)
            assert abs(inner(candidate,V[b])-D*frob2(lo)/cap)<1.e-7
            assert max(eig(mul(candidate,tr(candidate)))[0]) <= n*n/16+1.e-7
            assert n-sum(low)<=16*D**2
            total+=frob2(candidate)/n**3
            avg=[[x+y/n for x,y in zip(row,r)] for row,r in zip(avg,hi)]
        assert total<=D*D+1.e-8
        trace=sum(sqrt(max(0,u)) for u in eig(mul(avg,tr(avg)))[0])/n
        assert trace<=cap*D*4+1.e-6
        hits["spectral tests"]+=1
    hits["systems"]+=1


if __name__=="__main__":
    rng=Random(1228255)
    hits=Counter()
    for n in (3,4,5,6,8):
        for r in range(12):
            check(n,r,rng,hits)
    print(dict(hits))
