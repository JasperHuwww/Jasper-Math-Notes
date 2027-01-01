// Joint check with the first column fixed. Compile this translation unit alone.
#define main initial_offset_checks
#include "check_field_offsets.cpp"
#undef main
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
    printf("low rank %d mask %d residual %d\n",r,mask,delta0);fflush(stdout);
}

// An arbitrary labeling of the 15 nonzero points. If any restriction
// has negative price balance, move it symplectically to <1,2,4>.
void runSection() {
    int embed[16][8]={};
    for(int h=1;h<=15;h++) {
        int i=1,j=1;
        while(i<16 && (h==i||polar(h,i)))i++;
        while(j<16 && (polar(h,j)||!polar(i,j)))j++;
        assert(i<16&&j<16);
        for(int k=1;k<8;k++)embed[h][k]=((k&1)?i:0)^((k&2)?j:0)^((k&4)?h:0);
    }
    for(int k=1;k<8;k++)assert(embed[4][k]==k);
    int neg=0,all=0,best=INT_MAX;
    for(int p:psi) {assert(p!=INT_MAX);neg+=p<0;}
    for(int b=0;b<16384;b++)if(psi[b]<0) {
        Values v{};
        for(int i=1;i<8;i++) v[i]=(b>>(2*i-2))&3;
        for(int z=0;z<65536;z++) {
            for(int i=8;i<16;i++) v[i]=(z>>(2*i-16))&3;
            int sum=0;
            for(int h=1;h<=15;h++) {
                int w=0;
                for(int k=1;k<=7;k++)w|=v[embed[h][k]]<<(2*k-2);
                sum+=psi[w];
            }
            all++;
            best=std::min(best,sum);
            
        }
    }
    std::printf("negative Fano assignments %d tested sections %d minimum %d\n",neg,all,best);
    
}

void high(int b,int c){
    Values B{};
    for(int x=1;x<16;x++) B[x]=(x==8)?c:(Q(x%8)?b:9);
    tables(B);
    std::fill(psi,psi+16384,INT_MAX);
    int lo=INT_MAX,lowA=INT_MAX;
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int residual=0,totalA=0;
        for(int k=0;k<15;k++) {
            Score v=atlas[k][idx[i][k]+2*idx[j][k]];
            totalA+=v.cost;residual+=k<7?60*v.cost-3*v.price:90*v.cost;
        }
        lowA=std::min(totalA,lowA);int key=delta[i]+2*delta[j];
        psi[key]=std::min(psi[key],residual);
        lo=std::min(lo,residual);
    }
    printf("high b %d c %d minimum %d negatives %d\n",b,c,lo,
        int(std::count_if(psi,psi+16384,[](int p){return p<0;})));fflush(stdout);
    printf("minA %d zeros %d\n",lowA,(int)std::count(psi,psi+16384,0));
}
void rankFour(int b){
    Values B{};
    for(int x=1;x<16;x++) B[x]=Q(x)?b:9;
    tables(B);
    int best=INT_MAX;
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int r=0;
        for(int k=0;k<15;k++)r+=atlas[k][idx[i][k]+2*idx[j][k]].cost;
        best=std::min(best,r);
    }
    printf("rankFour b %d minimum %d\n",b,best);
}
int main(){
    prepare();
    rankFour(11);
    for(int m:{0,1,3,7})low(2,m);
    for(int b:{11})for(int c:{14,6})high(b,c);
}

