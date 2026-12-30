"""Local binary elimination with one loop letter and three ordinary letters.

Affine expressions are bitsets with bit zero the constant. Work in a
multilinear component with pairwise distinct letters. There is one fixed
ordinary input per chosen face and a list of independent loop directions.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random
from check_parity_circuit import tile


class System:
    def __init__(self, path, faces, loops=(1, 2, 4), dual=False):
        self.N = len(path)-1
        self.faces = {i+1: g for i, g in enumerate(faces)}
        self.ord = tuple(self.faces)
        self.loops = tuple(-m for m in loops)
        self.r = {i: [bin(p&m).count("1") % 2 for p in path]
                  for i, (s,t,m) in self.faces.items()}
        for i in self.loops:
            self.r[i] = [bin(p&-i).count("1") % 2 for p in path]
            self.faces[i] = (0,0,-i)
        self.names = {}
        self.dual = dual
        self.X = lru_cache(None)(self.X)
        self.G = lru_cache(None)(self.G)
        self.U = lru_cache(None)(self.U)

    def var(self, *name):
        k = self.names.setdefault(name, len(self.names)+1)
        return 1 << k

    @staticmethod
    def times(a,b):
        if a < 2:
            return b if a else 0
        assert b < 2, (a,b)
        return a if b else 0

    def X(self, i, w):
        if len(w) == 1:
            a = w[0]
            s = self.faces[a][0]
            return self.r[a][i]^self.r[a][s]
        if i == 0 and min(w) < 0:
            return 0
        if len(w) == 2:
            a,b = w
            if a < 0:
                return self.X(i,(b,a)) ^ self.times(self.X(i,(a,)),self.X(i,(b,)))
            s,t,_ = self.faces[a]
            A,B = self.r[a],self.r[b]
            if b < 0:
                S = sum((A[j]^A[j+1])*(B[j]^B[j+1]) for j in range(i)) % 2
                return ((i-s)%2)*S ^ (A[s]^A[i])*B[i]
            u,v,_ = self.faces[b]
            if self.dual and s == v and s:
                return sum((A[j+(j-s)%2]^A[s])*(B[j]^B[j+1])
                           for j in range(min(s,i),max(s,i)))%2
            if self.dual and t == u and u:
                return self.X(i,(b,a)) ^ self.times(self.X(i,(a,)),self.X(i,(b,)))
            if a < b:
                return self.var("x",i,w)
            return self.X(i,(b,a)) ^ self.times(self.X(i,(a,)),self.X(i,(b,)))
        assert len(w) == 3
        a,b,c = w
        if a == min(w):
            if self.dual == 2 and a < 0:
                s,t,_ = self.faces[b]
                u,v,_ = self.faces[c]
                if (s == v and s) or (t == u and u):
                    # An ordinary reversal requires one consistent choice
                    # of the reference vertex. Leave such pairs free here.
                    if not (s == v and t == u):
                        return 0
            return self.var("x",i,w)
        if b == min(w):
            return self.times(self.X(i,(a,)),self.X(i,(b,c))) ^ \
                self.X(i,(b,a,c)) ^ self.X(i,(b,c,a))
        return self.times(self.X(i,(a,b)),self.X(i,(c,))) ^ \
            self.X(i,(c,a,b)) ^ self.X(i,(a,c,b))

    def U(self, i, w):
        y = self.X(i,w)^self.X(i+1,w)^self.G(i,w)
        for k in range(1,len(w)):
            y ^= self.times(self.U(i,w[:k]),self.X(i+1,w[k:]))
        return y

    def G(self, i, w):
        if len(w)==1:
            a=w[0]
            s,t,_=self.faces[a]
            return self.r[a][s]^self.r[a][t]
        if i==0:
            if min(w)<0:
                return 0
            # At zero the column is a separate group word. Reconstruct it
            # from an independent shuffle basis at the same vertex.
            return self.X(0,w)^self.Y0(w)
        y=self.G(i-1,w)
        for k in range(1,len(w)):
            y ^= self.times(self.U(i-1,w[:k]),self.X(i,w[k:])^self.X(i-1,w[k:]))
        return y

    def Y0(self,w):
        if len(w)==1:
            return self.G(0,w)^self.X(0,w)
        if w[0]==min(w):
            return self.var("y",0,w)
        if len(w)==2:
            return self.Y0(w[::-1])^self.times(self.Y0(w[:1]),self.Y0(w[1:]))
        a,b,c=w
        if b == min(w):
            return self.times(self.Y0((a,)),self.Y0((b,c))) ^ \
                self.Y0((b,a,c)) ^ self.Y0((b,c,a))
        return self.times(self.Y0((a,b)),self.Y0((c,))) ^ \
            self.Y0((c,a,b)) ^ self.Y0((a,c,b))

    def internal(self):
        for size in (2,3):
            for letters in combinations(self.ord,2):
                for extra in (self.loops if size==3 else [None]):
                    support=letters if extra is None else (extra,)+letters
                    rows={self.faces[x][0] for x in support}
                    cols={self.faces[x][1] for x in support}
                    for rest in permutations(support[1:]):
                        w=(support[0],)+rest
                        for i in sorted(rows):
                            yield ('X',i,w),self.X(i,w)
                        for i in sorted(cols):
                            yield ('Y',i,w),self.X(i,w)^self.G(i,w)
        for a in self.ord:
            v=self.faces[a][0]
            if not v: continue
            for d in self.ord:
                if self.faces[d][1]!=v: continue
                for b in self.ord:
                    if b in (a,d): continue
                    for c in self.loops:
                        for w in ((a,b,c,d),(a,c,b,d)):
                            # Avoid caching degree four when using many directions.
                            y=0
                            for i in range(v):
                                for k in (1,2,3):
                                    y^=self.times(self.U(i,w[:k]),self.X(i+1,w[k:])^self.X(i,w[k:]))
                            yield ('I',v,w),y

    def equations(self):
        for size in (2,3,4):
            for numloop in (0,1):
                if size==4 and not numloop:
                    continue
                for letters in combinations(self.ord,size-numloop):
                    for extra in (self.loops if numloop else [None]):
                        support=letters if extra is None else (extra,)+letters
                        rows={self.faces[x][0] for x in support}
                        cols={self.faces[x][1] for x in support}
                        for rest in permutations(support[1:]):
                            w=(support[0],)+rest
                            if size<4:
                                for i in sorted(rows):
                                    yield ('X',i,w),self.X(i,w)
                                for i in sorted(cols):
                                    yield ('Y',i,w),self.X(i,w)^self.G(i,w)
                            else:
                                for i in sorted(rows & cols):
                                    if i:
                                        yield ('G',i,w),self.G(i,w)


def check(path,faces,dual=False,loops=(1,2,4),cert=False,internal=False):
    a=System(path,faces,loops,dual)
    pivots={}
    source=[]
    for tag,y in (a.internal() if internal else a.equations()):
        history = 0
        if cert:
            history=1<<len(source)
            source.append(tag)
        while y>1:
            head=y.bit_length()
            if head not in pivots:
                pivots[head]=(y,history)
                break
            u,v=pivots[head]
            y ^= u
            history ^= v
        if y==1:
            proof=[s for j,s in enumerate(source) if history>>j&1]
            return False,tag,proof
    return True,len(pivots),[]


if __name__=="__main__":
    rng=Random(11571040)
    for n in range(3,8):
        for mode in (False,True,2):
            for trial in range(30):
                faces=[(i,j,rng.choice([1,2,4])) for k in range(n)
                       for i,j in ((k,k+1),(k+1,k))]
                ok,t,_=check(tile[:n+1],faces,dual=mode)
                if not ok:
                    break
            print(n,mode,trial,ok,t,faces if not ok else "",flush=True)

