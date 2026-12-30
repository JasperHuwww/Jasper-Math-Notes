// Check intersections and all possible completions of high components up to 14 triples.
// Input is a stream of candidate families from fancheck.cpp.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <utility>
using Mask=unsigned;
constexpr int MAX=20;
constexpr int limit=14;
Mask bit(int i){return 1u<<i;}
int wt(Mask s){return __builtin_popcount(s);}
int first(Mask s){assert(s);return __builtin_ctz(s);}
using Row=std::array<Mask,MAX>;
using Key=std::array<int,3>;
struct Record {
    long long cases=0,extensions=0;
    int margin=999,eligible=999,min_credit=999999,x_min=999,x_max=-1;
    int max_size=0;
};
std::map<Key,Record> result;

struct Family {
    Row blocks{},meet{},reach{},old_component{},extra{};
    int m=0,p=0,e=0,A=0,x=0;
    std::pair<int,int> root{};
    Record *stats=nullptr;
    void append(int n,Mask b){
        blocks[n]=b;
        meet[n]=0;
        for(int i=0;i<n;i++){
            meet[i]&=bit(n)-1;
            if(blocks[i]&b){meet[n]|=bit(i);meet[i]|=bit(n);}
        }
    }
    // Return number of angles, sum of joining counts and number of old extra angles.
    Key component(int i,int j){
        reach=Row{};
        int a=0,joins=0,inside=0;
        std::pair<int,int> queue[MAX*MAX];
        auto visit=[&](int h,int k){
            if(reach[h]&bit(k))return;
            reach[h]|=bit(k);reach[k]|=bit(h);
            queue[a++]={h,k};
            inside+=!!(extra[h]&bit(k));
        };
        visit(i,j);
        for(int l=0;l<a;l++){
            auto [u,v]=queue[l];
            for(Mask t=meet[u]&meet[v];t;t&=t-1){
                int w=first(t);
                if(blocks[w]&blocks[u]&blocks[v])continue;
                joins++;
                visit(u,w);visit(v,w);
            }
        }
        assert(joins%3==0);
        return {a,joins,inside};
    }
    void intersection_check(){
        // Only the small families need a finite test of the strict majority.
        if(m>12)return;
        for(Mask q=1;q<bit(m);q++){
            int u=wt(q);
            if(u<m-5)continue;
            Mask points=0;
            int delta=0;
            for(Mask t=q;t;t&=t-1){
                int i=first(t);
                points|=blocks[i];
                delta+=wt(old_component[i]&q)-wt(extra[i]&q);
            }
            if(wt(points)!=u+3)continue;
            stats->margin=std::min(stats->margin,delta/2);
        }
    }
    void choice_check(){
        if(p<8)return;
        Mask all=0,twice=0;
        for(int i=0;i<p;i++){twice|=all&blocks[i];all|=blocks[i];}
        Mask leaves=all&~twice;
        int eligible=0;
        for(int i=0;i<m;i++)for(int j=0;j<i;j++)if(extra[i]&bit(j))
            if(j<p || (leaves&~(blocks[i]|blocks[j])))eligible++;
        stats->eligible=std::min(stats->eligible,eligible);
    }
    void complete(int n){
        // A newly introduced block cannot touch the original component.
        if(n>m){
            auto [a,j,t]=component(root.first,root.second);
            if(a!=A)return;
            assert(reach==old_component && t==0 && j==e+2*A);
        }
        Row remaining=extra;
        int credit=0;
        for(int i=0;i<m;i++)while(remaining[i]){
            int k=first(remaining[i]);
            auto [a,j,t]=component(i,k);
            assert(t>0 && 2*a>j);
            // Lower bound, rounded down separately for each donor.
            credit+=1000*t*(2*a-j)/a;
            for(int v=0;v<m;v++)remaining[v]&=~reach[v];
        }
        stats->min_credit=std::min(stats->min_credit,credit);
        stats->extensions++;
        stats->max_size=std::max(stats->max_size,n);
        if(n==limit)return;
        Row adj{};
        for(int i=0;i<n;i++)
            for(Mask t=blocks[i];t;t&=t-1)adj[first(t)]|=blocks[i];
        for(int i=0;i<n+3;i++)for(int j=0;j<i;j++){
            if(adj[i]&bit(j))continue;
            append(n,bit(i)|bit(j)|bit(n+3));
            complete(n+1);
        }
    }
    void run(std::string const &line){
        int fans;
        std::istringstream input(line);
        input>>m>>p>>e>>A>>x>>fans;
        assert(9<=m && m<=14 && p<=8 && e>=0);
        for(int i=0;i<m;i++){
            std::string w;
            input>>w;
            assert(w.size()==3);
            Mask b=0;
            for(char c:w)b|=bit(c-'a');
            append(i,b);
        }
        // Locate the reported component afresh.
        bool ok=false;
        for(int i=0;i<p&&!ok;i++)for(int j=0;j<i&&!ok;j++){
            if(!(meet[i]&bit(j)))continue;
            auto [a,h,t]=component(i,j);
            if(a!=A||h!=2*A+e)continue;
            if(std::any_of(reach.begin(),reach.begin()+m,[](Mask v){return !v;}))continue;
            old_component=reach;
            root={i,j};
            ok=true;
        }
        assert(ok);
        int nx=0;
        for(int i=0;i<m;i++){
            extra[i]=meet[i]&~old_component[i];
            nx+=wt(extra[i]);
        }
        assert(nx==2*x && A+x<6*(m-1));
        stats=&result[Key{m,p,e}];
        stats->cases++;
        stats->x_min=std::min(stats->x_min,x);
        stats->x_max=std::max(stats->x_max,x);
        intersection_check();
        choice_check();
        if(e>0)complete(m);
    }
};
int main(){
    std::string line;
    while(std::getline(std::cin,line)){
        Family family;
        family.run(line);
    }
    std::cout<<"m p E records margin eligible x_min x_max extensions credit_floor\n";
    for(auto const &[k,s]:result)
        std::cout<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<s.cases<<" "<<s.margin<<" "
                 <<s.eligible<<" "<<s.x_min<<" "<<s.x_max<<" "<<s.extensions<<" "
                 <<s.min_credit<<"\n";
}
