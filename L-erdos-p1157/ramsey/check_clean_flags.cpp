// Tight restrictions for short requests in linear triple systems. C++17, with assertions on.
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
constexpr int target=11;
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
using Signature=array<int,6>;
map<Signature,int> profiles;
bool audit(const Family& H) {
    bool active=false;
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
        active=true;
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
        // A tight subfamily on which the spanning component contains no angle
        // is the only possible obstruction after the positive excess pruning.
        int used[1<<target]{};
        int size[1<<target]{};
        bool internal[1<<target]{};
        int neighbours[target]{};
        for(int p:K)for(int i=0;i<m;++i)if(p>>i&1)neighbours[i]|=p^(1<<i);
        for(int s=1;s<(1<<m);++s){
            int i=__builtin_ctz(static_cast<unsigned>(s)), q=s&(s-1);
            used[s]=used[q]|H[i];
            size[s]=size[q]+1;
            internal[s]=internal[q]||bool(q&neighbours[i]);
        }
        array<int,target> excluded{};
        int shortPoints[target][target+1]{};
        for(int s=1;s<(1<<m);++s){
            if(wt(used[s])!=size[s]+3)continue;
            for(int q=s;q;q&=q-1){
                int i=__builtin_ctz(static_cast<unsigned>(q));
                if(!internal[s])excluded[i]|=used[s];
                if(neighbours[i]&s)shortPoints[i][size[s]]|=used[s];
            }
        }
        for(int k=max(7,m+1);k<=target+1;++k){
            int req=0,safe=0;
            if(2*m>=k+1 && 2*A>=3*m){
                for(int i=0;i<m;++i){
                    int points=0;
                    for(int j=2;2*j<=k+1&&j<=m;++j)points|=shortPoints[i][j];
                    points&=~(full[i]|H[i]);
                    req+=wt(points);
                    safe+=wt(points&~excluded[i]);
                }
            }
            profiles[{k,m,A,C,req,safe}]++;
        }
    }
    return active;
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
                    if(audit(H)&&m<target)now.push_back(H);
                }
                H.pop_back();
            }
        }
        cerr<<m<<" "<<keys.size()<<" "<<now.size()<<endl;
        prev=std::move(now);
    }
    for(auto &p:profiles){
        for(int x:p.first)cout<<x<<" ";
        cout<<p.second<<endl;
    }
}
