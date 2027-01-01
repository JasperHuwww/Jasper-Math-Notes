// Second implementation. Work directly with all 35 lines and the 15 normals.
// Compute scores by avoiding values with linear maps, not by the (k,z) table.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <set>
#include <algorithm>
using Mask=std::uint64_t;
struct Line {int x,y,z,star;};
Line L[35];
int through[16][7];
Mask allowed[16][16][4];
int act(int m,int a) {
    return (a&1 ? m%4:0)^(a&2 ? m/4:0);
}
bool unit(int m) {return act(m,1)&&act(m,2)&&act(m,3);}
void geometry(){
    int n=0;
    for(int x=1;x<16;x++)for(int y=x+1;y<16;y++)if((x^y)>y)
        L[n++]={x,y,x^y,0};
    assert(n==35);
    for(int u=1;u<16;u++){
        int p=0;
        for(int x=1;x<16;x++)if(!__builtin_parity(x&u))through[u][p++]=x;
        assert(p==7);
        for(auto &l:L)if(!__builtin_parity(l.x&u)&&!__builtin_parity(l.y&u))l.star|=1<<u;
        // An ambient linear map vanishing at a point outside the plane
        // represents each plane map exactly once.
        int a=__builtin_ctz(u);
        for(int j=0;j<64;j++){
            int f[16]={},k=j;
            for(int b=0;b<4;b++)if(b!=a){f[1<<b]=k%4;k/=4;}
            for(int x=1;x<16;x++) {
                if(x&(x-1))f[x]=f[x&(x-1)]^f[x&-x];
                for(int v=0;v<4;v++)if(v!=f[x])allowed[u][x][v]|=Mask(1)<<j;
            }
        }
    }
    for(auto l:L)assert(__builtin_popcount(l.star)==3);
}
struct Record {int score,j,t,h,g;};
Record Z[4][1<<14];
int B[16];
using Row=std::array<int,6>;
std::set<Row> profiles;
int cases=0;
void prepare(){
    for(int c=0;c<4;c++)for(int code=0;code<(1<<14);code++){
        int f[16]={},k[16]={};
        for(int x=1;x<8;x++)f[x]=act(B[x],c);
        for(int x=9;x<16;x++)f[x]=(code>>(2*(x-9)))&3;
        Record z{};
        for(auto l:L)if(!(f[l.x]^f[l.y]^f[l.z]))
            for(int s=l.star;s;s&=s-1)k[__builtin_ctz(s)]++;
        for(int u=1;u<16;u++){
            Mask choices=~Mask(0);
            for(int x:through[u])choices&=allowed[u][x][f[x]];
            z.score+=__builtin_popcountll(choices);
            if(k[u]==7)z.j|=1<<u;
            if(k[u]==4)z.t|=1<<u;
        }
        for(auto l:L)if(!(f[l.x]^f[l.y]^f[l.z])){
            int j=__builtin_popcount(z.j&l.star),t=__builtin_popcount(z.t&l.star);
            z.h+=t*(t-1);
            z.g+=t*j;
        }
        Z[c][code]=z;
    }
}
void evaluate(){
    int shift[4]={};
    for(int c=0;c<4;c++)for(int x=9;x<16;x++)shift[c]|=act(B[x],c)<<(2*(x-9));
    for(int i=0;i<16384;i++){
        int J=0,T=0,A=-495,h=0,g=0;
        for(int c=0;c<4;c++){
            Record a=Z[c][i^shift[c]];
            assert(!((J|T)&(a.j|a.t)));
            J|=a.j;T|=a.t;A+=a.score;h+=a.h;g+=a.g;
        }
        int m=__builtin_popcount(J),t=__builtin_popcount(T),r=15-m-t;
        assert(m>=1&&A>=t&&r>=0);
        // Sum the squared distances of the four scaled coordinates 8J_c-R
        // over unordered pairs. Indicator planes in one board have one owner.
        int dist=64*m*t+84*m*r+4*t*r;
        int slack=8*637*A+592*(15-m)-15*dist-249*(h-g);
        assert(slack>=0);
        profiles.insert({m,A,t,g,h,slack});
        ++cases;
    }
}
void generate(int x){
    if(x==16){evaluate();return;}
    for(int v=0;v<16;v++){
        bool ok=true;
        for(int y=1;y<x;y++)if(y<(x^y)&&(x^y)<x&&!unit(B[y]^B[x^y]^v))ok=false;
        if(ok){B[x]=v;generate(x+1);}
    }
}
int main(){
    geometry();
    for(int m=0;m<16;m++)if(unit(m)){
        // Value m at point 7 of the normalized inside plane, 9 elsewhere.
        // Set all four basis matrices to zero by subtracting a linear map.
        for(int x=1;x<8;x++)B[x]=(x==7?m:9)^(__builtin_parity(x)?9:0);
        B[8]=0;
        prepare();
        int n=cases;
        generate(9);
        std::printf("inside %d, count %d\n",m,cases-n);
        assert(cases-n==(m==9?636:188)*16384);
    }
    assert(profiles.size()==1791);
    int tight=0;
    for(auto z:profiles)if(!z[5]){
        std::printf("equality m A T g h = %d %d %d %d %d\n",z[0],z[1],z[2],z[3],z[4]);
        tight++;
    }
    assert(tight==4);
    std::printf("%d cases, %zu profiles\n",cases,profiles.size());
}
