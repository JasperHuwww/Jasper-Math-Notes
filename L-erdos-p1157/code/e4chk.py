import flint, sys
p=int(sys.argv[1]); k=int(sys.argv[2]); L=6; q=p*p
F=flint.fq_default_ctx(p,k)
def mul(A,B):
    C=[F.zero()]*3
    for i in range(3):
        for j in range(3-i):
            C[i+j]+=A[i]*(B[j]**(q**i))
    return C
def inv(A):
    B0=A[0]**-1; B1=-A[1]*B0**q/A[0]; B2=-(A[1]*B1**q+A[2]*B0**(q*q))/A[0]
    return [B0,B1,B2]
c=F.random_element()
for trial in range(4):
    x=[F.random_element() for _ in range(L)]
    rho=lambda a:[a,-c*a**p,F.zero()]
    Psi=[F.one(),F.zero(),F.zero()]
    for t in range(L):
        M=mul(inv(rho(x[t])),rho(x[(t+1)%L]))
        Psi=mul(M,Psi)
    w=[a**(p-1) for a in x]
    gam=[c*w[t]*w[(t+1)%L]*(w[(t+1)%L]-w[t])**p for t in range(L)]
    bet=[c*w[t]*w[(t+1)%L]**(p+1) for t in range(L)]
    E2=sum(gam,F.zero())
    Ea=sum((gam[t]**q*(bet[t]+sum(gam[t+1:],F.zero())) for t in range(L)),F.zero())
    Eb=sum((gam[t]**q*(bet[t]+sum(gam[:t],F.zero())) for t in range(L)),F.zero())
    r2=Psi[1]*w[0]**(p+1)/E2==F.one()
    print('e2 ok',r2, ' e4/Ea * w0^(q+1)*?:', [ (Psi[2]/Ea)*w[0]**e for e in (q+p+1, p*q+q, q*(p+1)+p+1)], ' Eb:',(Psi[2]/Eb)*w[0]**(q*(p+1)+p+1))
    print('e4 ok', Psi[2]*w[0]**((q+1)*(p+1))==Ea)
