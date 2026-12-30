"""Finite audit of the two opposite restricted scores and local Q estimates."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems, dot, low

TOL = 1.e-6

def sign(flag):
    return 2*int(flag)-1

def moment(A):
    return sum(dot(u,v)**2 for u,v in product(A,repeat=2))

def check(n,E,rng,stats):
    X = range(n)
    P,T = [[{} for _ in X] for _ in range(2)]
    g = [[-1]*n for _ in X]
    for i,b,t in E:
        P[b][i],T[b][t],g[i][t] = t,i,1
    def f(i,b):
        return sign(i in P[b])
    def h(b,t):
        return sign(t in T[b])
    I,table = {},defaultdict(dict)
    full = Counter()
    for b,s in product(X,repeat=2):
        I[b,s] = {i for i,t in P[b].items() if i in P[s] and t in T[s]}
        for i in I[b,s]:
            c,t = P[s][i],P[b][i]
            a = T[s][t]
            if f(a,b)+g[a][c]+h(b,c)==-3:
                table[b,s][a] = c
                full[a,b,c] += 1
    B,_ = low(decompose(g),1.5*sqrt(n))
    for k in range(3):
        def draw():
            return {x for x in X if k==0 or rng.random()<.67} or {0}
        A,C,S = draw(),draw(),draw()
        G = [[v*int(z in C) for z,v in enumerate(row)] for row in g]
        fourth = sqrt(moment(g)*moment(G))
        K,_,_ = decompose(G)
        op2 = max(row[j] for j,row in enumerate(K))
        norm_bound = min(n*n*op2,fourth)
        local = Counter((a,b,c) for (b,s),tab in table.items() if b in S and s in S
                        for a,c in tab.items() if c in C and full[a,b,c]>=1+k)
        for b in X:
            energy = 0
            for a in X:
                vals = [sum(B[p][c]*g[a][z] for p,z in P[b].items())/n for c in X]
                assert dot(vals,vals)<=1.5**2+TOL
                for c in C:
                    energy += sum(g[p][c]*g[a][z] for p,z in P[b].items())**2
            assert energy<=norm_bound+TOL
            stats['localized_q'] += 1
        rect = Counter()
        sumprod = 0
        scores = {}
        for b,s in product(S,repeat=2):
            A0 = A & P[b].keys()
            C0 = C & T[b].keys()
            x = sum(f(p,s)*h(s,P[b][p]) for p in A0)
            y = sum(f(T[b][t],s)*h(s,t) for t in C0)
            scores[b,s] = x,y
            assert 4*len(A & I[b,s])==len(A0)+x+sum(f(p,s)+h(s,P[b][p]) for p in A0)
            assert 4*len([t for t in C0 if T[b][t] in I[b,s]])==(
                len(C0)+y+sum(f(T[b][t],s)+h(s,t) for t in C0))
            outer = C & set(table[b,s].values())
            cand = {c for c in C & T[s].keys() if T[s][c] in P[b] and c not in T[b]}
            assert outer<=cand
            cs = C & T[s].keys()
            assert 4*len(cand)==len(cs)+sum(f(T[s][c],b)-h(b,c)-f(T[s][c],b)*h(b,c)
                                                for c in cs)
            for c in cand-outer:
                i = T[s][c]
                t = P[b][i]
                assert (h(b,c)==h(s,t) or f(T[s][t],b)==f(i,s) or g[T[s][t]][c]==g[i][t])
            chosen = {c for c in outer if full[T[s][P[b][T[s][c]]],b,c]>=1+k}
            for p,c in product(I[b,s],chosen):
                rect[p,c] += 1
            sumprod += len(I[b,s]&A)*len(chosen)
            stats['outer_errors'] += len(cand-outer)
            stats['score_pairs'] += 1
        assert sumprod==sum(rect[p,c] for p,c in product(A,C))
        for b,s in product(S,repeat=2):
            for idx,common in enumerate((P[b].keys() & P[s].keys() & A,
                                        T[b].keys() & T[s].keys() & C)):
                crosses = [(h(s,P[b][x]),h(b,P[s][x])) if idx==0 else
                           (f(T[b][x],s),f(T[s][x],b)) for x in common]
                assert abs(sum(int(u>0)+int(v>0) for u,v in crosses)-len(common))<=sum(
                           u==v for u,v in crosses)
        # Exact restricted multiplicity moment with all marked triangle pairs.
        paircnt = sum(v*v for v in local.values())
        tally = 0
        for b,s,j in product(S,repeat=3):
            common = [a for a,c in table[b,s].items()
                      if table[b,j].get(a)==c and local.get((a,b,c),0)>0]
            tally += len(common)
            stats['off_diagonal'] += int(j!=s)*len(common)
        assert tally==paircnt
        stats['covers'] += 1
    stats['boards'] += 1


if __name__=='__main__':
    rng = Random(9341698)
    stats = Counter()
    for n,E in systems():
        check(n,E,rng,stats)
    for i,j in product(range(-50,51),repeat=2):
        a,b = i/50,j/50
        total = (max(a,b)>=0)*(1+a)*(1+b)+(min(a,b)<=0)*(1-a)*(1-b)
        assert total+TOL>=1-abs(a)
        stats['score_grid'] += 1
    print(dict(stats))
