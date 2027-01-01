"""Integer comparisons for the sequential inequality and the added sum test."""
from itertools import product, combinations
from math import gcd
from random import Random


def scores(n, labels, j, h, w, scale):
    edges = [e for e,l in labels.items() if l<=h]
    return max((sum(w[i]**(j-h) for i in I),I)
               for k in range(n+1) for I in combinations(range(n),k)
               if all(a not in I or b not in I for a,b in edges))


def one(n,j,labels,streams,flags,scale):
    alpha = scores(n,labels,j,j,[0]*n,scale)[0]
    cost = link = 0
    before = after = None
    for h, ((w,U),D) in enumerate(zip(streams,flags),1):
        prev,I = scores(n,labels,j,h-1,w,scale)
        nxt,_ = scores(n,labels,j,h,w,scale)
        a = prev - alpha*scale**(j-h+1)
        b = nxt - alpha*scale**(j-h)
        # Scale the comparison by scale^(j+2), excluding the flag.
        R = max(a,0)*scale**(h+1)
        S = max(b,0)*scale**(h+2)
        A = (sum(w[i]**(j-h)*(w[i]-U[i]) for i in I)*scale**(h+1)
             if a>0 else 0)
        B = sum(U[a]*U[b] for (a,b),c in labels.items() if c==h)*scale**j
        assert R-S<=A+B
        if before is None:
            before = D*a*scale**(h+1)
        else:
            link += after-D*R
        after = D*S
        cost += D*(A+B)
    assert after==0 and before<=cost+link
    return before,cost,link


def check_scores():
    rng = Random(50883)
    count = 0
    for j in (1,2,3):
        for n in range(2,8):
            for _ in range(120):
                scale = rng.randrange(1,10)
                def array():
                    return [rng.randrange(scale+1) for _ in range(n)]
                streams = [(array(),array()) for h in range(j)]
                D = [rng.randrange(scale+1) for h in range(j)]
                graph = {e:rng.randint(1,j) for e in combinations(range(n),2)
                         if rng.randrange(3)}
                one(n,j,graph,streams,D,scale)
                count += 1
    # Exhaust binary w,U for every two-label simple graph on three vertices.
    masks = list(product((0,1), repeat=3))
    for labels in product(range(3),repeat=3):
        graph = {e:l for e,l in zip(combinations(range(3),2),labels) if l}
        for w,U in product(masks,repeat=2):
            one(3,2,graph,[(w,U)]*2,[1,1],1)
            count += 1
    print("score instances",count)


def separations():
    graph = {e:1 if e in {(0,1),(2,3)} else 2 for e in combinations(range(4),2)}
    cross = [(a,1-a,b,1-b) for a,b in product((0,1),repeat=2)]
    whole = [(a,a,1-a,1-a) for a in range(2)]
    for S in (cross,whole):
        assert all(2*sum(col)==len(S) for col in zip(*S))
    for x,y in product(cross,whole):
        assert one(4,2,graph,[(x,x),(y,y)],[1,1],1)==(1,0,1)
    x,y = cross[0],cross[-1]
    assert one(4,2,graph,[(x,x),(y,y)],[1,1],1)==(1,1,0)
    print("equal singletons and distinct score, equal score and disjoint vectors")


def check_directions():
    checks = 0
    for n in range(1,18):
        def unit(i):
            return tuple(int(k==i) for k in range(n+1))
        def add(a,b,t=1):
            return tuple(x+t*y for x,y in zip(a,b))
        v = unit(0)
        tests = {}
        for i in range(1,n+1):
            u = unit(i)
            for s in (-1,1):
                tests[add(v,u,s)] = [v,u,add(v,u,s)]
            tests[add(u,u)] = [u]+[(s,)+tuple(1 if k==i else -1
                                              for k in range(1,n+1)) for s in (-1,1)]
        for i,k in combinations(range(1,n+1),2):
            tests[add(unit(i),unit(k))] = [unit(i),unit(k),unit(i)]
        for target,dirs in tests.items():
            def dot(a,b):
                return sum(x*y for x,y in zip(a,b))
            assert all(abs(dot(target,d)) in (1,2) for d in dirs)
            for a in list(tests)+[v]:
                if a!=target:
                    assert any(dot(a,d)==0 for d in dirs)
            checks += 1
    print("ordinary targets with the extra test",checks)


def actual_law():
    rng = Random(3145)
    checked = 0
    for modulus in (15,21,45,63):
        assert gcd(2,modulus)==1
        # The two diagonal extras keep their ternary part across copies.
        tern = 1
        while modulus%(tern*3)==0:
            tern *= 3
        for trial in range(200):
            a,b,i,k = [(rng.randrange(modulus),rng.randrange(modulus)) for t in range(4)]
            v,u,z,ci = (rng.randrange(modulus) for t in range(4))
            def det(a,b):
                return a[0]*b[1]-a[1]*b[0]
            def plus(a,b,t=1):
                return tuple(x+t*y for x,y in zip(a,b))
            ck = ci+det(i,k)
            x = v+u+det(a,i)
            X = v+z+det(a,k)
            y = v-u+2*ci-det(b,i)
            Y = v-z+2*ck-det(b,k)
            left = x-Y-det(plus(a,i),plus(b,k,-1))
            right = X-y-det(plus(a,k),plus(b,i,-1))
            assert (left-right)%modulus==0
            assert x+y==2*v+2*ci+det(a,i)-det(b,i)
            assert X+Y==2*v+2*ck+det(a,k)-det(b,k)
            # Shift only k's correction by a nonzero remaining-component amount.
            assert (left-2*tern-right)%modulus!=0
            assert (X+Y+2*tern)%tern==(X+Y)%tern
            checked += 1
    for modulus in (3,5,9,15,21):
        seen={((v+u)%modulus,(v-z)%modulus,(z-u)%modulus)
              for v,u,z in product(range(modulus),repeat=3)}
        assert len(seen)==modulus**3
    print("true vs substituted labels",checked,"three-input laws",5)


if __name__=="__main__":
    check_scores()
    separations()
    check_directions()
    actual_law()

