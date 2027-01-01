#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
#include <map>
int Q(int i){return (i&1)*((i>>1)&1)^((i>>2)&1)*((i>>3)&1);}
int pairbit(int i,int j){return Q(i)^Q(j)^Q(i^j);}
int score[16384];
int indices[16][8];
void build(){
    for(int h=1;h<=15;h++){
        int i=1,j=1;
        while(h==i||pairbit(h,i))i++;
        while(pairbit(h,j)||!pairbit(i,j))j++;
        assert(i<16&&j<16);
        for(int k=1;k<8;k++)indices[h][k]=((k&1)?i:0)^((k&2)?j:0)^((k&4)?h:0);
    }
    for(int u=0;u<16384;u++)score[u]=10000000;
    int k,b,r,w,l,x,d,n;
    while(scanf("%d%d%d%d%d%d%d%d",&k,&b,&r,&w,&l,&x,&d,&n)==8){
       int m=15*r+18*w+22*l+60*x;
       if (k==2) {assert(m>=5*d);continue;}
       score[b]=std::min(score[b],350*(2*(w+2*l+7*x)+3*d)-41*m);
    }
}
int main(){
 build();
 int best=999999,nn=0,neg=0;
 std::vector<int> counts(16);
 for(int b=0;b<16384;b++)if(score[b]<0){
   if(b&3)continue;
   int t=b;while(!(t&3))t>>=2;
   if((t&3)!=1)continue;
   int u[16]={};
   for(int i=1;i<8;i++)u[i]=b>>(2*i-2)&3;
   assert(indices[4][1]==1&&indices[4][2]==2);
   for(int z=0;z<65536;z++){
     for(int i=8;i<16;i++)u[i]=z>>(2*i-16)&3;
     int sum=0,cnt=0;
     for(int h=1;h<=15;h++){
        int v=0;
        for(int k=1;k<=7;k++)v|=u[indices[h][k]]<<(2*k-2);
        sum+=score[v];
        cnt+=score[v]<0;
     }
     nn++;neg+=sum<0;counts[cnt]++;
     if(sum<best){
        best=sum;
        printf("min %d %d %d %d\n",sum,cnt,b,z);
     }
   }
 }
 printf("order %d negative %d min %d\n",nn,neg,best);
 for(int i=0;i<16;i++)if(counts[i])printf("%d %d\n",i,counts[i]);
}

