# loop level: is C_Q(A)={u: ua=au for all a in A} a subloop, for normal abelian A in the 5^5 loops?
import numpy as np, itertools, sys
exec(open('dcommon.py').read())
li=np.zeros((n,n),dtype=np.int32)
for x in range(n): li[x,T[x]]=np.arange(n)
for A,gens in normal_A_list():
    C=np.array([u for u in range(n) if (T[u,A]==T[A,u]).all()])
    Cs=set(C.tolist())
    closed=set(T[np.ix_(C,C)].ravel().tolist())<=Cs and set(li[np.ix_(C,C)].ravel().tolist())<=Cs
    Ccentral = all((T[np.ix_(C,A)]==T[np.ix_(A,C)].T).all() for _ in [0])
    print(f"|A|={len(A)} |C|={len(C)} C subloop:{closed}",flush=True)
