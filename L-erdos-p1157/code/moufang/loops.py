import itertools, numpy as np
from itertools import permutations
def perm_group(gens):
    # generate permutation group elements (tuples)
    idt=tuple(range(len(gens[0]))); G={idt}; frontier=[idt]
    while frontier:
        nf=[]
        for g in frontier:
            for h in gens:
                k=tuple(g[i] for i in h)
                if k not in G: G.add(k); nf.append(k)
        frontier=nf
    return sorted(G)
def group_table(G):
    idx={g:i for i,g in enumerate(G)}; n=len(G)
    T=np.zeros((n,n),dtype=int); inv=np.zeros(n,dtype=int)
    for i,g in enumerate(G):
        for j,h in enumerate(G):
            T[i,j]=idx[tuple(g[k] for k in h)]   # (g*h)(x)=g(h(x))
    e=idx[tuple(range(len(G[0])))]
    for i in range(n): inv[i]=list(T[i]).index(e)
    return T,inv,e
def chein(T,inv):
    n=len(T); N=2*n; M=np.zeros((N,N),dtype=int)
    for g in range(n):
        for h in range(n):
            M[g,h]=T[g,h]; M[g,n+h]=n+T[h,g]; M[n+g,h]=n+T[g,inv[h]]; M[n+g,n+h]=T[inv[h],g]
    return M
def cml81():
    els=list(itertools.product(range(3),repeat=4)); idx={e:i for i,e in enumerate(els)}
    M=np.zeros((81,81),dtype=int)
    for x in els:
        for y in els:
            z=[(x[i]+y[i])%3 for i in range(4)]
            z[3]=(z[3]+(x[0]-y[0])*(x[1]*y[2]-x[2]*y[1]))%3
            M[idx[x],idx[y]]=idx[tuple(z)]
    return M
def is_moufang(M):
    n=len(M); rng=np.random.default_rng(0)
    for _ in range(20000):
        x,y,z=rng.integers(0,n,3)
        # ((xy)x)z ... use identity z(x(zy)) = ((zx)z)y
        if M[z,M[x,M[z,y]]]!=M[M[M[z,x],z],y]: return False
    return True
def identity(M):
    for e in range(len(M)):
        if all(M[e,i]==i for i in range(len(M))): return e
