// Joint insertion bounds for partial S(4,5,n). Use C++17 with assertions enabled.
// Canonicalization uses the incidence lists of actual points, including multiplicity.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <functional>
#include <string>
#include <cstdint>
#ifdef NDEBUG
#error Assertions are required
#endif
#include <vector>
using namespace std;
using Family=vector<int>;
constexpr int target=18;
using Key=array<unsigned int,target+5>;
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
    using Desc=array<int,25>;
    map<Desc,vector<int>> groups;
    for(int i=0;i<m;++i){
        Desc d{};
        d[0]=(rooted&&i!=0); // Keep the distinguished root in the first position.
        for(int j=0;j<n;++j) if(H[i]>>j&1) ++d[wt(v[j])];
        for(auto B:H) ++d[19+wt(B&H[i])];
        groups[d].push_back(i);
    }
    vector<vector<int>> parts;
    for(auto &p:groups) parts.push_back(p.second);
    Key best;
    best.fill(~0U);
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
// Disprove a violation of 2A - 5M + bonus <= P R among sources with 2A >= 5M.
constexpr int G=1,B=5;
int P,bonus,limit;
// Analyse once per parent and screen all one-step continuations while
// retaining a joint upper bound for the other slots.
long long tested,expanded;
bool possible(const State& F,vector<int>& next){
    ++tested;
    next.clear();
    int m=F.H.size(),s=M-m,old=0;
    for(int i=0;i<m;++i){
        assert(wt(F.row[i])==F.deg[i]+1);
        if(F.deg[i]>D)return false;
        old+=min(s,D-F.deg[i]);
    }
    int init=2*G*F.A-B*M+bonus;
    int a=init+G*s*(s-1),b=init+G*s*D;
    int score=min(a+2*G*old,b+G*old);
    if(score<=0||score<bonus)return false;

    int avail[target]{},block[target]{},independent[target]{};
    for(int i=0;i<m;++i){
        block[i]=F.H[i];
        for(int e:F.H)if(wt(e&F.H[i])==3)block[i]|=e;
    }
    // In the inherited order, every prefix of at least two blocks in
    // a tight subfamily is tight. Enumerate only those prefixes.
    if(m<=limit)for(int i=0;i<m;++i)avail[i]=(1<<(m+5))-1;
    auto visit=[&](auto &self,int mask,int span,int ends,int rest,int size)->void{
        while(rest){
            int i=__builtin_ctz(static_cast<unsigned>(rest));
            int bit=rest&-rest;
            rest-=bit;
            int hits=mask&F.nb[i];
            if(hits&&m<=limit)continue;
            int v=span|F.H[i];
            if(wt(v)!=size+6)continue;
            int x=mask|bit,e=ends|(hits?(hits|bit):0);
            if(!e){
                for(int y=x;y;y&=y-1)independent[__builtin_ctz(static_cast<unsigned>(y))]|=v;
            }else if(size+1<=limit){
                for(int y=e;y;y&=y-1)avail[__builtin_ctz(static_cast<unsigned>(y))]|=v;
            }
            if(rest&&(!e||size+1<limit))self(self,x,v,e,rest,size+1);
        }
    };
    for(int i=0;i<m-1;++i)visit(visit,1<<i,F.H[i],0,(1<<m)-(2<<i),1);
    int R=0,byroot=0;
    for(int i=0;i<m;++i){
        avail[i]&=~(block[i]|independent[i]);
        int u=wt(avail[i]);
        R+=u;
        byroot+=max(0,u-s);
    }
    if(score<=P*byroot)return false;
    if(!s)return true;
    // Tables indexed by an uncovered old four-set. A future pure mark
    // must already have a hit by order freedom.
    constexpr int L=10*target*target;
    static uint32_t hits[1<<(target+5)],loss[1<<(target+5)];
    static uint8_t triples[1<<(target+5)];
    int touched[L],q=0,seen=0,multiple=0,heavy=0,ts[10*target],nt=0;
    for(int i=0;i<m;++i){
        int e=F.H[i];
        multiple|=seen&e;seen|=e;
        for(int x=e;x;x&=x-1)for(int y=x&(x-1);y;y&=y-1){
            int p=e^(x&-x)^(y&-y);
            if(!triples[p])ts[nt++]=p;
            heavy=max(heavy,int(++triples[p]));
            for(int w=F.row[i];w;w&=w-1){
                int t=p|(w&-w);
                if(!hits[t])touched[q++]=t;
                hits[t]|=1U<<i;
            }
        }
    }
    for(int i=0;i<nt;++i)triples[ts[i]]=0;
    for(int e:F.H)for(int r=e;r;r&=r-1)hits[e^(r&-r)]=0;
    int priv=seen&~multiple;
    // At most one private point per block, by heredity for m>=3.
    // The pair prefix never needs a deletion from a short support.
    int banned[32]={},owners[32]={};
    for(int i=0;i<m;++i){
        int e=F.H[i];
        for(int x=e;x;x&=x-1)for(int y=x&(x-1);y;y&=y-1){
            int p=e^(x&-x)^(y&-y);
            for(int w=avail[i];w;w&=w-1){
                int t=p|(w&-w);
                if(hits[t])loss[t]|=1U<<i;
            }
        }
        for(int w=e;w;w&=w-1)owners[__builtin_ctz(static_cast<unsigned>(w))]|=1<<i;
        // Exclude old independent tight supports and geometric neighbours.
        // Every geometric neighbour outside the member graph is a tight
        // independent pair. For a larger independent set use its entire span.
        for(int w=independent[i]|e;w;w&=w-1)
            banned[__builtin_ctz(static_cast<unsigned>(w))]|=1<<i;
    }
    int slots[2]={s-D+F.deg[0],D-F.deg[0]},phase=!!slots[1];
    assert(slots[0]>=0&&slots[1]>=0);
    // The first three tests use only old requests. The others also include
    // requests at prefix roots for fresh points born on pure insertions.
    constexpr int J=6,V=target*14+1;
    int hist[2][J][V]={},mx[2][J]={};
    int choices[L],val[L][J],count=0;
    for(int i=0;i<q;++i){
        int t=touched[i],z=hits[t]&1U;
        if(slots[z]&&hits[t]){
            int h=wt(hits[t]),w=wt(loss[t]);
            int c=0;
            if(m<limit||wt(priv&~t)>=m+1-limit){
                int mask=(1<<m)-1;
                for(int y=t;y;y&=y-1)
                    mask&=banned[__builtin_ctz(static_cast<unsigned>(y))];
                // The new block itself excludes the new point at every
                // geometric neighbour, including all member neighbours.
                int a=t&(t-1),b=a&(a-1),d=b&(b-1);
                int p=owners[__builtin_ctz(unsigned(t))],r=owners[__builtin_ctz(unsigned(a))];
                int x=owners[__builtin_ctz(unsigned(b))],y=owners[__builtin_ctz(unsigned(d))];
                mask|=(p&r&(x|y))|(x&y&(p|r));
                c=m-wt(mask);
                if(m>=limit&&wt(priv&~t)==m+1-limit)c=max(0,c-(m+1-limit));
            }
            if(z==phase)choices[count]=t;
            for(int j=0;j<J;++j){
                int value=(j%3)*h+P*(w-(j>=3?c:0));
                if(value>0){
                    ++hist[z][j][value];
                    mx[z][j]=max(mx[z][j],value);
                }
                if(z==phase)val[count][j]=value;
            }
            count+=(z==phase);
        }
        hits[t]=loss[t]=0;
    }
    int slack[J]={score-P*R,b-P*R,a-P*R,score-P*R,b-P*R,a-P*R};
    int last[J]={},without[J]={},base[J]={};
    for(int z=0;z<2;++z)if(slots[z]){
        for(int j=0;j<J;++j){
            int left=slots[z],floor=2*(j%3),sum=0;
            if(j>=3)floor=P*heavy+max(0,(j%3)-P)*min(heavy,2);
            int bottom=floor;
            for(int v=mx[z][j];v>floor&&left;--v){
                int use=min(left,hist[z][j][v]);
                sum+=v*use;
                left-=use;
                if(!left)bottom=v;
            }
            sum+=left*floor;
            slack[j]+=sum;
            if(z==phase){
                last[j]=bottom;
                without[j]=-sum;
                base[j]=floor;
            }
        }
    }
    for(int j=0;j<J;++j){
        if(slack[j]<=0)return false;
        without[j]+=slack[j];
    }
    // For any one objective we may put its best actually used pure mark
    // in the current phase first. Choose one objective for this entire state.
    int num[J]={};
    for(int i=0;i<count;++i){
        bool ok=true;
        for(int j=0;j<J;++j)if(val[i][j]+slack[j]<=last[j])ok=false;
        if(!ok){choices[i]=0;continue;}
        for(int j=0;j<J;++j)
            num[j]+=without[j]+val[i][j]+(slots[phase]-1)*max(val[i][j],base[j])>0;
    }
    int j=min_element(num,num+J)-num;
    for(int i=0;i<count;++i)if(choices[i]&&
        without[j]+val[i][j]+(slots[phase]-1)*max(val[i][j],base[j])>0)
        next.push_back(choices[i]);
    return !next.empty();
}
int main(int argc,char** argv){
    assert(argc==6);
    M=stoi(argv[1]);D=stoi(argv[2]);
    P=stoi(argv[3]);bonus=stoi(argv[4]);limit=stoi(argv[5]);
    assert(7<=M&&M<=target&&D>=5&&D<M&&0<P&&P<=10&&0<=bonus&&bonus<=100&&4<=limit&&limit<=M);
    cout<<"branch "<<M<<" "<<D<<" "<<P<<" "<<bonus<<" "<<limit<<endl;
    State init;
    init.H={31,103};
    init.row[0]=96;init.row[1]=24;
    init.nb[0]=2;init.nb[1]=1;
    init.deg[0]=init.deg[1]=1;
    vector<State> prev={init};
    for(int m=3;m<=M;++m){
        int n=m+4;
        vector<int> quadruples;
        set<Key> keys;
        tested=expanded=0;
        vector<State> now;
        long long tries=0;
        for(const State& F:prev){
            if(!possible(F,quadruples))continue;
            ++expanded;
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
                assert(G.C==m);
                if(G.deg[m-1]>D)continue;
                bool cap=true;
                for(int i=0;i<m-1;++i)if(G.deg[i]>D)cap=false;
                if(!cap)continue;
                if(m==M){
                    vector<int> dummy;
                    if(!possible(G,dummy))continue;
                }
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
        cout<<M<<" "<<D<<" layer "<<m<<" attempts "<<tries<<" families "<<keys.size()<<" expanded "<<expanded<<" tested "<<tested<<endl;
        prev=std::move(now);
    }
    cout<<"finished "<<M<<" "<<D<<endl;
}
