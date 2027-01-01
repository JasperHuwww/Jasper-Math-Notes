// Variable order version of the independent growth check. C++17, with assertions on.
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
constexpr int target=9;
constexpr int minA=(5*target+1)/2;
constexpr int budget=target*(target-1)/2-minA;
using Key=array<unsigned short,target+5>;
int wt(int x){return __builtin_popcount(static_cast<unsigned>(x));}
int un(const Family& H,int mask){
    int u=0;
    for(int i=0;i<int(H.size());++i) if(mask>>i&1) u|=H[i];
    return u;
}

Key code(const Family& H){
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
int missing(const Family& H){
    int bad=0;
    for(int i=0;i<int(H.size());++i)
        for(int j=0;j<i;++j) bad+=wt(H[i]&H[j])<3;
    return bad;
}
using Profile=array<int,3>;
map<Profile,int> report;
void audit(const Family& H) {
    // All geometric angles are put into components by their shared outside flags.
    vector<int> pairs;
    int full[target]={};
    for(int a=0;a<target;++a)for(int b=0;b<a;++b)if(wt(H[a]&H[b])==3){
        pairs.push_back((1<<a)|(1<<b));
        full[a]|=H[b];
        full[b]|=H[a];
    }
    set<int> todo(pairs.begin(),pairs.end());
    while(todo.size()>=minA){
        vector<int> K={*todo.begin()};
        todo.erase(K[0]);
        for(int j=0;j<int(K.size());++j){
            int p=K[j];
            for(auto it=todo.begin();it!=todo.end();){
                int q=*it;
                if((p&q)&&(un(H,p)&un(H,q)&~un(H,p&q))){
                    K.push_back(q);
                    it=todo.erase(it);
                }else ++it;
            }
        }
        int A=K.size(),mask=0;
        for(int p:K) mask|=p;
        if(A<minA||mask!=(1<<target)-1) continue;
        int C=0, req=0;
        for(int i=0;i<target;++i){
            int row=0,deg=0,available=0;
            for(int p:K) if((p>>i)&1){
                row|=un(H,p)&~H[i];
                ++deg;
                // Build short prefixes using actual four-old-point insertions.
                set<int> curr={p};
                for(int len=2;len<=5;++len){
                    set<int> next;
                    for(int s:curr){
                        int V=un(H,s);
                        assert(wt(V)==len+5);
                        available|=V&~(full[i]|H[i]);
                        if(len<5)for(int b=0;b<target;++b)
                            if(!(s>>b&1)&&wt(V&H[b])>=4) next.insert(s|(1<<b));
                    }
                    curr=std::move(next);
                }
            }
            C+=wt(row)-deg;
            req+=wt(available);
        }
        if(18*A<=44*C)continue;
        report[{A,C,req}]++;
        assert(A<=27 && C==9 && req>=8);
    }
}
int main(){
    vector<Family> prev={{31,103}}; // 01234, 01256
    for(int m=3;m<=target;++m){
        int n=m+4;
        vector<int> quadruples;
        for(int a=0;a<1<<n;++a) if(wt(a)==4) quadruples.push_back(a);
        set<Key> keys;
        vector<Family> now;
        long long tries=0;
        for(auto H:prev){
            int miss=missing(H);
            for(int t:quadruples){
                int lost=miss;
                bool adjacent=false;
                for(int B:H){
                    int d=wt(B&t);
                    if(d==4){lost=budget+1;break;}
                    if(d==3)adjacent=true;
                    else ++lost;
                }
                if(lost>budget||!adjacent)continue;
                // The new block can be reached from a previous angle.
                bool link=false;
                for(auto B:H) if(wt(B&t)==3)
                    for(auto D:H) if(wt(B&D)==3&&(D&t&~B)) link=true;
                if(!link)continue;
                H.push_back(t|(1<<n));
                ++tries;
                if(keys.insert(code(H)).second){
                    if(m==target)audit(H);
                    else now.push_back(H);
                }
                H.pop_back();
            }
        }
        cout<<m<<" extensions "<<tries<<" families "<<keys.size()<<endl;
        prev=std::move(now);
    }
    for(auto &p:report) cout<<p.first[0]<<" "<<p.first[1]<<" "<<p.first[2]<<" count "<<p.second<<endl;
    int total=0;
    for(const auto& p:report) total+=p.second;
    assert(total==983);
}
