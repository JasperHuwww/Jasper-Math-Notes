# Ramsey invariant toy: is there a 2-colouring of Z_n with no monochromatic {s,s',theta(s')-psi(s),theta(s)-psi(s')}, s!=s'?
import sys, random, time
from pysat.solvers import Cadical153
def rand_orth(n, rnd, tlim=5.0):
    # random backtracking for an orthomorphism theta (theta and theta-id bijections)
    t0=time.time()
    while time.time()-t0<tlim:
        th=[None]*n; usedT=[False]*n; usedP=[False]*n; order=list(range(n)); rnd.shuffle(order)
        def bt(k):
            if k==n: return True
            x=order[k]; cand=list(range(n)); rnd.shuffle(cand)
            for v in cand:
                if usedT[v] or usedP[(v-x)%n]: continue
                usedT[v]=usedP[(v-x)%n]=True; th[x]=v
                if bt(k+1): return True
                usedT[v]=usedP[(v-x)%n]=False
                if time.time()-t0>tlim: return False
            return False
        sys.setrecursionlimit(10000)
        if bt(0): return th
    return None
def sat(n, th):
    ps=[(th[x]-x)%n for x in range(n)]
    s=Cadical153()
    for a in range(n):
        for b in range(a+1,n):
            S={a,b,(th[b]-ps[a])%n,(th[a]-ps[b])%n}
            s.add_clause([-(v+1) for v in S]); s.add_clause([v+1 for v in S])
    r=s.solve(); m=s.get_model() if r else None; s.delete(); return r,m
mode=sys.argv[1]; n=int(sys.argv[2]); trials=int(sys.argv[3]) if len(sys.argv)>3 else 20
rnd=random.Random(1)
if mode=='lin':
    for lam in range(2,n):
        th=[(lam*x)%n for x in range(n)]
        if len(set(th))<n or len(set((t-x)%n for x,t in enumerate(th)))<n: continue
        print(n,'lam',lam,sat(n,th)[0])
else:
    cnt=0; res=[]
    for t in range(trials):
        th=rand_orth(n,rnd)
        if th is None: continue
        r,_=sat(n,th); res.append(r)
    print(n,'random theta: SAT count',sum(res),'of',len(res))
