"""Direct cube, graph triangle, partial Latin and recovery checks."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random


class Table(dict):
    def __init__(self, data):
        super().__init__(data)
        self.row = {(y,t):x for (x,y),t in self.items()}
        self.col = {(x,t):y for (x,y),t in self.items()}
        assert len(self.row) == len(self.col) == len(self)


def project(E, v, X, Y):
    Z = E[X,Y]
    A,B,C = {},{},{}
    for a,b in product(v, repeat=2):
        if (b,a) in E.row:
            A[a,b] = E.row[b,a]
        x = E.row.get((a,Z))
        if (x,b) in E.col:
            B[a,b] = E.col[x,b]
        t = E.get((E.row.get((Y,b)), E.col.get((X,a))))
        if t is not None:
            C[a,b] = t
    return Table(A),Table(B),Table(C)


def triangles(E,v,A,B,C):
    return {(i,j,k) for i,j,k in product(v,repeat=3)
            if (k,i) in C and E.get((A.get((i,j)),B.get((j,k))))==C[k,i]}


def cube(E,v):
    n = len(v)
    rect,pairs = Counter(),Counter()
    for (x,y),(a,b) in product(E,repeat=2):
        if (x,b) in E and (a,y) in E:
            rect[E[x,y],E[x,b],E[a,y],E[a,b]]+=1
        if E[x,y]==E[a,b]:
            for z in v:
                if (z,y) in E and (b,E[z,y]) in E.row:
                    pairs[x,z,a,E.row[b,E[z,y]]]+=1
    N=sum(k*k for k in rect.values())
    assert N==sum(k*k for k in pairs.values())
    assert len(E)**8 <= len(pairs)*N*n**8
    lifts = [project(E,v,*cell) for cell in E]
    sizes = [len(triangles(E,v,*abc)) for abc in lifts]
    assert sum(sizes)==N
    return lifts[sizes.index(max(sizes))],N,len(pairs)


def audit(E,v,A,B,C):
    counts=Counter()
    n=len(v)
    G=triangles(E,v,A,B,C)
    groups=defaultdict(dict)
    for i,j,r in G:
        for l in v:
            if (i,l,r) in G:
                L=groups[j,A[i,l]]
                assert (i,r) not in L
                L[i,r]=(l,C[r,i])
    assert sum(map(len,groups.values()))*n**2>=len(G)**2
    roots=set()
    for (j,x),L in groups.items():
        iz={(i,z):(r,l) for (i,r),(l,z) in L.items()}
        rz={(r,z):(i,l) for (i,r),(l,z) in L.items()}
        assert len(iz)==len(rz)==len(L)
        for i,r in L:
            for z in v:
                if (i,z) not in iz or (r,z) not in rz:
                    continue
                p,j1=rz[r,z]
                k,j2=iz[i,z]
                assert A[i,j2]==x==A[p,j1] and B[j1,r]==B[j2,k]
                key=j1,j2,p,r,j
                assert key not in roots
                roots.add(key)
                counts["triangles"]+=1
                counts["new"]+=int(L[i,r][1]!=z)
    counts["G"]=len(G)
    # Even extra roots satisfying (2) must have the claimed loads.
    found=set()
    marg=[set() for _ in range(4)]
    for j1,j2 in product(v,repeat=2):
        alpha={i:A.row[j2,A[i,j1]] for i in v if (i,j1) in A and (j2,A[i,j1]) in A.row}
        beta={k:B.col[j2,B[j1,k]] for k in v if (j1,k) in B and (j2,B[j1,k]) in B.col}
        for p,j,r in G:
            if p not in alpha or r not in beta:
                continue
            if (alpha[p],j,r) not in G or (alpha[p],j,beta[r]) not in G or C[r,p]!=C[beta[r],alpha[p]]:
                continue
            found.add((j1,j2,p,r,j))
            u,v0=A[p,j],B[j,r]
            coord=(p,r,u,v0)
            for i in range(4):
                key=j1,j2,coord[:i]+coord[i+1:]
                assert key not in marg[i]
                marg[i].add(key)
            def face(P,R):
                if P not in alpha or R not in beta:
                    return None
                ju,jv=A.col.get((P,u)),B.row.get((R,v0))
                if not all(t in G for t in ((P,ju,R),(alpha[P],ju,R),
                                            (alpha[P],jv,R),(alpha[P],jv,beta[R]))):
                    return None
                if C[R,P]!=C[beta[R],alpha[P]]:
                    return None
                return A[alpha[P],ju],A[alpha[P],jv],B[ju,R],B[jv,beta[R]],C[R,P],C[R,alpha[P]]
            S=face(p,r)
            assert S[0]==S[1] and S[2]==v0
            for pp in v:
                T=face(pp,r)
                if T is None:
                    continue
                for rr in v:
                    U,V=face(pp,rr),face(p,rr)
                    if U is None or V is None:
                        continue
                    counts["passing"]+=1
                    prev=(S[0],v0)
                    params=(j1,j2,p,pp,r,rr)
                    ok=True
                    for move,(D,tstep,index,private) in enumerate( ((S,1,2,1),(T,1,3,2),(T,0,3,2),
                            (U,0,3,4),(U,1,3,1),(V,1,2,4),(V,0,2,4))):
                        a,b,c,w,t,s=D
                        label,second=(t,w) if tstep else (s,v0)
                        ok &= c!=second
                        one,two=(E.row[c,label],second),(E.row[second,label],c)
                        assert prev in (one,two)
                        prev=two if prev==one else one
                        # Recover without looking up omitted coordinates.
                        data=list(params)
                        data[index]=data[private]=None
                        R=data[4 if move<3 else 5]
                        P=C.col[R,label]
                        if not tstep:
                            P=A.row[data[0], A[P,data[1]]]
                        data[index]=P
                        uu=A[P,B.row[R,c]]
                        if private==1:
                            jj=A.col[data[2],uu]
                            vv=B[jj,data[4]]
                            right=B.col[B.row[R,vv],second]
                            data[1]=B.row[right,B[data[0],R]]
                        else:
                            if not tstep:
                                vv=second
                            else:
                                right=B.col[data[1],B[data[0],R]]
                                vv=B[B.row[right,second],R]
                            if private==2:
                                jj=B.row[data[4],vv]
                                data[2]=A.row[jj,uu]
                            else:
                                jj=A.col[data[2],uu]
                                data[4]=B.col[jj,vv]
                        assert jj==j and tuple(data)==params
                        counts["decodes"]+=1
                    assert prev==(S[0],v0)
                    counts["nontrivial"]+=int(ok)
    assert roots<=found
    counts["roots"]=len(found)
    return counts


def main():
    rng=Random(740)
    total=Counter()
    examples=[]
    for n in (3,4,5,6):
        examples.append((n,{(a,b):(a-b)%n for a,b in product(range(n),repeat=2)}))
    S=list(permutations(range(3)))
    examples.append((6,{(i,j):S.index(tuple(a[b.index(k)] for k in range(3)))
                       for i,a in enumerate(S) for j,b in enumerate(S)}))
    # Alter one intercalate of the cyclic square.
    non=dict(examples[3][1])
    for i,j in product((0,3),repeat=2):
        non[i,j]=(non[i,j]+3)%6
    examples.append((6,non))
    for ix,(n,full) in enumerate(examples):
        v=range(n)
        for trial in range(4):
            E=Table({k:x for k,x in full.items() if not trial or rng.random()<.93})
            lift,N,load=cube(E,v)
            if not trial:
                assert (N==n**5)==(ix!=5)
                assert (load<=n**3)==(ix!=5)
            res=audit(E,v,*lift)
            if ix==5 and not trial:
                print("traded cyclic",n,N,load,dict(res))
            total.update(res)
            total["examples"]+=1
    print(dict(total))


if __name__=="__main__":
    main()
