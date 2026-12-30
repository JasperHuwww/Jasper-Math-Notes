"""Testing full Latin links, mask restrictions and the predicted obstruction."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(11571099)


class Example:
    # Represent odd base points by r and even points by nonzero p in F_2^(k-1).
    # At odd point r store its private bit in the otherwise unused slot r.
    def __init__(self, k, reverse=None):
        self.O = range(1 << (k-1))
        self.reverse = reverse if reverse is not None else {
            e: rng.randrange(2) for e in combinations(self.O,2)}
        self.b = 1 << len(self.O)

    def index(self,u,v):
        assert u!=v
        return int(u>v)^self.reverse[tuple(sorted((u,v)))]

    def f(self,c,u,v):
        return c>>self.index(u,v)&1

    def colour(self,u,v,y):
        return ((y>>u&1)<<self.index(u,v))|((y>>v&1)<<self.index(v,u))

    def third(self,u,v,x,z):
        y = (((x^z)>>v&1)<<u)|(((x^z)>>u&1)<<v)
        c = self.colour(u,v,y)
        for w in self.O:
            if w not in (u,v):
                t = 1^((x^z)>>w&1)^self.f(c,u,w)^self.f(c,v,w)^self.f(c,w,w^u^v)
                y |= t << w
        return y

    def recover(self,u,v,x,y):
        z = x ^ ((y>>u&1)<<v) ^ ((y>>v&1)<<u)
        c = self.colour(u,v,y)
        for w in self.O:
            if w not in (u,v):
                z ^= (1^(y>>w&1)^self.f(c,u,w)^self.f(c,v,w)^self.f(c,w,w^u^v))<<w
        return z

    def retained(self,u):
        return [x for x in range(self.b) if not (x>>u&1)]


def exhaustive():
    count = tests = leakage = 0
    for order in range(64):
        e = Example(3,{pair:order>>i&1 for i,pair in enumerate(combinations(range(4),2))})
        A = {u:e.retained(u) for u in e.O}
        hit = {}
        mid = {}
        for u,v in combinations(e.O,2):
            for x,z in product(range(e.b),repeat=2):
                y = e.third(u,v,x,z)
                assert e.third(v,u,z,x)==y
                assert e.recover(u,v,x,y)==z and e.recover(v,u,z,y)==x
                c = e.colour(u,v,y)
                assert e.colour(v,u,y)==c
                count += 1
                for a,b,i,j in [(u,v,x,z),(v,u,z,x)]:
                    if j in A[b]:
                        hit.setdefault((a,i,b),Counter())[c]+=1
                        mid.setdefault((u^v,y,b),Counter())[c]+=1
                        if i not in A[a]:
                            leakage += 1
            for y in range(e.b):
                assert sum(e.recover(u,v,x,y) in A[v] for x in A[u])==e.b//4
        for t in mid.values():
            assert len(t)==1 and sum(t.values())==e.b//2
        for t in hit.values():
            assert sorted(t.values())==[e.b//4,e.b//4]
        for u,v in combinations(e.O,2):
            for x,z in product(A[u],A[v]):
                y = e.third(u,v,x,z)
                c = e.colour(u,v,y)
                for w in set(e.O)-{u,v}:
                    assert min(hit[u,x,w][c],hit[v,z,w][c],mid[u^v,y,w][c])==0
                    tests += 1
    print("full input pairs",count,"queries with unretained output",leakage,
          "retained external tests",tests)


def random_tests():
    n = 0
    for k in range(4,8):
        e = Example(k)
        for _ in range(2000):
            u,v,w = rng.sample(e.O,3)
            x,z = rng.randrange(e.b)&~(1<<u), rng.randrange(e.b)&~(1<<v)
            y = e.third(u,v,x,z)
            assert e.recover(u,v,x,y)==z and e.recover(v,u,z,y)==x
            c = e.colour(u,v,y)
            if (x>>w&1)==e.f(c,u,w) and (z>>w&1)==e.f(c,v,w):
                assert e.colour(w,u^v^w,y)!=c
            n+=1
    print("larger pairs",n)


if __name__=="__main__":
    exhaustive()
    random_tests()
