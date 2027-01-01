"""Direct comparisons of the C++ predicate against realized completions.

The checker creates its own target violations with known exact demand.
It uses the complete angle graph and exhaustive support tests on block sets.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory
from check_flag_survival import state,requests
from check_joint_insertions import candidates

rng=Random(1500)
stats=Counter()
base=Path(__file__).resolve().parent
harness=r'''
#include "pruning.hpp"
int main(){
    int q,ans;
    while(cin>>M>>D>>P>>bonus>>limit>>q>>ans){
        State F;
        F.A=0;
        for(int i=0;i<q;++i){
            int B;
            cin>>B>>F.deg[i]>>F.row[i]>>F.nb[i];
            F.H.push_back(B);
            F.A+=F.deg[i];
        }
        assert(F.A%2==0);
        F.A/=2;
        vector<int> out;
        bool ok=possible(F,out);
        assert(ok==bool(ans));
        int size;
        cin>>size;
        bool found=false;
        for(int i=0;i<size;++i){
            int t;
            cin>>t;
            if(find(out.begin(),out.end(),t)!=out.end())found=true;
        }
        if(q<M&&ans&&!found){
            cerr<<"lost "<<M<<" "<<D<<" "<<P<<" "<<bonus<<" "<<limit<<" "<<q<<" "<<out.size()<<endl;
            for(int w:F.H)cerr<<w<<" ";
            cerr<<endl;return 3;
        }
    }
    return 0;
}
'''


def mask(points):
    return sum(1<<p for p in points)


def independent(H,K):
    bad=[set(B) for B in H]
    for j in range(2,len(H)+1):
        for I in combinations(range(len(H)),j):
            if any(a in K for a in combinations(I,2)):
                continue
            U=set().union(*(H[i] for i in I))
            if len(U)==j+5:
                for i in I:
                    bad[i].update(U)
    return bad


def inspect(H,lim):
    K,F=state(H,4,1)
    n=len(H)
    final=requests(H,4,1,K,lim)
    own=[{j if i==r else i for i,j in K if r in (i,j)} for r in range(n)]
    d=max(map(len,own))
    root=rng.choice([i for i in range(n) if len(own[i])==d])
    order=[root,rng.choice(sorted(own[root]))]
    for q in range(2,n):
        U=set().union(*(H[i] for i in order))
        good=[j for j in range(n) if j not in order and len(H[j]&U)==4
              and (j in own[root])==(q<=d) and any(
                (i,x) in F and x in U-H[i] and len(H[i]&H[j])==3 and
                any(x in H[k]-H[i] for k in order if k in own[i])
                for i in order for x in H[j]-H[i])]
        assert good
        order.append(rng.choice(good))
    labels={}
    H=[{labels.setdefault(x,len(labels)) for x in sorted(H[j])} for j in order]
    K,F=state(H,4,1)
    result=[]
    for q in range(2,n+1):
        Q=H[:q]
        A,flags=state(Q,4,1)
        assert A=={(i,j) for i,j in K if j<q}
        values=[]
        for i,E in enumerate(Q):
            N={a if b==i else b for a,b in A if i in (a,b)}
            values.extend((mask(E),len(N),mask(x for j,x in flags if j==i),mask(N)))
        U=set().union(*Q)
        old=requests(Q,4,1,A,lim)
        bad=independent(Q,A)
        pure=[]
        hit_total=0
        fresh=0
        paid=0
        potential=0
        mixedloss=0
        mult=max(Counter(tuple(sorted(P)) for E in Q for P in combinations(E,3)).values())
        priv=set(x for x in U if sum(x in W for W in Q)==1)
        for j in range(q,n):
            T=H[j]&U
            hit=sum((i,j) in K for i in range(q))
            hit_total+=hit
            if len(T)==4:
                assert hit>0
                root_hit=(0,j) in K
                assert root_hit==(j<=d)
                if root_hit==(q<=d):
                    pure.append(mask(T))
                w=sum((i,z) in old for i,E in enumerate(Q) if len(T-E)==1 for z in T-E)
                paid+=w
                c=0
                if q<lim or len(priv-T)>=q+1-lim:
                    c=sum(len(T&E)!=3 and not T<=bad[i] for i,E in enumerate(Q))
                    if q>=lim and len(priv-T)==q+1-lim:
                        c=max(0,c-(q+1-lim))
                Y=Q+[H[j]]
                A2,F2=state(Y,4,1)
                z,=H[j]-T
                exact=sum(i<q and v==z for i,v in requests(Y,4,1,A2,lim))
                assert c<=exact
                fresh+=c
                potential+=exact
                stats['pure marks']+=1
                stats['certified new requests']+=c
                stats['new requests']+=exact
            else:
                assert hit<=2
                if len(T)==3:
                    count=sum(T<=E for E in Q)
                    assert hit<=count<=mult
                    mixedloss+=count-hit
                else:
                    assert hit==0
                stats['mixed marks']+=1
        assert len(final)>=len(old)-paid+max(0,fresh-mixedloss)
        stats['prefix comparisons']+=1
        if 2*len(K)<5*n:
            continue
        assert q==n or pure
        for p in (1,2,5):
            # Put this family exactly one unit on the violating side.
            boundary=5*n-2*len(K)+p*len(final)
            for ans in ([1] if q<n else [1,0]):
                result.append([n,d,p,boundary+ans,lim,q,ans,*values,len(pure),*pure])
                stats['continuation' if q<n else 'terminal']+=1
    return result


def make(n,style):
    H=[{0,1,2,3,4},{0,1,2,5,6}]
    while len(H)<n:
        K,F=state(H,4,1)
        def score(T):
            h=sum((p,x) in F for p,B in enumerate(H) if len(T-B)==1 for x in T-B)
            return h+rng.random()*style
        T=max(sorted(candidates(H,F),key=sorted),key=score)
        H.append(set(T)|{len(H)+5})
    return H


if __name__=='__main__':
    tests=[]
    for i in range(72):
        n=7+i%6
        H=make(n,1 if i%4!=3 else 3)
        lim=min(n,(4,6,7,9)[(i//6)%4])
        tests.extend(inspect(H,lim))
    with TemporaryDirectory(dir=base/'tmp') as td:
        folder=Path(td)
        src=folder/'test.cpp'
        (folder/'pruning.hpp').write_text((base/'check_eighteen_five.cpp').read_text().split('int main(')[0])
        src.write_text(harness)
        exe=folder/'test'
        subprocess.run(['clang++','-std=c++17','-O2','-I',str(base),str(src),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],input=''.join(' '.join(map(str,row))+'\n' for row in tests),text=True,check=True)
    print(dict(stats))
