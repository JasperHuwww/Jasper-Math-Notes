// Joint check with the first column fixed. Compile this translation unit alone.
#define PALETTE_OFFSET_UTILITIES
#include "../check_field_offsets.cpp"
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

int main(){
prepare();
for(int a:{9,14,6})for(int b:{9,13,6,14,7,11}){
    Values B{};
    for(int i=1;i<16;i++)B[i]=i%4?9:i==12?b:a;
    tables(B);
    int worst=INT_MAX,u=0,v=0;
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int expense=0,credit=0;
        for(int k=0;k<15;k++) {
            Score z=atlas[k][idx[i][k]+2*idx[j][k]];
            if(k<3)expense+=12-z.cost;
            else {
                int h=(k+1)>>2;
                int c= h==3?b:a;
                if(z.cost==12)z.price=100;
                if(c!=6&&c!=13&&c!=11) {
                    if(z.price==0)z.price=54;
                    if(c==9 && z.price==18)z.price=20;
                }
                credit+=z.price;
            }
        }
        if(credit-6*expense<worst){worst=credit-6*expense;u=i;v=j;}
    }
    printf("a %d b %d worst %d  ",a,b,worst);
    if(worst<0)for(int k=0;k<15;k++){
        Score z=atlas[k][idx[u][k]+2*idx[v][k]];
        printf("%d/%d ",z.cost,z.price);
    }
    puts("");
}
}
