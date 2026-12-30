"""Exact price certificates and finite paired-probe tests. No host construction."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from random import Random

from check_cell_gini import price, h, j

gain, reserve, error = map(R, (".013", ".125", ".00034"))
mid = R(".60")
supports = [R(i,1000) for i in [400,450,500,525,550,570,580,590,600]]


def rate(v):
    return max(0, v-gain)/(1+v)


def tangent_data(s):
    slope = -2*(mid-s)*(1+s)**2/(1+gain)
    return (mid-s)**2-slope*rate(s), slope


lines = list(map(tangent_data, supports))


def envelope(r):
    return max(a+b*r for a,b in lines)


def proof(stats):
    # For v<=1/15 each intercept suffices. On [1/15,.60]
    # the composed square is convex, continuing as zero.
    assert gain<R(".05")<R(1,15) and supports[-1]==mid
    for s,(a,b) in zip(supports,lines):
        assert R(1,15)<=s<=mid and b<=0 and 0<=a<=R(".26")
        assert a+b*rate(s)==(mid-s)**2
        assert b*(1+gain)==-2*(mid-s)*(1+s)**2
        assert a+b*rate(mid)<=0
        stats["supporting lines"]+=1
    # Interval proof over (r,t). At fixed r the quadratic t-c*t^2
    # has its positive maximum at an endpoint or the vertex.
    stack=[(R(0),R(1,2),R(0),R(1),0)]
    while stack:
        l,r,x,y,depth=stack.pop()
        assert depth<=50,(l,r,x,y)
        c=l*l/((6+l)*gain)
        t=y if c==0 else max(x,min(y,1/(2*c)))
        L=max(0,t-c*t*t)
        cap=gain*L*L-reserve*x*envelope(r)/2
        if cap<=error:
            stats["interval boxes"]+=1
            stats["max depth"]=max(depth,stats["max depth"])
            continue
        if depth%2==0:
            b=(l+r)/2
            stack.extend([(l,b,x,y,depth+1),(b,r,x,y,depth+1)])
        else:
            b=(x+y)/2
            stack.extend([(l,r,x,b,depth+1),(l,r,b,y,depth+1)])


def prices(stats):
    for root,zi,yi,li,goal in [
        (100000,51000,75098,25359,13953),
        (1000,51625,75412,25196,13779),
        (200,54078,76636,24582,13073),
        (100,57215,78219,23853,12183),
        (50,63528,81457,22574,10373),
    ]:
        z,y,lam=[R(i,10**5) for i in [zi,yi,li]]
        m=(4-y)/(4+y)
        delta=reserve*(m-mid)**2/(2*(1+reserve))
        sigma=j(y)-delta
        a=(sigma-gain)*(1-z)**2/2
        b=sigma-a
        M=b-a-gain
        assert 0<z<1 and 0<y<1 and gain<=a<=R(".05")
        assert M>0 and 2*gain<=z*(b-a) and sigma<1
        assert M/a==2*z*(2-z)/(1-z)**2 and M/(2-z)>=(b-a)/2
        A,k=price(a,lam,R(0),R(0),R(0),stats,reserve=reserve)
        assert k==1
        b0=R("2.867")/root
        num=A-a/2-b0-error
        den=1+M/(2-z)+h(y)-b0
        val=num/den
        print(root,"bound",float(val),"margin",float(val-R(goal,10**5)))
        assert den>0 and val>R(goal,10**5)
        stats["margins"]+=1
        for i in range(501):
            v=R(i,500)
            loss=(mid-v)**2-2*max(0,a-v)
            assert loss>=max(0,v-mid)**2+envelope(rate(v))
            assert (v-m)**2/2+reserve*max(0,v-mid)**2/2>=delta
            assert a*v*v/2-M*(1-v)*(1+v-2/(2-z))/4==(M+2*a)*(v-z)**2/4
            stats["split costs"]+=1


def columns(stats, rng):
    for _ in range(1200):
        n=2*rng.randint(1,10)
        values=sorted(R(rng.randrange(-100,101),100) for _ in range(n))
        mean=sum(values)/n
        xi=rng.choice([values[n//2-1],values[n//2]])
        v=sum(abs(q-xi) for q in values)/n
        assert abs(xi)<=v+abs(mean)
        m,r=R(0),R(0)
        for i,q in enumerate(values):
            p=(1-q*(1 if i>=n//2 else -1))/2
            V=abs(q-xi)
            m+=min(p,V)/n
            r+=R(int(p<V),n)
            assert V<=1+v+abs(mean)
        assert v<=m+(1+v+abs(mean))*r
        if m<gain:
            assert r+abs(mean)>=rate(v)
        alpha=R(rng.randrange(13,51),1000)
        paid=min(m,alpha)
        X,Y=R(rng.randrange(17),16),R(rng.randrange(29),16)
        assert paid*X+(v-paid)*min(X,Y)<=alpha*X+max(0,v-alpha)*Y
        stats["median columns"]+=1


def boards(stats,rng):
    for n in range(6,18):
        I=range(n)
        for _ in range(12):
            X,Y,Z=[rng.sample(list(I),n) for j in range(3)]
            P={(i,b):Z[(X[i]+Y[b])%n] for i in I for b in I if rng.randrange(2)}
            G={(i,z):b for (i,b),z in P.items()}
            H={(b,z):i for (i,b),z in P.items()}
            T=defaultdict(list)
            for (r,b),t in P.items():
                for s in I:
                    if (s,t) not in H or (r,s) not in P:
                        continue
                    a,c=H[s,t],P[r,s]
                    if (a,b) not in P and (b,c) not in H and (a,c) not in G:
                        T[b,s].append((a,s,t,r,b,c,rng.randrange(6)))
            for a in I:
                # The two charges and the kernel are scaled by 25*10^6.
                m=[rng.randrange(51) for z in I]
                f=[max(0,13-v) for v in m]
                actual=loss=0
                paired=set()
                for (b,s),records in T.items():
                    for aa,_,_,_,_,_,R0 in records:
                        if a!=aa:
                            continue
                        for k,_,u,i,_,w,R1 in T.get((s,b),[]):
                            assert (a,b,s,i) not in paired
                            paired.add((a,b,s,i))
                            assert w==P[i,b] and u==P[i,s]
                            assert (b,P[a,s]) in H and (a,b) not in P
                            assert m[w]+m[u]>=13-R(f[w]*f[u],13)
                            actual+=R0*(5-R1)*f[w]*f[u]
                            loss+=R0*(5-R1)*(13-m[w]-m[u])*13
                full=angles=slack=total=0
                for i in I:
                    B=[b for b in I if (i,b) in P and (a,b) not in P]
                    S=[s for s in I if (i,s) in P and (a,s) in P]
                    bsum=sum(f[P[i,b]] for b in B)
                    ssum=sum(f[P[i,s]] for s in S)
                    weight=sum(f[z] for z in I if (i,z) in G)
                    assert bsum+ssum==weight
                    inner=sum(f[P[i,b]]*f[P[i,s]] for b in B for s in S
                              if (b,P[a,s]) in H)
                    full+=inner
                    angles+=2*inner-bsum*ssum
                    slack+=bsum*ssum
                    total+=weight**2
                assert loss<=actual<=25*full
                assert 2*full==angles+slack and 4*slack<=total
                stats["ordered opposite pairs"]+=len(paired)
                stats["rooted tests"]+=1
            stats["boards"]+=1


if __name__=="__main__":
    stats=Counter()
    proof(stats)
    prices(stats)
    rng=Random(1157521)
    columns(stats,rng)
    boards(stats,rng)
    print(dict(stats))
