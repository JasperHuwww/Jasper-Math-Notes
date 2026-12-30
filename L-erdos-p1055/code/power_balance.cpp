// P1055. Any segment away from the boundary can be pruned with T rounds
// on the base modulus and S rounds with an extra prime, independently.
// The DFS takes blocks 32 followed by l twos, keeping nonnegative prefixes
// of the score l-1. Its output concerns this finite language only.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
#include <array>
#include <cstdint>
#include <cassert>
using namespace std;
using U=uint64_t;
constexpr int R=7*11*13*17*19*23;
constexpr int P[]={29,31,37,41,43,47,53,59,61};
constexpr int N=sizeof(P)/sizeof(*P);
constexpr int T=32;
constexpr int S=24;
constexpr int MD=512;
using Step=array<int,2>;
using Mask=array<U,N>;
struct Vertex{Step next,prev;};
vector<Vertex> g;
vector<Mask> live;
struct Edge{int y,l;};
vector<int> head;
vector<Edge> edges;
int halfres(int x){return ((x+(x%2)*R)/2)%R;}
int prior(int x,int a){
    int u=x+1;
    for(int k=1;k<a;k*=2)u=halfres(u);
    return u;
}
int after(int x,int a){return (a*x-1)%R;}
void base(){
    vector<int> xs;
    vector<int> id(R,-1);
    for(int x=1;x<R;++x)if(gcd(x,R)==1){id[x]=0;xs.push_back(x);}
    for(int t=0;t<T;++t){
        vector<int> y;
        for(int x:xs){
            if((id[after(x,2)]>=0||id[after(x,32)]>=0)
                &&(id[prior(x,2)]>=0||id[prior(x,32)]>=0))
                y.push_back(x);
        }
        for(int x:xs)id[x]=-1;
        xs.swap(y);
        for(int x:xs)id[x]=0;
    }
    for(int i=0;i<int(xs.size());++i)id[xs[i]]=i;
    g.resize(xs.size());
    for(int i=0;i<int(g.size());++i){
        int x=xs[i];
        g[i].next={id[after(x,2)],id[after(x,32)]};
        g[i].prev={id[prior(x,2)],id[prior(x,32)]};
    }
    for(int i=0;i<int(g.size());++i)for(int j=0;j<2;++j){
        int k=g[i].next[j];assert(k<0||g[k].prev[j]==i);
    }
    printf("core %zu\n",g.size());fflush(stdout);
}
struct Map {
    U m[8][256]{};
    void add(int x,int y){
        for(int a=0;a<256;++a)if((a>>(x%8))&1)m[x/8][a]|=U(1)<<y;
    }
    U image(U x) const{
        U v=0;
        for(int j=0;x;++j,x>>=8)v|=m[j][x&255];
        return v;
    }
};
Map blocks[28][N];
void aux(int k){
    int p=P[k];
    Map f[2],r[2];
    for(int x=1;x<p;++x){
        for(int j=0;j<2;++j){
            int y=((j?32:2)*x-1)%p;
            if(y){f[j].add(x,y);r[j].add(y,x);}
        }
        int y=(32*x-1)%p;
        for(int l=0;l<=27&&y;++l){
            blocks[l][k].add(x,y);y=(2*y-1)%p;
        }
    }
    int n=g.size();
    U all=(U(1)<<p)-2;
    vector<U> mask(n,all),next(n);
    for(int t=0;t<S;++t){
        for(int i=0;i<n;++i){
            U a=0,b=0;
            for(int j=0;j<2;++j){
                int y=g[i].prev[j],z=g[i].next[j];
                if(y>=0)a|=f[j].image(mask[y]);
                if(z>=0)b|=r[j].image(mask[z]);
            }
            next[i]=a&b;
        }
        mask.swap(next);
    }
    long long total=0;
    for(int i=0;i<n;++i){
        live[i][k]=mask[i];
        total+=__builtin_popcountll(mask[i]);
    }
    printf("p %d viable %lld\n",p,total);fflush(stdout);
}
void graph(){
    int n=g.size();
    head.resize(n+1);
    for(int x=0;x<n;++x){
        head[x]=int(edges.size());
        for(int l=0,y=g[x].next[1];l<=27&&y>=0;y=g[y].next[0],++l)
            edges.push_back({y,l});
    }
    head[n]=edges.size();
    printf("edges %zu\n",edges.size());
    fflush(stdout);
}
#include <thread>
#include <atomic>
#include <chrono>
#include <mutex>
#include <stdexcept>
struct Counts {
    long long visits=0;
    int high=0,depth=0;
    void merge(const Counts& v){
        visits+=v.visits;
        high=max(high,v.high);
        depth=max(depth,v.depth);
    }
};
template<int k> inline bool step(Mask& z,const Mask& m,const Edge& e){
    U u=blocks[e.l][k].image(m[k])&live[e.y][k];
    if(!u)return false;
    z[k]=u;
    if constexpr(k+1==N)return true;
    else return step<k+1>(z,m,e);
}
void dfs(int x,int c,int d,const Mask& m,Counts& r){
    r.high=max(r.high,c);r.depth=max(r.depth,d);
    ++r.visits;
    if(d>=MD)throw runtime_error("unfinished branch");
    for(int i=head[x];i<head[x+1];++i){
        auto e=edges[i];
        int net=c+e.l-1;
        if(net<0)continue;
        Mask z;
        if(!step<0>(z,m,e))continue;
        dfs(e.y,net,d+1,z,r);
    }
}
constexpr int width=4096;
constexpr int batch=64;
int main(int argc,char** argv){
    base();graph();live.resize(g.size());
    for(int i=0;i<N;++i)aux(i);
    const int n=g.size();
    int from=argc>1?atoi(argv[1]):0;
    int to=argc>2?atoi(argv[2]):n;
    if(from<0||to>n||from>=to)return 4;
    Counts total;
    printf("checking [%d,%d)\n",from,to);
    for(int first=from;first<to;first+=width){
        int last=min(to,first+width);
        constexpr int jobs=4;
        array<Counts,jobs> parts{};
        array<thread,jobs> workers;
        atomic<int> pending(first);
        for(int i=0;i<jobs;++i)workers[i]=thread([&,i]{
            Counts r;
            for(;;){
                int lo=pending.fetch_add(batch);
                if(lo>=last)break;
                for(int u=lo;u<min(lo+batch,last);++u)
                    dfs(u,0,0,live[u],r);
            }
            parts[i]=r;
        });
        Counts r;
        for(int i=0;i<jobs;++i){workers[i].join();r.merge(parts[i]);}
        total.merge(r);
        printf("range %d %d %lld %d %d\n",first,last,r.visits,r.depth,r.high);
        fflush(stdout);
    }
    printf("complete %d %d %lld %d %d\n",from,to,total.visits,total.depth,total.high);
}
