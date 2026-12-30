"""Finite checks for the cyclic-reading Latin tables, with redundant formal functions."""
from itertools import product
from random import Random

rng = Random(6731157)


def neg(i, j):
    return tuple((-x-y)%3 for x, y in zip(i,j))


def dot(i, j):
    return sum(x*y for x,y in zip(i,j))%3


class Table:
    def __init__(self, forms, palette):
        self.forms = forms
        self.r = r = len(forms)
        self.q = q = 2*r+1
        self.c = lambda t: (q+1)//4
        if palette == 3:
            assert q%3 == 0
            self.c = lambda t: (t//(q//3))*(q//3)+(q//3-1)//2+(q+1)//4

    def v(self, k):
        return [dot(f,k) for f in self.forms]

    def word(self):
        return [rng.randrange(self.q) for _ in range(self.q)]

    def vertex(self):
        return self.word(), self.word(), [0]+self.word()[1:]

    def add(self, *args):
        return [sum(col)%self.q for col in zip(*args)]

    def sub(self,a,b):
        return [(x-y)%self.q for x,y in zip(a,b)]

    def ev(self,w,k):
        return (w[0]+sum(w[2*j+b] for j,b in enumerate(self.v(k)) if b))%self.q

    def D(self,k,w):
        out = w[:]
        for j,b in enumerate(self.v(k)):
            part = [0,w[2*j+1],w[2*j+2]]
            out[0] += part[-b]
            for i in [1,2]:
                out[2*j+i] = part[(-b-i)%3]-part[-b]
        return [a%self.q for a in out]

    def delta(self,i,p):
        u = p[:]
        u[0] = (u[0]-self.ev(p,i))%self.q
        return u

    def R(self,i,t):
        out = [self.c(t)]+[0]*(2*self.r)
        a = ((t-out[0])*(self.r+1)+self.r)%self.q-self.r
        for j,b in enumerate(self.v(i)[:abs(a)]):
            part = [(3*(h==b)-1)*(1 if a>0 else -1) for h in range(3)]
            out[0] += part[0]
            for h in [1,2]:
                out[2*j+h]=part[h]-part[0]
        u = [x%self.q for x in out]
        assert self.ev(u,i)==t
        return u

    def complete(self,i,j,x,y):
        s = neg(i,j)
        one = self.add(self.D(s,x[0]),y[1])
        t = self.ev(one,i)
        assert t==(self.ev(x[0],j)+self.ev(y[1],i))%self.q
        P = self.sub(one,self.R(i,t))
        P[0] = 0
        assert one==self.add(self.delta(i,P),self.R(i,t))
        v = self.sub(self.add(self.delta(j,x[2]),self.R(j,t)),self.D(i,y[0]))
        u = self.D(j,self.sub(self.add(self.delta(s,y[2]),self.R(s,t)),x[1]))
        return (u,v,P),t


def full_local():
    total = 0
    for q in (3,5,7,9):
        A = range(q)
        pairs = list(product(A,repeat=2))
        H = {}
        for (u,v),(a,c),(b,h) in product(pairs,repeat=3):
            t,t1 = (c+u)%q,(h+u)%q
            y,w = ((t-v)%q,(t-a)%q),((t1-v)%q,(t1-b)%q)
            i,j = (a+w[1])%q,(b+y[1])%q
            assert (i+j-t-t1)%q==0
            assert ((i-c)%q,(i-w[0])%q)==((j-h)%q,(j-y[0])%q) if (a,c)==(b,h) else (
                  ((i-c)%q,(i-w[0])%q)!=((j-h)%q,(j-y[0])%q))
            H[t,t1,i]=H.get((t,t1,i),0)+1
            total+=1
        assert set(H.values())=={q**3} and len(H)==q**3
    return total


def all_sections(d):
    # All forms once per cycle followed by a zero form, using multiple cycles.
    V = list(product(range(3),repeat=d))
    forms = V*12+[V[0]]
    count = 0
    for palette in (2,3):
        T = Table(forms,palette)
        q = T.q
        if palette==2:
            L = 2*(q//5)
            sets = [[x%q for x in range(i-L//2,i+L//2)] for i in (0,q//2)]
        else:
            L = q//3
            sets = [list(range(i,i+L)) for i in range(0,q,L)]
        for I in sets:
            sums = {(i+j)%q for i,j in product(I,repeat=2)}
            assert sum((i+j-k)%q in I for i,j,k in product(I,repeat=3))*3==2*L**3+L
            for k in V[1:]:
                # Translation invariance of the section readings.
                allowed = I if palette==3 else range(q)
                outputs = {T.ev(T.R(V[0],t),k) for t in allowed}
                assert not sums.intersection((i+j)%q for i,j in product(outputs, repeat=2))
                count += len(allowed)**2
        for _ in range(85):
            i,j,k = [rng.choice(V) for _ in range(3)]
            x,y = T.vertex(),T.vertex()
            s,l = neg(i,j),neg(neg(i,j),k)
            z,t=T.complete(i,j,x,y)
            assert T.complete(j,s,y,z)==(x,t) and T.complete(s,i,z,x)==(y,t)
            X=T.vertex()
            Y,t2=T.complete(s,k,z,X)
            assert T.complete(k,l,X,Y)==(z,t2)
            v=T.complete(i,l,x,Y)[1]
            w=T.complete(k,j,X,y)[1]
            assert (v+w-T.ev(T.R(i,t),k)-T.ev(T.R(k,t2),i))%q==0
            if i!=k:
                assert not any(v in I and w in I and (palette==2 or (t in I and t2 in I)) for I in sets)
    return count


def random_form_tests():
    count=0
    for d in (1,3,6,9):
        point = lambda:tuple(rng.randrange(3) for _ in range(d))
        for r in (1,4,10,19):
            T=Table([point() for _ in range(r)],3)
            for _ in range(100):
                i,j,k=point(),point(),point()
                s=neg(i,j)
                l=neg(k,s)
                w=T.word()
                assert T.D(i,T.D(i,w))==w
                assert T.ev(T.D(i,w),k)==T.ev(w,neg(i,k))
                x,y=T.vertex(),T.vertex()
                z,t=T.complete(i,j,x,y)
                assert T.complete(j,s,y,z)==(x,t)
                assert T.complete(s,i,z,x)==(y,t)
                X=T.vertex()
                Y,u=T.complete(s,k,z,X)
                v=T.complete(i,l,x,Y)[1]
                a=T.complete(k,j,X,y)[1]
                assert (v+a-T.ev(T.R(i,t),k)-T.ev(T.R(k,u),i))%T.q==0
                count+=1
    return count


if __name__=="__main__":
    print("projected pairs",full_local(),flush=True)
    print("arbitrary form tests",random_form_tests(),flush=True)
    print("remote pairs on section readings",sum(all_sections(d) for d in (1,2)),flush=True)
