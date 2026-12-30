"""Checks for eleven oriented copies of a class-four path, seed 11571044."""
from collections import Counter
from itertools import combinations, product
from random import Random
from check_parity_circuit import rows, Q, compose
from check_parity_circuit import dot, inv, I, kernel, sums, diff, prefix, vec, masks
from check_long_circuit import det

rng = Random(11571044)
stats = Counter()
states = [0,8,3,32,7,40,3,56,4,48,3,0]
r = [vec(x, 6) for x in states]
q = [[(-1)**i*(v-u) for u, v in zip(x,y)] for i,(x,y) in enumerate(zip(r,r[1:]))]
R0, Z0 = rows(5), Q(5)
L=len(R0)-1
n=L*len(q)
R = [R0[L-i if j%2 else i] for j in range(len(q)) for i in range(L)]+[R0[0]]


def test():
    assert len({x^y for x,y in zip(states,states[1:])})==11
    for i in range(1,11):
        assert states[i] and (states[i]&7 == 0 if i%2 else states[i]<8)
    for i in range(1,9):
        assert states[i]!=states[i+2]
    for a,b in product(range(6),repeat=2):
        for h in (0,1):
            assert not sum((r[i+1][a]-r[i-1][a])*r[i][b]
                           for i in range(1,11) if i%2==h)
        assert not sum((-1)**i*c[a]*c[b] for i,c in enumerate(q))
        assert not sum((-1)**i*c[a] for i,c in enumerate(q))
    for j,k in combinations(range(11),2):
        assert any(abs(q[j][x]*q[k][y]-q[j][y]*q[k][x])==1
                   for x,y in combinations(range(6),2))
    for j in range(11):
        if j<10: choose(j,j,False)
        if j>0: choose(j,j,True)
        if j<9: choose(j,j+1,False)
        if 0<j<10: choose(j,j+1,True)
    # A full block with up to the two end edges lost still has a unit minor.
    A=[[x-y for x,y in zip(R0[i+1],R0[i-1])] for h in range(5)
       for i in [7*h+(7-u if h%2 else u) for u in (1,2,4)]]
    from check_circuit_parameters import inverse
    inverse(A)
    for t in (masks(5)[:5], masks(5)[-5:]):
        assert abs(det([vec(x,5) for x in t]))==1


def choose(j,k,left):
    for w in product((0,1,-1),repeat=6):
        x=[dot(v,w) for v in q]
        if left:
            if x[j]!=1 or any(x[j+1:k+1]):continue
            if sum((-1)**h*x[h] for h in range(k+1,11)):continue
        else:
            if x[k]!=1 or any(x[j:k]):continue
            if sum((-1)**h*x[h] for h in range(j)):continue
        stats["one-sided choices"]+=1
        return x
    assert False,(j,k,left)


def spread(u, joins=None):
    if joins is None: joins=[0]*12
    z=[]
    for j in range(11):
        z.append(joins[j])
        for i in range(1,L):
            z.append(dot(u[L-i if j%2 else i],q[j]))
    return z+[joins[-1]]


def join(w):
    return [dot(row,w) for row in r]


def trial():
    c,d=[tuple(dot(x,w) for x in R) for w in
         (rng.choices(range(-5,6),k=15),rng.choices(range(-5,6),k=15))]
    z=spread([rng.choices(range(-3,4),k=6) for _ in range(L)],join(rng.choices(range(-5,6),k=6)))
    g=prefix(x*y for x,y in zip(sums(c),diff(z)))
    assert g[-1]==0
    K=[0]+diff(sums(d))+[0]
    for h in (0,1):
        assert sum(x*y for x,y in zip(K[h::2],g[h::2]))==0
        stats["global moments"]+=1
    for _ in range(20):
        j=rng.randrange(11)
        k=min(j+rng.randrange(2),10)
        left=bool(rng.randrange(2)) if j>0 and k<10 else k==10
        x=choose(j,k,left)
        w=rng.choices(range(-4,5),k=L-1)
        z=[]
        for a,b in enumerate(x):
            z.extend([0]+[b*t for t in (w[::-1] if a%2 else w)])
        z.append(0)
        g=prefix(y*t for y,t in zip(sums(c),diff(z)))
        interval=range((k+1)*L,n+1) if left else range(j*L+1)
        for h in (0,1):
            assert sum(K[i]*g[i] for i in interval if i%2==h)==0
        assert g[interval[0] if left else interval[-1]]==0
        stats["partial moments"]+=1


def matrices(m):
    def rand(k):
        return tuple(rng.randrange(m) if j-i>=k else 0
                     for i in range(5) for j in range(5))
    for _ in range(2):
        t=[rand(1) for _ in range(15)]
        z=[rand(2) for _ in range(90)]
        zextra=[spread([rng.choices(range(m),k=6) for _ in range(L)],
                       join(rng.choices(range(m),k=6))) for _ in range(6)]
        u=[kernel(R,m) for _ in range(3)]
        prev=g=I
        for i in range(1,n+1):
            j,k=divmod(i,L)
            y=I
            for b,x in zip(R[i]+Z0[L-k if j%2 else k],t+z):
                if b:y=compose(y,x,m)
            v=list(I)
            for x,h in zip((2,8,14,3,9,4),zextra):
                v[x]=h[i]%m
            y=compose(y,v,m)
            v=list(I)
            v[3],v[9],v[4]=(h[i] for h in u)
            if i<n:v[4]=rng.randrange(m)
            y=compose(y,v,m)
            col=compose(g,compose(inv(y,m),prev,m),m)
            assert compose(prev,inv(col,m),m)==compose(y,inv(g,m),m)
            prev,g=y,col
            stats["matrix steps"]+=1
        assert prev==I and g==I
        stats["closures"]+=1


if __name__=="__main__":
    test()
    for _ in range(10):trial()
    for m in (2,3,4,5,8,9):matrices(m)
    print(dict(stats))
