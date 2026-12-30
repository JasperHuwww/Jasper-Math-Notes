"""Exact integer checks for residual-diamonds.md sections 9 and 10."""
from collections import Counter
from itertools import product, combinations, permutations
from random import Random

from check_isolated_arcs import systems


def check(n,E,rng,stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    Y = [dict() for _ in X]
    for i,b,t in E:
        P[b][i],T[b][t],Y[i][t] = t,i,b
    def f(i,b):
        return 2*int(i in P[b])-1
    def h(b,t):
        return 2*int(t in T[b])-1
    def v(s,y,b):
        return f(y,b)*h(b,P[s][y])
    def w(s,t,b):
        return h(b,t)*f(T[s][t],b)
    i = max(X,key=lambda x:len(Y[x]))
    for full in (True,False):
        S = {s for s in Y[i].values() if full or rng.random()<.8}
        Z = {z for z in X if full or rng.random()<.7}
        pairs = list(product(S,repeat=2))
        pred,marked = {},{}
        valid_min = valid_prod = invalid = valid = raw = expanded = err1 = 0
        for s,b in pairs:
            if v(s,i,b)>0:
                continue
            c,t = P[s][i],P[b][i]
            A = [y for y,z in P[s].items() if z in Z]
            signs = Counter(v(s,y,b) for y in A if y in P[b])
            q = min(signs[1],signs[-1])
            pred[s,b] = sign = 1 if signs[1]>=signs[-1] else -1
            if t not in T[s] or T[s][t] in P[b] or c in Y[T[s][t]]:
                invalid += 1
            else:
                valid += 1
                valid_min += q
                valid_prod += signs[1]*signs[-1]
            L = sum(v(s,y,b)!=sign for y in A)
            cut = sum(f(y,b)-sign*h(b,P[s][y]) for y in A)
            assert 4*q==2*L+cut
            raw += q
            expanded += L
            err1 += abs(cut)
        assert raw<=valid_min+n*invalid
        assert valid_min**2<=valid*valid_prod
        assert 2*expanded<=4*raw+err1
        stats['minority'] += valid_min
        stats['triangles'] += valid
        stats['unfiltered'] += raw
        common = switches = both_flips = err2 = e = 0
        bad_rows = bad_labels = overlap = 0
        for s,b in pairs:
            A = T[s].keys() & Z
            B = A & T[b].keys()
            if v(s,i,b)==v(b,i,s):
                bad_rows += 1
            if (s,b) in pred:
                marked[s,b] = pred[s,b]
            elif (b,s) in pred:
                marked[s,b] = -pred[b,s]
            else:
                marked[s,b] = 1
            sign = marked[s,b]
            m = sum(w(s,z,b)!=sign for z in B)
            L = sum(w(s,z,b)!=sign for z in A)
            cut = sum(h(b,z)-sign*f(T[s][z],b) for z in A)
            assert 4*m==2*L+cut
            common += m
            both_flips += sum(w(s,z,b)==w(b,z,s) for z in B)
            e += L
            err2 += abs(cut)
        assert common<=2*expanded+both_flips+n*bad_rows
        assert 2*e<=4*common+err2
        for s,b in pairs:
            B = T[s].keys() & T[b].keys() & Z
            if marked[s,b]==marked[b,s]:
                bad_labels += 1
                overlap += len(B)
        assert overlap<=2*e+both_flips
        graph = {(p,z):b for p,b,z in E if b in S and z in Z}
        pos = set()
        for (u,s),(v0,b) in product(graph.items(),repeat=2):
            if w(s,u[1],b)==w(b,v0[1],s):
                pos.add((u,v0))
        assert len(pos)<=2*len(Z)*e+len(Z)**2*bad_labels
        stats['positive_pairs'] += len(pos)
        stats['predictions'] += sum(len(T[s].keys() & Z) for s,b in pairs)
        stats['bad_predictions'] += e
        # Audit all simple cycles up to order six and a fixed subsample above.
        if n>6 and (full or rng.randrange(3)):
            continue
        adj = [{z for z in Z if (a,z) in graph} for a in X]
        assert max(map(len,adj))<=len(S)
        loads = Counter()
        for a,b,c in permutations(X,3):
            for t,u,z in product(adj[a]&adj[b],adj[b]&adj[c],adj[c]&adj[a]):
                if len({t,u,z})<3:
                    continue
                cyc = [(a,t),(b,t),(b,u),(c,u),(c,z),(a,z)]
                plus = [(j,k) for j,k in combinations(range(6),2) if (cyc[j],cyc[k]) in pos]
                assert len(plus)%2==1
                stats['cycles'] += 1
                if all(k-j not in (1,5) for j,k in plus):
                    stats['clean_adjacent'] += 1
                for j,k in plus:
                    if k-j not in (1,5):
                        loads[j,k,cyc[j],cyc[k]] += 1
        assert max(loads.values(),default=0)<=len(S)**2
        assert sum(loads.values())<=9*len(pos)*len(S)**2
        stats['nonadjacent_loads'] += sum(loads.values())
    stats['boards'] += 1


if __name__=='__main__':
    rng = Random(298224)
    stats = Counter()
    for n,E in systems():
        check(n,E,rng,stats)
    print(dict(stats))
