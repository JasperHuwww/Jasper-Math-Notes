import numpy as np, sys
sys.path.insert(0,'.')
from tf import build
p,k,j=3,5,1
q,exp,log,add,sub=build(p,k); Q1=q-1; N=Q1//(p-1)
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
l=np.arange(N); cx=exp[(1+l*(p**j-1))%Q1]
rho=((dig[np.ones(N,dtype=int)]-dig[cx])%p)@pw; lr=log[rho]%N; lphi=(l+lr)%N
f=(np.random.default_rng(3).random(N)<0.4).astype(float)
A,B=np.meshgrid(l,l,indexing='ij')
cnt=(f[A]*f[B]*f[(lphi[B]-lr[A])%N]*f[(lphi[A]-lr[B])%N]).sum()
E=np.exp(2j*np.pi*np.outer(l,l)/N)        # chi_a(g^x)=E[a,x]
fh=(E.conj()@f)/N
# G1[a,b]=sum_x f(x) conj chi_a(rho x) chi_b(phi x); G2[a,b]=sum_y f(y) chi_a(phi y) conj chi_b(rho y)
G1=np.einsum('x,ax,bx->ab',f,E[:,lr].conj(),E[:,lphi]); G2=np.einsum('y,ay,by->ab',f,E[:,lphi],E[:,lr].conj())
tot=(fh[:,None]*fh[None,:]*G1*G2).sum()
diag=N*N*(np.abs(fh)**4).sum()
print("count",cnt,"expansion",tot.real,abs(tot.imag),"diag(U2)",diag)
