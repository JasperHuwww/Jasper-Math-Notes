// Joint check with the first column fixed. Compile this translation unit alone.
#define PALETTE_OFFSET_UTILITIES
#include "../check_field_offsets.cpp"
#undef PALETTE_OFFSET_UTILITIES
int mat(int a,int c) { return ((c&1)?a&3:0)^((c&2)?a>>2:0); }

using L=std::array<int,3>;
using R=std::array<int,8>;
const L lines[7]={{1,2,3},{1,4,5},{1,6,7},{2,4,6},{2,5,7},{3,4,7},{3,5,6}};
int inv[16],cost[64][64][64],minD[13],ctr;
int loss(const R& P){
    int d=45;
    for(int c=0;c<4;c++){
        int w=0,k=0,z=0;
        int b[8]{};
        for(int i=1;i<=7;i++){b[i]=(P[i]>>4)^mat(P[i]&15,c);w^=b[i];k+=b[i]==0;}
        for(int i=1;i<=7;i++)z+=b[i]==w;
        if(z==7) {assert(k==0||k==7);d-=k?0:15;}
        else if(z==3) {assert(k==0||k==3||k==4);d-=k==0?11:(k==3?8:6);}
        else {assert(z==1&&(k==1||k==2));d-=k==1?9:8;}
    }
    return d;
}
int palette[6]={9,13,6,14,7,11};
void extend(R& A,int i){
    if(i==8){
        int sum=0;
        R P{};int j=1;
        for(auto L:lines){
            int a=A[L[0]],b=A[L[1]],c=A[L[2]];
            P[j++]=a^b^c;
            sum+=cost[a][b][c];
        }
        int d=loss(P);
        minD[d]=std::min(minD[d],sum);
        ctr++; return;
    }
    for(int a:palette){
        bool ok=true;
        for(auto L:lines)if(L[2]==i && !inv[(a^A[L[0]]^A[L[1]])&15])ok=false;
        if(ok)for(int b=0;b<4;b++){
            A[i]=a+16*b;
            extend(A,i+1);
        }
    }
}
int main(){
    std::fill(minD,minD+13,10000);
    for(int i:palette)inv[i]=1;
    for(int a=0;a<64;a++)for(int b=0;b<64;b++)for(int c=0;c<64;c++)
    if(inv[a&15]&&inv[b&15]&&inv[c&15]&&inv[(a^b^c)&15])cost[a][b][c]=loss({0,a^b^c,a,a,b,b,c,c});
    R A{};A[1]=9;extend(A,2);
    printf("cases %d\n",ctr);
    for(int i=0;i<13;i++)if(minD[i]<=1000)printf("d=%d cost %d\n",i,minD[i]);
}
