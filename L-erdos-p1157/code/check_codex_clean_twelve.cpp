// An integer test for matched lists on a Hadamard matrix of order twelve.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <cstdlib>
#ifdef NDEBUG
#error This test needs assertions
#endif
#include <map>
#include <set>
#include <vector>
using namespace std;

constexpr int n=12;
using Vec=array<int,n>;
using Mat=array<Vec,n>;
constexpr Vec masks={0,126,910,3222,3370,1874,2786,3660,2868,1508,1720,2520};
int wt(int x){return __builtin_popcount(x);}
using Set=set<int>;
set<Set> all;
void generate(Set P,const vector<int>& L){
    if(P.size()==n){all.insert(P);return;}
    for(int i=0;i<int(L.size());i++){
        auto T=P;
        T.insert(L[i]);
        vector<int> next;
        for(int j=i+1;j<int(L.size());j++)
            if(wt(L[i]^L[j])==6)next.push_back(L[j]);
        generate(T,next);
    }
}
void verify(){
    vector<int> L;
    for(int r=0;r<(1<<n);r+=2)
        if(wt(r)==6 && wt(r^126)==6 && wt(r^910)==6)L.push_back(r);
    generate({0,126,910},L);
    set<Set> covered;
    Vec p;
    for(int i=0;i<n;i++)p[i]=i;
    do{
        do{
            do{
                do{
                    Set B;
                    for(int x:masks){
                        int y=0;
                        for(int i=0;i<n;i++)if(x>>i&1)y+=1<<p[i];
                        B.insert(y);
                    }
                    covered.insert(B);
                }while(next_permutation(p.begin()+10,p.end()));
            }while(next_permutation(p.begin()+7,p.begin()+10));
        }while(next_permutation(p.begin()+4,p.begin()+7));
    }while(next_permutation(p.begin()+1,p.begin()+4));
    cout<<"normalized "<<all.size()<<" covered "<<covered.size()<<endl;
    assert(all==covered);
}

int H[n][n];
vector<Vec> candidates;
map<int,int> components;
struct Iso { Vec r,c; };
vector<Iso> sym;
Iso moveTo[n];

void isos(){
    for(int j=0;j<n;j++){
        bool found=false;
        for(int x=1;x<n && !(j && found);x++)
        for(int t=1;t<n && !(j && found);t++)if(x!=t){
            Vec c{};
            c[0]=j;
            int dest[2][2]={{10,7},{4,1}};
            for(int y=0;y<n;y++)if(y!=j){
                int a=H[x][y]!=H[x][j],b=H[t][y]!=H[t][j];
                c[dest[a][b]++]=y;
            }
            do{do{do{do{
                Vec r{};
                bool good=true;
                for(int u=0;u<n && good;u++){
                    int v=0;
                    for(;v<n;v++){
                        int i=0;
                        while(i<n && H[v][c[i]]*H[v][j]==H[u][i])i++;
                        if(i==n)break;
                    }
                    if(v==n)good=false;
                    r[u]=v;
                }
                if(good){
                    assert(r[0]==0 && c[0]==j);
                    if(!j)sym.push_back({r,c});
                    moveTo[j]={r,c};
                    found=true;
                }
            }while(next_permutation(c.begin()+10,c.end()));
            }while(next_permutation(c.begin()+7,c.begin()+10));
            }while(next_permutation(c.begin()+4,c.begin()+7));
            }while(next_permutation(c.begin()+1,c.begin()+4));
        }
        assert(found);
    }
    cout<<"stabilizer "<<sym.size()<<endl;
}
Vec applyIso(const Vec& p,const Iso& T){
    Vec q;
    for(int i=0;i<n;i++)q[T.r[i]]=T.c[p[i]];
    return q;
}

