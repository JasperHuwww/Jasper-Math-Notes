"""Exact finite counts for latin-lifts.md. No hypotheses about half examples."""
from itertools import combinations, product
from random import Random
from collections import Counter
from math import isqrt

rng = Random(1157346)
counts = Counter()


class Board:
    def __init__(self,n,edges):
        self.n=n
        self.edges=edges
        self.P={(p,b):z for p,b,z in edges}
        self.T={(b,z):p for p,b,z in edges}
        self.M={(p,z):b for p,b,z in edges}
        assert len(edges)==len(self.P)==len(self.T)==len(self.M)

    def W(self,S):
        """Raw disagreement counts on row and test label."""
        W=Counter()
        for x,b,t in self.edges:
            if b not in S: continue
            for s in S:
                if (s,t) not in self.T or (x,s) not in self.P: continue
                a,c=self.T[s,t],self.P[x,s]
                if (a,b) in self.P or (a,c) in self.M or (b,c) in self.T: continue
                for p in range(self.n):
                    if (p,b) in self.P and (((p,c) in self.M)!=((a,self.P[p,b]) in self.M)):
                        W[p,s]+=1
        return W

    def moves(self,W):
        return {(p,s):sum(W.get((self.T[s,t],self.M[p,t]),0)
                          for t in range(self.n) if (s,t) in self.T and (p,t) in self.M)
                for p,s in product(range(self.n),repeat=2)}

    def angles(self):
        ans=[]
        for i in range(3):
            cells=[e[i:]+e[:i] for e in self.edges]
            sh={(x,y) for x,y,z in cells}
            ans.append(sum(z==c and (x,b) in sh and (a,y) in sh
                           for x,y,z in cells for a,b,c in cells))
        return ans

    def centres(self,sel):
        K=Counter()
        for p,t in product(range(self.n),repeat=2):
            B=[b for b in sel if (p,b) in self.P and (b,t) in self.T]
            for b,s in product(B,repeat=2):
                if (self.T[b,t],self.P[p,s]) in self.M and (self.T[s,t],self.P[p,b]) in self.M:
                    K[(p,t) in self.M]+=sel[b]*sel[s]
        return K


def lift(base,q,group):
    edges=[]
    for p,b,z in base.edges:
        perms=[rng.sample(range(q),q) for _ in range(3)]
        for u,v in product(range(q),repeat=2):
            w=(u^v) if group else perms[2][(perms[0][u]+perms[1][v])%q]
            edges.append((p*q+u,b*q+v,z*q+w))
    return Board(base.n*q,edges)


for n in range(3,8):
    for trial in range(12):
        base=Board(n,[(p,b,(p+b)%n) for p,b in product(range(n),repeat=2)
                      if rng.randrange(3)])
        group=trial%3==0
        q=4 if group else 2+(trial%3)
        N=n*q
        big=lift(base,q,group)
        S={s for s in range(N) if rng.randrange(3)}
        m=Counter(s//q for s in S)
        assert [x*q**3 for x in base.angles()]==big.angles()
        counts["angle equalities"]+=3
        assert {k:v*q*q for k,v in base.centres(m).items()}==big.centres({s:1 for s in S})
        counts["centre comparisons"]+=1
        # Weight base triangles by the sizes of the selected middle fibres.
        B=Counter()
        for x,b,t in base.edges:
            for s in range(n):
                if (s,t) not in base.T or (x,s) not in base.P: continue
                a,c=base.T[s,t],base.P[x,s]
                if (a,b) in base.P or (a,c) in base.M or (b,c) in base.T: continue
                for p in range(n):
                    if (p,b) in base.P and (((p,c) in base.M)!=((a,base.P[p,b]) in base.M)):
                        B[p,s]+=m[b]
        raw=big.W(S)
        for P,V in product(range(N),repeat=2):
            assert raw[P,V]==q*B[P//q,V//q]*(V in S)
            counts["testing pairs"]+=1
        W={(p,s):m[s]*w for (p,s),w in B.items()}
        W1,W2=base.moves(W),big.moves(raw)
        for P,V in product(range(N),repeat=2):
            assert W2[P,V]==q*W1[P//q,V//q]
            counts["first angular moves"]+=1
        if group and sum(raw.values()):
            assert 4*sum(w for (P,V),w in raw.items() if (P^V)%4==3)==sum(raw.values())
            counts["positive missed-mass tests"]+=1
        for board in (base,big):
            if len(board.edges)>42: continue
            witness=sum(sum(len(set(col)) for col in zip(*es))<=7 for es in combinations(board.edges,4))
            off=sum(board.angles())-3*len(board.edges)
            assert 2*witness<=off<=12*witness
            counts["witness enumerations"]+=1
            counts["actual witnesses"]+=witness

for l in (1,2,3):
    q=4**l
    parity=lambda x:bin(x).count("1")%2
    Q=lambda x:parity((x>>l)&x&((1<<l)-1))
    B=lambda a,u:Q(a^u)^Q(a)^Q(u)
    signs=[[(-1)**Q(u^v) for v in range(q)] for u in range(q)]
    for i,j in product(range(q),repeat=2):
        assert sum(a*b for a,b in zip(signs[i],signs[j]))==q*(i==j)
        assert sum(signs[i])==isqrt(q)
        counts["spectrum and bias"]+=1
    mass=0
    for u,a,v in product(range(q),repeat=3):
        w=u^a
        assert signs[u][v]==signs[a^v][a^u]
        counts["angular symmetries"]+=1
        if a and (Q(a)^B(a,u)) and not B(a,v):
            mass+=1
            assert signs[u][v]==-signs[w][v]
    assert 4*mass==(q-1)*q*q
    counts["complementary pairs"]+=mass
print(dict(counts))
