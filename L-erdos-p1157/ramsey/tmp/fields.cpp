#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <map>
#include <vector>
using List=std::vector<int>;
using Chart=std::array<int,4>;

int mul4(int a,int b) {
    int t=((a&1)?b:0)^((a&2)?(2*b):0);
    return t^((t&4)?7:0);
}
int code(const Chart &a) { return a[0]+4*a[1]+16*a[2]+64*a[3]; }
Chart decode(int x) { return {x&3,(x>>2)&3,(x>>4)&3,(x>>6)&3}; }
int evalnormal(Chart a,int x) {
    int w=a[0];
    for(int i=0;i<3;i++)if((x>>i)&1)w^=a[0]^a[i+1];
    return w;
}
int score(int f,int g){
    int S=0;
    for(int c=0;c<4;c++){
        int b=f^mul4(0,0);
        auto u=decode(f),v=decode(g);
        for(int i=0;i<4;i++)u[i]^=mul4(c,v[i]);
        int k=0,z=0;
        for(int i=1;i<8;i++){
            int t=evalnormal(u,i);
            k+=t==0;z+=t==u[0];
        }
        if(z==7)S+=k?0:15;
        if(z==3)S+=k==0?11:(k==3?8:6);
        if(z==1)S+=k==1?9:8;
    }
    return S-33;
}
std::array<List,15> pts;
int chart(int j,const int a[16]) {
    Chart C{};
    for(int k=0;k<4;k++){
        int u=k?(1<<(k-1)):0;
        for(int i=1;i<8;i++)if(!__builtin_parity(i&u))C[k]^=a[pts[j][i]];
    }
    return code(C);
}
int idx[2048][15];
void prep(){
    for(int j=0;j<15;j++){
        List &v=pts[j];
        v.push_back(0);
        for(int t=1;t<16;t++)if(!__builtin_parity(t&(j+1))&&std::find(v.begin(),v.end(),t)==v.end()){
            int m=v.size();
            for(int i=0;i<m;i++)v.push_back(v[i]^t);
        }
        assert(v.size()==8);
    }
    for(int s=0;s<2048;s++){
        int a[16]={};
        int w=s;
        for(int t=1;t<16;t++)if(t&(t-1)){a[t]=w&1;w>>=1;}
        for(int j=0;j<15;j++)idx[s][j]=chart(j,a);
    }
}

int mono(int b,int a){
    auto u=decode(b),v=decode(a);
    for(int c=0;c<4;c++){
        bool ok=true;
        for(int l=0;l<4;l++)if(u[l]!=mul4(c,v[l]))ok=false;
        if(ok)return 1;
    }
    return 0;
}
int main(){
 prep();
 for(int rank=2;rank<=3;rank++){
    int g[16]={};
    for(int i=1;i<16;i++){
        int x=i&((1<<rank)-1);
        g[i]=!x?2:(1+2*((x&1)*((x>>1)&1)^((x>>2)&1)*((x>>3)&1)));
    }
    int tbl[15][256],kind[15][256];
    for(int j=0;j<15;j++)for(int k=0;k<256;k++){
        int q=chart(j,g);
        tbl[j][k]=score(k,q);
        kind[j][k]=mono(k,q);
    }
    std::map<std::array<int,7>,int> counts;
    for(int s=0;s<2048;s++)for(int t=0;t<2048;t++){
        int a[16]={},u=s+2048*t;
        for(int i=1;i<16;i++)if(i&(i-1)){
            a[i]=(u&1)+2*((u>>11)&1);
            u>>=1;
        }
        int pp=0;
        if(rank==3)for(int i=1;i<8;i++)pp|=(a[i]^a[i+8])<<(2*i-2);
        int d=0,r=0,w=0,l=0,x=0;
        for(int j=0;j<15;j++){
            int b=idx[s][j]+2*idx[t][j];
            int v=tbl[j][b];
            bool mix=rank==2 ? j+1>=4 : j+1<8;
            if(mix){
                if(!kind[j][b]){
                    if(v==0)r++;
                    else if(v==1)w++;
                    else if(v==2)l++;
                    else {assert(v==7);x++;}
                }
            }else d+=rank==2?12-v:v;
        }
        counts[{rank,pp,r,w,l,x,d}]++;
    }
    for(auto kv:counts){for(int i:kv.first)printf("%d ",i);printf("%d\n",kv.second);}
 }
}

