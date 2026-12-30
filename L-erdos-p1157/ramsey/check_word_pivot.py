"""Search for short obstructions to the one-pivot group problem."""
from functools import lru_cache
from itertools import product
import shutil
import subprocess
import sys

def solver():
    exe=shutil.which("cadical")
    if exe:return exe
    root=subprocess.check_output(["lean","+leanprover/lean4:v4.36.0","--print-prefix"],text=True)
    return root.strip()+"/bin/cadical"

def inv(w):
    return tuple(-x for x in w[::-1])

def red(w):
    r=[]
    for x in w:
        if r and r[-1]==-x:r.pop()
        else:r.append(x)
    return tuple(r)

def uniform(w):
    return any(sum(abs(v)==abs(t) for v in w)==1 for t in w)

@lru_cache(None)
def rank(w):
    d={v:k for k,v in enumerate(sorted(set(map(abs,w)) - {0}),1)}
    d[0]=0
    return tuple(d[i] if i>=0 else -d[-i] for i in w)

def instance(L,n,negative,distinct=False,retain=False):
    letters=tuple(range(1,n+1))
    if negative:letters+=tuple(-i for i in letters)
    ws=[w for k in range(L+1) for w in product(letters,repeat=k) if w==red(w)]
    if distinct:ws=[w for w in ws if len(set(map(abs,w)))==len(w)]
    mp={}
    def lit(x,y):
        w=rank(x+(0,)+y)
        return mp.setdefault(w,len(mp)+1)
    pairs={}
    for i,x in enumerate(ws):
        for z in ws[i+1:]:
            g=red(inv(x)+z)
            if uniform(g):
                if g<inv(g):pairs.setdefault(g,[]).append((x,z))
                else:pairs.setdefault(inv(g),[]).append((z,x))
    # Select one orientation of each common reduced direction.
    data={}
    for g,list0 in pairs.items():
        for x,z in list0:
            for y,t in list0:
                if max(map(abs,x+y+z+t))>len(set(map(abs,x+y+z+t))):continue
                a,b,c,d=lit(x,y),lit(z,t),lit(x,t),lit(z,y)
                entries=(x,y,z,t)
                data[entries if retain else (a,b,c,d)]=entries
    return mp,data

def clauses(data):
    out=[]
    for a,b,c,d in data:
        for i in (-1,1):
            for j in (-1,1):
                u={a*i,b*i,c*j,d*j}
                if not any(-w in u for w in u):out.append(sorted(u))
    return out

def digest(mp,data):
    # Boolean data for an arbitrary ordered tournament on the support of a template.
    out={}
    blocks={}
    units=[]
    for w in mp:
        letters=max(map(abs,w))
        edges=[(i,j) for i in range(1,letters+1) for j in range(i+1,letters+1)]
        for t in range(1<<len(edges)):
            idx=len(out)+1
            out[w,t]=idx
            if w==(1,0,2):units.append([idx if t else -idx])
    for key,sample in data.items():
        x,y,z,t=sample
        n=max(map(abs,x+y+z+t))
        signatures=[]
        for i,j in [(x,y),(z,t),(x,t),(z,y)]:
            letters=sorted(set(map(abs,i+j)))
            bits=[(b-1)*(b-2)//2+a-1 for k,b in enumerate(letters) for a in letters[:k]]
            signatures.append((rank(i+(0,)+j),bits))
        for mask in range(1<<(n*(n-1)//2)):
            newkey=tuple(out[w,sum(((mask>>b)&1)<<i for i,b in enumerate(bits))]
                         for w,bits in signatures)
            blocks[newkey]=(sample,mask)
    return out,blocks,units

def solve(mp,data,units=None):
    cl=clauses(data)+([[1]] if units is None else units)
    s='p cnf %d %d\n'%(len(mp),len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl)
    p=subprocess.run([solver(),'-q','-t','10'],input=s,text=True,capture_output=True)
    if p.returncode==10:
        truth={int(i) for line in p.stdout.splitlines() if line.startswith("v ")
               for i in line.split()[1:] if int(i)!=0}
        assert len(truth)==len(mp) and all(-i not in truth for i in truth)
        assert all(any(i in truth for i in c) for c in cl)
        for a,b,c,d in data:
            assert ((a in truth)!=(b in truth)) or ((c in truth)!=(d in truth))
    print("Vars",len(mp),"squares",len(data),"clauses",len(cl),"code",p.returncode,p.stdout.splitlines()[0:1],p.stderr[:120],flush=True)
    return p.returncode

if __name__=="__main__":
    if len(sys.argv)>1:
        L,n,sgn,*arg=map(int,sys.argv[1:])
        solve(*instance(L,n,sgn,*arg))
    else:
        for inputs in [(2,5,1),(3,2,1)]:solve(*instance(*inputs))
        for inputs in [(2,3,1),(3,3,0),(2,4,0),(3,2,1),(2,4,1),(3,3,1,1)]:
            print("Tournament",inputs,flush=True)
            solve(*digest(*instance(*inputs,retain=True)))
