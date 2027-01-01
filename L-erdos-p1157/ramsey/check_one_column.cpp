// Joint check with the first column fixed. Compile this translation unit alone.
#define PALETTE_OFFSET_UTILITIES
#include "check_field_offsets.cpp"
#undef PALETTE_OFFSET_UTILITIES
int mat(int a,int c) { return ((c&1)?a&3:0)^((c&2)?a>>2:0); }
std::array<Score,256> atlas[15];
void tables(const Values& B) {
    for(int j=0;j<15;j++){
        Values f[4]{};
        int m[4]{};
        for(int c=0;c<4;c++){
            for(int t=1;t<16;t++)f[c][t]=mat(B[t],c);
            m[c]=chart(planes[j],f[c]);
        }
        for(int k=0;k<256;k++){
            Score v{};
            for(int c=0;c<4;c++) {
                auto p=decode(k^m[c]);
                int n=0,z=0;
                for(int l=1;l<8;l++) {
                    int t=normal(l,p);
                    n+=!t;z+=t==p[0];
                }
                v.joint|=n==7;
                if(z==7) {assert(n==0||n==7);v.cost+=n?0:15;}
                else if(z==3) {assert(n==0||n==3||n==4);v.cost+=n==0?11:(n==3?8:6);}
                else {assert(z==1&&(n==1||n==2));v.cost+=n==1?9:8;}
            }
            v.cost-=33;
            v.price=v.cost==0?(v.joint?0:3):(v.cost>=3?7:4);
            v.price*=6;
            if(v.cost==0 && !v.joint) {
                int x=0;
                for(int c=1;c<4;c++){
                    auto a=decode(m[c]);
                    if(a[0]==a[1] && a[0]==a[2] && a[0]==a[3])x++;
                }
                if(x==0)v.price++;
            }
            atlas[j][k]=v;
        }
    }
}
#ifndef SPANNING_UTILITIES
// Bit zero selects the even matrix with first column 2. A set bit selects the odd option.
void low(int r,int mask){
    Values B{};
    for(int x=1;x<16;x++)
        B[x]=(x&((1<<r)-1))?9:((mask>>((x>>r)-1)&1)?6:14);
    tables(B);
    int delta0=INT_MAX;
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int expense=0,credit=0;
        for(int k=0;k<15;k++) {
            Score v=atlas[k][idx[i][k]+2*idx[j][k]];
            if(k+1<(1<<r))expense+=12-v.cost;
            else credit+=r==1?12-v.cost:v.price;
        }
        int a=r==1?5*credit-14*expense:credit-6*expense;
        if(a<delta0)delta0=a;
    }
    assert(delta0>=0);
}
void high(int b,int c){
    Values B{};
    for(int x=1;x<16;x++) B[x]=(x==8)?c:(Q(x%8)?b:9);
    tables(B);
    std::fill(psi,psi+16384,INT_MAX);
    int lo=INT_MAX,minA=INT_MAX;
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int residual=0,totalA=0;
        for(int k=0;k<15;k++) {
            Score v=atlas[k][idx[i][k]+2*idx[j][k]];
            totalA+=v.cost;
            residual+=k<7?60*v.cost-3*v.price:90*v.cost;
        }
        minA=std::min(totalA,minA);
        int key=delta[i]+2*delta[j];
        psi[key]=std::min(psi[key],residual);
        lo=std::min(lo,residual);
    }
    printf("high b %d c %d minimum %d negatives %d\n",b,c,lo,
        int(std::count_if(psi,psi+16384,[](int p){return p<0;})));fflush(stdout);
    if(b==7) {
        if(c==14)section(192,276);
        else section(312,120);
    }
    assert(minA==((b==7&&c==14)?0:2));
}

int main() {
    prepare();
    for(int b:{7,11})for(int c:{14,6})high(b,c);
    for(int m=0;m<8;m++)low(2,m);
    puts("rank-two masks 8, offsets per mask 4194304");
    for(int m=0;m<128;m++)low(1,m);
    puts("rank-one masks 128, offsets per mask 4194304");
}
#endif
