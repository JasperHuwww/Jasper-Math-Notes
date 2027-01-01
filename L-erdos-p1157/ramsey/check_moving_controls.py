"""Independent short certificates, growth and direct checks against the C++ counters."""
from collections import Counter
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from check_window_growth import trial,Family
from check_eighteen_pruning import make,mask
from check_flag_survival import requests
from run_moving_five import core

counts=Counter()
records=[]
harness=r'''
int main(){
    int q;
    while(cin>>M>>q){
        D=M-1;
        P=3;bonus=5;limit=(M+2)/2;
        State F;
        F.A=0;
        for(int i=0;i<q;++i){
            int B;
            cin>>B>>F.deg[i]>>F.row[i]>>F.nb[i];
            F.H.push_back(B);
            F.A+=F.deg[i];
        }
        F.A/=2;
        vector<int> out;
        assert(possible(F,out));
    }
}
'''


def inspect(H,t):
    short=set()
    active=[]
    l=len(H[0])-t
    for j in range(2,len(H)+1):
        p=Family(H[:j],t)
        now=requests(p.H,t,l,p.A,(j+2)//2)
        good=[I for I in p.maximal if any(len(S&I)>=2 and 2*len(S-I)<=j-len(I)+1 for S in p.tight)]
        assert len(good)+len(now)==p.status((j+2)//2)
        trace=[]
        for I in active:
            J,=[J for J in good if I<=J]
            trace.append(J)
            counts['extensions']+=int(I!=J)
        for i,z in short-now:
            J=frozenset([i,j-1])
            assert J in good and z in H[j-1]-H[i]
            trace.append(J)
            counts['losses']+=1
        assert len(set(trace))==len(trace)
        assert len(now)+len(good)>=len(short)+len(active)
        short,active=now,good
        counts['prefixes']+=1
        counts['requests']+=len(now)
        counts['internal']+=len(good)
        if t==4 and l==1:
            val=[]
            for i,E in enumerate(p.H):
                val.extend([mask(E),len(p.nb[i]),mask(x for a,x in p.F if a==i),mask(p.nb[i])])
            for m in {j,18}:
                large=requests(p.H,t,l,p.A,(m+2)//2)
                records.append([m,j,*val,len(now),len(large)])
                counts['different']+=int(len(large)>len(now))
    counts['trials']+=1


if __name__=='__main__':
    for t in range(2,7):
        for l in range(1,4):
            for j in range(8):
                inspect(trial(t,l,j),t)
    for j in range(48):
        inspect(trial(4,1,j,11),4)
        inspect(make(7+j%6,1+j%4),4)
    header=core.source.split('int main(')[0]
    # Exercise counting even if an earlier scalar prune would stop this prefix.
    assert header.count('if(score<=0)return false;')==1
    header=header.replace('if(score<=0)return false;','')
    stop='if(score<=P*byroot)return false;'
    assert header.count(stop)==1
    header=header.replace(stop,'int a1,b1;cin>>a1>>b1;assert(native==a1&&R==b1);return true;')
    with TemporaryDirectory(dir=core.storage) as td:
        folder=Path(td)
        cpp=folder/'test.cpp'
        exe=folder/'test'
        cpp.write_text(header+harness)
        subprocess.run(['clang++','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],input=''.join(' '.join(map(str,row))+'\n' for row in records),text=True,check=True)
    print(core.key)
    print(dict(counts),'C++ comparisons',len(records))
