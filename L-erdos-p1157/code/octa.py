# Octahedron-richness of the norm-1 split-octonion loop: for random labels (a,b,c), how many y1 give the same 4th label
# d(y1) = (c/y1)((a/y1)\b)? Group: all equal (n^5 octahedra). Random: all distinct (n^4).
import sys, random, itertools
sys.argv=[sys.argv[0]]+sys.argv[1:]
p=int(sys.argv[1]); exec(open('/private/tmp/claude-1429503521/s/725946816289/scratchpad/paige/zorn.py').read().split('random.seed(1)')[0])
els=[]
for a in range(p):
  for b in range(p):
    for u in itertools.product(range(p),repeat=3):
      for v in itertools.product(range(p),repeat=3):
        if (a*b-dot(u,v))%p==1: els.append((a,u,v,b))
n=len(els); print("p=%d: |Q1|=%d (loop of norm-1 octonions; Paige loop = Q1/{+-1})"%(p,n))
def key(X): # identify X and -X  (Paige loop)
    v=vec(X); w=tuple((-c)%p for c in v); return min(v,w)
random.seed(2)
for trial in range(4):
    a,b,c=random.choice(els),random.choice(els),random.choice(els)
    cnt={}
    for y1 in els:
        yi=inv(y1); x1=mul(a,yi); x2=mul(c,yi); y2=mul(inv(x1),b); d=key(mul(x2,y2))
        cnt[d]=cnt.get(d,0)+1
    m=sorted(cnt.values(),reverse=True); s2=sum(v*v for v in m)
    print("  trial %d: distinct d = %d, largest fibres %s, sum m^2 / n = %.1f"%(trial,len(m),m[:6],s2/n))
