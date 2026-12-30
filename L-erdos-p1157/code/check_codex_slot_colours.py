"""Exact finite accounting in slot-colours.md, including the cut defects."""
from itertools import product
from random import Random
from math import prod

rng = Random(1157278)


def full_assignment(colours,classes):
    full = [None]*len(colours)
    defect = 0
    for j in set(classes):
        members = [u for u,c in enumerate(classes) if c==j]
        a0,a1 = [sum(colours[u]==b for u in members) for b in (0,1)]
        k = len(members)
        ones = min(k,2*a1)
        for t,u in enumerate(members):
            full[u] = int(t<ones)
        assert abs(k-ones-2*a0)+abs(ones-2*a1) == abs(k-2*a0-2*a1)
        defect += abs(k-2*a0-2*a1)
    return full,defect


def test_steps():
    scores = repeats = 0
    for n in range(1,8):
        for trial in range(14):
            N = rng.randrange(1,5)
            classes = [rng.randrange(N) for _ in range(n)]
            data = [rng.randrange(-1,2) for _ in range(n)]
            bits,cost = full_assignment(data,classes)
            for l in range(1,5):
                coeff = {b:rng.choice([-1,1]) for b in product(range(N),repeat=l)}
                for word in product((0,1),repeat=l):
                    def by_slots(values):
                        ans = 0
                        for us in product(range(n),repeat=l):
                            if all(values[u]==b for u,b in zip(us,word)):
                                ans += coeff[tuple(classes[u] for u in us)]
                        return ans
                    def by_class(values):
                        weights = [[sum(c==j and b==v for c,v in zip(classes,values))
                                    for j in range(N)] for b in word]
                        return sum(f*prod(w[a] for a,w in zip(key,weights)) for key,f in coeff.items())
                    a,b = by_slots(data),by_slots(bits)
                    assert (a,b) == (by_class(data),by_class(bits))
                    assert abs(b-2**l*a) <= cost*l*(2*n)**(l-1)
                    scores += 1
                    repeats += n**l-prod(max(n-k,0) for k in range(l))
    return scores,repeats


def test_actual():
    boards = lists = pairs = 0
    for n in range(2,10):
        for _ in range(9):
            def perm():
                return rng.sample(range(n),n)
            rows,labels,syms = perm(),perm(),perm()
            P = {(x,j):syms[(rows[x]+labels[j])%n]
                 for x,j in product(range(n),repeat=2) if rng.randrange(4)}
            H = {(j,u) for (x,j),u in P.items()}
            M = {(x,u):j for (x,j),u in P.items() if rng.randrange(5)}
            S = {v for v in range(n) if rng.randrange(5)}
            # Optional slot thinning gives the same accounting.
            L = {(u,v) for u,v in product(S,repeat=2) if rng.randrange(4)}
            for x,y in product(range(n),repeat=2):
                slots = [(M[x,z],M[y,z]) for z in range(n)
                         if M.get((x,z)) in S and M.get((y,z)) in S]
                if not slots:
                    continue
                lists += 1
                assert len(set(j for j,o in slots))==len(set(o for j,o in slots))==len(slots)
                def bit(j,o,r):
                    return -1 if (r,o) not in P else int((j,P[r,o]) in H)
                W = [[bit(j,o,r) for j,o in slots] for r in range(n)]
                for u,(j,o) in enumerate(slots):
                    assert sum(row[u]==1 for row in W)==sum((j,v) in H and (o,v) in H for v in range(n))
                arcs = []
                for u,(j,o) in enumerate(slots):
                    for w,(d,i) in enumerate(slots):
                        pairs += 1
                        if not ((j,o) in L and (i,o) in L and (o,d) in L):
                            continue
                        arcs.append((u,w))
                        both = sum(row[u]==row[w]==1 for row in W)
                        assert both==sum((r,o) in P and (r,i) in P and
                                         (j,P[r,o]) in H and (d,P[r,i]) in H for r in range(n))
                        domains = [row for row in W if min(row[u],row[w])>=0]
                        a0 = sum(row[u]==row[w]==0 for row in domains)
                        assert both-a0 == sum(row[u]+row[w]-1 for row in domains)
                        assert 2*(both+a0)-len(domains)==sum((2*row[u]-1)*(2*row[w]-1)
                                                            for row in domains)
                mono = lambda w: sum(w[u]==w[v] for u,v in arcs)
                minimum = min(mono(w) for w in product((0,1),repeat=len(slots)))
                # Exact finite residual on one simultaneous candidate law.
                full = [full_assignment(row,[s//3 for s in range(len(slots))])[0] for row in W]
                target = sum(sum(row[u]==row[v]==1 for row in W) for u,v in arcs)
                fairness = sum(abs(sum(row[u]+row[v]-1 for row in full)) for u,v in arcs)
                partial = sum(abs(sum(int(f[u]==f[v]==1)-4*int(w[u]==w[v]==1)
                                      for w,f in zip(W,full))) for u,v in arcs)
                assert n*minimum <= sum(mono(w) for w in full) <= 8*target+fairness+2*partial
            boards += 1
    return boards,lists,pairs


if __name__ == "__main__":
    print("Scores and repeated-index terms",test_steps())
    print("Boards, lists, ordered pairs",test_actual())
