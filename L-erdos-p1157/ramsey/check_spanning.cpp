// Extension through a spanning family of special five-spaces.
// Build this translation unit alone with C++17 and assertions enabled.
#define SPANNING_UTILITIES
#include "check_one_column.cpp"
#undef SPANNING_UTILITIES
#include <set>

// An affine permutation is encoded by its matrix and two high offset bits.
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
void rankZero(){
    std::fill(minD,minD+13,10000);
    for(int i:palette)inv[i]=1;
    for(int a=0;a<64;a++)for(int b=0;b<64;b++)for(int c=0;c<64;c++)
    if(inv[a&15]&&inv[b&15]&&inv[c&15]&&inv[(a^b^c)&15])cost[a][b][c]=loss({0,a^b^c,a,a,b,b,c,c});
    // A nonzero defect changes each opposite pair by the same translation.
    int least=100;
    for(int a=0;a<64;a++)for(int b=0;b<64;b++)for(int c=0;c<64;c++)
    if(inv[a&15]&&inv[b&15]&&inv[c&15]&&inv[(a^b^c)&15])
        for(int u:{16,32,48})least=std::min(least,loss({0,a^b^c^u,a,a^u,b,b^u,c,c^u}));
    assert(least>=9);
    R A{};A[1]=9;extend(A,2);
    assert(ctr==3014656);
    for(int i=0;i<13;i++)assert(5*minD[i]>=11*i);
    printf("rank zero %d\n",ctr);
    for(int i=0;i<13;i++)if(minD[i]<=1000)printf("d=%d cost %d\n",i,minD[i]);
}

// Prices in sixths. The projected line has matrix 9 or 7.
// The old price depends on whether the matrix ratio is a three-cycle.
int price(Score z,int c){
    if(c==9||c==7){
        if(z.cost==12)return 66;
        if(!z.price)return 54;
        if(z.price==18)return 19;
    }
    return z.price;
}
void rankOne(){
    int n=0;
    for(int a:palette)for(int b:palette)for(int c:palette) {
        if(!inv[a^b^c])continue;
        assert(a==b || b==c || a==c);
        n++;
    }
    assert(n==96);
    for(int a:palette)for(int b:palette) {
        Values B{};
        for(int i=1;i<16;i++)B[i]=i%4?9:i==12?b:a;
        tables(B);
        int worst=INT_MAX;
        for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
            int balance=0;
            for(int k=0;k<15;k++) {
                Score z=atlas[k][idx[i][k]+2*idx[j][k]];
                if(k<3)balance-=6*(12-z.cost);
                else balance+=price(z,((k+1)>>2)==3?b:a);
            }
            worst=std::min(worst,balance);
        }
        assert(worst>=0);
    }
    puts("rank one 96 triples, 36 ordered matrix pairs, 4194304 offsets per pair");
}
int coupled[16384][256];
std::vector<Values> perms;
void makeperms(){
 for(int i=1;i<16;i++)for(int j=1;j<16;j++)if(polar(i,j))
 for(int h=1;h<16;h++)if(!polar(i,h)&&!polar(j,h))
 for(int l=1;l<16;l++)if(polar(h,l)&&!polar(i,l)&&!polar(j,l)){
     Values v{};
     for(int k=1;k<16;k++)v[k]=((k&1)?i:0)^((k&2)?j:0)^((k&4)?h:0)^((k&8)?l:0);
     perms.push_back(v);
 }
 assert(perms.size()==720);
}
Values canonical(Values v){
 Values b=v;
 for(const auto& P:perms)for(int c=1;c<4;c++){
    Values a{};
    for(int i=1;i<16;i++)a[i]=mul(c,v[P[i]]^v[P[1]]);
    b=std::min(a,b);
 }
 return b;
}
void checkSections(int c) {
    int embed[16][8]={};
    for(int h=1;h<=15;h++) {
        int i=1,j=1;
        while(i<16 && (h==i||polar(h,i)))i++;
        while(j<16 && (polar(h,j)||!polar(i,j)))j++;
        assert(i<16&&j<16);
        for(int k=1;k<8;k++)embed[h][k]=((k&1)?i:0)^((k&2)?j:0)^((k&4)?h:0);
    }
    for(int k=1;k<8;k++)assert(embed[4][k]==k);
    std::set<Values> bad; int hits=0;int neg=0,all=0,best=INT_MAX;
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
            if(sum<=0){hits++;bad.insert(canonical(v));}
            all++;
            best=std::min(best,sum);

        }
    }

    assert(bad.size()==3);
    int costTable[15][256],keys[2048][15];
    for(int h=1;h<=15;h++) {
        std::vector<int> u(8);
        for(int k=1;k<=7;k++)u[k]=embed[h][k];
        for(int i=0;i<2048;i++)keys[i][h-1]=chart(u,scalar(i));
    }
    int least=INT_MAX;
    for(const auto& v:bad) {
        for(int h=1;h<=15;h++) {
            int w=0;
            for(int k=1;k<=7;k++)w|=v[embed[h][k]]<<(2*k-2);
            for(int k=0;k<256;k++)costTable[h-1][k]=coupled[w][k];
        }
        int opt=INT_MAX;
        for(int i=0;i<2048;i++)for(int j=0;j<2048;j++) {
            int r=0;
            for(int h=0;h<15;h++)r+=costTable[h][keys[i][h]+2*keys[j][h]];
            opt=std::min(r,opt);
        }
        least=std::min(least,opt);
    }
    printf("matrix %d negatives %d extensions %d weak min %d hits %d orbits %d coupled min %d\n",
           c,neg,all,best,hits,int(bad.size()),least);
    assert(all==65536*neg);
    if(c==9)assert(neg==1488 && best==-684 && hits==6336 && least==5598);
    else assert(c==7 && neg==900 && best==-504 && hits==3168 && least==4068);
}
void rankTwo(int c){
    Values B{};
    for(int x=1;x<16;x++) B[x]=(x==8)?c:(Q(x%8)?7:9);
    tables(B);
    std::fill(psi,psi+16384,INT_MAX);
    for(auto& row:coupled)std::fill(row,row+256,INT_MAX);
    for(int i=0;i<2048;i++)for(int j=0;j<2048;j++){
        int r=0;
        for(int k=0;k<15;k++) {
            Score z=atlas[k][idx[i][k]+2*idx[j][k]];
            r+=k<7?60*z.cost-3*price(z,c):90*z.cost;
        }
        int key=delta[i]+2*delta[j],chartKey=idx[i][7]+2*idx[j][7];
        assert(coupled[key][chartKey]==INT_MAX);
        coupled[key][chartKey]=r;
        psi[key]=std::min(psi[key],r);
    }
    checkSections(c);
}
int main(){
    prepare();
    rankZero();
    rankOne();
    makeperms();
    for(int c:{9,7})rankTwo(c);
}
