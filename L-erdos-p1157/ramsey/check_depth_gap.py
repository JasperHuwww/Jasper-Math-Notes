"""Exact boundary recurrences and truncated prefix diameters of the complete rounds."""
from collections import Counter
from fractions import Fraction as Q
from random import Random

from check_general_depth import params,first,next_counts,indexed_component,available
from check_general_weights import slack

rng=Random(1497)
data=Counter()


def scalar(t,s):
    _,N,F,b,P=params(t,s)
    l=s-1
    tr2=2*N+l*(b*(N+F)+P*(t+s*(t-1)))
    det2=l*P*(s*(t-1)*N-t*F)
    assert 2-tr2+det2==2+N*(l*(P*P-3*P-2*t-2)-2)+l*P*(t*P-t+2)
    assert 2-tr2+det2!=0
    assert (2-tr2+det2<0)==((s==2 and t<=5) or (t==2 and s<=4))
    # Verify the residual multiplier identity after clearing the fixed point
    # relation in the ring Q[D]/(A D^2+B D+C).
    A=2*l*(N+F)
    B=4*N-tr2
    C=-b*N-P*t
    # 2g times the multiplier from the charge inequality equals 2 det.
    # Since w = 2t k/(beta*s), the multiplier is t P k/(2D).
    # At the fixed point t P k=(2D-b)N-Pt=2D N+C.
    # Hence multiplier = N+C/(2D) = N-(A D+B)/2 = tr-g.
    assert 2*N-B==tr2-2*N
    d=Q(10**8)
    beta=l*d/(1+l*d)
    assert slack(t,s,beta)>0
    n,a=first(t,s)
    for _ in range(3):
        m,z=next_counts(t,s,n,a)
        assert m*a<n*z
        n,a=m,z
    data["scalars"]+=1


def test(t,s,hmax):
    l=s-1
    _,N,F,b,P=params(t,s)
    H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
    birth={z:-1 for B in H for z in B}
    K={(0,1)}
    old=0
    for h in range(1,hmax+1):
        m=len(H)
        marks=available(H,K,t)
        rng.shuffle(marks)
        marks.sort(key=lambda T:max(birth[x] for x in T))
        parent=Counter(max(birth[x] for x in T) for T in marks)
        for T in marks:
            j=len(H)
            x=len(birth)
            Z=set(range(x,x+l))
            H.append(set(T)|Z)
            birth.update({z:j for z in Z})
        J=indexed_component(H,t)
        assert J>=K
        deg=Counter(j for i,j in J)
        assert sum(deg[j] for j in range(m,len(H)))==len(J)-len(K)
        assert max(deg.values())<=3+(t-1)*(1+3*l)
        if h>1:
            a=z=n=0
            for i in range(old,m):
                a+=deg[i]
                z+=sum(deg[j] for j in range(m+n,m+n+parent[i]))
                n+=parent[i]
                # The tested set is the complete union of the first i-old+1
                # time groups, including the single-group boundary.
                assert (2*n,2*z)==next_counts(t,s,2*(i-old+1),2*a)
                data["boundary"]+=1
                assert parent[i]<=N+l*(N+F)*(3+(t-1)*(1+3*l))
            assert m+n==len(H)
        if len(H)<=120:
            for a in range(m+1,len(H)+1):
                assert indexed_component(H[:a],t)=={(i,j) for i,j in J if j<a}
                data["recomputed prefix"]+=1
        data["prefix"]+=len(H)-m
        K=J
        old=m
    print(t,s,hmax,len(H),len(K),flush=True)


def run():
    for t in range(2,31):
        for s in range(2,31):
            scalar(t,s)
    for t,s,h in [(2,2,5),(2,3,3),(3,2,3),(3,3,2),(4,2,2),(5,2,2),(6,2,2),(2,5,2)]:
        test(t,s,h)
    print(data)


if __name__=="__main__":
    run()
