#ifdef NDEBUG
#error Enable assertions for this check.
#endif
// Four-dimensional extensions at a plane with a distinguished zero colour.
// Labels use binary numbers, and matrices use successive two-bit columns.
#include <array>
#include <cassert>
#include <cstdio>
#include <set>
#include <vector>
#include <algorithm>
using Row=std::array<int,8>;
constexpr int M=16384;
constexpr int I=9, T=6, R=14;
constexpr int invertible[]={9,13,6,14,7,11};

int applyMatrix(int g,int c) {
    return ((c&1) ? (g&3) : 0) ^ ((c&2) ? (g>>2) : 0);
}
struct Totals {
    int S=0,Z=0,D=0,J=0,K=0;
};
Totals operator+(const Totals &a,const Totals &b) {
    return {a.S+b.S,a.Z+b.Z,a.D+b.D,a.J+b.J,a.K+b.K};
}
int score(int k,int z) {
    if (z==7) {assert(k==0||k==7);return k?0:15;}
    if (z==3) {assert(k==0||k==3||k==4);return k==0?11:(k==3?8:6);}
    assert(z==1&&(k==1||k==2));
    return k==1?9:8;
}
Totals evaluate(const std::array<int,7>& b) {
    int w=0;
    for(int x:b)w^=x;
    int k=std::count(b.begin(),b.end(),0);
    int z=std::count(b.begin(),b.end(),w);
    return {score(k,z),z,9*z-2*k*(k-1),int(k==7),k};
}
Totals data[4][M];
void prepare(const Row &H) {
    for(int c=0;c<4;c++)for(int t=0;t<M;t++) {
        Row g{},a{};
        for(int j=1;j<8;j++){
            g[j]=applyMatrix(H[j],c);a[j]=(t>>(2*j-2))&3;
        }
        Totals res=evaluate({g[1]^g[2]^g[3],g[1]^g[4]^g[5],g[1]^g[6]^g[7],
            g[2]^g[4]^g[6],g[2]^g[5]^g[7],g[3]^g[4]^g[7],g[3]^g[5]^g[6]});
        for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)for(int k=j+1;k<8;k++){
            int l=i^j^k;
            if(l<=k)continue;
            std::array<int,4> F{i,j,k,l};
            std::array<int,7> b{};
            b[0]=g[i^j]^g[i^k]^g[i^l];
            int t0=1;
            for(int x:F)for(int y:F)if(x<y)b[t0++]=a[x]^a[y]^g[x^y];
            res=res+evaluate(b);
        }
        data[c][t]=res;
    }
}
using Summary=std::array<int,5>;
std::set<Summary> summaries;
int countY;
void extend(const Row &H,Row &Y,int d) {
    if(d==8) {
        ++countY;
        Row s{};
        for(int c=1;c<4;c++)for(int i=1;i<8;i++)
            s[c]|=applyMatrix(Y[i],c)<<(2*i-2);
        for(int i=0;i<M;i++) {
            Totals a=data[0][i],b=a+data[1][i^s[1]]+data[2][i^s[2]]+data[3][i^s[3]];
            assert(b.K==15*7 && a.K%3==0 && b.J==a.J);
            int m=a.J,h=a.K/3,A=b.S-15*33,Z=b.Z,D=b.D-15*42;
            assert(A>=0 && 8*A>=m*(15-m));
            summaries.insert({m,h,A,Z,D});
        }
        return;
    }
    for(int q:invertible) {
        Y[d]=H[d]^q;
        bool ok=true;
        for(int j=1;j<d;j++) {
            int u=Y[d]^Y[j]^H[d^j];
            if(!(u&3)||!(u>>2)||((u>>2)==(u&3)))ok=false;
        }
        if(ok)extend(H,Y,d+1);
    }
}
int main() {
    for(int a:{I,T,R}) {
        Row H{0,a,I,I,I,I,I,I},Y{};
        prepare(H);
        countY=0;
        extend(H,Y,1);
        assert(countY==(a==I?636:188));
        std::fprintf(stderr,"type %d, matrix extensions %d, cumulative profiles %zu\n",a,countY,summaries.size());
    }
    assert(summaries.size()==2371);
    std::array<int,16> smallest;
    smallest.fill(1000);
    for(auto u:summaries) smallest[u[0]]=std::min(smallest[u[0]],u[2]);
    for(int m=0;m<=15;m++) if(smallest[m]<1000)
        std::printf("indicator planes %d minimum total excess %d\n",m,smallest[m]);
}
