"""Small independent checks on thin-tables and ternary-matchings."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from fractions import Fraction as Fr
from math import comb, lcm

count = Counter()


@lru_cache(None)
def odd(s):
    if s == 1:
        return [(frozenset(),)]
    j = (s-1)//2
    P0 = set(range(j))
    if j%2:
        choices = [(T,T) for T in odd(j)]
    else:
        grouped = defaultdict(list)
        for T in odd(j+1):
            grouped[T[-1]].append(tuple(S-{j} for S in T[:-1]))
        assert len(grouped) == comb(j,j//2)
        assert len(set(map(len,grouped.values()))) == 1
        choices = [pair for L,R in product(grouped.values(),repeat=2) for pair in zip(L,R)]
    out = []
    for v in range(s):
        for P in combinations(sorted(set(range(s))-{v}),j):
            Q = sorted(set(range(s))-{v}-set(P))
            for D in combinations(range(j),(j+1)//2):
                for L,R in choices:
                    T = [set() for _ in range(s)]
                    for A,U in [(P,L),(Q,R)]:
                        for i,x in enumerate(A):
                            T[x].update(A[t] for t in U[i])
                            if (j%2 and A==P) or (not j%2 and len(U[i])==j//2):
                                T[v].add(x)
                            else:
                                T[x].add(v)
                    for i,t in product(P0,repeat=2):
                        if (t-i)%j in D:
                            T[P[i]].add(Q[t])
                        else:
                            T[Q[t]].add(P[i])
                    out.append(tuple(map(frozenset,T)))
    return out


def test_tournaments():
    for s in range(1,8):
        choices = odd(s) if s%2 else [tuple(S-{s} for S in T[:-1]) for T in odd(s+1)]
        for T in choices:
            assert all((j in T[i]) + (i in T[j]) == 1 for i,j in combinations(range(s),2))
            assert all(i not in T[i] and abs(2*len(T[i])-s+1)<=1 for i in range(s))
        for i in range(s):
            freq = Counter(T[i] for T in choices)
            for k in {(s-1)//2,s//2}:
                values = [v for S,v in freq.items() if len(S)==k]
                assert len(values)==comb(s-1,k) and min(values)==max(values)
                assert sum(values)*(2-s%2)==len(choices)
        count['tournament states'] += len(choices)


def direct(a, n, edges, no_cycle):
    Y, Z = [dict() for _ in range(n)], [dict() for _ in range(n)]
    seen = set()
    for i,y,z in edges:
        assert i not in Y[y] and i not in Z[z] and (y,z) not in seen
        Y[y][i]=z
        Z[z][i]=y
        seen.add((y,z))
    for L,R in ((Y,Z),(Z,Y)):
        U = sum(a-len(A.keys() | R[v].keys()) for A in L for v in A.values())
        q = b = 0
        for A in L:
            for i,j in combinations(A,2):
                first,second = j in R[A[i]],i in R[A[j]]
                q += 2*(first and second)
                b += 2*(not first and not second)
        rhs = 2*sum(len(d)**2 for d in R)+sum(len(d)**2 for d in L)-(2*a+1)*len(edges)+2*U+b
        assert q==rhs
        if no_cycle:
            assert q==0
        count['degree identities']+=1
    if no_cycle:
        pairs = set()
        for d in Y:
            for pair in combinations(sorted(d.values()),2):
                assert pair not in pairs
                pairs.add(pair)
        count['4-cycle tests']+=len(pairs)
    count['tested cells']+=len(edges)


def template(a):
    d,t = divmod(a,3)
    if t==0:
        mult = {2*d:2*d+1, 2*d+1:d}
    elif t==1:
        mult = {2*d+1:1}
    else:
        mult = {2*d+1:d+1,2*d+2:2*d+1}
    units = {}
    for s in mult:
        choices = odd(s) if s%2 else [tuple(S-{s} for S in T[:-1]) for T in odd(s+1)]
        units[s]=list(dict.fromkeys(choices))
        deg = Counter(map(tuple, choices))
        assert len(set(deg.values()))==1
    factor = lcm(*(comb(a,s)*len(units[s]) for s in mult))
    ports = defaultdict(list)
    X=set(range(a))
    states=[]
    for s in mult:
        reps = factor*mult[s]//(comb(a,s)*len(units[s]))
        for S in combinations(range(a),s):
            for T in units[s]:
                for _ in range(reps):
                    for i,x in enumerate(S):
                        C = tuple(sorted(X-{S[r] for r in T[i]}))
                        ports[S,x,C].append(len(states))
                    states.append(S)
    n=len(states)
    edges=[]
    for (S,x,C),left in ports.items():
        right = ports.get((C,x,S),[])
        assert len(left)==len(right)
        edges.extend((x,y,z) for y,z in zip(left,right))
    k=(2*a+1)//3
    assert Fr(len(edges),n)==Fr(3*k*(k+1),6*k+2-2*a)
    count['wired ports']+=len(edges)
    if a<=4:
        l=8*a**3+1
        lifted=[(i,y*l+t,z*l+(t+i+2*a*i*i)%l) for i,y,z in edges for t in range(l)]
        direct(a,n*l,lifted,True)


def rank_cols(A):
    B=[]
    for row in A:
        v=list(row)
        for k,r in B:
            v=[(a-v[k]*b)%3 for a,b in zip(v,r)]
        if any(v):
            k=next(i for i,t in enumerate(v) if t)
            B.append((k,tuple(x*v[k]%3 for x in v)))
    return [v for k,v in B]


def ff_mul(x,y):
    # F_3[u]/(u^3-u-1)
    w=[0]*5
    for i,j in product(range(3),repeat=2):
        w[i+j]+=x[i]*y[j]
    for i in (4,3):
        w[i-2]+=w[i]
        w[i-3]+=w[i]
    return tuple(t%3 for t in w[:3])


def quadratic(x,y):
    z=tuple((a-b)%3 for a,b in zip(x,y))
    t=(1,0,0)
    for _ in range(13):
        t=ff_mul(t,z)
    assert t[1:]==(0,0)
    return t[0]


def ternary(A, full=False):
    a=len(A)
    assert all((A[i][j]+A[j][i])%3==0 and bool(A[i][j])==(i!=j)
               for i,j in product(range(a),repeat=2))
    basis=rank_cols(A)
    r=len(basis)
    assert r*(r+1)//2>=a-1
    if full:
        assert (r,a)==(8,27)
    V={tuple(sum(x*y for x,y in zip(c,t))%3 for t in zip(*basis))
       for c in product(range(3),repeat=r)}
    assert len(V)==3**r
    V.remove((0,)*a)
    idx={v:i for i,v in enumerate(V)}
    edges=[(i,idx[v],idx[tuple((x+v[i]*y)%3 for x,y in zip(v,A[i]))])
            for v in V for i in range(a) if v[i]]
    # Using rows instead of columns gives the same construction at -A.
    assert len(edges)==2*a*3**(r-1)
    direct(a,len(V),edges,True)
    count['ternary boards']+=1


def main():
    test_tournaments()
    for a in range(1,8):
        template(a)
    for a in range(1,55):
        z=[i+2*a*i*i for i in range(a)]
        assert len({(i+j)%(8*a**3+1) for i in z for j in z})==a*(a+1)//2
    for a in range(1,5):
        n=4
        edges=[(i,y,(y+i)%n) for i in range(a) for y in range(n)]
        for b in range(0,2**len(edges),max(1,2**len(edges)//256)):
            direct(a,n,[e for j,e in enumerate(edges) if b>>j&1],False)
    for a in range(2,5):
        for signs in product((1,2),repeat=comb(a,2)):
            A=[[0]*a for _ in range(a)]
            for (i,j),t in zip(combinations(range(a),2),signs):
                A[i][j]=t
                A[j][i]=3-t
            ternary(A)
    V=list(product(range(3),repeat=3))
    ternary([[quadratic(x,y) for y in V] for x in V],True)
    print(dict(count))


if __name__=='__main__':
    main()
