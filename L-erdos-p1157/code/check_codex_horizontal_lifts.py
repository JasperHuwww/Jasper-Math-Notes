"""Latin lift, mixed tail and three-axis tests for horizontal-lifts.md."""

from itertools import product, permutations
from random import Random
from check_codex_horizontal import times, inv, lab, read, adjacent

rng = Random(11570760)
p = 3
G = list(product(product(range(3),repeat=2),range(3)))
triples = [(x,y,lab(x,y,p)) for x,y in product(G,repeat=2)]


def axes(x,y,z):
    return ((x,y,z),(inv(z,p),inv(x,p),y),(z,inv(y,p),x))


def rotate():
    images = [set() for _ in range(3)]
    for x,y,z in triples:
        for i,(a,b,c) in enumerate(axes(x,y,z)):
            assert lab(a,b,p)==c
            images[i].add((a,b))
    assert all(len(s)==len(G)**2 for s in images)
    labels = [rng.choice(G) for _ in range(6)]
    independent = set()
    for v in rng.sample(G,len(G)):
        if not any(adjacent(v,w,p) for w in independent):
            independent.add(v)
    survived = [set() for _ in range(3)]
    for x,y,z in triples:
        charts = axes(x,y,z)
        if all(read(times(labels[2*i],a,p),times(labels[2*i+1],b,p),p) in independent
               for i,(a,b,c) in enumerate(charts)):
            for i,(a,b,c) in enumerate(charts):
                survived[i].add((a,b))
    for board in survived:
        for a,b in board:
            for g in G:
                if g[0]!=(0,0):
                    assert (times(a,g,p),b) not in board or (a,times(b,g,p)) not in board
    return 3*len(triples)


def test_lift():
    # Project to the first coordinate in each fibre of arbitrary size <=6.
    h = rng.randrange(2,7)
    lift = {(x,y):rng.sample(range(h),h) for x,y,z in triples}
    R,C = [{x:rng.sample(range(h),rng.randrange(h+1)) for x in G} for _ in range(2)]
    def select(D):
        return {x:rng.choice(v) for x,v in D.items() if v}
    r,c = select(R),select(C)
    T = {(x,y):(z,lift[x,y][(r[x]+c[y])%h]) for x,y,z in triples
         if x in r and y in c and rng.randrange(4)}
    assert len({(x,t) for (x,y),t in T.items()})==len(T)
    assert len({(y,t) for (x,y),t in T.items()})==len(T)
    actual = {(x,y,u,v) for (x,y),t in T.items() for (u,v),s in T.items()
              if s==t and (x,v) in T and (u,y) in T}
    coloured = set()
    for (x,y),t in T.items():
        for g in G:
            u,v=times(x,g,p),times(y,g,p)
            if (u,v) in T and (x,v) in T and (u,y) in T and T[u,v][1]==t[1]:
                coloured.add((x,y,u,v))
    assert actual==coloured
    return len(actual)


def tail():
    # Many-to-one coordinates on the additive Latin table of order 81.
    N=81
    X=[i%9 for i in range(N)]
    board=[(i,j,(i+j)%N) for i in range(N) for j in range(N) if rng.randrange(4)]
    domains=[set(i for i in range(N) if rng.random()<rng.random()) for _ in range(3)]
    board=[t for t in board if all(t[k] in domains[k] for k in range(3))]
    counts=[[sum(X[i]==a for i in domain) for a in range(9)] for domain in domains]
    pairs=0
    for A,B in permutations(range(3),2):
        for q,Q in combinations:
            m=sum(counts[A][X[t[A]]]<=q and counts[B][X[t[B]]]>Q for t in board)
            assert m*Q<=q*N*N
            pairs+=1
    return pairs


if __name__=="__main__":
    combinations = [(a,b) for a in range(1,9) for b in range(a+1,10)]
    print("axis changes",rotate())
    print("lifted readings",sum(test_lift() for _ in range(24)))
    print("mixed bounds",sum(tail() for _ in range(12)))
