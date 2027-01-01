"""Small-order search of the local test in request-forest (10)."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import hashlib

base=Path(__file__).resolve().parent
original=(base/'check_eleven_five.cpp').read_text()
header=original[:original.index('using Profile')]
rebuild=original[original.index('    // Rebuild'):original.index('    int available')]
main=original[original.index('int main('):original.index('    int total=0;')]
source=header+r"""
#ifdef NDEBUG
#error Enable assertions
#endif
int total=0,failures=0,lower=1000000,needed=0;
long long internals=0,requests=0;
int exA=0,exC=0,exH=0,exR=0;
void audit(const State& F){
    const Family& H=F.H;
    assert(82*F.A>204*M-153);
"""+rebuild+r"""
    assert(c0==M);
    int V[1<<target]{},ind[1<<target]{};
    ind[0]=1;
    int alpha=0;
    vector<int> tight,absent;
    for(int s=1;s<(1<<M);++s){
        int i=__builtin_ctz(unsigned(s)),a=s&(s-1);
        V[s]=V[a]|H[i];
        ind[s]=ind[a]&&!(F.nb[i]&a);
        if(ind[s])alpha=max(alpha,wt(s));
        if(!a)continue;
        assert(wt(V[s])>=wt(s)+5);
        if(wt(V[s])==wt(s)+5)(ind[s]?absent:tight).push_back(s);
    }
    const int cover=M-alpha,lim=(cover+3)/2;
    int U[target]{},X[target]{};
    for(int i=0;i<M;++i)X[i]=H[i]|F.row[i];
    for(int s:tight)if(wt(s)<=lim)
        for(int i=0;i<M;++i)if(s>>i&1){
            assert(F.nb[i]&s);
            U[i]|=V[s];
        }
    int h=0,slack=M*(M-1)-2*F.A;
    for(int s:absent){
        bool maximal=true;
        for(int x:absent)if(x!=s&&(s&x)==s){maximal=false;break;}
        if(!maximal)continue;
        for(int i=0;i<M;++i)if(s>>i&1){
            assert((V[s]&X[i])==H[i]);
            X[i]|=V[s];
        }
        slack-=wt(s)*wt(s);
        for(int x:tight)if(wt(x&s)>=2&&2*wt(x&~s)-1<=cover){
            ++h;break;
        }
    }
    int r=0;
    for(int i=0;i<M;++i){
        r+=wt(U[i]&~X[i]);
        slack-=M+5-wt(X[i]);
    }
    assert(slack==0);
    int gap=204*M+153*(h+r-1)-82*F.A;
    ++total;
    internals+=h;
    requests+=r;
    needed+=int(gap>=0&&gap<153*h);
    if(gap<lower){lower=gap;exA=F.A;exC=cover;exH=h;exR=r;}
    if(gap<0&&++failures<=3){
        cerr<<"failure "<<F.A<<" "<<cover<<" "<<h<<" "<<r<<" blocks ";
        for(int e:H)cerr<<e<<" ";
        cerr<<endl;
    }
}
bool possible(const State& F){
    int m=F.H.size(),s=M-m,old=0;
    for(int i=0;i<m;++i){
        assert(wt(F.row[i])==F.deg[i]+1);
        if(F.deg[i]>D)return false;
        old+=min(s,D-F.deg[i]);
    }
    int ub=min(2*old+s*(s-1),old+s*D);
    return 41*(2*F.A+ub)>204*M-153;
}
"""+main+r"""
    cout<<M<<" "<<D<<" "<<total<<" "<<failures<<" "<<needed<<" "<<internals<<" "<<requests
        <<" "<<lower<<" "<<exA<<" "<<exC<<" "<<exH<<" "<<exR<<endl;
}
"""
key=hashlib.sha256(source.encode()).hexdigest()
cache=base/'tmp'/('forest-test-'+key)


def run(sizes):
    cache.mkdir(exist_ok=True,parents=True)
    records=[]
    with TemporaryDirectory(dir=cache) as tmp:
        cpp,exe=Path(tmp)/'test.cpp',Path(tmp)/'test'
        cpp.write_text(source)
        subprocess.run(['clang++','-std=c++17','-O3','-Wall','-Wextra','-pedantic',str(cpp),'-o',str(exe)],check=True)
        for m in sizes:
            assert 7<=m<=10
            for d in range(5,m):
                path=cache/f'{m}-{d}.txt'
                if not path.exists():
                    proc=subprocess.run([str(exe),str(m),str(d)],text=True,capture_output=True,check=True)
                    temp=path.with_suffix('.partial')
                    temp.write_text(proc.stderr+proc.stdout)
                    temp.replace(path)
                lines=path.read_text().splitlines()
                record=list(map(int,lines[-1].split()))
                assert record[:2]==[m,d] and len(record)==12
                assert len(lines)==m-1+min(3,record[3])
                assert record[2]==int(lines[-2].split()[-1])
                print(lines[-1],flush=True)
                if record[3]:
                    print(*[s for s in lines if s.startswith('failure')],sep='\n')
                records.extend(lines)
    return records


if __name__=='__main__':
    records=run(list(map(int,sys.argv[1:])) or range(7,11))
    if len(sys.argv)==1:
        (base/'forest-five-small.txt').write_text('\n'.join(records)+'\n')
