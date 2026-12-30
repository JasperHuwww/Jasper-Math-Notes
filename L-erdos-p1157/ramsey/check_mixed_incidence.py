"""Exact finite tests for mixed-incidence.md."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from check_isolated_arcs import systems
from check_label_incidence import template


def slots(pair):
    (j,i),(k,r) = pair
    return (('J',min(j,k),max(j,k)),('I',min(i,r),max(i,r)),
            ('X',j,r),('X',k,i))


def audit(n,E,stats,mark):
    P,T = [dict() for _ in range(n)],[dict() for _ in range(n)]
    G = set()
    for a,j,t in E:
        assert a not in P[j] and t not in T[j] and (a,t) not in G
        P[j][a],T[j][t] = t,a
        G.add((a,t))
    M2 = 0
    roots = defaultdict(list)
    for b in range(n):
        for t,i in T[b].items():
            for j in range(n):
                if i not in P[j] or t not in T[j]:
                    continue
                a,c = T[j][t],P[j][i]
                if a in P[b] or c in T[b] or (a,c) in G:
                    continue
                if mark and (a+2*c+3*b+j+2*i+4*t)%5==0:
                    continue
                roots[b,a,c].append((j,i))
    M2 = sum(len(L)**2 for L in roots.values())
    R = {}
    adj = defaultdict(list)
    for root,L in roots.items():
        b,a,c = root
        if 2*len(L)*n**3<M2:
            continue
        for pair in combinations(L,2):
            idx = len(R)
            R[idx] = set((b,)+s for s in slots(pair))
            assert len(R[idx])==4
            for key in R[idx]:
                adj[key].append((idx,a,c,pair))
    assert len(adj)<=2*n**3
    assert 8*len(R)>=M2 or M2<4*n**3
    for (b,typ,u,v),L in adj.items():
        assert len({a for _,a,_,_ in L})==len({c for _,_,c,_ in L})==len(L)
        other = defaultdict(set)
        for idx,a,c,pair in L:
            if typ=='I':
                assert {i for j,i in pair}=={u,v}
            if typ=='J':
                assert {j for j,i in pair}=={u,v}
            if typ=='X':
                assert (u,v) not in pair
                assert sum(j==u or i==v for j,i in pair)==2
            for j,i in pair:
                if typ=='I' or (typ=='X' and i==v):
                    assert j not in other['I',i]
                    other['I',i].add(j)
                if typ=='J' or (typ=='X' and j==u):
                    assert i not in other['J',j]
                    other['J',j].add(i)
        stats['slots_'+typ] += 1
        stats['reused_'+typ] += len(L)>1
    for threshold in (max(1,(M2+64*n**3-1)//(64*n**3)),2,3):
        live = set(R)
        D = {k:{idx for idx,*_ in L} for k,L in adj.items()}
        todo = [k for k,L in D.items() if len(L)<threshold]
        while todo:
            k = todo.pop()
            for idx in tuple(D[k]):
                live.remove(idx)
                for key in R[idx]:
                    D[key].remove(idx)
                    if len(D[key])==threshold-1:
                        todo.append(key)
        assert len(R)-len(live)<=len(D)*(threshold-1)
        assert all(len(D[key])>=threshold for idx in live for key in R[idx])
        stats['prunings'] += 1
        stats['removed'] += len(R)-len(live)
    stats['hosts_with_marks'] += 1


def trial(rng,steps,stats):
    # Resources are consecutive integers, and each root has its own new outer pair.
    records = [((0,0),(1,1))]
    roots = [[(0,0),(1,1)]]
    J = I = 2
    count = 6
    for op in steps:
        if op=='S':
            rng.choice(roots).append((J,I))
            J += 1
            I += 1
            count += 3
        else:
            (j,i),(k,r) = rng.choice(records)
            if op=='J':
                new = ((j,I),(k,I+1))
                I += 2
                count += 6
            elif op=='I':
                new = ((J,i),(J+1,r))
                J += 2
                count += 4
            else:
                new = ((j,I),(J,r)) if rng.randrange(2) else ((k,I),(J,i))
                J += 1
                I += 1
                count += 5
            records.append(new)
            roots.append(list(new))
        stats['step_'+op] += 1
    used = {u for L in roots for u in L}
    assert all((j,r) not in used and (k,i) not in used for (j,i),(k,r) in records)
    E = {(i,J,i) for i in range(I)}
    for l,L in enumerate(roots):
        for j,i in L:
            E.update([(I+l,j,i),(i,j,I+l)])
    assert len(E)==count
    assert sum(len(set(col)) for col in zip(*E))==count+3
    for pair in combinations(range(3),2):
        assert len({tuple(e[d] for d in pair) for e in E})==count
    for four in combinations(E,4):
        assert sum(len(set(col)) for col in zip(*four))>7
        stats['four_tests'] += 1
    stats['abstract_patterns'] += 1
    return max(I+len(roots),J+1),E


if __name__=='__main__':
    stats = Counter()
    rng = Random(283146)
    boards = list(systems())
    boards += [template(2,7,Counter()),template(3,5,Counter())]
    for e in range(9,31):
        h,s = divmod(e,3)
        ops = (['X' if s==2 else 'I'] if s else [])+['S']*(h-2-int(s!=0))
        n,E = trial(rng,ops,stats)
        assert len(E)==e
        boards.append((n,E))
    for k in range(100):
        ops = [rng.choice('JSIX') for _ in range(1+k%6)]
        boards.append(trial(rng,ops,stats))
    for n,E in boards:
        for mark in (False,True):
            audit(n,E,stats,mark)
    print(dict(stats))
