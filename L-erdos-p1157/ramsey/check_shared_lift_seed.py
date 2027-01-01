"""Check the slot-collision bound in all orientations with the full denominator."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random
from fractions import Fraction as Q
from check_crossed_name_trace import groups


def collision_tests(G,h,partial,rng):
    m,H = len(G),range(len(G))
    maps = [rng.sample([i%h for i in H],m) for _ in range(2)]
    cap = (m+h-1)//h
    tbl = [(i,j,G[i][j]) for i,j in product(H,repeat=2)
           if not partial or rng.randrange(3)]
    out = []
    for p,q,r in permutations(range(3)):
        for nc in (2,4):
            sources = [q,q] if nc==2 else [q,q,r,r]
            # Each map uses an independent source name variable and a pivot variable.
            slots = [(i,nc+j) for i in range(nc) for j in range(2)]
            lookup = [{(e[side],e[p]):(maps[0][e[0]],maps[1][e[1]]) for e in tbl}
                      for side in sources]
            for a,b in combinations(slots,2):
                var = sorted(set(a+b))
                same = 0
                for z in product(H,repeat=len(var)):
                    args = dict(zip(var,z))
                    x = lookup[a[0]].get((args[a[0]],args[a[1]]))
                    y = lookup[b[0]].get((args[b[0]],args[b[1]]))
                    same += x is not None and x==y
                assert same <= cap*m**(len(var)-1)
                out.append(Q(same,cap*m**(len(var)-1)))
    return out


if __name__=="__main__":
    rng = Random(11571364)
    tests = []
    for name,G in groups():
        if name not in ("C3","S3","D8"):
            continue
        for h in (2,len(G)-1,len(G)+2):
            for partial in (False,True):
                tests.extend(collision_tests(G,h,partial,rng))
    print("slot pairs, maximum ratio to bound, tight",len(tests),max(tests),tests.count(1))

