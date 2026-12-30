// An alternative enumeration via the necessary inequalities on individual stars.
#define RAMSEY_SCAN_LIBRARY
#include "fancheck.cpp"
#include <numeric>
template <class Base> struct StarSearch : Scan{
    int threshold=0;
    // At a vertex z, state is the set of its new neighbours already selected.
    // Listed choices give all additional neighbours with larger labels.
    struct Choice {Mask add;int cost;};
    std::array<std::vector<std::vector<Choice>>,MAX> allowed;
    Row added{};
    int leaves=0,limit=0;
    long long visited=0;
    void enumerate(int z,int k,int budget,int need) {
        if(z==n){
            if(k!=m)return;
            visited++;
            int fans=2*m-p-6-limit+budget;
            assert(fans==m+threshold+budget);
            static_cast<Base*>(this)->visit(fans);
            return;
        }
        int left=m-k;
        // Pending degree-one vertices need at least one incident new edge each.
        if(need>2*left)return;
        if(!left && need)return;
        for(auto opt:allowed[z][added[z]]){
            if(opt.cost>budget)continue;
            Mask d=opt.add;
            int extra=weight(d);
            if(extra>left)continue;
            int rest=need-((degree[z]==1)?1:0);
            if(rest>2*left-extra)continue;
            int t=k;
            for(Mask q=d;q;q&=q-1){
                int y=__builtin_ctz(q);
                if(degree[y]==1)rest--;
                added[y]|=bit(z);
                put(t,z,y,t+3);
                t++;
            }
            enumerate(z+1,t,budget-opt.cost,rest);
            while(t>k)pop(--t);
            for(Mask q=d;q;q&=q-1)added[__builtin_ctz(q)]^=bit(z);
        }
    }
    void run(std::string const &line,int target){
        std::istringstream input(line);
        std::vector<std::string> core;
        std::string e;
        m=target;
        while(input>>e)core.push_back(e);
        p=int(core.size());n=p+3;
        assert(3<=p && p<=m-6 && m+3<=MAX);
        limit=m-p-6-threshold;
        assert(limit>=0);
        std::vector<int> order(n),freq(n),label(n);
        std::iota(order.begin(),order.end(),0);
        for(auto const &s:core)for(char c:s)freq[c-'a']++;
        std::stable_sort(order.begin(),order.end(),[&](int i,int j){return freq[i]>freq[j];});
        for(int i=0;i<n;i++)label[order[i]]=i;
        for(int i=0;i<p;i++){
            e=core[i];
            put(i,label[e[0]-'a'],label[e[1]-'a'],label[e[2]-'a']);
        }
        for(int z=0;z<n;z++){
            assert(degree[z]);
            if(degree[z]==1)leaves++;
            allowed[z].resize(bit(z));
            Mask optional=(bit(n)-1)&~(bit(z)|nbr[z]);
            for(Mask d=optional;;d=(d-1)&optional){
                int a=weight(d);
                if(a<=m-p && a+degree[z]>=2){
                    int f=0;
                    for(int i=0;i<p;i++)f+=!(blocks[i]&~(nbr[z]|d));
                    int cost=degree[z]+a-2-f;
                    if(cost>=0 && cost<=limit){
                        Mask lo=d&(bit(z)-1);
                        allowed[z][lo].push_back({d^lo,cost});
                    }
                }
                if(!d)break;
            }
        }
        enumerate(0,p,limit,leaves);
    }
};
#ifndef RAMSEY_UNION_LIBRARY
struct Stars : StarSearch<Stars>{
    void visit(int fans){check(fans);}
};
int main(int argc,char **argv){
    if(argc!=3 && argc!=5)return 2;
    std::ifstream input(argv[2]);
    if(!input)return 3;
    int start=argc==3?0:std::stoi(argv[3]),stop=argc==3?100000000:std::stoi(argv[4]);
    int target=std::stoi(argv[1]);
    std::string line;
    int index=0;
    long long visited=0,heavy=0;
    while(std::getline(input,line)){
        int id=index++;
        if(id<start || id>=stop)continue;
        Stars s{};
        s.run(line,target);
        visited+=s.visited;
        heavy+=s.heavy;
    }
    std::cerr<<argv[1]<<" "<<argv[2]<<" "<<start<<" "<<stop<<" "<<visited<<" "<<heavy<<"\n";
}
#endif
