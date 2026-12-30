"""Finite seed incidences and approximation margins in pair-face-residuals."""
from collections import Counter
from itertools import product
from random import Random

rnd = Random(1157290)
tot = Counter()


def check(n):
    S = range(n)
    pairs = list(product(S,repeat=2))
    E = {(a,t):(3*a+t)%n for a,t in pairs if rnd.random()<.93}
    T = {(k,t):a for (a,t),k in E.items()}
    J = {(a,k):t for (a,t),k in E.items()}
    assert len(T)==len(J)==len(E)
    A = {cell for cell in E if rnd.random()<.9}
    B = {cell for cell in E if rnd.random()<.8}
    Y0 = {i for i in S if rnd.random()<.93}
    D = {(i,j) for i in S for j in S if i!=j and rnd.random()<.88}
    L = {(i,j) for i in Y0 for j in Y0 if rnd.random()<.87}
    seeds = []
    first,second,third = Counter(),Counter(),Counter()
    num = den = 0
    omega = 0
    for a,r,t,u in product(S,repeat=4):
        corners = [(a,t),(a,u),(r,t),(r,u)]
        if any(c not in A for c in corners):
            continue
        param = (a,r,t,u)
        labs = [E[c] for c in corners]
        H = {k for k in S if all((i,k) in L for i in labs)}
        K = {k for k in H if all((i,k) in D for i in labs)}
        chosen = {k for k in K if (k,t) in T and (T[k,t],t) in B}
        if not chosen:
            continue
        omega += 1
        V = {z for z in S if rnd.randrange(2)}
        U = {y for y in S if rnd.randrange(2)}
        cutoff = rnd.randrange(1,n+1)
        low = set()
        for y in S:
            cells = [z for z in S if (y,z) in B and E[y,z] in H]
            b = len(cells)
            d = sum(z in V for z in cells)
            cost = sum((y in U)!=(z in V) for z in cells)
            assert cost==abs(d-b*(y in U))
            # The column weight may be thresholded only after choosing cutoff.
            mu = rnd.randrange(0,n+1)
            if 4*d>=3*cutoff and 2*mu<cutoff:
                assert 4*abs(mu-d)>cutoff
            if y not in U and 2*mu>=cutoff:
                assert 2*(abs(mu-d)+cost)>=cutoff
            if b<cutoff:
                low.add(y)
                num += sum(k in H and (y,k) in J and (y,J[y,k]) in B for k in S)
                den += cutoff-1
            tot['degree identities']+=1
        for j in chosen:
            y = T[j,t]
            if y not in low:
                continue
            assert J[y,j]==t
            seeds.append((param,y,j))
            first[param,j]+=1
            second[param,y]+=1
            third[y,j]+=1
        tot['parameters']+=1
    assert len(seeds)<=num<=den
    assert all(v<=1 for v in first.values())
    assert all(v<=1 for v in second.values())
    assert all(v<=n**3 for v in third.values())
    # Relative pair loads after uniform independent cloning of the three parts.
    if omega:
        common = n*omega
        k,w = common//omega,common//n
        assert common**2<=n**5*k*w
        assert common**2*n**3<=n**5*w*w
    tot['seed triangles']+=len(seeds)
    tot['all low triangles']+=num
    tot['boards']+=1


if __name__=="__main__":
    for n in (4,5,7,8):
        for _ in range(10):
            check(n)
    print(dict(tot))
