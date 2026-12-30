"""Small palette optimizations. Colours are numbered starting at one, zero is blank."""
from itertools import product,combinations
from random import Random


def independent_masks():
    # Order lexicographic in two row coordinates and one central digit.
    v = list(product(range(3), repeat=3))
    closed = []
    for i,(a,b,c) in enumerate(v):
        closed.append(sum(1<<j for j,(d,e,f) in enumerate(v)
                          if (f-c-a*e+b*d)%3==0))

    def search(x,free):
        yield x
        while free:
            bit = free & -free
            free ^= bit
            yield from search(x|bit,free & ~closed[bit.bit_length()-1])

    masks = list(search(0,(1<<27)-1))
    bysize = [sum(bin(x).count("1")==s for x in masks) for s in range(8)]
    best = [x for x in masks if bin(x).count("1")==6]
    assert len(best)>0 and sum(bysize[:7])==len(masks)
    byvertex = [[x for x in masks if (x>>i)&1] for i in range(27)]
    for family in byvertex:
        family.sort(key=lambda x: -bin(x).count("1"))

    def cover(mask,k,goal):
        if goal<=0:
            return []
        n = bin(mask).count("1")
        if min(6*k,n)<goal:
            return None
        i = (mask & -mask).bit_length()-1
        for x in byvertex[i]:
            size = bin(x).count("1")
            if size+6*(k-1)<goal:
                break
            if (mask & x)!=x:
                continue
            t = cover(mask^x,k-1,goal-size)
            if t is not None:
                return [x]+t
        if n>goal:
            return cover(mask^(1<<i),k,goal)
        return None

    scores = []
    for k in range(1,8):
        for goal in range(min(k*6,27),-1,-1):
            t = cover((1<<27)-1,k,goal)
            if t is not None:
                assert sum(bin(x).count("1") for x in t)==goal
                assert not any(x&y for x,y in combinations(t,2))
                scores.append(goal)
                break
        if scores[-1]==27:
            break
    return bysize,scores


def test_rewards():
    # The integer graph at m=3,k=1,B=3 has nine test vertices.
    cells = [(u,v,-u-v) for u,v in product(range(3),repeat=2)]
    def row(x):
        return (x[0]+2*x[1])%3
    edges = [(i,j,d) for (i,x),(j,y) in combinations(enumerate(cells),2)
             for d in range(3) if x[d]==y[d] and row(x)!=row(y)]
    assert len(edges)==9+9+5
    rng = Random(11571179)
    count = 0
    for _ in range(12):
        conflicts = [{(a,b) for a,b in [(1,1),(1,2),(2,2)] if rng.randrange(2)}
                     for d in range(3)]
        reward = [0,rng.randrange(1,7),rng.randrange(1,7)]
        opt = 0
        for col in product(range(3),repeat=9):
            def ok(a,b,d):
                return (min(a,b),max(a,b)) not in conflicts[d]
            if any(not ok(col[i],col[j],d) for i,j,d in edges):
                continue
            # Enlarge each tag's lookup greedily, then take best common colours.
            tables = [{(x[d],row(x)):set() for x in cells} for d in range(3)]
            for i,x in enumerate(cells):
                for d in range(3):
                    if col[i]:
                        tables[d][x[d],row(x)].add(col[i])
            for d,lookup in enumerate(tables):
                for (tag,r),s in lookup.items():
                    for c in (1,2):
                        if all(ok(c,y,d) for (u,r1),old in lookup.items()
                               if u==tag and r1!=r for y in old):
                            s.add(c)
            picked = []
            for x in cells:
                cand = [tables[d][x[d],row(x)] for d in range(3)]
                s = set.intersection(*cand)
                best = max([0]+list(s),key=lambda j:reward[j])
                vals = sorted(set(reward))
                inc = 0
                for lo,hi in zip(vals,vals[1:]):
                    inc += (hi-lo)*sum((-1)**(t-1)
                          for t in (1,2) for U in combinations([c for c in (1,2) if reward[c]>=hi],t)
                          if all(set(U)<=T for T in cand))
                assert inc==reward[best]
                picked.append(best)
            assert all(ok(picked[i],picked[j],d) for i,j,d in edges)
            assert sum(map(reward.__getitem__,picked))>=sum(map(reward.__getitem__,col))
            opt = max(opt,sum(map(reward.__getitem__,col)))
            count += 1
        assert opt>0
    return len(edges),count


if __name__ == "__main__":
    print("P2 sizes and coverage",independent_masks(),flush=True)
    print("integer edges and reward checks",test_rewards())

