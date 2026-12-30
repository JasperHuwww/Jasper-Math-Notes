// Reverse, independent check for power_balance.cpp. Compile with C++17.
// Form projected paths by counting possible incoming and outgoing edges.
// Reverse whole blocks, process one-sided supports separately, and start
// the nonnegative score test at the upper endpoint of each word.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <array>
#include <cassert>
#include <algorithm>
#include <stdexcept>
using namespace std;
using Bits = uint64_t;
constexpr int mod_base=7*11*13*17*19*23;
constexpr int base_primes[]={7,11,13,17,19,23};
constexpr int aux_primes[]={29,31,37,41,43,47,53,59,61};
using Labels=array<Bits,9>;
struct Node{
    int previous[2]={-1,-1};
    int next[2]={-1,-1};
};
vector<Node> graph;
vector<Labels> label;
void build(){
    vector<uint8_t> in(mod_base,1), flags(mod_base);
    for(int p:base_primes)for(int x=0;x<mod_base;x+=p)in[x]=0;
    for(int depth=1;depth<=32;++depth){
        fill(flags.begin(),flags.end(),0);
        for(int x=1;x<mod_base;++x)if(in[x]){
            for(int a:{2,32}){
                int y=(x*a-1)%mod_base;
                if(in[y]){flags[y]|=1;flags[x]|=2;}
            }
        }
        for(int i=0;i<mod_base;++i)in[i]=flags[i]==3;
    }
    vector<int> rename(mod_base,-1);
    int n=0;
    for(int x=1;x<mod_base;++x)if(in[x])rename[x]=n++;
    graph.resize(n);
    label.resize(n);
    for(int x=1;x<mod_base;++x)if(in[x]){
        for(int a:{2,32}){
            int i=rename[x],j=rename[(x*a-1)%mod_base];
            if(j<0)continue;
            int k=a==32;
            graph[i].next[k]=j;
            graph[j].previous[k]=i;
        }
    }
    printf("base %d\n",n);
    assert(n==679198);
}
int pre(int x,int a,int p){
    int u=x+1;
    while(a>1){
        if(u%2)u+=p;
        u/=2;
        a/=2;
    }
    return u%p;
}
// Actions on bits indexed by 0,...,p-2 for the residues 1,...,p-1.
struct Table {
    Bits map[8][256]{};
    void init(const array<int,64>& dest,int p){
        Bits single[64]{};
        for(int i=1;i<p;++i)if(dest[i])single[i-1]=Bits(1)<<(dest[i]-1);
        for(int j=0;j<8;++j)
            for(unsigned s=1;s<256;++s)
                map[j][s]=map[j][s&(s-1)]|single[8*j+__builtin_ctz(s)];
    }
    Bits apply(Bits x)const{
        Bits r=map[0][x&255];
        for(int k=1;(x>>=8);++k)r|=map[k][x&255];
        return r;
    }
};
Table reverse_step[9][28];
void refine(int k){
    int p=aux_primes[k];
    for(int l=0;l<=27;++l){
        array<int,64> inverse{};
        for(int y=1;y<p;++y){
            int v=y;
            for(int j=0;j<l&&v;++j)v=pre(v,2,p);
            if(v)inverse[y]=pre(v,32,p);
        }
        reverse_step[k][l].init(inverse,p);
    }
    int n=graph.size();
    for(int side=0;side<=1;++side){
        Table tab[2];
        for(int a:{2,32}){
            array<int,64> f{};
            for(int y=1;y<p;++y)f[y]=side ? pre(y,a,p) : (a*y-1)%p;
            tab[a==32].init(f,p);
        }
        vector<Bits> prev(n,(Bits(1)<<(p-1))-1),now(n);
        for(int t=0;t<24;++t){
            for(int y=0;y<n;++y){
                const int* v=side ? graph[y].next : graph[y].previous;
                Bits b=0;
                for(int j=0;j<2;++j)if(v[j]>=0)b|=tab[j].apply(prev[v[j]]);
                now[y]=b;
            }
            now.swap(prev);
        }
        for(int y=0;y<n;++y)if(side)label[y][k]&=prev[y];else label[y][k]=prev[y];
    }
    long long total=0;
    for(const auto& z:label)total+=__builtin_popcountll(z[k]);
    printf("p %d count %lld\n",p,total);fflush(stdout);
}
struct Hop{int x,l;};
vector<Hop> hops;
vector<int> off;
void connect(){
    for(const auto& item:graph){
        off.push_back(int(hops.size()));
        auto v=&item;
        for(int l=0;l<=27;++l){
            if(v->previous[1]>=0)hops.push_back({v->previous[1],l});
            if(v->previous[0]<0)break;
            v=&graph[v->previous[0]];
        }
    }
    off.push_back(int(hops.size()));
    printf("block count %zu\n",hops.size());
    assert(hops.size()==902887);
}
#include <thread>
struct Scan {
    long long visits=0;
    int peak=0,longest=0;
    void visit(int v,const Labels& state,int score,int length){
        if(length>=500)throw runtime_error("unfinished");
        ++visits;
        peak=max(peak,score);longest=max(longest,length);
        for(int j=off[v];j<off[v+1];++j){
            auto [x,l]=hops[j];
            int s=score+l-1;
            if(s<0)continue;
            Labels z;
            int k=0;
            for(;k<9;++k){
                z[k]=label[x][k]&reverse_step[k][l].apply(state[k]);
                if(!z[k])break;
            }
            if(k==9)visit(x,z,s,length+1);
        }
    }
    void add(const Scan& s){
        visits+=s.visits;peak=max(peak,s.peak);longest=max(longest,s.longest);
    }
};
int main(int argc,char** argv){
    build();connect();
    for(int i=0;i<9;++i)refine(i);
    const int n=graph.size();
    int from=argc>1?stoi(argv[1]):0;
    int to=argc>2?stoi(argv[2]):n;
    if(from<0||to>n||from>=to)return 4;
    Scan total;
    for(int a=from;a<to;a+=8192){
        int b=min(to,a+8192);
        array<Scan,4> part{};
        array<thread,4> jobs;
        for(int k=0;k<4;++k)jobs[k]=thread([&,k]{
            Scan s;
            for(int v=a+k;v<b;v+=4)s.visit(v,label[v],0,0);
            part[k]=s;
        });
        Scan batch;
        for(int k=0;k<4;++k){jobs[k].join();batch.add(part[k]);}
        total.add(batch);
        printf("range %d %d %lld %d %d\n",a,b,batch.visits,batch.longest,batch.peak);
        fflush(stdout);
    }
    printf("complete %d %d %lld %d %d\n",from,to,total.visits,total.longest,total.peak);
}
