"""Exact finite error accounting for symmetric-centres §3 and the gluing of labels."""
from collections import Counter
from itertools import product
from math import prod
from random import Random
from check_codex_pivots import partial_latin

rng = Random(12226)
stats = Counter()


def signs(n):
    return [rng.choice((-1,1)) for _ in range(n)]


def check(E,n,full=False):
    L = range(n)
    P = [dict() for _ in L]
    f,h = [[-1]*n for _ in L], [[-1]*n for _ in L]
    for x,i,z in E:
        P[i][x] = z
        f[x][i] = h[i][z] = 1
    U = {x for x in L if full or rng.randrange(3)}
    V = {z for z in L if full or rng.randrange(3)}
    C = [signs(n) for _ in L]
    s = [signs(n) for _ in L]
    S = [{k for k in L if k!=i and rng.randrange(3)} for i in L]
    for i,j in product(L,repeat=2):
        if i==j:
            continue
        tests=S[i]
        common=tests & S[j]
        p={x for x in U if f[x][i]!=f[x][j]}
        for a in (-1,1):
            q={z for z in V if h[i][z]!=a*h[j][z]}
            shared=[k for k in common if s[k][i]*s[k][j]==a]
            used=set()
            for k in shared:
                for x,z in P[k].items():
                    if x in U and z in V:
                        d = sum(f[x][r] != C[k][x]*s[k][r]*h[r][z] for r in (i,j))
                        assert int((x in p)!=(z in q)) <= d
                        if x in p and z in q:
                            assert (x,z) not in used
                            used.add((x,z))
                        stats['reverse cancellations'] += 1
            assert len(used) <= len(p)*len(q)
            # Charge errors on U one row at a time. No prescribed centre at j.
            for x in U & P[j].keys():
                wrong=active=mass_f=mass_b=0
                if x not in P[i]:
                    assert x in p
                    continue
                z,zp=P[i][x],P[j][x]
                for k in tests:
                    b=a*C[i][x]*s[i][k]*h[k][zp]
                    wrong += b!=f[x][k]
                    mass_f+=f[x][k]
                    mass_b+=b
                    if x not in P[k]:
                        continue
                    active += b!=f[x][k]
                    t=P[k][x]
                    charge = ((C[i][x]*s[i][k]*h[k][z]!=f[x][k])
                              + (h[k][z]!=-h[i][t]) + (h[k][zp]!=-h[j][t])
                              + (t not in V or t in q))
                    assert int(b!=f[x][k]) <= charge
                    stats['active comparisons']+=1
                assert 2*wrong == 4*active+mass_b-mass_f
                assert 2*wrong <= 4*active+abs(mass_b)+abs(mass_f)
                stats['completed rows']+=1
    stats['systems']+=1


def average_check():
    for _ in range(1200):
        n = rng.randrange(2,12)
        labels=list(range(n))
        rng.shuffle(labels)
        q=rng.randrange(1,n+1)
        classes=[labels[r::q] for r in range(q)]
        centre=signs(n)
        domain=[rng.randrange(2) for _ in labels]
        s=signs(n)
        p=rng.randrange(1,7)
        u=signs(p)
        v=[signs(p) for _ in labels]
        for group in classes:
            a = sum(domain[i] for i in group)*prod(u)
            b = sum(domain[i]*centre[i]**(p%2)*prod(v[i]) for i in group)
            err = sum(domain[i]*(u[j]!=centre[i]*s[j%n]*v[i][j])
                      for i in group for j in range(p))
            assert abs(a-prod([s[j%n] for j in range(p)])*b)<=2*err
            stats['group products']+=1


if __name__ == '__main__':
    for E in partial_latin(3):
        check(E,3)
    for n in (4,6,9,13):
        for u in range(32):
            T=rng.sample(range(n),n)
            check([(x,i,T[(x+i)%n]) for x,i in product(range(n),repeat=2)
                   if rng.randrange(4)],n,full=(u%3==0))
    average_check()
    print(dict(stats))
