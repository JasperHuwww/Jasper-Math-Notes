"""Exact checks for the orbit transfer, the shifts and the degree obstruction."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from random import Random


def independent(n, edges, allowed):
    return max(bin(s).count("1") for s in range(1 << n)
               if s & ~allowed == 0 and not any(s >> i & s >> k & 1 for i,k in edges))


def finite():
    rng = Random(78314)
    examples = 0
    for j in (2,3):
        n = 4
        for trial in range(96):
            E = [[] for h in range(j)]
            for edge in combinations(range(n),2):
                E[rng.randrange(j)].append(edge)
            alpha = independent(n,sum(E,[]),(1<<n)-1)
            deletions = [[bin(s).count("1")-independent(n,cls,s)
                          for s in range(1<<n)] for cls in E]
            # Each record sees two orbits of length three. All masses are rational.
            X = list(product(range(2),range(2),range(3)))
            orbits = list(product(range(2),repeat=2))
            r = {b:rng.randrange(5) for b in orbits}
            r[0,0] += 1
            q = {x:Q(r[x[:2]],3*sum(r.values())) for x in X}
            D = [Q(1),Q(rng.randrange(5),4)]
            def vector():
                return [Q(rng.randrange(3),2) for i in range(n)]
            a = {x:vector() for x in X}
            base = {x:vector() for x in X}
            w = {b:[sum(base[b+(r,)][i] for r in range(3))/3 for i in range(n)]
                 for b in orbits}
            G = {x:sum(j*t**(j-1)*u-(j-1)*t**j for t,u in zip(a[x],base[x])) for x in X}
            Z, modulus, exact, common = Q(0), Q(0), Q(0), Q(0)
            for x in X:
                b = x[:2]
                mass = q[x]*D[x[0]]
                common += mass*(sum(t**j for t in w[b])-alpha)
                exact += mass*(G[x]-sum(t**j for t in w[b]))
                for i in range(n):
                    t = a[x][i]**(j-1)
                    Z += mass*j*t*(base[x][i]-w[b][i])
                    modulus += mass*j*sum(abs(t-a[b+(r,)][i]**(j-1))
                                          for r in range(3))/6
            assert exact <= Z <= modulus
            costs, loss, refdel = Q(0),Q(0),Q(0)
            for h in range(j):
                shifts = [rng.randrange(3) if h else 0 for i in range(n)]
                raw = {x:rng.randrange(7)+1 for x in X}
                t = Q(trial%4,8)
                p = {x:(1-t)*q[x]+t*Q(raw[x],sum(raw.values())) for x in X}
                loss += n*(1 if h else j)*sum(abs(p[x]-q[x]) for x in X)/2
                if h==0:
                    left = sum(p[x]*D[x[0]]*(G[x]-alpha) for x in X)
                for x in X:
                    u = [base[x[:2]+((x[2]+s)%3,)][i] for i,s in enumerate(shifts)]
                    coins = [1]
                    for y in u:
                        coins = [v*(1-y) for v in coins]+[v*y for v in coins]
                    R = sum(v*z for v,z in zip(coins,deletions[h]))
                    edge = sum(u[i]*u[k] for i,k in E[h])
                    if not h:
                        assert -(j-1)*n<=G[x]-R<=n
                    assert R<=edge
                    costs += p[x]*D[x[0]]*edge
                    refdel += q[x]*D[x[0]]*R
            assert common <= refdel
            assert left <= costs+loss+exact
            examples += 1
    print("rational orbit laws",examples)


def obstruction():
    E = [[(0,1),(2,3)], [(i,k) for i in (0,1) for k in (2,3)]]
    e = [[0]*4,[0,2,-2,0]]
    c = {(i,k):(e[h][k]-e[h][i])%5 for h in range(2) for i,k in E[h]}
    assert (c[0,1]+c[1,2]-c[0,2])%5==3
    mass = 0
    for h in range(2):
        for v in range(5):
            u = [int(((v+e[h][i])%5)//2==i%2) for i in range(4)]
            assert all(not u[i]*u[k] for i,k in E[h])
            mass += sum(u)
    assert Q(mass,10)-1==Q(3,5)
    print("zero-edge covariance obstruction",Q(mass,10)-1)


def cycles():
    rng = Random(91725)
    count = 0
    for n in range(2,10):
        for modulus in (5,25,35):
            for _ in range(40):
                e = [[rng.randrange(modulus) for i in range(n)] for h in range(3)]
                labels = {(i,k):rng.randrange(3) for i,k in combinations(range(n),2)
                          if rng.randrange(3)}
                edges = {(i,k):e[h][k]-e[h][i] for (i,k),h in labels.items()}
                p = [None]*n
                for root in range(n):
                    if p[root] is not None:
                        continue
                    p[root] = 0
                    stack = [root]
                    while stack:
                        i = stack.pop()
                        for k in range(n):
                            if p[k] is None and (min(i,k),max(i,k)) in edges:
                                p[k] = p[i]+edges.get((i,k),0)-edges.get((k,i),0)
                                stack.append(k)
                d = modulus
                for (i,k),z in edges.items():
                    d = gcd(d,z-p[k]+p[i])
                # Subtract any lift of the common residue. This works even for isolated vertices.
                r = [[(e[h][i]-(e[h][i]-p[i])%d)%modulus for i in range(n)] for h in range(3)]
                for (i,k),h in labels.items():
                    assert (r[h][k]-r[h][i]-edges[i,k])%modulus==0
                assert all((r[h][i]-r[0][i])%d==0 for h in range(3) for i in range(n))
                assert gcd(modulus,*(r[h][i]-r[0][i] for h in range(3) for i in range(n)))==d
                count += 1
    print("cyclic correction groups",count)


def rank(rows,p):
    a = [list(row) for row in rows]
    r = 0
    for i in range(len(a[0])):
        b = next((s for s in range(r,len(a)) if a[s][i]%p),None)
        if b is None:
            continue
        a[r],a[b] = a[b],a[r]
        t = pow(a[r][i],-1,p)
        for k in range(r+1,len(a)):
            w = a[k][i]*t%p
            a[k] = [(x-w*y)%p for x,y in zip(a[k],a[r])]
        r += 1
    return r


def degrees():
    checks = 0
    for p,j in product((5,7,11,13,17,19),(2,3)):
        k = j+1
        table = [tuple(pow(z,k,p) for z in (u,v,u-v,u+v,u-2*v,v-2*u)[:j+3])
                 for u,v in product(range(p),repeat=2)]
        assert rank(table,p)==k+1
        for i in range(j+3):
            assert rank([x[:i]+x[i+1:] for x in table],p)==k+1
        # The kth multiplicative derivative unit-character average.
        zeros = sum(1 for h in product(range(p),repeat=k-1) if 0 in h)
        assert Q(zeros,p**(k-1))==1-Q(p-1,p)**(k-1)
        checks += 1
        if p==5:
            state = {(0,)*(j+3):1}
            for m in range(1,25):
                nxt = {}
                for x,w in state.items():
                    for y in table:
                        a = tuple((b+c)%p for b,c in zip(x,y))
                        nxt[a] = nxt.get(a,0)+w
                state = nxt
            den = sum(w for x,w in state.items() if not any(x[:3]))
            ratio = Q(state[(0,)*(j+3)],den)
            print("F5 power sum m=24, j",j,"joint given ordinary",float(ratio),"limit",Q(1,p**(j-1)))
            assert ratio > Q(1,p**j)
    print("power-sum tests",checks)


if __name__=="__main__":
    finite()
    obstruction()
    cycles()
    degrees()
