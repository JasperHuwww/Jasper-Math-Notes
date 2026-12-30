"""Integer audit for shadow-transfer.md. No matrix numerical library needed."""
from collections import Counter
from itertools import product, permutations
from random import Random

from check_isolated_arcs import systems
from check_prism_obstruction import links

rng = Random(299230)
stats = Counter()


def check(n,edges):
    E = set(edges)
    at = links(E)
    R = range(n)
    pairs = list(product(R,repeat=2))
    F,G,H = [{(x,y):int((i,j,x,y) in at) for x,y in pairs}
             for i,j in [(0,1),(0,2),(1,2)]]
    f,g,h = [{p:2*v-1 for p,v in B.items()} for B in (F,G,H)]
    alpha = [[2*sum(e[i]==x for e in E)-n for x in R] for i in range(3)]
    vx,vy,vz = [sum(v*v for v in A) for A in alpha]
    C = {(x,y):sum(g[x,z]*h[y,z] for z in R) for x,y in pairs}
    L = {(x,z):sum(f[x,u]*h[u,z] for u in R) for x,z in pairs}
    A = {(x,u):sum(g[x,z]*g[u,z] for z in R) for x,u in pairs}
    D = sum(f[p]*C[p] for p in pairs)
    S = sum(c*c for c in C.values())
    assert S == sum(sum(g[x,z]*g[x,w] for x in R)*sum(h[y,z]*h[y,w] for y in R)
                    for z,w in pairs)
    p,b = Counter(),Counter()
    for e in E:
        x,y,z = e
        for k,i,j in [(0,1,2),(1,0,2),(2,0,1)]:
            pos,neg=0,0
            for u in R:
                v=at.get((k,i,e[k],u))
                if v is None or u==e[i]:
                    continue
                left, right = (i,j,u,e[j]) in at, (i,j,e[i],v) in at
                pos += int(left and right)
                neg += int(not (left or right))
            p[k] += pos
            b[k] += neg
            if k==0:
                assert C[x,y]+L[x,z]+alpha[1][y]+alpha[2][z] == 4*(1+pos-neg)
                assert (1+pos-neg)**2<=n*(1+pos+neg)
                stats['cell_id'] += 1
    for k,W in enumerate([vy+vz,vx+vz,vx+vy]):
        assert 4*(len(E)+p[k]-b[k])==n*(2*len(E)-n*n)+D+W
        stats['scalar'] += 1
    occupied = sum(F[pair]*C[pair]**2 for pair in pairs)
    assert S==2*occupied-sum(f[pair]*C[pair]**2 for pair in pairs)
    assert occupied<=64*n*(len(E)+p[0]+b[0])+4*(sum(v*v for v in L.values())+n*(vy+vz))
    V = sum(a*a for a in A.values())
    T = sum(A[x,u]*F[u,y]*g[u,z] for x,y,z in E for u in R)
    diag = sum(A[x,x]*g[x,z] for x,y,z in E)
    assert diag == len(E)*n
    assert abs(T-diag)<=n*(b[1]+p[1])
    U = sum(A[x,u]*f[u,y]*g[u,z] for x,y,z in E for u in R)
    assert 4*T == V+sum(A[x,u]*alpha[0][u] for x,u in pairs)+2*U
    # Test the two Cauchy terms using arbitrary integer splittings.
    H1 = {a:(rng.choice([-2,-1,1,2]) if rng.randrange(5)==0 else 0) for a in pairs}
    H0 = {a:f[a]-H1[a] for a in pairs}
    op0 = max(max(sum(abs(H0[x,y]) for x in R) for y in R),
              max(sum(abs(H0[x,y]) for y in R) for x in R))
    sq1 = sum(v*v for v in H1.values())
    for j in (1,2):
        test = sum(H1[a]*C[a]**j for a in pairs)
        assert test**2<=sq1*S*n**(2*j-2)
        assert abs(sum(H0[a]*C[a]**j for a in pairs))<=op0*n**(j+1)
        stats['product_tests']+=1
    for weight in [A,{(x,u):A[x,u]*A[x,u] for x,u in pairs}]:
        Vw = sum(v*v for v in weight.values())
        U1 = sum(weight[x,u]*H1[u,y]*g[u,z] for x,y,z in E for u in R)
        assert U1*U1 <= n*n*sq1*Vw
        stats['gram_tests']+=1
    # Entrywise powers in (8)-(11). A stores n times the normalized kernel.
    assert sum(v**3 for v in A.values()) >= 0
    assert sum(v**2*(n+v)*v for v in A.values()) >= sum(v**4 for v in A.values())
    neg = Counter()
    pos = Counter()
    for x,y,z in E:
        for u in R:
            if x==u or not F[u,y]:
                continue
            w=at[0,1,u,y]
            if g[x,w]==g[u,z]:
                (pos if g[x,w]==1 else neg)[x,u]+=1
    assert (sum(neg[q]*A[q] for q in pairs))**2<=b[1]*sum(neg[q]*A[q]**2 for q in pairs)
    for k in (1,2,3):
        W={a:v**k for a,v in A.items()}
        T=sum(W[x,u]*g[u,z] for x,y,z in E for u in R if F[u,y])
        U=sum(W[x,u]*f[u,y]*g[u,z] for x,y,z in E for u in R)
        assert T==len(E)*n**k+sum(W[q]*(pos[q]-neg[q]) for q in pairs)
        assert 4*T==sum(W[x,u]*(A[x,u]+alpha[0][u]) for x,u in pairs)+2*U
        stats['signed_powers']+=1
    stats['angles_neg']+=sum(b.values())
    stats['angles_pos']+=sum(p.values())
    stats['boards']+=1


if __name__=='__main__':
    for n,E in systems():
        check(n,E)
    for n in (1,2,4,8,16):
        for rate in range(11):
            base = [(x,y,x^y) for x,y in product(range(n),repeat=2) if rng.randrange(10)<rate]
            for order in permutations(range(3)):
                check(n,[tuple(e[i] for i in order) for e in base])
    print(dict(stats))

