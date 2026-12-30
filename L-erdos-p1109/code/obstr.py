import sys
src=open('phirank.py').read()
q=int(sys.argv[1]); f=int(sys.argv[2]); fn=sys.argv[3]
head=src.split("res=[]")[0].replace("q=int(sys.argv[1]); f=int(sys.argv[2]); fn=sys.argv[3]","")
exec(head)
def pmodp(a,b):
    a=[x%q for x in a]
    while len(a)>=len(b):
        if a[-1]==0: a.pop(); continue
        t=a[-1]*pow(b[-1],q-2,q)%q; sh=len(a)-len(b)
        for i,c in enumerate(b): a[sh+i]=(a[sh+i]-t*c)%q
        a.pop()
    return a+[0]*(len(b)-1-len(a))
out=[]
for line in open(fn):
    P=[[int(x) for x in t.split(',')] for t in line.split()[1:]]
    d=len(P[0])-1; D=2*d; F=[mul(p,p) for p in P]
    n=4*(f+1); m=D+f+1
    M=[[0]*n for _ in range(m)]
    for i in range(4):
        for s in range(f+1):
            for t,c in enumerate(F[i]): M[s+t][i*(f+1)+s]=c
    ker=nullspace(M,n)
    v=[[ker[0][i*(f+1)+s] for s in range(f+1)] for i in range(4)]
    w=[[ker[1][i*(f+1)+s] for s in range(f+1)] for i in range(4)]
    r=2*d-3*f-2
    if r<0: out.append(('r<0',)); continue
    # unknowns: R (r+1), R' (r+1); conditions: (v_i R + w_i R') mod P_i = 0
    cols=2*(r+1); rows=[]
    for i in range(4):
        blocks=[]
        for j in range(cols):
            e=[0]*(r+1); e[j%(r+1)]=1
            poly=mul(v[i] if j<r+1 else w[i], e)
            blocks.append(pmodp(poly,P[i]))
        for k in range(d): rows.append([blocks[j][k] for j in range(cols)])
    R,_=rref(rows,cols)
    out.append(cols-len(R))
print(fn,'dim of (R,R\') solutions per point:',out)
