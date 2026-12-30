"""Integer checks for the uniform laws in rank-steps. No asymptotic input."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_prism_chart import quaternion, symmetric, direct
from check_product_steps import cyclic, plan

stats=Counter()
rng=Random(11571001)


def generate(T,S):
    seen={0}
    todo=[0]
    while todo:
        a=todo.pop()
        for b in S:
            z=T[a][b]
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def power(T,x,d):
    y=0
    for _ in range(d):y=T[y][x]
    return y


def layer_test(p,k):
    # C_(p^k) acted on by powers of 1+p (or 1+4 at two).
    a=1 if p>2 else 2
    m,n=p**k,p**(k-a)
    q=1+p**a
    assert pow(q,n,m)==1
    G=range(m*n)
    T=[[(x%m+pow(q,x//m,m)*(y%m))%m+m*((x//m+y//m)%n)
        for y in G] for x in G]
    inv=[row.index(0) for row in T]
    def comm(x,y):
        return T[T[x][y]][T[inv[x]][inv[y]]]
    powers=generate(T,{power(T,x,p**a) for x in G})
    assert all(comm(x,y) in powers for x,y in product(G,repeat=2))
    layers=[set(G)]
    while len(layers[-1])>1:
        H=layers[-1]
        sources={power(T,x,p) for x in H}|{comm(x,y) for x in H for y in G}
        J=generate(T,sources)
        assert J<H
        layers.append(J)
    layers.append({0})
    for i in range(len(layers)-2):
        H,J,K=layers[i:i+3]
        image={T[power(T,x,p)][z] for x in H for z in K}
        assert image==J
        px={x:power(T,x,p) for x in H}
        for x,y in product(H,repeat=2):
            assert T[inv[px[T[x][y]]]][T[px[x]][px[y]]] in K
            stats["power comparisons"]+=1
        stats["layers"]+=1
    for _ in range(75):
        s=[rng.choice(G) for j in range(rng.randrange(2,5))]
        while len(generate(T,s))<len(G):s.append(rng.choice(G))
        counts=Counter({0:1})
        for x in s:
            old=counts
            counts=Counter()
            for h in generate(T,[x]):
                for v,mass in old.items():counts[T[v][h]]+=mass
        assert set(counts)==set(G) and len(set(counts.values()))==1
        stats["uniform products"]+=1
        stats["nonunique"]+=counts[0]>1


def lifted(T,normal):
    # Reconstruct the quotient and disintegrate each change of law upstairs.
    G=range(len(T))
    cosets=[]
    pi={}
    for x in G:
        if x not in pi:
            C={T[x][a] for a in normal}
            assert C=={T[a][x] for a in normal}
            for h in C:pi[h]=len(cosets)
            cosets.append(C)
    Q=[[pi[T[min(C)][min(D)]] for D in cosets] for C in cosets]
    assert all(pi[T[x][y]]==Q[pi[x]][pi[y]] for x,y in product(G,repeat=2))
    def lift(m):return Counter({x:m[pi[x]] for x in G if m[pi[x]]})
    current=Counter(G)
    records=[]
    for rest,old,new in plan(Q):
        r,u,v=map(lift,(rest,old,new))
        assert current==r+u
        assert set(v)<=set(u) and set(u.values())=={1}
        assert sum(u.values())==sum(v.values())
        assert all(T[x][y] in u for x,y in product(u,repeat=2))
        if any(T[x][y]!=T[y][x] for x,y in product(u,repeat=2)):
            stats["nonabelian preimages"]+=1
        stats["peels"]+=1
        current=r+v
        records.append((r,u,v))
    assert current==Counter({x:len(Q) for x in normal})
    return records


def flags(A,B):
    for (r,u,v),(s,w,z) in product(A,B):
        for a,b in [(u,w),(v,z)]:
            parts=Counter()
            for c,d in product([r,a],[s,b]):
                for x,y in product(c,d):
                    parts[x,y]+=c[x]*d[y]
            law={(x,y):p*q for x,p in (r+a).items() for y,q in (s+b).items()}
            assert dict(parts)==law
            stats["joint atoms"]+=len(law)
            stats["flag decompositions"]+=1


if __name__=="__main__":
    for p,k in [(2,3),(2,4),(2,5),(3,2),(3,3),(5,2)]:layer_test(p,k)
    s=symmetric(4)
    V={i for i,v in enumerate(permutations(range(4))) if i==0 or
       (s[i][i]==0 and all(v[a]!=a for a in range(4)))}
    trials=[lifted(quaternion(),{0,2}),lifted(cyclic(16),{0,8}),
            lifted(s,V),lifted(direct(quaternion(),cyclic(3)),{0,6})]
    for A,B in product(trials,repeat=2):flags(A,B)
    print(stats)
