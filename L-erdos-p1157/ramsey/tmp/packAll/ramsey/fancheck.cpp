// Independent check via the induced triple family on the internal points.
// Input lines are from cores.py. Output records all candidates with E>=0.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using Mask=unsigned;
constexpr int MAX=20;
using Edge=std::array<int,3>;
using Row=std::array<Mask,MAX>;
Mask bit(int i){return 1u<<i;}
int weight(Mask a){return __builtin_popcount(a);}
struct Scan {
    int p,m,n;
    long long trials=0,passed=0,heavy=0;
    Row blocks{},nbr{};
    std::array<int,MAX> degree{};
    std::array<Edge,MAX> points{};
    std::vector<std::pair<int,int>> unused;
    void put(int i,int x,int y,int z) {
        blocks[i]=bit(x)|bit(y)|bit(z);
        points[i]={x,y,z};
        for(int v:points[i]){
            degree[v]++;
            nbr[v]|=blocks[i]^bit(v);
        }
    }
    void pop(int i){
        for(int v:points[i]){
            degree[v]--;
            nbr[v]^=blocks[i]^bit(v);
        }
    }
    void check(int fans){
        Row all{},seen{};
        int angles=0;
        for(int i=0;i<m;i++)for(int j=0;j<i;j++)
            if(blocks[i]&blocks[j]){
                all[i]|=bit(j); all[j]|=bit(i);
                angles++;
            }
        if(angles<3*m-3)return;
        for(int i=0;i<p;i++)for(int j=0;j<i;j++){
            if(!(all[i]&bit(j))||(seen[i]&bit(j)))continue;
            Row active{};
            std::pair<int,int> q[MAX*MAX];
            int a=0,joins=0;
            auto add=[&](int x,int y){
                if(active[x]&bit(y))return;
                active[x]|=bit(y);active[y]|=bit(x);
                q[a++]={x,y};
            };
            add(i,j);
            for(int t=0;t<a;t++){
                auto [x,y]=q[t];
                for(Mask bits=all[x]&all[y];bits;bits&=bits-1){
                    int z=__builtin_ctz(bits);
                    if(blocks[x]&blocks[y]&blocks[z])continue;
                    joins++;
                    add(x,z);add(y,z);
                }
            }
            bool full=true;
            for(int t=0;t<m;t++){
                seen[t]|=active[t];
                full=full&&active[t];
            }
            if(!full||joins<2*a)continue;
            assert(joins%3==0 && joins-2*a<=fans-m && fans<=2*m-p-6);
            heavy++;
            std::cout<<m<<" "<<p<<" "<<joins-2*a<<" "<<a<<" "<<angles-a<<" "<<fans;
            for(int t=0;t<m;t++){
                std::cout<<" ";
                for(int v:points[t])std::cout<<char('a'+v);
            }
            std::cout<<"\n";
        }
    }
    void solve(int k,int index){
        if(k==m){
            trials++;
            for(int i=0;i<n;i++)if(degree[i]<2)return;
            int fans=0;
            for(int i=0;i<p;i++){
                auto [a,b,c]=points[i];
                fans+=weight(nbr[a]&nbr[b]&nbr[c]);
            }
            if(fans>=m){passed++;check(fans);}
            return;
        }
        for(int j=index;j<=int(unused.size())-(m-k);j++){
            auto [x,y]=unused[j];
            put(k,x,y,k+3);
            solve(k+1,j+1);
            pop(k);
        }
    }
    void run(std::string const &line,int target){
        std::istringstream input(line);
        std::string e;
        p=0;m=target;
        while(input>>e){
            assert(e.size()==3);
            put(p++,e[0]-'a',e[1]-'a',e[2]-'a');
        }
        n=p+3;
        assert(n<=MAX&&m+3<=MAX&&p<=m-6);
        for(int i=0;i<n;i++)for(int j=0;j<i;j++)
            if(!(nbr[i]&bit(j)))unused.emplace_back(j,i);
        solve(p,0);
    }
};
#ifndef RAMSEY_SCAN_LIBRARY
int main(int argc,char **argv){
    if(argc!=3&&argc!=5)return 2;
    int target=std::stoi(argv[1]);
    std::ifstream input(argv[2]);
    if(!input)return 3;
    long long trials=0,passed=0,heavy=0;
    std::string line;
    int index=0;
    while(std::getline(input,line)){
        int id=index++;
        if(argc==5 && (id<std::stoi(argv[3])||id>=std::stoi(argv[4])))continue;
        Scan s{};
        s.run(line,target);
        trials+=s.trials; passed+=s.passed; heavy+=s.heavy;
    }
    std::cerr<<argv[1]<<" "<<argv[2]<<" "<<trials<<" "<<passed<<" "<<heavy<<"\n";
}
#endif
