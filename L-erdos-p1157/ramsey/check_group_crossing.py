"""Independent finite group checks. All comparisons use integer normalization."""
from collections import Counter
from itertools import product
from random import Random


def inspect(G, k2, f, stats, full):
    n=len(G)
    V=range(n)
    inv=[row.index(0) for row in G]
    def R(x,y,i,j):
        u,v=G[x][i],G[y][j]
        return f[x][y]*f[u][y]*f[x][v]*f[u][v]
    A=[[[f[G[s][i]][i]*f[G[s][j]][j]*f[G[s][i]][j]*f[G[s][j]][i]
         for j in V] for i in V] for s in V]
    e=p=corr=0
    for x,y,g in product(V,repeat=3):
        u,v=G[x][g],G[y][g]
        S=R(x,y,g,g)
        assert S==A[G[x][inv[y]]][y][v]
        assert R(x,y,G[g][g],G[g][g])==S*R(u,y,g,g)*R(x,v,g,g)*R(u,v,g,g)
        e+=S==1
        p+=f[x][y]==f[x][v]==f[u][y]==f[u][v]
        corr+=f[x][y]*f[u][G[y][inv[g]]]
    X=sum(sum(row)**2 for row in f)
    Y=sum(sum(col)**2 for col in zip(*f))
    Z=sum(sum(f[G[s][i]][i] for i in V)**2 for s in V)
    assert 8*p==2*e+corr+2*X+2*Y+Z
    if n%2==1:
        assert 5*e>=n**3 and 120*p>=n**3
        stats["odd boards"]+=1
    three=four=deg=tri=0
    for s in V:
        K=A[s]
        for i,j in product(V,repeat=2):
            q=sum(K[i][h]*K[h][j] for h in V)
            four+=q*q
            three+=q*K[i][j]
            tri+=sum(K[i][h]==K[h][j]==K[i][j]==1 for h in V)
        deg+=sum(sum(v==1 for v in row)**2 for row in K)
    assert n**4+three==2*(3*n*e-6*deg+4*tri)
    assert tri<=6*p*n
    assert n**4+three<=6*e*n-12*deg+48*p*n
    if not k2:
        assert 25840*p>=11*n**3
    assert 4*four<=(2+k2)*n**5+(2-k2)*n*three
    assert 16*e>=(2-k2)*n**3
    assert four*n**7 >= (n**3-2*e)**4
    if full:
        rhs=lhs=0
        for x,y,i,j in product(V,repeat=4):
            q=R(x,y,i,j)
            rhs+=q*R(x,y,j,i)
            for t in V:
                v=G[y][inv[t]]
                s=G[x][inv[v]]
                a,b,c,d=v,G[v][i],y,G[y][j]
                K=A[s]
                term=q*R(G[x][t],v,j,i)
                assert term==K[a][c]*K[a][d]*K[b][c]*K[b][d]
                lhs+=term
        assert lhs==four and rhs==three
        stats["crossings"]+=n**5
        stats["diagonal crossings"]+=n**4
    stats["boards"]+=1
    stats["squares"]+=n**3
    stats["negative base correlation"]+=corr<0


def main():
    stats=Counter()
    rng=Random(1157986)
    for n in range(1,4):
        G=[[(i+j)%n for j in range(n)] for i in range(n)]
        for bits in product((-1,1), repeat=n*n):
            inspect(G,0,[bits[a:a+n] for a in range(0,n*n,n)],stats,True)
    for n in (4,5,6,8,10):
        for dihedral in (False,True) if n in (6,8,10) else (False,):
            h=n//2
            def entry(i,j):
                if not dihedral:
                    return (i+j)%n
                return ((i//h)^(j//h))*h+(i+(-1)**(i//h)*j)%h
            G=[[entry(i,j) for j in range(n)] for i in range(n)]
            for k in range(40):
                f=[[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
                inspect(G,int(dihedral),f,stats,k<4)
    F=[[1-2*((sum((x>>i&1)*(y>>j&1) for i in range(3) for j in range(i+1))
              + sum((x>>i&1)*(x>>j&1)*(y>>(3-i-j)&1)
                    for i in range(3) for j in range(i+1,3)))%2)
        for y in range(8)] for x in range(8)]
    for x,y,g in product(range(8),repeat=3):
        assert F[x][y]*F[x^g][y]*F[x][y^g]*F[x^g][y^g]==(1 if g==0 else -1)
        stats["sharp binary"]+=1
    inspect([[x^y for y in range(8)] for x in range(8)],0,F,stats,True)
    H=[(a,b) for a in range(7) for b in range(3)]
    G=[[H.index(((a+c*pow(2,b,7))%7,(b+d)%3)) for c,d in H] for a,b in H]
    for _ in range(6):
        inspect(G,1,[[rng.choice([-1,1]) for _ in H] for _ in H],stats,False)
    print(stats)


if __name__=="__main__":
    main()
