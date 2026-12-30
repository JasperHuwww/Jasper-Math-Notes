import sys, itertools, time, numpy as np, cvxpy as cp
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('ff_theta.py').read().split("for n in [int(a)")[0].replace("q=int(sys.argv[1])","q=int(sys.argv[1])"))
n=int(sys.argv[2])
V=[trim(c) for c in itertools.product(range(q),repeat=n)]
V=[v for v in V if sqfree(v)]; k=len(V)
E=np.array([(i,j) for i in range(k) for j in range(i+1,k) if not sqfree(add(V[i],V[j]))])
Y=cp.Variable((k+1,k+1),symmetric=True)
d=cp.diag(Y)[1:]
e0=E[:,0]+1; e1=E[:,1]+1
cons=[Y>>0, Y[0,0]==1, Y[0,1:]==d, Y[e0,e1]==0, Y>=0]
th=cp.Problem(cp.Maximize(cp.sum(d)),cons).solve(solver=cp.SCS,eps=1e-6,max_iters=50000)
print(f"q={q} n={n} |V|={k} |E|={len(E)} theta'(moment)={th:.3f}",flush=True)
# LS+ (N+ on FRAC): columns Y e_i and Y(e_0-e_i) satisfy edge inequalities
Yv=Y[1:,1:]
ones=np.ones((len(E),1))
c1 = Y[e0,1:]+Y[e1,1:] <= ones@cp.reshape(d,(1,k),order='C')
col0=cp.reshape(Y[1:,0],(k,1),order='C')@np.ones((1,k))   # Y_{j0} for all i
c2 = (col0[E[:,0],:]-Yv[E[:,0],:]) + (col0[E[:,1],:]-Yv[E[:,1],:]) <= ones@(1-cp.reshape(d,(1,k),order='C'))
t0=time.time()
ls=cp.Problem(cp.Maximize(cp.sum(d)),cons+[c1,c2]).solve(solver=cp.SCS,eps=1e-5,max_iters=50000)
print(f"   LS+ one round: {ls:.3f}  ({time.time()-t0:.0f}s)",flush=True)
