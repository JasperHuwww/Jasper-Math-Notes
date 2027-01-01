"""Integer checks for coupled matching traces, shared labels and tag summation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random
from check_crossed_name_trace import groups


def trial(G,h,rng,tests):
    m=len(G)
    n=m*h
    H=range(h)
    I=range(n)
    k=sum(G[a][b]==G[b][a] for a,b in product(range(m),repeat=2))//m
    inv=[r.index(0) for r in G]
    perm={(a,b):[rng.sample(H,h) for _ in range(3)] for a,b in product(range(m),repeat=2)}
    T=[]
    for x in I:
        row=[]
        for y in I:
            i,j=x//h,y//h
            r,c,z=perm[i,j]
            row.append(h*G[i][j]+z[(r[x%h]+c[y%h])%h])
        T.append(row)
    pos=[{z:y for y,z in enumerate(row)} for row in T]
    mp=[[pos[x][z] for x in I] for z in I]
    ip=[[row.index(v) for v in I] for row in mp]
    words=Counter((T[x][y],T[u][y],T[u][v],T[x][v])
                  for x,y,u,v in product(I,repeat=4))
    ordinary=sum(a*a for a in words.values())
    delta=Q(ordinary,n**4)-m
    s2=0
    leg=[]
    grouped=defaultdict(list)
    for w in product(I,repeat=4):
        a,b,c,d=tuple(v//h for v in w)
        if c==G[G[b][inv[a]]][d]==G[G[d][inv[a]]][b]:
            t=(w[0],w[3],w[2],w[1])
            s2+=(words[w]-m)**2
            leg.append((words[w]-m,words[t]))
            grouped[a,b,c,d].append((words[w]-m,words[t]))
    assert len(leg)==m*m*k*h**4
    assert Q(s2,n**4)<=delta
    assert Q(sum(abs(u)*v*v for u,v in leg),len(leg)*m**3)>=Q(h-1,k)
    def packed(t):
        # Unweighted auxiliary arms with the same physical label as the root.
        # The column tuple is identified with the same index set as the rows.
        B={}
        AI=defaultdict(dict)
        for p in product(I,repeat=t+1):
            x,*vs=p
            bucket=Counter()
            for z in I:
                us=tuple(ip[z][v] for v in vs)
                y=mp[z][x]
                for b in H:
                    q=(y//h*h+b,)+us
                    bucket[q]+=h*(q[0]==y)-1
            B[p]=bucket
            for q,v in bucket.items():
                AI[q][p]=v
        # Form A A* explicitly, without using any word multiplicities.
        total=0
        for p,row in B.items():
            paths=Counter()
            for q,w in row.items():
                for j,v in AI[q].items():
                    paths[j]+=v*w
            total+=sum(v*v for v in paths.values())
        r=Q(total,(n*h)**4)
        expected=Q(sum(u*v**t for u,v in leg),n**4)
        assert r==expected
        assert r<=Q(sum(abs(u)*v**t for u,v in leg),n**4)
        return sum(u*v**t!=u*(u+m)**t for u,v in leg)
    bad=sum(packed(t) for t in range(1,tests+1))
    # Work with one name row, t auxiliary name columns.
    for t in range(1,4):
        step={}
        for p in product(range(m),repeat=t+1):
            i,*js=p
            step[p]=[(G[inv[i]][s],)+tuple(G[s][inv[j]] for j in js) for s in range(m)]
        rev=defaultdict(list)
        for p,r in step.items():
            for q in r:rev[q].append(p)
        for p,r in step.items():
            three=Counter(v for q in r for u in rev[q] for v in step[u])
            assert all(three[q]==m*k for q in r)
    # Product tests. A simultaneous label, a dense arm, and two labels
    # resampled independently within the same fibre.
    def signs():
        return [[rng.choice((-1,1)) for _ in I] for _ in I]
    f,g,w=signs(),signs(),signs()
    def D(z,x,y):
        return sum(f[x][mp[z][u]]*g[u][y]*w[z][u] for u in I)
    def DD(z,x,y):
        return sum(f[x][v]*g[u][y]*w[z][u] for u in I
                   for v in range(mp[z][u]//h*h,mp[z][u]//h*h+h))
    q1=q2=q3=0
    a,b=[rng.randrange(3) for _ in I],[rng.randrange(3) for _ in I]
    P={(i,j,r,s):rng.choice((-1,1)) for i,j,r,s in product(range(m),range(m),range(3),range(3))}
    def cross(x,y):return P[x//h,y//h,a[x],b[y]]
    for x,y in product(I,repeat=2):
        z=T[x][y]
        zs=range(z//h*h,z//h*h+h)
        vals=[D(i,x,y) for i in zs]
        dens=[DD(i,x,y) for i in zs]
        true=vals[z%h]
        q1+=h*true*true-sum(v*v for v in vals)
        q2+=(h*true-sum(vals))*sum(vals)
        q3+=h*true*dens[z%h]-sum(u*v for u,v in zip(vals,dens))
        for l in zs:
            orig=sum(cross(x,mp[l][u])*cross(u,y)*w[l][u] for u in I)
            decomp=Counter()
            for u in I:
                v=mp[l][u]
                decomp[u//h,v//h,a[u],b[v]]+=w[l][u]
            alt=sum(P[x//h,j,a[x],s]*P[i,y//h,r,b[y]]*weight
                    for (i,j,r,s),weight in decomp.items())
            assert orig==alt
    upper=Q(sum(abs(u)*v**2 for u,v in leg),len(leg)*m**3)
    assert Q(q1,h*n**4)**4<=upper
    upper2=Q(sum(sum(abs(u)*v for u,v in r)*sum(v for u,v in r)
                 for r in grouped.values()),len(leg)*h**4*m**3)
    assert Q(q2,h**2*n**4)**4<=upper2
    assert Q(q3,h**2*n**4)**4<=Q(sum(abs(u)*v for u,v in leg),len(leg)*m**2)
    return tests,bad,n*n*h


if __name__=="__main__":
    rng=Random(11571331)
    gs=dict(groups())
    # The explicit cubes of the state space are small here.
    cases=[("C2",2,3),("C3",2,2),("C2",3,2),("C3",3,2),("S3",2,2),("D8",2,1)]
    results=[trial(gs[g],h,rng,t) for g,h,t in cases]
    print("lifts",len(cases),"traces, changed summands under untransposing, tag contractions",
          tuple(map(sum,zip(*results))))
