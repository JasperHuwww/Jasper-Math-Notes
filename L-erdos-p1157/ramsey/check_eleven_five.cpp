// Connected projection at a selected root. C++17, assertions must be enabled.
// Canonicalization uses the incidence lists of actual points, including multiplicity.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Family=vector<int>;
constexpr int target=10;
using Key=array<unsigned short,target+5>;
int wt(int x){return __builtin_popcount(static_cast<unsigned>(x));}
int un(const Family& H,int mask){
    int u=0;
    for(int i=0;i<int(H.size());++i) if(mask>>i&1) u|=H[i];
    return u;
}

Key code(const Family& H,bool rooted){
    int m=H.size(),n=m+5;
    int v[target+5]={};
    for(int j=0;j<n;++j)
        for(int i=0;i<m;++i)
            if(H[i]>>j&1) v[j]|=1<<i;
    // Partition the block indices by incidence degrees and intersections.
    using Desc=array<int,20>;
    map<Desc,vector<int>> groups;
    for(int i=0;i<m;++i){
        Desc d{};
        d[0]=(rooted&&i!=0); // Keep the distinguished root in the first position.
        for(int j=0;j<n;++j) if(H[i]>>j&1) ++d[wt(v[j])];
        for(auto B:H) ++d[12+wt(B&H[i])];
        groups[d].push_back(i);
    }
    vector<vector<int>> parts;
    for(auto &p:groups) parts.push_back(p.second);
    Key best;
    best.fill(65535);
    int order[target]={};
    auto rec=[&](auto &self,int a,int pos)->void{
        if(a==int(parts.size())){
            Key k{};
            for(int j=0;j<n;++j) {
                int w=v[j];
                while(w){
                    int i=__builtin_ctz(static_cast<unsigned>(w));
                    k[j]|=1<<order[i];
                    w&=w-1;
                }
            }
            sort(k.begin(),k.begin()+n);
            best=min(best,k);
            return;
        }
        auto &b=parts[a];
        do{
            for(int j=0;j<int(b.size());++j) order[b[j]]=pos+j;
            self(self,a+1,pos+b.size());
        }while(next_permutation(b.begin(),b.end()));
    };
    rec(rec,0,0);
    return best;
}
struct State{
    Family H;
    int A=1,C=2;
    array<int,target> row{},deg{},nb{};
};
int M,D;
using Profile=array<int,4>;
map<Profile,int> report;
void audit(const State& F){
    const Family& H=F.H;
    assert(14*F.A>34*F.C);
    // Rebuild the component directly from its first angle, using no insertion data.
    int rows[target]{},nei[target]{};
    bool change=true;
    int a0=0,c0=0;
    while(change){
        change=false;
        for(int i=0;i<M;++i)for(int j=0;j<i;++j){
            if(wt(H[i]&H[j])!=3||(nei[i]>>j&1))continue;
            if(i!=1 && !(H[j]&rows[i]) && !(H[i]&rows[j])) continue;
            nei[i]|=1<<j;nei[j]|=1<<i;
            rows[i]|=H[j]&~H[i];rows[j]|=H[i]&~H[j];
            ++a0;change=true;
        }
    }
    for(int i=0;i<M;++i){
        assert(nei[i]==F.nb[i]&&rows[i]==F.row[i]&&wt(nei[i])==F.deg[i]);
        int left=rows[i],c=0;
        while(left){
            int tree=left&-left,last=0;
            while(last!=tree){
                last=tree;
                for(int j=0;j<M;++j)
                    if((nei[i]>>j&1)&&(H[j]&tree))tree|=H[j]&~H[i];
            }
            left&=~tree;++c;
        }
        assert(c==wt(rows[i])-F.deg[i]);
        c0+=c;
    }
    assert(a0==F.A&&c0==F.C);
    int available[target]{},excluded[target]{},full[target]{};
    for(int i=0;i<M;++i){
        full[i]=H[i];
        for(int b:H)if(wt(H[i]&b)==3)full[i]|=b;
    }
    for(int s=1;s<(1<<M);++s){
        int V=un(H,s);
        if(wt(s)<2)continue;
        assert(wt(V)>=wt(s)+5);
        if(wt(V)!=wt(s)+5)continue;
        bool internal=false;
        for(int i=0;i<M;++i)if((s>>i&1)&&(F.nb[i]&s)){
            internal=true;
            if(2*wt(s)<=M+2)available[i]|=V;
        }
        if(!internal)for(int i=0;i<M;++i)if(s>>i&1)excluded[i]|=V;
    }
    int R=0,U=0;
    for(int i=0;i<M;++i){
        U+=wt(available[i]&~full[i]);
        R+=wt(available[i]&~(full[i]|excluded[i]));
    }
    report[{F.A,F.C,U,R}]++;
    int b=11-M;
    // (2A + R*(b-1)/b)/(2A+C+R) <= 34/41.
    assert(14*b*F.A <= 34*b*F.C+(41-7*b)*R);
}
bool possible(const State& F){
    int m=F.H.size(),s=M-m,old=0;
    for(int i=0;i<m;++i){
        int c=wt(F.row[i])-F.deg[i];
        assert(c>=1);
        int cap=c==1?D:M-1;
        if(F.deg[i]>cap)return false;
        int g=min(s,cap-F.deg[i]);
        if(i==0)g=min(g,D-F.deg[i]);
        old+=g;
    }
    // Count all new pairs of old and new, then new and new.
    if(14*(F.A+old+s*(s-1)/2)<=34*(F.C+s))return false;
    // New roots contribute at most 7D-34 each to 14A-34C, even when split.
    return 14*F.A-34*F.C+7*old+s*(7*D-34)>0;
}
int main(int argc,char** argv){
    assert(argc==3);
    M=stoi(argv[1]);D=stoi(argv[2]);
    assert(M>=7&&M<=target&&D>=5&&D<M);
    State init;
    init.H={31,103};
    init.row[0]=96;init.row[1]=24;
    init.nb[0]=2;init.nb[1]=1;
    init.deg[0]=init.deg[1]=1;
    vector<State> prev={init};
    for(int m=3;m<=M;++m){
        int n=m+4;
        vector<int> quadruples;
        for(int a=0;a<1<<n;++a)if(wt(a)==4 && (m>D+1||wt(a&31)==3))quadruples.push_back(a);
        set<Key> keys;
        vector<State> now;
        long long tries=0;
        for(const State& F:prev){
            for(int t:quadruples){
                int hit=0,row=0;
                bool ok=true;
                for(int i=0;i<m-1;++i){
                    int B=F.H[i],x=t&~B;
                    if(!x){ok=false;break;}
                    if(!(x&(x-1))&&(x&F.row[i])){
                        hit|=1<<i;
                        row|=B&~t;
                    }
                }
                if(!ok||!hit||bool(hit&1)!=(m<=D+1))continue;
                State G=F;
                G.H.push_back(t|(1<<n));
                G.A+=wt(hit);
                G.C+=wt(row)-wt(hit);
                G.deg[m-1]=wt(hit);
                G.row[m-1]=row;
                G.nb[m-1]=hit;
                for(int i=0;i<m-1;++i)if(hit>>i&1){
                    ++G.deg[i];
                    G.row[i]|=1<<n;
                    G.nb[i]|=1<<(m-1);
                }
                if(!possible(G))continue;
                ++tries;
                if(keys.insert(code(G.H,m<M)).second){
                    if(m==M)audit(G);
                    else now.push_back(std::move(G));
                }
            }
        }
        cerr<<M<<" "<<D<<" layer "<<m<<" attempts "<<tries<<" families "<<keys.size()<<endl;
        prev=std::move(now);
    }
    int total=0;
    for(const auto& p:report){
        cout<<M<<" "<<D<<" ";
        for(int x:p.first)cout<<x<<" ";
        cout<<p.second<<endl;
        total+=p.second;
    }
    cerr<<"total "<<M<<" "<<D<<" "<<total<<endl;
}
