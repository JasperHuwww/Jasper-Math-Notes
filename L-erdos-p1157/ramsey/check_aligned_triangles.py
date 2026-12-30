"""Exact finite tests for aligned-triangles.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from random import Random
from check_synchronized_boxes import paired, box
from check_prism_chart import symmetric

rng = Random(1157766)
stats = Counter()


def triangles(E):
    labels = defaultdict(list)
    for pos,s in E.items():
        labels[s].append(pos)
    return {((x,y),(u,v),(s,E[x,v])) for s,M in labels.items()
            for (x,u),(y,v) in permutations(M,2) if (x,v) in E}


def cells(t):
    (x,y),(u,v),(s,b) = t
    return ((x,u,s),(y,v,s),(x,v,b))


def flip(t, axis):
    # Reorient so that the specified part indexes the entries.
    X,U,S=t
    if axis==0:
        return U[::-1],S[::-1],X
    if axis==1:
        return X,S[::-1],U[::-1]
    return t


def check_axis(H, T, axis, n):
    order = [(1,2,0),(0,2,1),(0,1,2)][axis]
    E = {(p[order[0]],p[order[1]]):p[order[2]] for p in H}
    TF = {t:flip(t,axis) for t in T}
    assert set(TF.values())==triangles(E)
    for t,J in TF.items():
        assert set(cells(J)) == {tuple(p[i] for i in order) for p in cells(t)}
    data = paired(E)
    boxes = []
    loads = Counter()
    area = Counter()
    for a in data[0]:
        A = box(data,a)
        boxes.append(A)
        loads.update(A.keys())
        for ((x,y),(u,v)),s in A.items():
            pos = x,u,s
            area[tuple(pos[order.index(i)] for i in range(3))]+=1
    extra = {t:{} for t in T}
    for t,((x,y),(u,v),(s,b)) in TF.items():
        for a,z in E:
            if all(p in E for p in ((x,z),(y,z),(a,u),(a,v))):
                w = s,b,E[a,z],E[x,z],E[y,z],E[a,u],E[a,v]
                assert w not in extra[t]
                extra[t][w] = a,z
    for t,((x,y),(u,v),(s,b)) in TF.items():
        common = set()
        # Independently enumerate the common rectangle words of the two cells.
        def rect(p,r):
            return {(E[p,j],E[i,r],E[i,j]) for i,j in E if (p,j) in E and (i,r) in E}
        assert len(rect(x,u) & rect(y,v)) == loads[(x,y),(u,v)]
        assert loads[(x,y),(u,v)]>0
        stats["paired_loads"]+=1
        for anchor,A in zip(data[0],boxes):
            if all(any((i[0],j[0])==(r,c) for i,j in A)
                   for r,c,_ in cells(TF[t])):
                common.add(anchor)
        recovered = set()
        for Q in T:
            if t[axis]!=Q[axis]:
                continue
            for w in extra[t].keys() & extra[Q].keys():
                (a,z),(p,r) = extra[t][w],extra[Q][w]
                assert ((a,p),(z,r)) not in recovered
                recovered.add(((a,p),(z,r)))
        assert recovered == common
        stats["aligned_anchors"] += len(common)
    # A finite analogue of (4), retaining all words, with nonuniform list sizes.
    rows = defaultdict(dict)
    for t in T:
        for w in extra[t]:
            rows[w][t] = Fraction(1,len(extra[t]))
    kernels = {t:Counter() for t in T}
    for w,line in rows.items():
        assert len(line)<=n
        denom=sum(line.values())
        for t,h in line.items():
            for q,j in line.items():
                kernels[t][q]+=h*j/denom
                stats["word_transitions"]+=1
                stats["unequal_probabilities"] += h!=j
    for t,line in kernels.items():
        assert sum(line.values())==1
        assert all(kernels[q][t]==p for q,p in line.items())
    # The ordered input pairs already include the appropriate reversals.
    choices = (defaultdict(set),defaultdict(set))
    for j in range(n):
        if not boxes:
            break
        for left,right in rng.choice(boxes):
            choices[0][left].add(j)
            choices[1][right].add(j)
    select = [{x:rng.choice(sorted(opts)) for x,opts in side.items()} for side in choices]
    accepted = {t:select[0][A] for t,(A,B,S) in TF.items() if A in select[0]
                and select[0][A]==select[1].get(B)}
    return area,accepted


def audit(H,n):
    E={(x,u):s for x,u,s in H}
    T=triangles(E)
    stats["hosts"]+=1
    profiles = [check_axis(H,T,i,n) for i in range(3)]
    assert profiles[0][0]==profiles[1][0]==profiles[2][0]
    accepted = [p[1] for p in profiles]
    A=set(T).intersection(*accepted)
    stats["retained"]+=len(A)
    for perm in permutations(range(3)):
        l,m,r=perm
        bins = defaultdict(set)
        left,right = defaultdict(set),defaultdict(set)
        for t in A:
            bins[accepted[r][t],accepted[l][t]].add(t[m])
            left[t[l]].add(accepted[r][t])
            right[t[r]].add(accepted[l][t])
        assert all(len(s)==1 for s in list(left.values())+list(right.values()))
        for t,q in product(A,repeat=2):
            if t[m]==q[m]:
                assert t[m] in bins[accepted[r][t],accepted[l][q]]
                stats["middle_pairs"]+=1
    # Auxiliary loose triangles and the six specified positions.
    idx = {(U,S):X for X,U,S in T}
    assert len(idx)==len(T)
    edges = defaultdict(list)
    for t in T:
        edges[t[0]].append(t)
    for X,U,S in T:
        for _,J,D in edges[X]:
            if J==U or (U,D) not in idx:
                continue
            P=idx[U,D]
            a,b,c = cells((X,U,S)),cells((X,J,D)),cells((P,U,D))
            assert (P[0]==X[1])==(J[1]==U[0])==(D[1]==S[0])
            if P[0]==X[1]:
                stats["degenerate"]+=1
                continue
            grid = (a[0],a[1],b[1],b[2],c[0],c[2])
            assert len(set(grid))==6 and set(grid)<=H
            assert all(len(set(s))==3 for s in zip(*grid))
            graph = {e:{f for f in grid if f!=e and any(x==y for x,y in zip(e,f))}
                     for e in grid}
            assert all(len(s)==3 for s in graph.values())
            assert all(not graph[e] & graph[f] for e in grid for f in graph[e])
            stats["grids"]+=1


if __name__=="__main__":
    for n in range(2,7):
        tables = [[[(x+y)%n for y in range(n)] for x in range(n)]]
        if n==4:
            tables.append([[x^y for y in range(n)] for x in range(n)])
        if n==6:
            tables.append(symmetric(3))
        for G in tables:
            for p in (1,.94,.76):
                H={(x,u,G[x][u]) for x,u in product(range(n),repeat=2)
                   if rng.random()<=p}
                audit(H,n)
    assert stats["grids"] and stats["degenerate"] and stats["unequal_probabilities"]
    print(dict(stats))