struct List{
    Vec p;
    int a,b;
};
vector<Vec> byFirst[n];
vector<List> pool[n];
long long visited[n+1],switched,survived[n+1],levels[n+1];
int F[n][n];
int signbit(int m,int j){return m>>j&1;}
bool compatible(const List& A,const List& B){
    if(wt(A.a^B.a)!=6 || wt(A.b^B.b)!=6)return false;
    for(int i=0;i<n;i++){
        int y=A.p[i],z=B.p[i];
        if(y==z)return false;
        int sx=signbit(A.a^B.a,i);
        int sy=signbit(A.b^B.b,y);
        if(!sx && signbit(B.b,y)==signbit(A.b,z))return false;
        if(!sy){
            int t=0;
            while(B.p[t]!=y)t++;
            if(signbit(B.a,i)==signbit(A.a,t))return false;
        }
    }
    return true;
}
bool makeList(const Vec& p,List& L){
    int a=0,b=0;
    for(int i=0;i<n;i++){
        if(F[i][p[i]]<0){a|=1<<i;b|=1<<p[i];}
        int s=0;
        for(int j=0;j<n;j++)if(i!=j){
            int u=F[i][p[j]]*F[j][p[j]];
            if(u==F[j][p[i]]*F[i][p[i]]){
                if(F[i][p[i]]==F[j][p[j]])return false;
                s+=u;
            }
        }
        if(s)return false;
    }
    L={p,a,b};
    return true;
}
List chosen[n];
void recurse(int depth){
    visited[depth]++;
    if(depth==n){cerr<<"unexpected exact cover"<<endl;abort();}
    for(const List& x:pool[depth]){
        int i=1;
        while(i<depth && compatible(chosen[i],x))i++;
        if(i==depth){chosen[depth]=x;recurse(depth+1);}
    }
}
void test(const Vec& p,int r,int a){
    int s=0;
    for(int i=0;i<n;i++)
        s|=(signbit(a^r,i)^(H[i][p[i]]<0))<<p[i];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)
        F[i][j]=(signbit(r,i)^signbit(s,j))?-H[i][j]:H[i][j];
    assert(makeList(p,chosen[0]));
    assert(chosen[0].a==a);
    switched++;
    for(int j=1;j<n;j++){
        levels[j]++;
        pool[j].clear();
        for(const auto& q:byFirst[j]){
            bool disj=true;
            for(int i=1;i<n;i++)if(p[i]==q[i]){disj=false;break;}
            if(!disj)continue;
            List B;
            if(makeList(q,B) && compatible(chosen[0],B))
                pool[j].push_back(B);
        }
        survived[j]+=pool[j].size();
        if(pool[j].empty())return;
    }
    sort(pool+1,pool+n,[](const vector<List>& a,const vector<List>& b){return a.size()<b.size();});
    recurse(1);
}
void classify(){
    isos();
    for(const Vec& p:candidates)for(int j=1;j<n;j++)
        byFirst[j].push_back(applyIso(p,moveTo[j]));
    int reps=0;
    for(const Vec& p:candidates){
        bool first=true;
        for(auto& T:sym)if(applyIso(p,T)<p){first=false;break;}
        if(!first)continue;
        Vec adj{},neg{};
        int edges=0;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){
            int a=H[i][p[j]]*H[j][p[j]];
            if(a!=H[j][p[i]]*H[i][p[i]])continue;
            adj[i]|=1<<j;edges++;
            if(a<0)neg[i]|=1<<j;
        }
        if(!edges)continue;
        reps++;
        cout<<"representative";
        for(int x:p)cout<<" "<<x;
        cout<<endl;
        for(int r=0;r<(1<<n);r+=2){
            bool good=true;
            for(int i=0;i<n;i++)if(2*wt((r^neg[i])&adj[i])!=wt(adj[i]))good=false;
            if(!good)continue;
            for(int a=0;a<(1<<n);a+=2){
                int i=0;
                for(;i<n;i++)if((adj[i] & (signbit(a,i)?a:~a))!=0)break;
                if(i==n)test(p,r,a);
            }
        }
    }
    cout<<"nonempty representatives "<<reps<<" switched "<<switched<<endl;
    for(int i=1;i<=n;i++)cout<<i<<" trials "<<levels[i]<<" extensions "<<survived[i]<<" visited "<<visited[i]<<endl;
}
int main(){
    verify();
    Vec p;
    for(int i=0;i<n;i++){
        p[i]=i;
        for(int j=0;j<n;j++)H[i][j]=1-2*(masks[i]>>j&1);
    }
    int total=0,bip=0;
    map<int,int> count;
    do {
        total++;
        int bits=0;
        for(int i=1;i<n;i++) if(H[i][p[i]]==1)bits|=1<<i;
        if(wt(bits)>6 || wt(bits)%2) continue;
        bool ok=true;
        for(int i=1;i<n && ok;i++)if(bits>>i&1)
            for(int j=1;j<i;j++)if((bits>>j&1) && H[i][p[j]]==H[j][p[i]]){ok=false;break;}
        if(!ok)continue;
        Vec adj{},neg{};
        int edges=0;
        for(int i=0;i<n;i++){
            for(int j=0;j<i;j++){
                int a=H[i][p[j]]*H[j][p[j]];
                int b=H[j][p[i]]*H[i][p[i]];
                if(a!=b)continue;
                adj[i]|=1<<j;adj[j]|=1<<i;edges++;
                if(a<0){neg[i]|=1<<j;neg[j]|=1<<i;}
            }
        }
        int marked=0,nc=0;
        for(int i=0;i<n && ok;i++){
            if(wt(adj[i])>6 || wt(adj[i])%2){ok=false;break;}
            if(marked>>i&1)continue;
            nc++;
            int side[2]={1<<i,0};
            int old=0;
            while(old!=(side[0]|side[1]) && ok){
                old=side[0]|side[1];
                for(int s=0;s<2;s++)
                    for(int t=side[s];t;t&=t-1)side[1-s]|=adj[__builtin_ctz(t)];
                if(side[0]&side[1])ok=false;
            }
            marked|=old;
        }
        if(!ok)continue;
        bip++;
        int num=0;
        for(int r=0;r<(1<<n);r+=2){
            ok=true;
            for(int i=0;i<n;i++)if(2*wt((r^neg[i])&adj[i])!=wt(adj[i])){ok=false;break;}
            if(ok)num++;
        }
        if(num){count[edges]++;candidates.push_back(p);components[1000000*edges+10000*nc+num]++;}
    }while(next_permutation(p.begin()+1,p.end()));
    cout<<"total "<<total<<" bip "<<bip<<endl;
    for(auto x:count)cout<<x.first<<" "<<x.second<<endl;
    for(auto x:components)cout<<x.first<<" "<<x.second<<endl;
    classify();
}
