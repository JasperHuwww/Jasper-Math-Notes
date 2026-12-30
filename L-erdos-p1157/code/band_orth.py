# Search orthomorphisms of Z_p affine on consecutive intervals of length w (last one shorter), slopes not all equal.
import sys, random, time
p=int(sys.argv[1]); w=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
rnd=random.Random(seed)
ints=[list(range(s,min(s+w,p))) for s in range(0,p,w)]
usedT=[False]*p; usedP=[False]*p; sol=[]; t0=time.time(); found=[]
def bt(k):
    if time.time()-t0>60: return
    if k==len(ints):
        sl=[a for a,b in sol]
        if len(set(sl))>1: found.append(list(sol))
        return
    I=ints[k]; cand=[(a,b) for a in range(2,p) for b in range(p)]; rnd.shuffle(cand)
    for a,b in cand:
        vals=[(a*t+b)%p for t in I]; ps=[(v-t)%p for v,t in zip(vals,I)]
        if any(usedT[v] for v in vals) or any(usedP[q] for q in ps): continue
        if len(set(vals))<len(I) or len(set(ps))<len(I): continue
        for v in vals: usedT[v]=True
        for q in ps: usedP[q]=True
        sol.append((a,b)); bt(k+1); sol.pop()
        for v in vals: usedT[v]=False
        for q in ps: usedP[q]=False
        if found: return
bt(0)
print("p=%d w=%d:"%(p,w), ("FOUND slopes "+str([a for a,b in found[0]])) if found else "none within 60s")
