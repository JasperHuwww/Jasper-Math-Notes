"""Integer checks for the two different coefficient lifts in power-box §§4,6."""
from itertools import product
from random import Random

BITS = list(product(range(2),repeat=3))
FACES = [(1,0,-1,0,0),(0,1,0,-1,0),(1,1,0,0,-1)]


def slot(v,bit):
    a,b,h,s,t = v
    i,j,k = bit
    return a+i*h+k*t,b+j*s+k*t


def add(x,y):
    return [a+b for a,b in zip(x,y)]


def face(bit,key,alpha,beta):
    return (-1)**sum(bit)*(1-bit[key])*(alpha,beta,alpha+beta)[key]


def run(p,l,rng):
    n=p**l
    L=n//p
    first=second=char=split=bad=wrong=wronglift=0

    def sample(k):
        return [rng.randrange(k) for _ in range(5)]

    for _ in range(250):
        R,S=sample(n),sample(n)
        k=rng.randrange(1,p)
        linear={}
        expected=[[0]*2 for _ in range(3)]
        no_carry=[[0]*2 for _ in range(3)]
        for bit in BITS:
            a,b=(z%L for z in slot(R,bit))
            c,d=(z%L for z in slot(S,bit))
            if (a,b,c,d) not in linear:
                linear[a,b,c,d]=sample(p)
            t,u,v,w,_=linear[a,b,c,d]
            for f in range(3):
                expected[f][0]+=face(bit,f,L*t-k*d,L*v+k*c)
                expected[f][1]+=face(bit,f,L*u+k*b,L*w-k*a)
                no_carry[f][0]+=face(bit,f,L*t,L*v)
                no_carry[f][1]+=face(bit,f,L*u,L*w)

        def skew(r,s):
            total=0
            for bit in BITS:
                x,y=slot(r,bit)
                z,w=slot(s,bit)
                a,b,c,d=(v%L for v in (x,y,z,w))
                x,y,z,w=(v//L for v in (x,y,z,w))
                q1,q2,q3,q4,_=linear[a,b,c,d]
                total+=(-1)**sum(bit)*(k*(x*w-z*y)+q1*x+q2*z+q3*y+q4*w)
            return L*total%n

        base=skew(R,S)
        for f,direction in enumerate(FACES):
            lift=[L*e for e in direction]
            for j,test in enumerate((skew(add(R,lift),S),skew(R,add(S,lift)))):
                assert (test-base-expected[f][j])%n==0
                first+=1
                bad+=(test-base-no_carry[f][j])%n!=0

        # A is the first coordinate in the isotropic splitting.
        # The lower-order component W has order p, even if L is larger.
        E=sample(p)
        m=rng.randrange(1,p)
        linear={}
        pred=[0]*3
        incorrect=[0]*3
        for bit in BITS:
            a,b=(z%L for z in slot(S,bit))
            c,d=(z%p for z in slot(E,bit))
            if (a,b,c,d) not in linear:
                linear[a,b,c,d]=sample(L)
            q,r,*_=linear[a,b,c,d]
            u=k*a+m*c
            v=k*b
            for f in range(3):
                pred[f]+=face(bit,f,p*q-v,p*r+u)
                incorrect[f]+=face(bit,f,L*q-v,L*r+u)
            X,Y=slot(R,bit)
            Z,W=slot(S,bit)
            # Original top terms, minus the global phase, equal the new twist
            # after subtraction of their common lower-digit discrepancy.
            z=L*((X%L)*k*(W//L)+u*(Y//L))-X*k*W
            lower=-(X%L)*k*(W%L)-u*(Y%L)+v*(X%L)
            assert (z-u*Y+X*v-lower)%n==0
            wrong+=(z-u*Y-X*v-lower)%n!=0
            split+=1

        def twisted(r0):
            z=0
            for bit in BITS:
                a,b=(v%L for v in slot(S,bit))
                c,d=(v%p for v in slot(E,bit))
                q,r,*_=linear[a,b,c,d]
                X,Y=slot(r0,bit)
                z+=(-1)**sum(bit)*(p*(q*(X%L)+r*(Y%L))+(k*a+m*c)*Y-X*k*b)
            return z%n
        t0=twisted(R)
        for f,direction in enumerate(FACES):
            z=twisted(add(R,direction))
            assert (z-t0-pred[f])%n==0
            second+=1
            wronglift+=(z-t0-incorrect[f])%n!=0
        for i in range(5):
            H=[0]*5
            H[i]=L
            assert twisted(add(R,H))==t0
            char+=1

    assert bad and wrong and (wronglift>0)==(l>2)
    assert all((L*x)%n!=0 or x%p==0 for x in range(n))
    return first,second,split,char,bad,wrong,wronglift


if __name__=="__main__":
    rng=Random(11571156)
    rows=[run(p,l,rng) for p in (3,5,7) for l in (2,3,4)]
    print("first, second, decomposition, character, no carries, wrong sign, L for p")
    print([sum(x) for x in zip(*rows)])

