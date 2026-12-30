"""Exact checks for the separated lift. Base and position laws computed independently."""
from itertools import product, combinations
from math import comb
from random import Random
from check_codex_three_stars import create, unpack, cyclic

rng = Random(1157668)


def additive(m):
    B = cyclic(m)
    n = 1<<(3*m-1)
    count = 0
    # Characterize the full operation above each cell by binary additivity after
    # internal translations. Check all mixed four-point identities via one root.
    tests = []
    for i,j in product(range(m), repeat=2):
        zz = create(B,i,j,0,0)[0]
        if m<=3:
            pairs = product(range(n),repeat=2)
        else:
            pairs = ((rng.randrange(n),rng.randrange(n)) for _ in range(500))
        for x,y in pairs:
            co = create(B,i,j,x,y)
            assert co[0]==zz^create(B,i,j,x,0)[0]^create(B,i,j,0,y)[0]
            tests.append((co[1],x,y))
            count += 1
        if m<=3:
            # At selected bits level check both 2 by 2 maps explicitly.
            for a,c,e,d in product(range(2),repeat=4):
                z,t = create(B,i,j,a<<j | (c<<((i+j)%m))<<m,
                             e<<((i+j)%m) | (d<<i)<<m)
                f,g,o = unpack(z,m)
                assert ((f>>i)&1,(g>>j)&1)==(a^c^d,a^e^d)
    return count


def all_codes():
    # Small cyclic simplex codes of distance k-1. Compare all crossed pairs
    # against both tails by a subset table on colour masks.
    tot = 0
    for p in (2,3,5,7):
        C = [(tuple((x+a*y)%p for a in range(p))+(y,)) for x,y in product(range(p),repeat=2)]
        k = len(C[0])
        assert all(sum(a==b for a,b in zip(u,v))==1 for u,v in combinations(C,2))
        A = {x for x in range(1<<k) if 2*bin(x).count("1")<=k-2}
        possible = {u^v for u,v in product(A,repeat=2)}
        # Both tails have the same possible differences.
        for h in range(3):
            for s,i,j in product(C,repeat=3):
                if i==j:
                    continue
                def solve(w):
                    if h==0:
                        return tuple((a-b)%p for a,b in zip(s,w))
                    if h==1:
                        return tuple((a+b)%p for a,b in zip(s,w))
                    return tuple((b-a)%p for a,b in zip(s,w))
                assert solve(i) in C and solve(j) in C
                fixed = sum(1<<r for r,(a,b) in enumerate(zip(i,j)) if a!=b)
                d = ((1<<k)-1)^fixed
                assert fixed not in possible and fixed|d not in possible
                tot += 1
        # Exact pre-normalized four-word probability by the binary energy.
        hit = sum((x^y^z) in A for x,y,z in product(A,repeat=3))
        assert len(A)**4<=hit*(1<<k) and hit<=len(A)**3
    return tot


def parameters():
    checks = 0
    for den in range(3,18):
        for l in range(1,21):
            k = 2*2*l*l*den*den
            for p in (2,5):
                m = 1
                while m*l<4*k:
                    m *= p
                power = 2*l if p==2 else l
                assert p**power*comb(k,2*l) < m**(2*l)
                cost = (2*l if p==2 else 3*l)+k*(3*m-1)
                assert cost<=(700 if p==2 else 2000)*l**3*den**4
                checks += 1
    return checks


def actual_code(p,t):
    # Deterministic seeded search in the certified parameter range, plus all
    # word differences. Use epsilon 1/3 and map into blocks of s digits.
    l = 2
    k = 4*l*l*9
    s,m = 0,1
    while m*l<4*k:
        s += 1
        m *= p
    rows = [[rng.randrange(p) for _ in range(t)] for _ in range(s*k)]
    results = []
    for word in product(range(p),repeat=t):
        if not any(word):
            continue
        coords = [sum(x*y for x,y in zip(word,r))%p for r in rows]
        zeros = sum(not any(coords[j:j+s]) for j in range(0,s*k,s))
        assert zeros<2*l
        results.append(zeros)
    return m,len(results),max(results)


if __name__=="__main__":
    print("full local additive identities",sum(additive(m) for m in (1,2,3,5)),flush=True)
    print("distinct projected pairs",all_codes(),flush=True)
    print("parameter bounds",parameters(),flush=True)
    print("seeded codes",actual_code(2,4),actual_code(5,2))
