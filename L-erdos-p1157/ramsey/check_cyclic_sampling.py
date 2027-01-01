"""Independent finite audit of the row and entry marginals in cyclic-rows.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from check_common_holes import mixture, tables
from check_cyclic_rows import gap, a

stats = Counter()


def check(n,table,laws):
    stats['law choices'] += 1
    d = Q(len(table),n*n)
    N = range(n)
    pairs = {(i,j):{(x[i],x[j]) for x in table} for i,j in permutations(range(3),2)}
    # For each axis pair and each actual entry, compute the posterior first
    # and second moments of the conditional degree at the destination.
    moments = {}
    for i,j in pairs:
        for x,y in pairs[i,j]:
            m,v,total = Q(0),Q(0),Q(0)
            for p,mu in laws[i][0]:
                post = n*p*mu[x]
                f = sum(mu[s] for s in N if (s,y) in pairs[i,j])
                m += post*f
                v += post*f*f
                total += post
            assert total == 1 and v >= m*m
            moments[i,j,x,y] = m,v
    sums = Counter()
    for i,j,k in permutations(range(3)):
        F,G,H = pairs[i,j],pairs[i,k],pairs[j,k]
        output = {(x[i],x[j]):x[k] for x in table}
        for e in table:
            def at(u,v):
                return moments[u,v,e[u],e[v]]
            m,p = at(i,k)
            b,q = at(j,i)
            c,r = at(k,j)
            f,g = at(j,k)
            wt = Q(1,6*n*n)
            sums['M'] += wt*m*f
            sums['L'] += wt*m*b
            sums['T'] += wt*b
            sums['U'] += wt*q
            sums['S2'] += wt*((m+f-2*a)**2 + p-m*m+g-f*f)
            sums['S3'] += wt*((m+b+c-3*a)**2 + p-m*m+q-b*b+r-c*c)
            stats['posterior entries'] += 1
        for (x,s),p in laws[i][1].items():
            for (y,t),q in laws[j][1].items():
                if (x,y) not in F:
                    continue
                z = output[x,y]
                if (s,z) in G:
                    sums['P'] += p*q*((s,y) in F)/6
                    sums['Mraw'] += p*q*((t,z) in H)/6
                    sums['Lraw'] += p*q*((x,t) in F)/6
                    if (s,y) not in F and (x,t) not in F and (s,t) in F and (t,z) in H:
                        sums['R'] += p*q/6
            for q,nu in laws[j][0]:
                stats['row tests'] += 1
                def masses(x,s):
                    b,w = Q(0),Q(0)
                    for y in N:
                        if (x,y) in F and (s,y) not in F:
                            w += nu[y]
                            b += nu[y]*((s,output[x,y]) in G)
                    return b,w
                beta,v = masses(x,s)
                other,w = masses(s,x)
                m = sum(nu[y] for y in N if (x,y) in F and (s,y) in F)
                l,h = (v+w)/2,(v-w)/2
                t = m+l
                C = m-(m+v)*(m+w)
                assert gap(t,l,h,beta,other) > 0
                for name,val in [('Tr',(m+v)**2),('Ur',(m+v)**3),('Lr',beta*(m+v)),
                                 ('Gr',C**3),('B',beta),('j',l),('h',(t-a)**2-h**2),
                                 ('Z',beta*w+other*v-v*w),('vw',v*w)]:
                    sums[name] += p*q*val/6
    M,L,T,U,P,R = (sums[key] for key in ('M','L','T','U','P','R'))
    b = 2*a*T-a*a*d
    J = U-b
    assert T==sums['Tr'] and U==sums['Ur']
    assert L==sums['Lraw'] and M==sums['Mraw']
    assert sums['S2']==2*J+2*(M-b)>=0
    assert sums['S3']==3*J+6*(L-b)>=0
    assert 0<=L-sums['Lr']<=P and sums['j']==d-T and sums['B']==T-P
    assert sums['Gr']>=0 and sums['h']>=0 and sums['Z']<=R
    assert M+L-T+(sums['Z']+sums['vw'])/2<=2*P+R
    assert Q('3.944')*P+Q('3.336')*R >= Q('1.551')*d-Q('.62')


if __name__ == '__main__':
    for idx,(n,table) in enumerate(tables()):
        check(n,table,[mixture(n,(idx+j)%3) for j in range(3)])
        if n>3:
            check(n,table,[mixture(n,2) for _ in range(3)])
    print(stats)
