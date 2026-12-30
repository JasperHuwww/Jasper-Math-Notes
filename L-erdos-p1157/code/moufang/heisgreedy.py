import numpy as np, sys
p=5; n=int(sys.argv[1])
exec(open('heis.py').read().split("rng=np.random.default_rng(0)")[0].replace("p=int(sys.argv[1]); n=int(sys.argv[2])",""))
exec(open('cext.py').read().split("def brf(C)")[0].split("rng=np.random.default_rng(seed)")[1])
B=np.zeros((2,d),dtype=np.int64); B[0,E1]=1; B[1,E2]=1
# candidates z: z in Ann(B), [z,L] in span(B), J(z,B,L)=0
Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
rows=[np.einsum('zik,bi->zbk',C,B).reshape(d,-1).T, np.einsum('zbjl,cb->zcjl',Jt,B).reshape(d,-1).T]
red=C.copy(); red[:,:,E1]=0; red[:,:,E2]=0
rows.append(red.reshape(d,-1).T)
cand=nullspace(np.concatenate(rows))
print("n",n,"dim L",d,": candidates beyond B:",len(cand)-2," (0 => <e1,e2> is a maximal abelian ideal)")
Ann=nullspace(np.einsum('zik,bi->zbk',C,B).reshape(d,-1).T)
print("   dim Ann(B') =",len(Ann),"; Q' = B' since [x_i,y_i]=u not in Ann")
