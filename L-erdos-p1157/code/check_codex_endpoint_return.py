"""Integer checks for the one-input return argument, including repeated pairs."""
from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(11571197)


def inverse(p):
    q = [0]*len(p)
    for i,x in enumerate(p):
        q[x] = i
    return q


def run(m,h):
    G,H = range(m),range(h)
    base = [[(j-r)%m for j in G] for r in G]
    T = {}
    raw = {}
    old_back = {}
    back = {}
    w = Counter()
    budget = m*h*h
    trial = 0
    agreements = 0
    # Deliberately change different input coordinates in each box.
    for r,j in product(G,repeat=2):
        rot = rng.sample(list(H),h)
        zperm = rng.sample(list(H),h)
        perm = rng.sample(list(H),h)
        p = list(H)
        for _ in range(rng.randrange(h+1)):
            a,b = rng.sample(list(H),2)
            p[a],p[b] = p[b],p[a]
        chosen = []
        for a in H:
            e = r,j,a
            ideal = [zperm[(rot[a]+x)%h] for x in H]
            raw[e] = [ideal[p[x]] for x in H]
            old_back[e] = inverse(raw[e])
            T[e] = [perm[x] for x in raw[e]]
            back[e] = inverse(T[e])
            chosen.append({x for x,y in zip(raw[e],ideal) if x==y})
        hits = 0
        for a,b in product(H,repeat=2):
            relative = [old_back[r,j,b][i] for i in raw[r,j,a]]
            assert relative == [back[r,j,b][i] for i in T[r,j,a]]
            good = 0
            for x,y in product(H,repeat=2):
                ret = (relative[x]-relative[y]-x+y)%h==0
                w[j,x,y] += ret
                good += ret
            assert good >= len(chosen[a]&chosen[b])**2
            hits += good
            trial += h*h
        count = sum(map(len,chosen))
        assert hits*h**4>=count**4
        agreements += count
    assert sum(w.values())*(m*m*h*h)**4 >= trial*agreements**4

    f = {(j,s,x,v):rng.choice([-1,1]) for j,s,x,v in product(G,G,H,H)}
    W = Counter()
    for r,j,a,z,d in product(G,G,H,H,H):
        s = base[r][j]
        inv = back[r,j,a]
        W[s,z,d] += w[j,inv[z],inv[d]]
    for s in G:
        assert sum(W[s,z,d] for z,d in product(H,repeat=2))==h*sum(w.values())
        assert all(W[s,z,z]==m*h*budget for z in H)
    transported = original = charged = 0
    terms = 0
    for j,r,l,a,x,y in product(G,G,G,H,H,H):
        s,t = base[r][j],base[r][l]
        z,d = T[r,j,a][x],T[r,j,a][y]
        p,q,miss = 0,0,0
        for u in H:
            v = T[r,l,a][u]
            p += f[j,t,x,v]*f[j,t,y,v]
            q += f[l,s,u,z]*f[l,s,u,d]
            for i,c in [(x,z),(y,d)]:
                miss += f[j,t,i,v]*f[l,s,u,c]*f[j,s,i,c]*f[l,t,u,v]==1
        assert abs(p*p-q*q) <= 4*h*miss
        charged += 4*h*miss*w[j,x,y]
        original += w[j,x,y]*(h*h-p*p)
        transported += w[j,x,y]*(h*h-q*q)
        terms += 1
    assert abs(original-transported)<=charged
    collapsed = sum(W[s,z,d]*(h*h-sum(f[l,s,u,z]*f[l,s,u,d] for u in H)**2)
                    for s,l,z,d in product(G,G,H,H))
    assert collapsed==transported
    return trial,terms


def matrix_expectation():
    tests = 0
    for h in range(2,7):
        H = range(h)
        data = [[rng.randrange(31) for _ in H] for _ in H]
        for x,y in product(H,repeat=2):
            vals = [data[p[x]][p[y]] for p in permutations(H)]
            ref = [data[i][j] for i,j in product(H,repeat=2) if (x==y)==(i==j)]
            assert sum(vals)*len(ref)==sum(ref)*len(vals)
            tests += len(vals)
    return tests


if __name__=="__main__":
    totals = [0,0]
    for m,h in [(2,5),(3,4),(4,3),(5,5),(7,6)]:
        for _ in range(6):
            totals = [x+y for x,y in zip(totals,run(m,h))]
    print("relative pairs / transported comparisons",totals)
    print("simultaneous relabellings",matrix_expectation())
