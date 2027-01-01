"""Independent flag growth plus rational checks for arbitrary strength and excess."""
from fractions import Fraction as Q
from math import comb
from random import Random
from itertools import combinations
from check_depth_layers import member,available


def indexed_component(H,t):
    # A visited outside pair (i,x) queries at most binom(r,t-1) faces.
    owner={}
    for i,B in enumerate(H):
        for P in combinations(sorted(B),t):
            assert P not in owner
            owner[P]=i
    masks=[set() for _ in H]
    K={(0,1)}
    todo=[(0,1)]
    while todo:
        a,b=todo.pop()
        for i,j in [(a,b),(b,a)]:
            W=H[j]-H[i]-masks[i]
            if not W:
                continue
            masks[i].update(W)
            for P in combinations(sorted(H[i]),t-1):
                for x in W:
                    k=owner.get(tuple(sorted(P+(x,))))
                    if k is None:
                        continue
                    e=(i,k) if i<k else (k,i)
                    if e not in K:
                        K.add(e)
                        todo.append(e)
    assert all(masks)
    if len(H)<=600:
        assert K==member(H,t)
    return K


def params(t,s):
    l=s-1
    B=comb(t+l,t-1)
    N=B-t
    F=N-l*(t-1)
    b=2+s*(t-1)
    L=l*(t-1)
    return B,N,F,b,L


def first(t,s):
    B,N,F,b,L=params(t,s)
    n=2*s*(B-1)-s*s*(t-1)
    return n,(b*n+(L+1)*s*s*(t-1))//2


def next_counts(t,s,n,a):
    B,N,F,b,L=params(t,s)
    l=s-1
    m=N*n+l*(N+F)*a
    val=b*m+L*(t*n+l*(t+s*(t-1))*a)
    assert val%2==0
    return m,val//2


def scalar(t,s,beta):
    l=s-1
    B,N,F,b,L=params(t,s)
    c=L*(t+beta*s*(t-1))/(N+beta*F)
    eps=2-c*F/(2*comb(s,2)*comb(t-1,2)) if F else Q(0)
    w=2+(t-2)*eps
    k=beta*s*w/(2*t)
    assert 0<=eps<=2 and k>=0
    assert c*N==L*t*(1+k)
    assert c*F==(4-2*eps)*comb(s,2)*comb(t-1,2)
    if t==2:
        assert F==0 and c==2+beta*s
        return c,eps,w,k,[],[]
    n=[comb(l,i)*comb(t,i+1) for i in range(min(l,t-1)+1)]
    f=[comb(s,i)*comb(t-1,i) for i in range(min(s,t-1)+1)]
    assert sum(n[1:])==N and sum(f[2:])==F
    up=[Q(0)]
    for i in range(1,len(n)-1):
        up.append(c*sum(n[i+1:])/(n[i]*(l-i)*(t-1-i)))
        assert 0<=up[-1]<=1
        if i>1:
            assert up[-1]<=up[-2]
    up.append(Q(0))
    down=[Q(0),Q(0)]
    for i in range(2,len(f)-1):
        down.append(c*sum(f[i+1:])/(f[i]*(s-i)*(t-1-i)))
        assert 0<=down[-1]<=1
        if i>2:
            assert down[-1]<=down[-2]
    down.append(Q(0))
    q=max(k-1,Q(0))/(s-2) if s>2 else Q(0)
    assert min(k,Q(1))+(s-2)*q==k
    assert up[1]+q<=1 and -1<=up[1]-2*q<=1
    for i in range(1,len(n)):
        base=2*(1+k) if i==1 else 0
        assert base+i*(i+1)*up[i-1]-(t-1-i)*(l-i)*up[i]==c
    for i in range(2,len(f)):
        base=4-2*eps if i==2 else 0
        assert base+i*i*down[i-1]-(t-1-i)*(s-i)*down[i]==c
    return c,eps,w,k,up,down


def whole(t,s,hmax,verbose=True):
    l=s-1
    H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
    K={(0,1)}
    rng=Random(1495)
    n=a=1
    times=[]
    birth={z:-1 for B in H for z in B}
    for h in range(1,hmax+1):
        marks=available(H,K,t)
        rng.shuffle(marks)
        start=len(H)
        for T in marks:
            j=len(H)
            v=len(birth)
            times.append(max(birth[z] for z in T))
            birth.update({z:j for z in range(v,v+l)})
            H.append(set(T)|set(range(v,v+l)))
        J=indexed_component(H,t)
        n1,a1=len(marks),len(J)-len(K)
        if verbose:
            print(t,s,h,n1,a1,flush=True)
        assert (n1,a1)==(first(t,s) if h==1 else next_counts(t,s,n,a))
        if h>1:
            D=Q(a,n)
            c,*_=scalar(t,s,l*D/(1+l*D))
            assert 2*a1==(params(t,s)[3]+c)*n1
            byn=[0]*start
            bya=[0]*start
            earlier=[0]*start
            for i,j in K:
                earlier[j]+=1
            for j in range(start,len(H)):
                byn[times[j-2]]+=1
            for i,j in J-K:
                assert j>=start
                bya[max(times[j-2],times[i-2] if i>=start else -1)]+=1
            for i in range(start-n,start):
                m,z=next_counts(t,s,2,2*earlier[i])
                assert (2*byn[i],2*bya[i])==(m,z)
        K=J
        n,a=n1,a1
    return H,K


def run():
    for t,s,h in [(2,3,3),(2,5,2),(3,3,2),(3,4,2),(4,3,2),(5,3,1),(3,2,2)]:
        whole(t,s,h)
    tests=0
    for t in range(2,51):
        for s in range(2,51):
            B,N,F,b,L=params(t,s)
            n,a=first(t,s)
            d=Q(a,n)
            beta=(s-1)*d/(1+(s-1)*d)
            assert b+scalar(t,s,beta)[0]>2*d
            for z in [Q(0),Q(1,2),Q(1)]:
                scalar(t,s,z)
            tests+=1
    print("parameter pairs",tests)


if __name__=="__main__":
    run()
