"""Independent exact scalar checks and finite score accounting after deletion."""
from collections import Counter
from fractions import Fraction as Q
from random import Random

from check_missing_energy import systems


def score(a):
    x = a/4
    return 8*x**4/(2+x*x)


def scalar(count):
    a0,kappa = Q(1,2),Q(1,256*1032**2)
    assert score(a0)==Q(1,1032)>Q(1,1033)
    assert score(Q('.25001'))>score(Q(1,4))==Q(1,16416)
    assert 1-a0-Q(1,4)-32*kappa/score(a0)**2==Q(1,8)
    for i in range(1,101):
        v = Q(i,100)
        assert score(v)==v**4/(2*(32+v*v)) and score(v)>score(v-Q(1,100))
        for j in range(101):
            w = v*Q(j,100)
            assert (v-w)**2-2*(w-w*w/v)==(v-w)*(1+2/v)*(v*v/(2+v)-w)
            if w<=v*v/(2+v):
                assert (v-w)*(1+2/v)>=2
            count["conditional charges"]+=1
        for j in range(1,51):
            a = Q(j,100)
            assert (v if v>=a else 0)+(1-v if 1-v>=a else 0)>=1-a
            count["tilted pairs"]+=1
    for sigma in (-1,1):
        for i in (-1,1):
            for j in (-1,1):
                for g in (-1,1):
                    for w in (-1,1):
                        second = i if g==sigma else j
                        e1,e2 = int(i<0 and g==sigma),int(j<0 and g==-sigma)
                        assert e1+e2==int(second==-1)
                        assert e1+e2<=int(w<0)+int(w>0 and second<0)
                        count["two predictions"]+=1
    for n in range(2,35):
        for m in range(1,n+1):
            for k in range(1,n+1):
                h = min(n,3*k)
                lo,hi = sorted([Q(m),Q(n,m)])
                assert max(k*hi,h*lo)==min(max(k*m,h*Q(n,m)),max(h*m,k*Q(n,m)))
                assert 7*k*hi/max(k*hi,h*lo)==min(7,7*k*hi/(h*lo))
                count["rank ratios"]+=1


def board(n,edges,count,rng):
    idx = range(n)
    P = [{} for _ in idx]
    T = [{} for _ in idx]
    cells = set()
    for p,b,z in edges:
        assert (p,z) not in cells and p not in P[b] and z not in T[b]
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    g = [[2*int((p,c) in cells)-1 for c in idx] for p in idx]
    gram = sum(sum(g[a][c]*g[p][c] for c in idx)**2 for p in idx for a in idx)
    d4 = Q(gram,n**4)
    qnum = {(a,b,c):sum(g[p][c]*g[a][z] for p,z in P[b].items())
            for a in idx for b in idx for c in idx}
    assert Q(4*sum(v*v for v in qnum.values()),n*n)<=4*n**3*d4
    triangles = []
    for i,b,t in edges:
        for s in idx:
            if i not in P[s] or t not in T[s]:
                continue
            a,c = T[s][t],P[s][i]
            if a in P[b] or c in T[b] or (a,c) in cells:
                continue
            triangles.append(((a,b,c),s,t))
    if not triangles:
        return
    for _ in range(6):
        rng.shuffle(triangles)
        law = triangles[len(triangles)//4:]
        mult = Counter(key for key,s,t in law)
        assert 4*sum(mult.values())>=3*len(triangles)
        for u in range(1,max(mult.values())+1):
            kappa = u*d4
            charged = Q(4*sum(m*qnum[key]**2 for key,m in mult.items() if m<=u),n*n)
            assert charged<=4*kappa*n**3
            count["surviving square budgets"]+=1
        groups = {}
        for key,s,t in law:
            groups.setdefault(key,[]).append((s,t))
        seen = set()
        for key,L in groups.items():
            a,b,c = key
            for s,t in L:
                for j,u in L:
                    assert (b,s,j,u) not in seen
                    seen.add((b,s,j,u))
                    assert (T[j][u],P[j][T[b][u]],P[s][a])==(a,c,t)
                    count["ordered reconstructions"]+=1
        count["quarter deletions"]+=1


if __name__=="__main__":
    rng,count = Random(572),Counter()
    scalar(count)
    for n,edges in systems():
        board(n,edges,count,rng)
        count["boards"]+=1
    print(dict(count))

