// Second implementation of the request and loss tests. Shares rooted generation. C++17, assertions must be enabled.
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
constexpr int target=12;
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
        for(auto B:H) ++d[13+wt(B&H[i])];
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
// Check component membership from the geometric links, without using the
// accumulated degrees or the previous incidence test for any individual edge.
void replay(const State& F){
    int n=F.H.size();
    int V[target]{},seen[target]{};
    bool more=true;
    seen[0]=2;seen[1]=1;
    while(more){
        more=false;
        for(int i=0;i<n;++i){
            for(int j=0;j<n;++j)if(seen[i]>>j&1)V[i]|=F.H[j]&~F.H[i];
            for(int j=0;j<n;++j)if(!(seen[i]>>j&1)&&(V[i]&F.H[j])&&wt(F.H[i]&F.H[j])==3){
                seen[i]|=1<<j;seen[j]|=1<<i;
                more=true;
            }
        }
    }
    int a=0,c=0;
    for(int i=0;i<n;++i){
        assert(seen[i]==F.nb[i]&&V[i]==F.row[i]);
        assert(wt(seen[i])==F.deg[i]);
        a+=wt(seen[i]); c+=wt(V[i])-wt(seen[i]);
    }
    assert(a==2*F.A&&c==F.C);
}
bool possible(const State& F){
    const auto& H=F.H;
    int m=H.size(),s=M-m,old=0;
    int score=0;
    for(int i=0;i<m;++i){
        int d=wt(F.nb[i]),c=wt(F.row[i])-d;
        assert(c>=1);
        int cap=c==1?D:M-c;
        if(d>cap)return false;
        int g=min(s,cap-d);
        old+=g;
        score+=7*(g+d)-34*c;
    }
    int extra=max(7*D-34,7*(M-2)-68);
    int upper=min(14*(F.A+old+s*(s-1)/2)-34*(F.C+s),score+s*extra);
    if(upper<=0)return false;
    if(m<6)return true;
    // Scan the sets directly. For each tight set test all its incidences.
    int seen[target]{},bad[target]{},pts[1<<target]{};
    for(int i=0;i<m;++i){
        for(int B:H)if(wt(H[i]&B)>=3)bad[i]|=B;
        for(int x=0;x<(1<<i);++x){
            int mask=x+(1<<i);
            int v=pts[mask]=pts[x]|H[i];
            if(wt(v)!=wt(mask)+5)continue;
            bool independent=true;
            for(int j=0;j<=i;++j)if((mask>>j&1)&&(F.nb[j]&mask)){
                independent=false;
                if(wt(mask)<=6)seen[j]|=v;
            }
            if(independent)for(int j=0;j<=i;++j)if(mask>>j&1)bad[j]|=v;
        }
    }
    int req=0,local=0;
    for(int i=0;i<m;++i){
        seen[i]&=~bad[i];
        req+=wt(seen[i]);
        local+=max(0,wt(seen[i])-s);
    }
    auto fails=[&](int count){
        return M==11?2*upper>27*count:upper>34*count;
    };
    if(!fails(local))return false;
    if(fails(req))return true;
    static int costs[1<<17];
    int touched[1500],p=0;
    for(int i=0;i<m;++i)if(seen[i]){
        for(int face=H[i];face;face=(face-1)&H[i])if(wt(face)==3)
            for(int z=seen[i];z;z&=z-1){
                int t=face|(z&-z);
                if(++costs[t]==1)touched[p++]=t;
            }
    }
    for(int j=0;j<p;++j){
        int t=touched[j];
        touched[j]=costs[t];
        costs[t]=0;
    }
    int used=min(s,p);
    partial_sort(touched,touched+used,touched+p,greater<int>());
    for(int j=0;j<used;++j)req-=touched[j];
    return fails(req);
}
int main(int argc,char** argv){
    assert(argc==3);
    M=stoi(argv[1]);D=stoi(argv[2]);
    assert((M==11||M==12)&&D>=5&&D<M);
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
                    replay(G);
                    if(m==M){
                        cerr<<"candidate "<<G.A<<" "<<G.C<<endl;
                        for(int x:G.H)cerr<<x<<" ";
                        cerr<<endl;return 2;
                    }
                    else now.push_back(std::move(G));
                }
            }
        }
        cerr<<M<<" "<<D<<" layer "<<m<<" attempts "<<tries<<" families "<<keys.size()<<endl;
        prev=std::move(now);
    }
    cout<<"finished "<<M<<" "<<D<<endl;
}
