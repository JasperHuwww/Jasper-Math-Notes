// Short prefixes in triple systems. C++17, with assertions on.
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
constexpr int target=7;
using Key=array<unsigned short,target+5>;
int wt(int x){return __builtin_popcount(static_cast<unsigned>(x));}
int un(const Family& H,int mask){
    int u=0;
    for(int i=0;i<int(H.size());++i) if(mask>>i&1) u|=H[i];
    return u;
}

Key code(const Family& H){
    int m=H.size(),n=m+3;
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
    best.fill(255);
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
        for(int j=0;j<i;++j) bad+=wt(H[i]&H[j])<1;
    return bad;
}
using Signature=array<int,7>;
map<Signature,int> profiles;
void audit(const Family& H) {
    int m=H.size();
    set<int> todo;
    int full[target]={};
    for(int a=0;a<m;++a)for(int b=0;b<a;++b)if(H[a]&H[b]){
        todo.insert((1<<a)|(1<<b));
        full[a]|=H[b];
        full[b]|=H[a];
    }
    while(!todo.empty()){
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
        for(int p:K)mask|=p;
        if(mask!=(1<<m)-1)continue;
        int C=0;
        array<int,target> deg{},row{};
        for(int i=0;i<m;++i){
            for(int p:K) if((p>>i)&1){
                row[i]|=un(H,p)&~H[i];
                ++deg[i];
            }
            C+=wt(row[i])-deg[i];
        }
        assert(C==m);
        for(int k=11;k<=11;++k){
            int req=0,safe=0,light=0;
            if(2*m>=k+1 && 2*A>=3*m){
                for(int i=0;i<m;++i){
                    int eligible=((1<<(m+3))-1)&~(full[i]|H[i]);
                    if(!eligible)continue;
                    for(int s=0;s<(1<<m);++s){
                        if(!(s>>i&1)||2*wt(s)>k+1)continue;
                        int V=un(H,s);
                        if(wt(V)!=wt(s)+3||!(eligible&V))continue;
                        bool has=false;
                        for(int p:K)if((p>>i&1)&&(s&p)==p)has=true;
                        if(!has)continue;
                        int count=wt(eligible&V);
                        req+=count;
                        if(2*deg[i]+4>k)safe+=count;
                        if(2*deg[i]+4==k)light+=count;
                        eligible&=~V;
                        if(!eligible)break;
                    }
                }
            }
            profiles[{k,m,A,C,req,safe,light}]++;
            if(m==7&&A==16&&safe==5){
                for(int i=0;i<7;++i)cerr<<i<<" "<<H[i]<<" d"<<deg[i]<<" r"<<row[i]<<" f"<<(full[i]&~H[i])<<endl;
                for(int x:K)cerr<<x<<" ";
                cerr<<endl;
            }
        }
    }
}
int main(){
    vector<Family> prev={{7,25}};
    audit(prev[0]);
    for(int m=3;m<=target;++m){
        int n=m+2;
        set<Key> keys;
        vector<Family> now;
        for(auto H:prev){
            for(int a=0;a<n;++a)for(int b=0;b<a;++b){
                int t=(1<<a)|(1<<b);
                bool valid=true,link=false;
                for(int B:H) if((t&B)==t)valid=false;
                if(!valid)continue;
                for(int B:H) if(B&t)
                    for(int D:H) if((B&D)&&(D&t&~B))link=true;
                if(!link)continue;
                H.push_back(t|(1<<n));
                if(keys.insert(code(H)).second){
                    audit(H);
                    if(m<target)now.push_back(H);
                }
                H.pop_back();
            }
        }
        cerr<<m<<" "<<keys.size()<<endl;
        prev=std::move(now);
    }
    for(auto &p:profiles){
        for(int x:p.first)cout<<x<<" ";
        cout<<p.second<<endl;
    }
}
