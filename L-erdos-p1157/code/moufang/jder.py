import numpy as np, sys
exec(open('gzmal.py').read().split("rng=np.random.default_rng(0)")[0])
rng=np.random.default_rng(5)
Jf=lambda a,b,c:(B(B(a,b),c)+B(B(b,c),a)+B(B(c,a),b))%p
cnt=0; res=[]
for _ in range(30):
    x,y,z,w=rng.integers(0,p,(4,D))
    lhs=Jf(x,y,B(z,w)); rhs=(B(Jf(x,y,z),w)+B(z,Jf(x,y,w)))%p
    diff=(lhs-rhs)%p
    # candidate extra term: J(x,y,[z,w]) = [J(x,y,z),w]+[z,J(x,y,w)] + k*(J([x,y],z,w)?) test
    extra=Jf(B(x,y),z,w)
    res.append((diff.any(), extra.any()))
    # solve diff = k*extra
    ks=[k for k in range(p) if not ((diff-k*extra)%p).any()]
    cnt+= bool(ks)
    if _<5: print("diff nonzero:",diff.any()," k with diff=k*J([x,y],z,w):",ks)
print("fits:",cnt,"/30")
# also Sagle identity check: [[x,y],[z,t]] = [[[x,y],z],t]+[[[y,z],t],x]+[[[z,t],x],y]+[[[t,x],y],z]
ok=0
for _ in range(30):
    x,y,z,t=rng.integers(0,p,(4,D))
    l=B(B(x,y),B(z,t)); r=(B(B(B(x,y),z),t)+B(B(B(y,z),t),x)+B(B(B(z,t),x),y)+B(B(B(t,x),y),z))%p
    ok+= not ((l-r)%p).any()
print("Sagle variant holds:",ok,"/30")
