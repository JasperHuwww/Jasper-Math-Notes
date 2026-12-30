"""Local compatibility of the cross signs on two subdivided stars."""
from itertools import product
from collections import defaultdict, Counter


def star(side, direction, block):
    edges = []
    for i in range(3):
        edges.extend([(0,i,i+1),(i+1,(i+direction)%3,i+1)])
    if side:
        edges = [(z,i,x) for x,i,z in edges]
    return [(x+4*block,i,z+4*block) for x,i,z in edges]


def solve(left,right):
    adj = defaultdict(list)
    equations = []
    def add(a,b,sign):
        adj[a].append((b,sign))
        adj[b].append((a,sign))
        equations.append((a,b,sign))
    for L,R in ((left,right),(right,left)):
        for x,i,t in L:
            for p,b,z in R:
                if i != b:
                    continue
                add((p,t),(x,z),-1)
                for a,j,u in L:
                    if u!=t or i==j:
                        continue
                    for y,k,v in L:
                        if y==x and k==j:
                            add((p,v),(a,z),1)
    values = {}
    count = 0
    for root in adj:
        if root in values:
            continue
        count += 1
        values[root] = 1
        stack = [root]
        while stack:
            a = stack.pop()
            for b,s in adj[a]:
                if b not in values:
                    values[b] = s*values[a]
                    stack.append(b)
    assert all(values[a]*values[b]==s for a,b,s in equations)
    return len(adj),count


if __name__ == "__main__":
    stats = Counter()
    for a,b,d,e in product((0,1),(0,1),(-1,1),(-1,1)):
        stats[a==b,d==e,solve(star(a,d,0),star(b,e,1))] += 1
    assert sum(stats.values())==16
    for key,value in sorted(stats.items()):
        print(key,value)

