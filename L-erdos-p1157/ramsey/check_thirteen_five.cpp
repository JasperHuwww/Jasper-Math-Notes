// Check sizes eleven and twelve at rate 34/41 by prefix losses. C++17, assertions must be enabled.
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
// A row is the bit mask of outside points in the chosen projection.
// Requests counted at this prefix can be lost only on new geometric angles.
int unavoidable(const State& F,int s,int bound){
    int m=F.H.size();
    int avail[target]{},block[target]{};
    for(int i=0;i<m;++i){
        block[i]=F.H[i];
        for(int e:F.H)if(wt(e&F.H[i])==3)block[i]|=e;
    }
    int spans[1<<target], ends[1<<target];
    spans[0]=ends[0]=0;
    for(int x=1;x<(1<<m);++x){
        int i=__builtin_ctz(static_cast<unsigned>(x)),p=x&(x-1);
        int v=spans[x]=spans[p]|F.H[i],hits=F.nb[i]&p;
        int e=ends[x]=ends[p]|(hits?(hits|(1<<i)):0);
        int a=wt(x);
        if(wt(v)!=a+5)continue;
        if(!e){
            for(int y=x;y;y&=y-1)block[__builtin_ctz(static_cast<unsigned>(y))]|=v;
        }else if(a<=6){
            for(int y=e;y;y&=y-1)avail[__builtin_ctz(static_cast<unsigned>(y))]|=v;
        }
    }
    int R=0,byroot=0;
    for(int i=0;i<m;++i){
        avail[i]&=~block[i];
        int u=wt(avail[i]);
        R+=u;
        byroot+=max(0,u-s);
    }
    if(!s||R<=bound)return s?0:R;
    if(byroot>bound)return byroot;
    // The top s old four-sets bound losses, including sets already covered.
    static unsigned char cnt[1<<17];
    int touched[2048],n=0;
    for(int i=0;i<m;++i){
        int e=F.H[i];
        for(int a=e;a;a&=a-1)for(int b=a&(a-1);b;b&=b-1){
            int p=e^(a&-a)^(b&-b);
            for(int z=avail[i];z;z&=z-1){
                int t=p|(z&-z);
                if(!cnt[t]++)touched[n++]=t;
            }
        }
    }
    int hist[13]{};
    for(int i=0;i<n;++i){
        int &t=touched[i];
        ++hist[cnt[t]];
        cnt[t]=0;
    }
    int u=s;
    for(int j=m;j>0&&u;--j){
        int l=min(hist[j],u);
        R-=l*j;
        u-=l;
    }
    return max(R,byroot);
}
bool possible(const State& F){
    int m=F.H.size(),s=M-m,old=0;
    for(int i=0;i<m;++i){
        int c=wt(F.row[i])-F.deg[i];
        assert(c>=1);
        int cap=c==1?D:M-c;
        if(F.deg[i]>cap)return false;
        old+=min(s,cap-F.deg[i]);
    }
    int extra=max(7*D-34,7*(M-2)-68);
    int score=min(14*(F.A+old+s*(s-1)/2)-34*(F.C+s),14*F.A-34*F.C+7*old+s*extra);
    if(score<=0)return false;
    int loss=M==11?27:68; // twice the price of an unavoidable request
    int bound=(2*score-1)/loss;
    return m<6||unavoidable(F,s,bound)<=bound;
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

