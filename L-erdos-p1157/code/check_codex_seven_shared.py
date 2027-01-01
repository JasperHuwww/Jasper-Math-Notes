"""Exact constant-term and binary-cell tests for seven-fibres §§5-6."""

from collections import Counter
from itertools import product
from fractions import Fraction as Fr
from random import Random

from check_codex_seven_fibres import drawings, grid, slots, axes, by_paths, d3

rng = Random(231177)
stats = Counter()


def common(h,B,M):
    signs = list(product((-1,1), repeat=h))
    probes = list(product(signs,repeat=2))
    t = []
    for axis in range(3):
        best = Counter()
        for e in B:
            for a in signs:
                other = [r for r in range(3) if r!=axis]
                z = max(sum((h*a[q[axis]]-sum(a))*b[q[other[0]]]*c[q[other[1]]]
                            for q in M[e]) for b,c in probes)
                best[e[axis],a]+=z
                stats['shared cell tests'] += 1
        t.append(sum(max(best[i,a] for a in signs) for i in {e[axis] for e in B}))
    # Numerator in units m^2 h^3.
    return t


def constant(h,box,entries,c):
    # Integer face evaluation with seven densities multiplied by h^2.
    def slot(v,x,y,z):
        e = entries[v]
        return len(box[e]) if v in c else h**3*int((x,y,z) in box[e])
    def arm(start,a,b,d,y,z):
        i,j,k=slots[start:start+3]
        return sum(slot(i,a,y,t)*slot(j,b,l,t)*slot(k,d,l,z)
                   for t,l in grid(h,2))
    total=0
    for a,b,d in grid(h,3):
        side=sum(arm(4,a,b,d,y,z) for y,z in grid(h,2))
        face=sum(slot(1,x,y,z)*arm(1,a,b,d,y,z) for x,y,z in grid(h,3))
        total+=side*face
    return total


def constant_tests():
    h=2
    for m in (2,3):
        for rep in range(3):
            B={(i,j,(i+j)%m) for i,j in grid(m,2)
               if rep==0 or rng.random()<0.86}
            M={e:{(i,j,(i+j)%h) for i,j in grid(h,2) if rng.random()<0.72}
               for e in B}
            # Give equal one-point coordinate types different cell laws.
            for e in M:
                p=rng.choice((0,1))
                M[e]={(x,y,z^p) for x,y,z in M[e]}
            t=common(h,B,M)
            price=Counter()
            n=m*h
            H={tuple(a*h+b for a,b in zip(e,q)) for e in B for q in M[e]}
            count=0
            for q,E in drawings(m,B):
                c=set()
                prev=constant(h,M,E,c)
                count+=prev
                # A center is adjacent to 3,5,6.
                for v in (1,2,4,3,5,6,7):
                    c.add(v)
                    new=constant(h,M,E,c)
                    price[v]+=abs(prev-new)
                    prev=new
                val=h**12
                for e in E.values():
                    val*=len(M[e])
                assert val==prev
                stats['constant telescopes']+=1
            assert count==sum(by_paths(n,[H]*7).values())*h**21
            for i,a in enumerate(axes):
                assert price[a] <= (sum(t)-t[i])*m**3*h**23
                assert price[7^a] <= t[i]*m**3*h**23
                stats['summed star and path bounds'] += 2
            assert price[7]==0


