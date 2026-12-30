// Count blocks requested by five-block supports. Input from starcheck or fancheck.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <tuple>
using M=unsigned;
constexpr int MAX=20;
using Row=std::array<M,MAX>;
M bit(int i){return 1u<<i;}
int wt(M x){return __builtin_popcount(x);}
int idx(M x){assert(x);return __builtin_ctz(x);}
struct Result {
    long long n=0;
    int least=100,leastpairs=100,maxE=-1;
    std::string example;
};
std::map<std::tuple<int,int,bool>,Result> census;
struct System {
    int m,p,E,A,x,f;
    Row blocks{},adj{},link{},requested{};
    int pair[MAX][MAX]{};
    int q[MAX*MAX][2];
    void component(int i,int j,int &a,int &s){
        a=s=0;
        link=Row{};
        auto push=[&](int u,int v){
            if(link[u]&bit(v))return;
            link[u]|=bit(v);
            link[v]|=bit(u);
            q[a][0]=u;q[a][1]=v;
            a++;
        };
        push(i,j);
        for(int l=0;l<a;l++){
            int u=q[l][0],v=q[l][1];
            for(M t=adj[u]&adj[v];t;t&=t-1){
                int w=idx(t);
                if(blocks[u]&blocks[v]&blocks[w])continue;
                s++;
                push(u,w);push(v,w);
            }
        }
        assert(s%3==0);
    }
    bool read(){
        if(!(std::cin>>m>>p>>E>>A>>x>>f))return false;
        assert(9<=m && m+3<=MAX && 3<=p && p<=m-6 && E>=0);
        std::string row;
        M once=0,twice=0;
        for(int i=0;i<m;i++){
            std::string w;
            std::cin>>w;
            assert(w.size()==3);
            row+=" "+w;
            for(char c:w)blocks[i]|=bit(c-'a');
            assert(wt(blocks[i])==3);
            for(char b:w)for(char c:w)if(b!=c){
                assert(!pair[b-'a'][c-'a']);
                pair[b-'a'][c-'a']=i+1;
            }
            twice|=once&blocks[i];once|=blocks[i];
            for(int j=0;j<i;j++)if(blocks[i]&blocks[j]){
                adj[i]|=bit(j);adj[j]|=bit(i);
            }
        }
        assert(wt(once)==m+3 && wt(twice)==p+3);
        for(int i=0;i<m;i++)assert(wt(twice&blocks[i])==2+(i<p));
        Row seen{};
        bool ok=false;
        for(int i=0;i<p && !ok;i++)for(int j=0;j<i && !ok;j++){
            if(!(adj[i]&bit(j))||(seen[i]&bit(j)))continue;
            int a,s;
            component(i,j,a,s);
            for(int h=0;h<m;h++)seen[h]|=link[h];
            if(a!=A || s!=2*A+E)continue;
            if(std::any_of(link.begin(),link.begin()+m,[](M t){return !t;}))continue;
            assert(A+x<6*(m-1));
            ok=true;
        }
        assert(ok);
        M covered=0;
        int pairs=0;
        for(int i=0;i<p;i++)for(int j=0;j<i;j++){
            if(!(link[i]&bit(j)))continue;
            for(M s=link[i]&link[j]&(bit(j)-1);s;s&=s-1){
                int l=idx(s);
                M b=blocks[i],c=blocks[j],d=blocks[l];
                if(b&c&d)continue;
                int u=idx(b&~(c|d)),v=idx(c&~(b|d)),w=idx(d&~(b|c));
                int arm[3]={pair[u][v]-1,pair[v][w]-1,pair[w][u]-1};
                for(int h=0;h<3;h++){
                    int y=arm[h],z=arm[(h+1)%3];
                    if(y<0 || z<0)continue;
                    assert(y!=z && !(link[y]&bit(z)));
                    assert(wt(b|c|d|blocks[y]|blocks[z])==8);
                    if(!(requested[y]&bit(z)))pairs++;
                    requested[y]|=bit(z);requested[z]|=bit(y);
                    covered|=bit(y)|bit(z);
                }
            }
        }
        auto &res=census[{m,p,E>0}];
        res.n++;
        res.maxE=std::max(res.maxE,E);
        res.leastpairs=std::min(res.leastpairs,pairs);
        if(wt(covered)<res.least){
            res.least=wt(covered);
            res.example=row;
        }
        return true;
    }
};
int main(){
    std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
    while(true){
        System sys{};
        if(!sys.read())break;
    }
    assert(std::cin.eof());
    std::cout<<"m p positive records max_E min_pairs min_blocks\n";
    for(auto const &[k,res]:census){
        auto [m,p,pos]=k;
        std::cout<<m<<" "<<p<<" "<<pos<<" "<<res.n<<" "<<res.maxE<<" "
                 <<res.leastpairs<<" "<<res.least<<"\n";
        if(!res.least || (pos && res.least+p<10))
            std::cerr<<m<<" "<<p<<" "<<pos<<" "<<res.least<<res.example<<"\n";
    }
}
