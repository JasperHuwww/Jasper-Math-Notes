"""Independent finite tests for digit sections and interval lower estimates."""
from itertools import product
from random import Random

rng=Random(1157680)


def digits(x,n):
    return [(x//3**i)%3 for i in range(n)]


def field(h):
    q=3**h
    vectors=[digits(x,h) for x in range(q)]
    for coeff in range(1,q):
        if coeff%3==0:
            continue
        v=vectors[coeff]
        r=1
        g=[]
        seen=set()
        while r not in seen:
            seen.add(r)
            g.append(r)
            x=vectors[r]
            r=sum(((y+z*x[-1])%3)*3**i for i,(y,z) in enumerate(zip([0]+x,v)))
        if r==1 and len(g)==q-1:
            break
    assert r==1 and len(g)==q-1 and 0 not in seen
    def trace(i):
        w=[vectors[g[(i*3**j)%(q-1)]] for j in range(h)]
        a=[sum(u)%3 for u in zip(*w)]
        assert not any(a[1:])
        return a[0]
    return [trace(i) for i in range(q-1)]


def bias(h):
    q=3**h
    t=field(h)
    U=list(range(-1,q-1))
    total=0
    for k in range(1,h//2+1):
        inputs=product(U,repeat=k) if q**k<=13000 else (tuple(rng.choice(U) for _ in range(k)) for _ in range(310))
        for a in inputs:
            if max(a)<0:
                continue
            count=1
            terms=[(x,3**j+1) for j,x in enumerate(a) if x!=-1]
            for i in range(q-1):
                count+=sum(t[(x+y*i)%(q-1)] for x,y in terms)%3==0
            assert (3*count-q)**2<=4*9**(k-1)*q
            total+=1
    return total


def shapes():
    cases=0
    for N in range(2,10):
        q=3**N
        r=(q-1)//2
        for kind in (0,1):
            partial=[rng.choice([-1,2])*3**h for h in range(N)]
            groups={}
            for t in range(q):
                c=rng.randrange(q)
                a=((t-c)*(r+1))%q
                if kind:
                    code=c*16//q,a//(q//9)
                    z=digits(a,N)
                    assert (c+sum(2*y*3**j for j,y in enumerate(z)))%q==t
                    out=c+sum(x*y for x,y in zip(z,partial))
                else:
                    if a>r:
                        a-=q
                    code=c*16//q,(2*a+q)*8//q
                    out=c+(2*min(a,0)-max(a,0))
                    assert (c+2*a)%q==t
                groups.setdefault(code,[]).append(out)
                cases+=1
            assert len(groups)<=256 and max(max(L)-min(L) for L in groups.values())<=q//2
    return cases


def arcs():
    count=0
    for q in range(3,62):
        for L in range((q+2)//3,(q+1)//2+1):
            if 2*L>q:
                continue
            z=rng.randrange(q)
            I=[(z+i)%q for i in range(L)]
            C=[0]*q
            for x,y in product(I,repeat=2):
                C[(x+y)%q]+=1
            assert 3*sum(v*v for v in C)==2*L**3+L
            for g in range(q//4+1):
                # Translate the zero-count arc to start at zero.
                start=(2*z+2*L-1-g)%q
                assert all(C[x]>g or (x-start)%q<=q-2*L+2*g for x in range(q))
                count+=1
    return count


if __name__=="__main__":
    print("arc tests",arcs(),"real lifts",shapes(),flush=True)
    for h in range(2,8):
        print("degree and quadratic tests",h,bias(h),flush=True)