def z_queries():
    for m,h in [(2,3),(3,2),(4,2),(3,3),(4,3),(5,2)]:
        for rep in range(4):
            rows = ['01234','10342','23401','34120','42013']
            B={(i,j,(i+j)%m if m<5 else int(rows[i][j])) for i,j in grid(m,2)
               if rep==0 or rng.random()<0.93}
            M={}
            for e in B:
                a = rng.sample(range(h),h)
                M[e]={(i,j,a[(i+j)%h]) for i,j in grid(h,2)
                      if rep==0 or rng.random()<0.76}
            costs=common(h,B,M)
            V={(e,z):sum(1 for p in M[e] if p[2]==z) for e in B for z in range(h)}
            tau0=costs[0]+costs[1]+sum(abs(h*v-len(M[e])) for (e,z),v in V.items())
            n=m*h
            H={tuple(a*h+b for a,b in zip(e,q)) for e in B for q in M[e]}
            W=by_paths(n,[H]*7)
            g=Counter()
            for q,E in drawings(m,B):
                weight=1
                for e in E.values():
                    weight*=len(M[e])
                g[q]+=weight
            # Integer contraction of the upper square at every Z letter.
            sq=Counter()
            for q,E in drawings(m,B):
                def mat(v):
                    return [[int(any((a,b)==(x,y) for a,b,z in M[E[v]]))
                             for y in range(h)] for x in range(h)]
                A,C,D=map(mat,(5,6,7))
                coeff=len(M[E[1]])*len(M[E[2]])*len(M[E[3]])
                for a,b,z in M[E[4]]:
                    sq[q,z]+=coeff*sum(A[a][v]*D[u][v]*C[u][b] for u,v in grid(h,2))
            # The square uses h-scaled tested slot, averaged in its four edges,
            # and three lower slot constants. The denominator at fixed z is h^9.
            assert sum(abs(h**5*sq[q,z]-g[q]) for q in g for z in range(h)) <= (
                m**3*h**12*(3*(costs[0]+costs[1])+tau0-costs[0]-costs[1]))
            stats['upper square letter contractions']+=len(g)*h
            err=Counter()
            for (s,y,z),count in W.items():
                q=(s//h,y//h,z//h)
                err[q,z%h]+=count*h**10
            for q in g:
                for z in range(h):
                    err[q,z]-=g[q]
            total=0
            for k in range(m):
                vals=[]
                for a in product((-1,1),repeat=h):
                    vals.append(sum(abs(sum(a[z]*err[q,z] for z in range(h)))
                                    for q in g if q[2]==k))
                    stats['bounded third-axis queries']+=1
                total+=max(vals)
            # Absolute sum on all name targets, without cancellation between boxes.
            assert Fr(total,m**5*h**15)<=4*Fr(tau0,m*m*h**3)
            stats['two-axis estimates']+=1


def degree_tests():
    for h in (2,3,4):
        for m in (1,2,3,4):
            for _ in range(32):
                cells=[]
                for j in range(m*m):
                    p=rng.random()
                    cells.append({(a,b,(a+b)%h) for a,b in grid(h,2)
                                  if rng.random()<p})
                d=Fr(sum(map(len,cells)),m*m*h*h)
                ds=[Fr(len(c),h*h) for c in cells]
                dz=[[Fr(sum(1 for x,y,z in c if z==k),h)
                     for k in range(h)] for c in cells]
                positive=[sum(max(v-Fr(1,2),Fr(0)) for v in row)/h for row in dz]
                b=sum(positive)/(m*m)
                t=sum(abs(v-Fr(1,2)) for row in dz for v in row)/(m*m*h)
                assert t==2*b+Fr(1,2)-d
                assert sum(abs(v-Fr(1,2)) for v in ds)/(m*m)<=t
                assert sum(abs(v-r) for row,r in zip(dz,ds) for v in row)/(m*m*h)<=2*t
                for axis in (0,1):
                    q=q0=0
                    for j,c in enumerate(cells):
                        f={(e[1-axis],e[2]) for e in c}
                        scores=[Fr(sum((v,k) in f for v in range(h)),h) for k in range(h)]
                        assert dz[j]==scores
                        for r,s in product(c,repeat=2):
                            if r[axis]!=s[axis]:
                                continue
                            if (r[1-axis],s[2]) in f and (s[1-axis],r[2]) in f:
                                q+=1
                                q0+=int(r!=s)
                        stats['box degree tests']+=1
                    assert Fr(q-q0,m*m*h**3)==d/h
                    stats['pivot repeat prices']+=1


def bits(x):
    return bin(x).count('1')%2


def relative_tests(m,h):
    A={(i,j):rng.sample(range(h),h) for i,j in grid(m,2)}
    chars=[[1-2*bits(x&i) for x in range(h)] for i in range(1,h)]
    for i in range(m):
        V=[[[c[v] for v in A[i,j]] for c in chars] for j in range(m)]
        def corr(v,w):
            return abs(sum(a*b for a,b in zip(v,w)))
        bound=m*h+sum(max(corr(v,w) for v,w in product(V[j],V[k]))
                      for j,k in grid(m,2) if j!=k)
        for u in product((-1,1),repeat=h):
            assert sum(max(corr(u,v) for v in r) for r in V)**2<=bound*h
            stats['Walsh list bounds'] += 1
        for j in range(m):
            assert d3(h,{(x,y,z):h*int((y^z)==A[i,j][x])-1
                         for x,y,z in grid(h,3)})>=h**3
    T={(i*h+x,j*h+y,(i^j)*h+(y^A[i,j][x])) for i,j in grid(m,2)
       for x,y in grid(h,2)}
    n=m*h
    tally=0
    for a,b,c in grid(m,3):
        d=a^b^c
        used=set()
        for j in range(m):
            path=[(a,j),(b,j^a^b),(c,j^a^b),(d,j)]
            if len({a,b,c,d})==4:
                assert not used.intersection(path)
            used.update(path)
        for x,w,u,v in grid(h,4):
            good=sum((A[a,j][x]^A[b,j^a^b][w]^A[c,j^a^b][u]^A[d,j][v])==0
                     for j in range(m))
            tally+=(good*h)**2
            stats['compatible physical words']+=1
    full=by_paths(n,[T]*7)
    assert tally==sum(full[t] for t in T)


if __name__=='__main__':
    constant_tests()
    z_queries()
    relative_tests(2,4)
    relative_tests(4,4)
    relative_tests(8,2)
    degree_tests()
    print(dict(stats))
